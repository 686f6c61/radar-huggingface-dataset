# er0slab/er0s-first-move-gemma-4-E4B

## Resumen

`er0slab/er0s-first-move-gemma-4-E4B` es un adaptador LoRA entrenado por er0slab sobre el modelo base `unsloth/gemma-4-E4B-it`. Su unica tarea es la clasificacion de la primera accion de un asistente en conversaciones en italiano: buscar informacion, pensar, responder o preguntar al usuario. No genera la respuesta final, sino que decide que "movimiento" inicial corresponde antes de actuar.

Se entreno el 31 de diciembre de 2026 sobre 1091 frases inventadas generadas por Gemma 4 26B y filtradas segun si Mistral Small 3.2 elegia el mismo movimiento sin ver el resultado del modelo generador. El conjunto de datos no contiene datos de clientes reales.

El adaptador reporta una mejora en una evaluacion interna de 219 casos (de 206/219 a 218/219) y acierta 73/73 en las 73 formas nuevas del examen. Es relevante para desarrolladores que quieran experimentar con enrutamiento de acciones de agente en italiano sobre un modelo base eficiente, aunque el autor advierte de que la evaluacion usa preguntas generadas por un modelo de Anthropic y no solicitudes de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 (modelo base `unsloth/gemma-4-E4B-it`) |
| Parametros totales | No disponible (tamano del repo: 0.1 GB; parametros del adaptador no detallados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base Gemma 4) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango montado sobre `unsloth/gemma-4-E4B-it`, que actua como base de generacion de texto. El adaptador se ha entrenado para una tarea de clasificacion implicita en cuatro clases: buscar (`search`), pensar (`think`), responder (`answer`) y preguntar (`ask`). El repo ocupa 0.1 GB y utiliza la libreria PEFT con pesos en safetensors.

El entrenamiento se realizo el 31 de diciembre de 2026 sobre 1091 frases inventadas por Gemma 4 26B, que se conservaron solo cuando Mistral Small 3.2 seleccionaba el mismo movimiento sin conocer la salida del generador. No se menciona el uso de RLHF, DPO, datos de clientes ni composicion detallada del dataset. La evaluacion se hizo con 219 casos generados por un modelo de Anthropic (102 formas), segun indica el autor en la model card.

## Capacidades

- Clasificacion de la primera accion de un asistente en italiano: buscar informacion, pensar, responder o preguntar al usuario.
- Generacion de texto / conversacional heredada del modelo base Gemma 4 (`text-generation`, `conversational`).
- Soporte de integracion como adaptador PEFT junto al modelo base para pipelines de agentes.
- Capacidades multilingues: solo italiano declarado en la metadata.
- Sin soporte declarado de vision, audio, tool calling nativo ni funcionamiento autonomo; el adaptador predice el movimiento pero no lo ejecuta.
- Modo "razonamiento" solo como etiqueta de eleccion (`think`), no como cadena de pensamiento generada.

## Casos de uso

- Enrutamiento inicial de agentes en italiano: usar el adaptador para decidir si una peticion debe derivarse a una herramienta de busqueda, a un bloque de reflexion, a una respuesta directa o a una pregunta de aclaracion, antes de invocar el modelo conversacional.
- Clasificacion previa en pipelines RAG: detectar si la consulta requiere recuperar informacion externa antes de generar la respuesta, reduciendo llamadas innecesarias al retriever.
- Sistemas de atencion al cliente en italiano: filtrar mensajes entrantes y decidir si se responde de inmediato o se formula una pregunta de aclaracion para completar datos.
- Escaneo de conversaciones para investigacion: analizar si las peticiones de un corpus en italiano corresponden a consultas de busqueda, razonamiento o preguntas directas.
- Prototipado de asistentes con varios modos: integrar el adaptador en un orquestador que seleccione ramas de ejecucion (search, think, answer, ask) sin necesidad de reentrenar el modelo base.
- Evaluacion de modelos sobre tareas de decision de accion en italiano: usar el adaptador como referencia ligera en comparaciones de enrutamiento de agentes.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (examen de 219 casos basado en 102 formas generadas por un modelo de Anthropic):

| Fase | Total | search | think | answer | ask | Solo formas nuevas |
|---|---|---|---|---|---|---|
| Antes (base) | 206/219 | 55/57 | 46/57 | 55/55 | 50/50 | 68/73 |
| Despues (adaptador) | 218/219 | 56/57 | 57/57 | 55/55 | 50/50 | 73/73 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente; depende del modelo base Gemma 4 E4B (el adaptador ocupa 0.1 GB en disco).
- GPU recomendadas: no especificadas por el autor.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: PEFT junto con `unsloth/gemma-4-E4B-it`; compatible con stack Hugging Face Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `er0slab/er0s-first-move-gemma-4-E4B` | Adaptador LoRA sobre Gemma 4 E4B | No disponible (repo 0.1 GB) | No disponible | Apache 2.0 | Hugging Face |
| `unsloth/gemma-4-E4B-it` | Modelo base | No disponible | No disponible | No disponible en la info | Hugging Face |
| Adaptadores LoRA genericos de clasificacion de intencion | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de modelos comparables equivalentes en la informacion proporcionada; la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- El adaptador decide el movimiento inicial pero no ejecuta la accion (buscar, pensar, responder o preguntar); no esta integrado en un sistema "er0s" completo.
- Evaluacion basada en preguntas generadas por un modelo de Anthropic (102 formas), no en solicitudes reales de usuarios.
- Entrenado sobre 1091 frases inventadas por Gemma 4 26B, con potencial de sesgos y artefactos propios de datos sinteticos.
- Idioma limitado a italiano; rendimiento en otros idiomas no garantizado.
- Riesgo de alucinacion heredado del modelo base en tareas generativas.
- Licencia Apache 2.0 propia, pero sujeta a los terminos del modelo base `unsloth/gemma-4-E4B-it`, no detallados aqui.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa.
- No se proporcionan datos de cuantizacion, contexto maximo ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/er0slab/er0s-first-move-gemma-4-E4B
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
