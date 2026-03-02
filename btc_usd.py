import pandas as pd
import matplotlib.pyplot as plt

print("Script started")

def main():
    filename = "btc_usd_dummy.csv"

    print("Checking file:", filename)

    try:
        df = pd.read_csv(filename)
        print("Loaded CSV successfully!")
    except Exception as e:
        print("ERROR loading CSV:", e)
        return

    print(df.head())

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"])

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Close"])
    plt.title("BTC/USD Close Price")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.xticks(rotation=45)
    plt.tight_layout()

    print("Showing graph...")
    plt.show()

if __name__ == "__main__":
    main()