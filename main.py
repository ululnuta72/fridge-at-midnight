"""Write the midnight-fridge one-liner for the grader.

The scene: opening the fridge at midnight "just to look" — and being
caught. The leftovers stand in the fridge light like suspects in a
police lineup, and every one of them points at the cheese.
"""

import os
from pathlib import Path

LINE = (
    "I opened the fridge at midnight 'just to look,' and the "
    "leftovers, lit like a police lineup, all pointed at the "
    "cheese I'd promised my doctor I'd never met."
)


def check(line):
    """The gate wants 1-280 characters of UTF-8 on a single line."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-280")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be one trimmed line, no newlines")
    # The brief asks for one sentence: exactly one full stop, at the end.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be a single sentence ending in a full stop")
    return line


def main():
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError("the written copy differs from the line")
    print(f"fridge lineup: wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
