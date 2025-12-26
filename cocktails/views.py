from django.shortcuts import render

# База данных коктейлей
COCKTAILS_DB = {
    'long_island': {
        'name': 'Long Island Iced Tea',
        'ingredients': ['ром', 'водка', 'джин', 'текила', 'ликер трипл сек', 'сок лимона', 'кола'],
        'description': 'Крепкий коктейль, который выглядит как обычный чай со льдом.',
        'recipe': 'Смешайте все алкогольные ингредиенты по 15 мл каждый, добавьте 25 мл лимонного сока и колу.',
        'image': 'long_island.jpg'
    },
    'mojito': {
        'name': 'Мохито',
        'ingredients': ['ром', 'содовая', 'мята', 'лайм', 'сахар'],
        'description': 'Освежающий кубинский коктейль с мятой и лаймом.',
        'recipe': 'Разомните мяту с лаймом и сахаром, добавьте ром, лед и содовую.',
        'image': 'mojito.jpg'
    },
    'bloody_mary': {
        'name': 'Кровавая Мэри',
        'ingredients': ['водка', 'томатный сок', 'лимонный сок', 'вустерский соус', 'табаско', 'сельдерей'],
        'description': 'Пряный коктейль, идеальный для бранча.',
        'recipe': 'Смешайте все ингредиенты в шейкере со льдом, украсьте стеблем сельдерея.',
        'image': 'bloody_mary.jpg'
    },
    'whiskey_sour': {
        'name': 'Виски Сауэр',
        'ingredients': ['виски', 'лимонный сок', 'сахарный сироп'],
        'description': 'Классический кисло-сладкий коктейль.',
        'recipe': 'Взбейте в шейкере виски, лимонный сок и сахарный сироп.',
        'image': 'whiskey_sour.jpg'
    },
    'margarita': {
        'name': 'Маргарита',
        'ingredients': ['текила', 'ликер трипл сек', 'лаймовый сок'],
        'description': 'Самый популярный коктейль на основе текилы.',
        'recipe': 'Смешайте в шейкере все ингредиенты и подавайте в бокале с соленой окантовкой.',
        'image': 'margarita.jpg'
    },
    'cosmopolitan': {
        'name': 'Космополитен',
        'ingredients': ['водка', 'ликер трипл сек', 'клюквенный сок', 'лаймовый сок'],
        'description': 'Элегантный и слегка сладкий коктейль.',
        'recipe': 'Смешайте все ингредиенты в шейкере со льдом и процедите.',
        'image': 'cosmopolitan.jpg'
    }
}

# Ингредиенты для выбора
INGREDIENTS = ['ром', 'водка', 'джин', 'текила', 'ликер трипл сек', 'сок лимона', 'кола', 
               'содовая', 'мята', 'лайм', 'сахар', 'томатный сок', 'вустерский соус', 
               'табаско', 'сельдерей', 'виски', 'сахарный сироп', 'клюквенный сок']

def index(request):
    return render(request, 'cocktails/index.html', {'ingredients': INGREDIENTS})

def find_cocktail(request):
    if request.method == 'POST':
        selected_ingredients = request.POST.getlist('ingredients')
        
        # Ищем подходящие коктейли
        matching_cocktails = []
        for cocktail_id, cocktail in COCKTAILS_DB.items():
            # Проверяем, есть ли выбранные ингредиенты в коктейле
            matching = all(ingredient in cocktail['ingredients'] for ingredient in selected_ingredients)
            if matching and selected_ingredients:
                matching_cocktails.append(cocktail)
        
        # Если нет полного совпадения, ищем частичное
        if not matching_cocktails and selected_ingredients:
            for cocktail_id, cocktail in COCKTAILS_DB.items():
                common_ingredients = set(selected_ingredients) & set(cocktail['ingredients'])
                if common_ingredients:
                    cocktail_copy = cocktail.copy()
                    cocktail_copy['match_percentage'] = len(common_ingredients) / len(cocktail['ingredients']) * 100
                    matching_cocktails.append(cocktail_copy)
        
        context = {
            'selected_ingredients': selected_ingredients,
            'cocktails': matching_cocktails[:3],  # Максимум 3 коктейля
            'all_cocktails': COCKTAILS_DB.values()
        }
        
        return render(request, 'cocktails/result.html', context)
    
    return render(request, 'cocktails/index.html', {'ingredients': INGREDIENTS})