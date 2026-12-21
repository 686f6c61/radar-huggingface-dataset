# fahad-fardin/veritas-gaia-agent

## Resumen

Veritas GAIA Agent es un agente de investigacion multimodal con capacidad de tool calling, construido sobre la libreria `smolagents` de Hugging Face (concretamente `ToolCallingAgent`). Lo desarrolla el usuario fahad-fardin como proyecto para la evaluacion de la Unit 4 del Hugging Face AI Agents Course sobre el benchmark GAIA Level 1 de validacion. No es un modelo de lenguaje en si mismo, sino un sistema orquestador que combina un LLM externo (por defecto Gemini via LiteLLM) con un conjunto de herramientas deterministas para resolver tareas de investigacion.

El agente no incluye pesos propios ni arquitectura neuronal: su "inteligencia" reside en el LLM externo que configura mediante `LiteLLM`, mientras que su valor anadido esta en el diseno del bucle de razonamiento y en el conjunto de herramientas especializadas (inspeccion de ficheros adjuntos, ejecucion de codigo Python en sandbox, busqueda web, Wikipedia, transcripciones de YouTube y extraccion de contenido de paginas web). Su relevancia actual radica en que ilustra un patron reproducible de agente de investigacion con fallbacks y resiliencia ante errores de API, orientado a benchmarks abiertos como GAIA.

El proyecto se publica bajo licencia MIT y su uso principal es la evaluacion en el leaderboard de la Unit 4 del curso de agentes de Hugging Face, aunque su arquitectura es extensible a otros escenarios de automatizacion documental y busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en `smolagents.ToolCallingAgent` con LLM externo via `LiteLLM` (no es un modelo neuronal propio) |
| Parametros totales | no disponible (depende del LLM externo configurado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (determinada por el LLM externo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no distribuye pesos; el artefacto es codigo Python) |

## Arquitectura y entrenamiento

El sistema se compone de un bucle de razonamiento nativo con tool calling implementado en `agent.py`, que emplea `smolagents.ToolCallingAgent` respaldado por `LiteLLMModel`. El modelo por defecto es `gemini/gemini-3.5-flash-lite`, con fallback automatico a `gemini/gemini-helium` ante picos de errores 503. El agente combina el razonamiento del LLM con ejecucion determinista de Python y un sintetizador de respaldo si se alcanza el limite de `max_steps`.

El conjunto de herramientas (`tools.py`) incluye: `inspect_attached_file`, que enruta adjuntos (`.xlsx`, `.csv`, `.pdf`, `.png`, `.jpg`, `.mp3`, `.wav`, `.py`, `.txt`) a `pandas`/`openpyxl`, `pypdf`, lectores de texto plano o analisis multimodal de Gemini, con fallback automatico a `gaia-benchmark/GAIA` via `hf_hub_download` si la ruta `/files/{task_id}` devuelve HTTP 404; `run_python_code`, ejecucion de Python en sandbox con guardas contra recorrido del sistema de ficheros; `google_web_search` con fallback a DuckDuckGo y Wikipedia; `wikipedia_search`, parser HTML de Wikipedia en ingles que preserva tablas e infoboxes; `get_youtube_transcript`; y `fetch_webpage_text` con extraccion de contenido principal via BeautifulSoup. El postprocesado aplica coincidencia exacta eliminando preambulos conversacionales, formato Markdown, prefijos `"FINAL ANSWER:"` y puntuacion final sobrante. No se documenta entrenamiento ni ajuste fino de ningun modelo.

## Capacidades

- Razonamiento con tool calling nativo mediante `ToolCallingAgent` de `smolagents`.
- Inspeccion multimodal de adjuntos: imagenes (`.png`, `.jpg`) y audio (`.mp3`, `.wav`) analizados por Gemini; documentos tabulares y PDF mediante pandas y pypdf.
- Ejecucion de codigo Python en sandbox para aritmetica, analisis tabular, ordenacion, decodificacion de cadenas y evaluacion de scripts.
- Busqueda web en vivo con Google Search grounding y fallback a DuckDuckGo y Wikipedia.
- Extraccion de contenido de paginas web y de transcripciones de YouTube.
- Parseo de Wikipedia en ingles preservando tablas e infoboxes.
- Postprocesado de respuestas orientado a evaluadores de coincidencia exacta (GAIA).
- Resiliencia: backoff exponencial ante errores 429 y 503, seguridad UTF-8 en consola Windows y cache local de respuestas (`answers_cache.json`).
- Ejecucion local y envio de resultados al leaderboard oficial de la Unit 4.

## Casos de uso

- Evaluacion en el benchmark GAIA Level 1: el agente resuelve las 20 preguntas de validacion combinando busqueda web, inspeccion de adjuntos y ejecucion de codigo, y envia las respuestas al leaderboard mediante `run_local_and_submit.py --submit`.
- Automatizacion de investigacion documental: dado un conjunto de PDFs, hojas de calculo y transcripciones, el agente extrae datos, ejecuta calculos con `run_python_code` y sintetiza una respuesta verificable.
- Analisis de datos tabulares adjuntos: `inspect_attached_file` enruta `.csv` y `.xlsx` a pandas/openpyxl, permitiendo consultas agregadas sin salir del bucle del agente.
- Verificacion de hechos con fuentes en linea: la combinacion de `google_web_search`, `wikipedia_search` y `fetch_webpage_text` permite contrastar afirmaciones contra fuentes primarias y secundarias.
- Extraccion de conocimiento de videos: `get_youtube_transcript` recupera subtitulos para responder preguntas sobre contenido audiovisual referenciado en una tarea.
- Prototipado de agentes para el curso de Hugging Face: el repositorio sirve como plantilla reproducible para construir agentes con `smolagents` y patrones de fallback.
- Procesamiento de tareas con adjuntos remotos: el fallback a `hf_hub_download` sobre `gaia-benchmark/GAIA` permite resolver tareas cuando la ruta HTTP original devuelve 404.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: el razonamiento se delega en un LLM externo accedido mediante API (Gemini), por lo que la inferencia ocurre en servidores del proveedor.
- VRAM estimada para inferencia local: no disponible (no se distribuyen pesos).
- GPU recomendadas: no aplica para el agente; dependen del LLM externo si se sustituye LiteLLM por un modelo local.
- Cabe en cualquier maquina con Python 3 y conexion a internet; el consumo de CPU/RAM es el de las herramientas (pandas, BeautifulSoup, ejecucion de codigo en sandbox).
- Opciones de despliegue: ejecucion local con `python -m venv` y `pip install -r requirements.txt`, o despliegue como Hugging Face Space con secretos configurados en Space Settings.
- Latencia y throughput: no disponibles; dependen del proveedor del LLM y del `REQUEST_DELAY_SEC` configurado (por defecto 4,0 segundos entre tareas).

## Comparativa con modelos similares

| Aspecto | Veritas GAIA Agent | Agentes GAIA genericos con smolagents | Agentes basados en ReAct puro |
|---|---|---|---|
| Tipo | Agente orquestador con LLM externo | Agente orquestador con LLM externo | Agente orquestador con LLM externo |
| Tool calling nativo | Si (`ToolCallingAgent`) | Variable | No (formato texto) |
| Multimodal | Si (imagen y audio via Gemini) | Variable | Raro |
| Fallbacks de herramientas | Si (busqueda, adjuntos, modelo) | No documentado | No documentado |
| Licencia | MIT | Variable | Variable |
| Pesos propios | No | No | No |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no incluye pesos ni arquitectura neuronal propia; su comportamiento depende del LLM externo configurado y de la disponibilidad de la API de Gemini.
- Requiere `GEMINI_API_KEY` obligatoria y `HF_TOKEN` recomendado para el fallback de adjuntos; sin estas credenciales el agente no funciona correctamente.
- La evaluacion se limita al benchmark GAIA Level 1 de validacion (20 preguntas); no hay evidencia de generalizacion a otros conjuntos.
- El postprocesado de coincidencia exacta puede eliminar informacion legitima de la respuesta si el formato esperado no coincide con las heurísticas aplicadas.
- La ejecucion de codigo en sandbox incluye guardas contra recorrido del sistema de ficheros, pero no se documenta el aislamiento completo del entorno de ejecucion.
- Los fallbacks de busqueda (DuckDuckGo, Wikipedia) pueden degradar la calidad de las respuestas frente a Google Search grounding.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion; el comportamiento multilingue depende del LLM externo.
- La licencia MIT permite uso comercial, pero el uso de la API de Gemini esta sujeto a los terminos del proveedor.

## Enlaces

- Hugging Face: https://huggingface.co/fahad-fardin/veritas-gaia-agent
- Benchmark GAIA: https://huggingface.co/datasets/gaia-benchmark/GAIA
- Libreria smolagents: https://github.com/huggingface/smolagents
- Curso de agentes de Hugging Face: https://huggingface.co/learn/agents-course
