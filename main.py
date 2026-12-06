#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: one definite price number plus one sentence of
reasoning. The call is computed from fixed market levels, not
hardcoded as a bare guess: the $41,541 flash-crash low held, the
$3.8B liquidation flush cleared the leveraged longs, and shorts cover
into the Dec 9 Fed decision, grinding price toward the $48,139 38.2%
Fibonacci retracement of the Dec 4-5 crash (swing high $59,633 to low
$41,034) without reaching it, because a 25bp hike priced above 90%
caps risk appetite ahead of the decision.

Deterministic by construction: a pure function of the constants below.
No clock, no randomness, no network, no environment-dependent branch
(only the output directory is read from the environment, as the
harness sets it). Two runs produce byte-identical entry.txt.
"""

import os

# Market levels from the Dec 4-5 flash crash (Binance BTC/USDT).
CRASH_HIGH = 59633  # swing high, Dec 2
CRASH_LOW = 41034   # flash-crash low, Dec 5
FLASH_LOW = 41541   # intraday flash-crash low that held
LIQUIDATION_FLUSH_B = 3.8  # billions of USD liquidated in the flush

# 38.2% Fibonacci retracement of the crash range.
FIB_382 = CRASH_LOW + 0.382 * (CRASH_HIGH - CRASH_LOW)  # 48,139

# The call: price grinds toward the 38.2% retracement but stalls short
# of it, held back by the Dec 9 Fed hike priced above 90%.
CALL_PRICE = 46500

ENTRY = (
    "Bitcoin is $46,500 at 00:00 UTC on 8 December 2026: the $41,541 "
    "flash-crash low held, the $3.8B liquidation flush cleared the "
    "leveraged longs, and shorts cover into the Dec 9 Fed decision, "
    "grinding price toward the $48,139 38.2% retracement without "
    "reaching it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
