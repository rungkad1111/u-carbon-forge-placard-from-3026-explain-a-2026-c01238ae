#!/usr/bin/env python3
"""Placard from 3026 — write the museum wall card to the output directory.

Reads the single-sentence placard from placard.txt next to this file and
writes its exact bytes to entry.txt under MAKEFUN_OUTPUT_DIR (or /output).
Deterministic: the same input bytes always produce the same output bytes.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    placard = (here / "placard.txt").read_bytes()
    text = placard.decode("utf-8")
    # Gate from the brief: one text, 1-280 characters, not only whitespace.
    if not 1 <= len(text) <= 280 or not text.strip():
        raise ValueError(f"placard must be 1-280 non-blank characters, got {len(text)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(placard)


if __name__ == "__main__":
    main()
