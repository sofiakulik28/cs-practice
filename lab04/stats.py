def parse_record(line):
    line = line.strip()
    parts = line.split(';')
    
    if len(parts) != 3:
        raise ValueError("ошибка")
    city = parts[0].strip()
    temp_str = parts[1].strip()
    date = parts[2].strip()

    if not city or not date:
        raise ValueError("...")

    temp = float(temp_str.replace(',', '.'))

    return {'city': city, 'temperature': temp, 'date': date}

def read_valid(lines):
    valid_records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            record = parse_record(line)
            valid_records.append(record)
        except ValueError:
            continue 
    return valid_records

def average_by_city(records):
    totals = {}
    counts = {}
    for r in records:
        city = r['city']
        temp = r['temperature']
        totals[city] = totals.get(city, 0) + temp
        counts[city] = counts.get(city, 0) + 1
        
    return {city: round(totals[city] / counts[city], 1) for city in totals}

def warmest_city(records):
    if not records:
        return ""

    averages = average_by_city(records)

    best_city = ""

    for city in averages:
        if best_city == "" or (averages[city] == averages[best_city] and city < best_city):
            best_city = city

    return best_city