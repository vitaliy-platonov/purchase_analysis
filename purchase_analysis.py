purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]


def total_revenue(purchases):
    total = 0

    for purchase in purchases:
        total += purchase["price"] * purchase["quantity"]

    return total


def items_by_category(purchases):
    result = {}

    for purchase in purchases:
        category = purchase["category"]
        item = purchase["item"]

        if category not in result:
            result[category] = []

        if item not in result[category]:
            result[category].append(item)

    return result


def expensive_purchases(purchases, min_price):
    result = []

    for purchase in purchases:
        if purchase["price"] >= min_price:
            result.append(purchase)

    return result


def average_price_by_category(purchases):
    prices = {}
    result = {}

    for purchase in purchases:
        category = purchase["category"]
        price = purchase["price"]

        if category not in prices:
            prices[category] = []

        prices[category].append(price)

    for category in prices:
        result[category] = sum(prices[category]) / len(prices[category])

    return result


def most_frequent_category(purchases):
    quantities = {}

    for purchase in purchases:
        category = purchase["category"]
        quantity = purchase["quantity"]

        if category not in quantities:
            quantities[category] = 0

        quantities[category] += quantity

    return max(quantities, key=quantities.get)


print("Общая выручка:", total_revenue(purchases))
print("Товары по категориям:", items_by_category(purchases))
print("Покупки дороже 1.0:", expensive_purchases(purchases, 1.0))
print("Средняя цена по категориям:", average_price_by_category(purchases))
print(
    "Категория с наибольшим количеством проданных товаров:",
    most_frequent_category(purchases)
)