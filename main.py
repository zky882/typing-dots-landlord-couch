"""Emit the typing-dots one-liner as /output/entry.txt."""

import os

LINE = (
    "My landlord typed for 4 minutes, stopped; in that time I had "
    "mentally moved my couch out twice and apologized to it once."
)
DEST = "/output/entry.txt"
MAX_CHARS = 140


def guard(line):
    assert line.strip(), "blank line"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"line length {len(line)} outside 1-140"
    line.encode("utf-8")  # gate requires UTF-8 text


def emit():
    guard(LINE)
    payload = LINE + "\n"
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as fh:
        fh.write(payload)
    with open(DEST, encoding="utf-8") as fh:
        assert fh.read() == payload, "read-back differs from payload"


if __name__ == "__main__":
    emit()
