import random


def analyze_stock(symbol):
    price = round(random.uniform(80, 250), 2)
    trend_score = random.randint(-100, 100)

    if trend_score > 30:
        trend = "Bullish"
        recommendation = "HOLD / WATCH"
    elif trend_score < -30:
        trend = "Bearish"
        recommendation = "AVOID / REVIEW"
    else:
        trend = "Neutral"
        recommendation = "HOLD"

    if abs(trend_score) > 70:
        risk_level = "High"
    elif abs(trend_score) > 30:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "symbol": symbol.upper(),
        "price": price,
        "trend_score": trend_score,
        "trend": trend,
        "risk_level": risk_level,
        "recommendation": recommendation,
    }


def main():
    symbol = input("Enter stock symbol: ").strip()
    if not symbol:
        print("Please enter a stock symbol.")
        return

    result = analyze_stock(symbol)

    print("\n=== Simple Financial Analysis Report ===")
    print(f"Symbol: {result['symbol']}")
    print(f"Price: ${result['price']}")
    print(f"Trend Score: {result['trend_score']}")
    print(f"Trend: {result['trend']}")
    print(f"Risk Level: {result['risk_level']}")
    print(f"Recommendation: {result['recommendation']}")
    print("\nDisclaimer: This is a demo project and not financial advice.")


if __name__ == "__main__":
    main()
