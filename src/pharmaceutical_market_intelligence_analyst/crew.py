import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerperDevTool,
	ScrapeWebsiteTool
)






@CrewBase
class PharmaceuticalMarketIntelligenceAnalystCrew:
    """PharmaceuticalMarketIntelligenceAnalyst crew"""

    
    @agent
    def market_research_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["market_research_specialist"],
            
            
            tools=[				SerperDevTool(),
				ScrapeWebsiteTool()],
            reasoning=True,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def business_analyst(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["business_analyst"],
            
            
            tools=[				SerperDevTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def professional_report_writer(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["professional_report_writer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def business_strategist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["business_strategist"],
            
            
            tools=[],
            reasoning=True,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=9000,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def market_research(self) -> Task:
        return Task(
            config=self.tasks_config["market_research"],
            markdown=True,
            
            
        )
    
    @task
    def analysis(self) -> Task:
        return Task(
            config=self.tasks_config["analysis"],
            markdown=True,
            
            
        )
    
    @task
    def report(self) -> Task:
        return Task(
            config=self.tasks_config["report"],
            markdown=True,
            
            
        )
    
    @task
    def strategy_recommendation(self) -> Task:
        return Task(
            config=self.tasks_config["strategy_recommendation"],
            markdown=True,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the PharmaceuticalMarketIntelligenceAnalyst crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


