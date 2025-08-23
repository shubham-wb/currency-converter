import requests

API_KEY="fca_live_OuF0BNMBpfk39l6XIVJVpLvdqRtEvQk8Trdnevpf"
BASE_URL=f"https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}"

CURRENCIES = ["USD","CAD","EUR","AUD","CNY"]

def convert_currency(base):
    currencies= ",".join(CURRENCIES)
    url = f"{BASE_URL}&base_currency={base}&currencies={currencies}"
    try:
        response = requests.get(url)
        data = response.json()
        return data
    except Exception as e:
        print("Invalid Currency")
        return None
    
while True:
    base = input("Enter the base currency (q for quit):").upper()
    if base=="Q":
        break
    
    data = convert_currency(base)
    print(data)
    if not data:
        continue 
    if base in data:
        del data[base]
    else:
        print(f"Base currency {base} not found in response.")
    for ticker, value in data.items():
        print(f"{ticker}:{value}")
 

