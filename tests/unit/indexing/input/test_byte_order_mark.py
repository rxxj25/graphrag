# Copyright (c) 2026 Microsoft Corporation.
# Licensed under the MIT License

from pathlib import Path

import pytest
from graphrag_input import InputConfig, InputType, create_input_reader
from graphrag_storage import StorageConfig, create_storage


@pytest.mark.parametrize(
    ("input_type", "file_name", "content"),
    [
        (InputType.Csv, "input.csv", "text\r\nhello\r\n"),
        (InputType.Json, "input.json", '[{"text": "hello"}]'),
        (InputType.JsonLines, "input.jsonl", '{"text": "hello"}\n'),
        (InputType.Text, "input.txt", "hello"),
    ],
)
async def test_input_with_byte_order_mark(
    tmp_path: Path, input_type: str, file_name: str, content: str
):
    (tmp_path / file_name).write_text(content, encoding="utf-8-sig")
    reader = create_input_reader(
        InputConfig(type=input_type),
        create_storage(StorageConfig(base_dir=str(tmp_path))),
    )

    documents = await reader.read_files()

    assert [document.text for document in documents] == ["hello"]
