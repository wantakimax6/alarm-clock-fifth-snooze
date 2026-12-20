"""Entry for the make.fun bounty "The Funniest One-Line Text From Your
Alarm Clock After the Fifth Snooze".

The gate: /output/entry.txt must be UTF-8 text of 1 to 139 characters,
not only white space. The judge compares entries head to head and prizes
concrete morning detail over generic wake-up jokes, so the line leans on
three specific images: the traffic alibi, the blanket burrito, and the
clock demoted to furniture.
"""

import os
from pathlib import Path

ENTRY = (
    "Fifth snooze. I told your boss you're stuck in traffic "
    "\u2014 you're stuck in a blanket burrito, and I'm just furniture now."
)


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def validate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(text) <= 139:
        raise ValueError(f"entry must be 1-139 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
