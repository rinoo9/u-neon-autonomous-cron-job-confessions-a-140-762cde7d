import os
from pathlib import Path

EXCUSE = (
    "In my defense, '* * * * *' looked like a five-star review, "
    "so I did 43,200 encores this month."
)


def main() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
