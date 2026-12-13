"""Funniest One-Line Review of Being Human Wins — entry program.

Writes one product review of being a human (a single sentence of at
most 25 words and 180 characters, closing with a star rating) to
/output/entry.txt and prints it to stdout. The review treats the body
like a shipped product: sleep is an add-on, knees have an expiry date,
and back pain is a subscription that renews itself.

The output folder defaults to ``/output`` (the judge sandbox) and can be
redirected with the ``MAKEFUN_OUTPUT_DIR`` environment variable for a
local dry run. Failures go to stderr with a non-zero exit code.
"""

import os
import sys
from pathlib import Path

MAX_LINE_LENGTH = 180
MAX_WORDS = 25

LINE = (
    "Sleep is sold separately, knees expire at thirty, and the free "
    "trial of back pain auto-renews every morning ★★☆☆☆."
)


def validate_line(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the bounty rules."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty without outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_LINE_LENGTH}"
        )
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry line exceeds {MAX_WORDS} words")
    return line


def write_entry(line: str, out_dir: Path) -> Path:
    """Write ``line`` plus a trailing newline to ``out_dir/entry.txt``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the line, write it out, and echo it; 0 on success."""
    try:
        line = validate_line(LINE)
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        write_entry(line, out_dir)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
