# Mirija30/notebooks

## Resumen

`Mirija30/notebooks` no es un modelo de inteligencia artificial, sino un repositorio de cuadernos Jupyter (notebooks) publicado en Hugging Face bajo el identificador de usuario `Mirija30`. Su contenido corresponde a los materiales practicos del curso de agentes de Hugging Face (Hugging Face Agents Course), organizados por unidades e incluyendo ejemplos con librerias como smolagents, LlamaIndex y LangGraph.

El repositorio se distribuye con licencia Apache 2.0 y no incluye pesos, tokenizador ni configuracion de inferencia. Por tanto, no existe arquitectura, numero de parametros, ventana de contexto ni capacidades de generacion que evaluar. Su relevancia es exclusivamente formativa: sirve como indice de ejercicios para aprender a construir agentes basados en LLM.

Esta ficha documenta el repositorio tal como aparece en Hugging Face, indicando explicitamente los campos que no aplican o no estan disponibles, para evitar confundirlo con un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de notebooks, no es un modelo) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica (archivos `.ipynb` y un script `.py`) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio contiene cuadernos Jupyter que ilustran patrones de construccion de agentes: agentes de codigo, agentes multiagente, agentes de recuperacion (RAG), agentes con tool calling, agentes de vision, agentes con LlamaIndex y flujos con LangGraph, ademas de un cuaderno de ajuste supervisado (SFT) de Gemma con funcion de llamada a herramientas y otro de monitorizacion y evaluacion de agentes.

Los notebooks referencian modelos externos que el usuario debe cargar por su cuenta; el repositorio en si no incluye checkpoints, datasets de entrenamiento ni detalles de RLHF/DPO. No hay innovaciones tecnicas propias del autor mas alla de la organizacion didactica del material.

## Capacidades

- No es un modelo: no genera texto, codigo ni imagenes por si mismo.
- Proporciona ejemplos ejecutables de agentes basados en LLM mediante smolagents, LlamaIndex y LangGraph.
- Incluye cuadernos de tool calling, agentes de codigo, agentes multiagente y agentes de recuperacion.
- Incluye un ejemplo de agente de vision y un navegador web con vision.
- Incluye un cuaderno de SFT de Gemma con funcion de llamada a herramientas (etiquetas think en el contexto del curso).
- Incluye un cuaderno de monitorizacion y evaluacion de agentes.
- Las capacidades efectivas dependen del modelo que el usuario conecte en cada cuaderno.

## Casos de uso

- Formacion en construccion de agentes: el repositorio sirve como material practico para seguir el Hugging Face Agents Course, ejecutando cada cuaderno en local o en Colab para entender el ciclo de un agente.
- Prototipado de agentes de codigo: el cuaderno `code_agents.ipynb` permite experimentar con agentes que escriben y ejecutan codigo para resolver tareas.
- Diseno de sistemas multiagente: `multiagent_notebook.ipynb` ilustra la coordinacion entre varios agentes con roles diferenciados.
- Implementacion de RAG: `retrieval_agents.ipynb` muestra como combinar recuperacion de documentos con un LLM para responder preguntas sobre una base de conocimiento.
- Integracion de tool calling: `tool_calling_agents.ipynb` y `tools.ipynb` sirven para aprender a exponer funciones externas (APIs, calculadoras, busquedas) a un agente.
- Orquestacion con LlamaIndex y LangGraph: los cuadernos de las unidades 2.2 y 2.3 permiten comparar dos frameworks de orquestacion sobre tareas concretas como clasificacion de correo (`mail_sorting.ipynb`).
- Ajuste fino de un modelo para function calling: `bonus-unit1.ipynb` muestra un flujo de SFT sobre Gemma para mejorar el uso de herramientas.
- Evaluacion y observabilidad de agentes: `monitoring-and-evaluating-agents.ipynb` aporta patrones para medir calidad y trazar ejecuciones en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene modelos ni metricas de evaluacion propias.

## Requisitos de hardware

- No aplica para el repositorio en si: los notebooks son archivos de texto y no requieren GPU para abrirse.
- La ejecucion de los ejemplos depende del modelo que se conecte en cada cuaderno. Los cuadernos de smolagents, LlamaIndex y LangGraph suelen invocar APIs remotas (por ejemplo, Inference Providers de Hugging Face), en cuyo caso no se necesita GPU local.
- El cuaderno de SFT de Gemma (`bonus-unit1.ipynb`) requiere GPU con memoria suficiente para el modelo base y el ajuste; la VRAM concreta no esta especificada en la informacion disponible.
- Opciones de despliegue: no aplica al repositorio; los notebooks pueden ejecutarse en Jupyter, JupyterLab, VS Code o Google Colab.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Licencia | Contenido | Uso de GPU |
|---|---|---|---|---|
| `Mirija30/notebooks` | Repositorio de notebooks | apache-2.0 | Curso de agentes (smolagents, LlamaIndex, LangGraph) | Depende del modelo conectado |
| `huggingface/agents-course` | Repositorio de curso | no disponible en la informacion | Material original del Agents Course | Depende del modelo conectado |
| `huggingface/smolagents` | Libreria | apache-2.0 | Framework para agentes | Depende del modelo conectado |

No disponible para comparar con modelos de lenguaje, ya que este repositorio no es un modelo.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse ni desplegarse como tal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una copia personal o un espejo del material del curso.
- El contenido de los cuadernos puede quedar desactualizado respecto al curso original de Hugging Face.
- Algunos cuadernos dependen de APIs externas y de credenciales (tokens de Hugging Face), por lo que no son completamente reproducibles sin configuracion adicional.
- La licencia Apache 2.0 permite uso comercial del material, pero los modelos externos que se carguen en los cuadernos tienen sus propias licencias que deben revisarse por separado.
- No hay garantia de soporte ni mantenimiento por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mirija30/notebooks
- Curso de agentes de Hugging Face: https://huggingface.co/learn/agents-course/unit0/introduction
- Repositorio original de notebooks del curso: https://huggingface.co/agents-course/notebooks
- Cuaderno Unit 1 (Dummy Agent Library): https://huggingface.co/agents-course/notebooks/blob/main/unit1/dummy_agent_library.ipynb
- Cuaderno Unit 2.1 (Code Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/code_agents.ipynb
- Cuaderno Unit 2.1 (Multi-agent): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/multiagent_notebook.ipynb
- Cuaderno Unit 2.1 (Retrieval Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/retrieval_agents.ipynb
- Cuaderno Unit 2.1 (Tool Calling Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tool_calling_agents.ipynb
- Cuaderno Unit 2.1 (Tools): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tools.ipynb
- Cuaderno Unit 2.1 (Vision Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_agents.ipynb
- Script Unit 2.1 (Vision Web Browser): https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_web_browser.py
- Cuaderno Unit 2.2 (LlamaIndex - Agents): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/agents.ipynb
- Cuaderno Unit 2.2 (LlamaIndex - Components): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/components.ipynb
- Cuaderno Unit 2.2 (LlamaIndex - Tools): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/tools.ipynb
- Cuaderno Unit 2.2 (LlamaIndex - Workflows): https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/workflows.ipynb
- Cuaderno Unit 2.3 (LangGraph - Agent): https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/agent.ipynb
- Cuaderno Unit 2.3 (LangGraph - Mail Sorting): https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/mail_sorting.ipynb
- Cuaderno Bonus Unit 1 (Gemma SFT & Thinking Function Call): https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit1/bonus-unit1.ipynb
- Cuaderno Bonus Unit 2 (Monitoring & Evaluating Agents): https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit2/monitoring-and-evaluating-agents.ipynb
