#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — a single exact USD call for Friday 18 Dec 2026.

Writes the line verbatim to entry.txt.

Basis (checked 13 Dec 2026, ~00:30 UTC): BTC trades around $47,600–$48,000,
up ~2% on the day but still down ~45% year-to-date after a 9-week losing
streak. The $48,000 ceiling held twice this week, and traders are loading
Dec 25 puts struck $35,000–$45,000 — downside hedging, not dip-buying.
So the call is a modest drift down to $46,800 by Friday 18 Dec, not a
breakout and not a crash: resistance above, put flow below, momentum flat.
One number, one reason, checkable on Friday — no range, no hype, no
"could go either way".
"""

import os
from pathlib import Path

LINE = "Bitcoin closes next Friday at $46,800 — the $48,000 ceiling held twice this week while traders load Dec 25 puts, so the drift is down, not up."

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
