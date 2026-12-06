#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one Bitcoin price call to /output/entry.txt: a definite price
number for 00:00 UTC on 8 December 2026 plus one sentence of reasoning.

The call is a fixed, researched forecast. The program is deterministic:
no network, no randomness, no timestamps. Two runs produce
byte-identical output.

Research (6 Dec 2026, ~00:50 UTC, Finnhub/Binance + CoinGlass):
- BTC ~$43,300, down ~10% in 24h and ~27% in 7 days.
- 3 Dec close $52,853 -> 4 Dec $45,500 -> 5 Dec $45,028 -> 6 Dec ~$43,200.
- Intraday low $40,833; $3.9bn liquidated in the cascade;
  ETF outflows $715M + $536M = $1.25bn.
- Trigger: 2 Dec NSA post-quantum warning.
"""

import os

# The call: a definite price for 00:00 UTC on 8 December 2026, plus one
# sentence of reasoning. The driver (liquidation cascade + ETF outflows
# forcing sales into thin weekend liquidity) supports a modest further
# slide from ~$43,200 toward $42,000, not a new cliff.
ENTRY = (
    "Bitcoin trades at $42,400 at 00:00 UTC on 8 December 2026 because "
    "the $3.9 billion liquidation cascade and $1.25 billion in ETF "
    "outflows keep forcing sales into thin weekend liquidity, pushing "
    "price back toward $42,000 before dip buyers step in."
)


def main() -> None:
    """Write the call to /output/entry.txt and verify the gate."""
    text = ENTRY
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside 1-280 chars")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(encoded)} bytes, {len(text)} chars)")


if __name__ == "__main__":
    main()
