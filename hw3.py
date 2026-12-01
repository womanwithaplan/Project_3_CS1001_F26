from data import CountyDemographics

def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties:
        population = county.population['2014 Population']
        total = total + population
    return total

def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:
    state_list = []
    for county in counties:
        current_state = county.state
        if current_state == state:
            state_list.append(county)
    return state_list

#Calculate Sub-Populations
def population_by_education(counties: list[CountyDemographics], key: str) -> float:
    total_catogory = 0
    for county in counties:
        if key in county.education:
            percentage = county.education[key]
            population_total = county.population['2014 Population']
            num_catogory = population_total * percentage / 100
            total_catogory = total_catogory + num_catogory
    return total_catogory

def population_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    total_catogory = 0
    for county in counties:
        if key in county.ethnicities:
            percentage = county.ethnicities[key]
            population_total = county.population['2014 Population']
            num_catogory = population_total * percentage / 100
            total_catogory = total_catogory + num_catogory
    return total_catogory

def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total_catogory = 0
    for county in counties:
        if "Persons Below Poverty Level" in county.income:
            percentage = county.income["Persons Below Poverty Level"]
            population_total = county.population['2014 Population']
            num_catogory = population_total * percentage / 100
            total_catogory = total_catogory + num_catogory
    return total_catogory

def percent_by_education(counties: list[CountyDemographics], key: str) -> float:
    num = population_by_education(counties, str)
    total_pop = population_total(counties)
    percentage = (num/total_pop)*100
    return percentage

def percent_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    num = population_by_ethnicity(counties, str)
    total_pop = population_total(counties)
    percentage = (num/total_pop)*100
    return percentage

def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    num = population_below_poverty_level(counties)
    total_pop = population_total(counties)
    percentage = (num/total_pop)*100
    return percentage

def education_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    new_list = []
    for county in counties:
        if county.education[key] > threshold:
            new_list.append(county)
    return new_list

def education_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    new_list = []
    for county in counties:
        if county.education[key] < threshold:
            new_list.append(county)
    return new_list
                
def ethnicity_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    new_list = []
    for county in counties:
        if county.ethnicities[key] > threshold:
            new_list.append(county)
    return new_list

def ethnicity_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    new_list = []
    for county in counties:
        if county.ethnicities[key] < threshold:
            new_list.append(county)
    return new_list     
def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    new_list = []
    for county in counties:
        if county.income['Persons Below Poverty Level'] > threshold:
            new_list.append(county)
    return new_list 

def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    new_list = []
    for county in counties:
        if county.income['Persons Below Poverty Level'] < threshold:
            new_list.append(county)
    return new_list 