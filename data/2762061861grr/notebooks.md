# 2762061861grr/notebooks

## Resumen

El repositorio `2762061861grr/notebooks` no contiene un modelo de inteligencia artificial, sino una coleccion de cuadernos Jupyter (notebooks) educativos vinculados al curso de agentes de Hugging Face (Hugging Face Agents Course). El autor del repositorio es el usuario `2762061861grr`, que actua como espejo o copia de los materiales oficiales del curso, cuyo contenido original pertenece a la organizacion `agents-course` de Hugging Face.

El material cubre el uso de frameworks de agentes como smolagents, LlamaIndex y LangGraph, e incluye ejemplos de agentes de codigo, agentes multiagente, agentes de recuperacion (RAG), tool calling, agentes de vision y navegacion web, ademas de unidades sobre monitorizacion y evaluacion de agentes. No se trata, por tanto, de pesos entrenados ni de una arquitectura de red neuronal, sino de contenido formativo en formato `.ipynb` y `.py`.

Dado que el repositorio no aloja un modelo, la mayor parte de las especificaciones tecnicas habituales (parametros, contexto, cuantizacion, benchmarks) no son aplicables y se indican como no disponibles. La ficha se completa senalando la naturaleza real del artefacto y las implicaciones practicas para quien lo encuentre buscando un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de notebooks educativos, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el contenido de los notebooks esta en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica (archivos `.ipynb` y `.py`) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento asociado a este repositorio. El contenido son cuadernos Jupyter que documentan el uso de bibliotecas de agentes: smolagents (unidades 2.1), LlamaIndex (unidad 2.2) y LangGraph (unidad 2.3), ademas de una unidad introductoria con una libreria de agente ficticia ("Dummy Agent Library") y unidades bonus sobre ajuste fino de Gemma con funcion de pensamiento y sobre monitorizacion y evaluacion de agentes.

Los notebooks dependen de modelos externos que se invocan desde el codigo (por ejemplo, modelos servidos via la Inference API de Hugging Face o endpoints propios), pero el repositorio en si no incluye pesos, tokenizadores ni configuracion de entrenamiento. No hay datos sobre volumen de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- No aplica: el repositorio no implementa un modelo con capacidades de generacion, razonamiento o vision.
- Como material didactico, los notebooks ilustran:
  - Construccion de agentes de codigo con smolagents.
  - Patrones multiagente y orquestacion.
  - Agentes de recuperacion (retrieval agents) para RAG.
  - Tool calling y definicion de herramientas.
  - Agentes de vision y navegacion web basada en vision.
  - Flujos con LlamaIndex (componentes, herramientas, workflows).
  - Grafos de agentes con LangGraph (ejemplo de clasificacion de correo).
  - Ajuste fino supervisado (SFT) de Gemma con funcion de pensamiento.
  - Monitorizacion y evaluacion de agentes en produccion.

## Casos de uso

- Formacion de desarrolladores en agentes: los notebooks sirven como material guiado para aprender a construir agentes con smolagents, LlamaIndex y LangGraph, con ejemplos ejecutables paso a paso.
- Prototipado rapido de agentes de codigo: la unidad 2.1 permite partir de un agente que escribe y ejecuta codigo para resolver tareas, util como base para automatizaciones internas.
- Implementacion de RAG sobre documentacion propia: el notebook de retrieval agents muestra como conectar un modelo con un indice vectorial para responder preguntas sobre corpus privados.
- Orquestacion de pipelines multiagente: el ejemplo multiagente y el de LangGraph (clasificacion de correo) sirven de plantilla para dividir tareas complejas en subtareas delegadas.
- Automatizacion con tool calling: el notebook de tool calling agents ejemplifica como exponer funciones (APIs, calculadoras, busquedas) a un modelo para que las invoque de forma estructurada.
- Navegacion web automatizada con vision: el script `vision_web_browser.py` demuestra como un agente puede interpretar capturas de pantalla y operar sobre interfaces web, util para pruebas de UI o extraccion de datos.
- Evaluacion y monitorizacion de agentes: la unidad bonus 2 aporta patrones para medir calidad, coste y latencia de agentes antes de llevarlos a produccion.
- Ajuste fino de modelos abiertos para agentes: la unidad bonus 1 muestra un flujo de SFT sobre Gemma orientado a mejorar el razonamiento y el uso de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable, por lo que no procede comparar metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No aplica al repositorio en si: los notebooks se ejecutan en CPU o en el entorno de Google Colab / Jupyter local.
- Los requisitos reales dependen del modelo que se invoque desde cada notebook:
  - Si se usa la Inference API de Hugging Face, no se requiere GPU local.
  - Si se ejecuta un modelo abierto en local (por ejemplo, para las unidades de smolagents o el ajuste fino de Gemma), se necesitara VRAM acorde al tamano del modelo y a la cuantizacion elegida.
- Opciones de despliegue mencionadas o implicitas en el ecosistema: endpoints de Hugging Face, vLLM, llama.cpp, Ollama y TGI, segun el modelo concreto que se conecte.
- No se dispone de datos de latencia ni throughput porque el repositorio no fija un modelo de referencia.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, por lo que no existe una categoria de modelos comparables. Como referencia, el material original del curso se mantiene en `huggingface.co/agents-course/notebooks`, que es la fuente canonica frente a esta copia.

## Limitaciones y advertencias

- No es un modelo: quien llegue a este repositorio buscando pesos, tokenizador o ficha de rendimiento no los encontrara.
- Es una copia no oficial: el contenido pertenece al Hugging Face Agents Course y la fuente autorizada es la organizacion `agents-course`; esta copia puede quedar desactualizada respecto al original.
- Sin descargas ni interacciones: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no es un artefacto mantenido ni verificado por la comunidad.
- Contenido en ingles: los notebooks y sus explicaciones estan redactados en ingles, aunque la licencia apache-2.0 permite reutilizarlos y traducirlos.
- Dependencias externas: la ejecucion requiere credenciales (token de Hugging Face) y acceso a modelos servidos, por lo que los notebooks no son autocontenidos.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion, pero no otorga garantias sobre el contenido educativo ni sobre los modelos de terceros que se invoquen.
- Riesgo de confusion: el nombre generico `notebooks` y la ausencia de pipeline o tags de modelo pueden llevar a error en busquedas automatizadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/2762061861grr/notebooks
- Repositorio original del curso: https://huggingface.co/agents-course/notebooks
- Curso de agentes de Hugging Face: https://huggingface.co/learn/agents-course/unit0/introduction
- Unidad 1 - Dummy Agent Library: https://huggingface.co/agents-course/notebooks/blob/main/unit1/dummy_agent_library.ipynb
- Unidad 2.1 - Code Agents: https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/code_agents.ipynb
- Unidad 2.1 - Multi-agent Notebook: https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/multiagent_notebook.ipynb
- Unidad 2.1 - Retrieval Agents: https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/retrieval_agents.ipynb
- Unidad 2.1 - Tool Calling Agents: https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tool_calling_agents.ipynb
- Unidad 2.1 - Tools: https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/tools.ipynb
- Unidad 2.1 - Vision Agents: https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_agents.ipynb
- Unidad 2.1 - Vision Web Browser: https://huggingface.co/agents-course/notebooks/blob/main/unit2/smolagents/vision_web_browser.py
- Unidad 2.2 - LlamaIndex Agents: https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/agents.ipynb
- Unidad 2.2 - LlamaIndex Components: https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/components.ipynb
- Unidad 2.2 - LlamaIndex Tools: https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/tools.ipynb
- Unidad 2.2 - LlamaIndex Workflows: https://huggingface.co/agents-course/notebooks/blob/main/unit2/llama-index/workflows.ipynb
- Unidad 2.3 - LangGraph Agent: https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/agent.ipynb
- Unidad 2.3 - LangGraph Mail Sorting: https://huggingface.co/agents-course/notebooks/blob/main/unit2/langgraph/mail_sorting.ipynb
- Bonus Unit 1 - Gemma SFT & Thinking Function Call: https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit1/bonus-unit1.ipynb
- Bonus Unit 2 - Monitoring & Evaluating Agents: https://huggingface.co/agents-course/notebooks/blob/main/bonus-unit2/monitoring-and-evaluating-agents.ipynb
