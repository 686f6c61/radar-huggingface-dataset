# flintglass/PrismAgent-8B

## Resumen

PrismAgent-8B es un modelo de lenguaje de 8.190 millones de parámetros desarrollado por flintglass, derivado mediante fine-tuning de Qwen/Qwen3-8B. Está diseñado específicamente como modelo de ejecución local para agentes, optimizado para cuatro tareas deterministas donde los pipelines de agentes suelen fallar: llamada nativa a funciones y herramientas con abstención correcta, cumplimiento estricto de JSON Schema, generación de SQL ejecutable y síntesis de código Python verificable. Se distribuye bajo licencia Apache-2.0.

El modelo se entrena con RLVR (Reinforcement Learning with Verifiable Rewards) de cuatro verificadores deterministas, sin destilación de LLM propietarios y sin juicio por LLM. La propuesta central es un modo de ejecución rápido y no verboso (etiquetas think desactivadas mediante `/no_think`), con una reducción de entre el 17 % y el 18 % en tokens de salida respecto al modelo base, manteniendo o mejorando la precisión en tareas de ejecución.

Es relevante ahora porque ataca el cuello de botella práctico de los agentes locales: la fiabilidad en la invocación de herramientas, el cumplimiento de esquemas y la ejecución de código, con un tamaño que cabe en hardware de consumo y cuantizaciones GGUF desde 4,7 GB. El contexto no está especificado en la información disponible, aunque hereda la arquitectura del modelo base Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en flintglass/PrismAgent-8B-GGUF, desde 4,7 GB); otras no disponibles |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros. El entrenamiento se basa en RLVR con cuatro verificadores deterministas de ejecución: un verificador AST para llamadas a herramientas y abstención (nombre exacto, valor y tipo de argumento, emparejamiento bipartito de llamadas paralelas y verificación estricta de no invocación ante parámetros faltantes, consultas no soportadas del mismo dominio y saludos multilingües); un verificador de JSON Schema en vivo (Draft-4, Draft-7 y Draft-2020-12 con `jsonschema`); un verificador de ejecución SQLite (DDL + INSERT + SELECT con equivalencia de conjunto de resultados y timeouts); y un verificador de tests unitarios en subproceso Python aislado, con pares de auto-juego 100 % on-policy.

Los datos de entrenamiento usan exclusivamente licencias permisivas (Apache-2.0, MIT, CC-BY-4.0), sin destilación de LLM propietarios. El corpus RLVR contiene 39.700 filas verificadas por ejecución y se detectaron y purgaron 832 filtraciones de benchmark mediante deduplicación normalizada de prompt y punto de entrada de función. La ablación publicada muestra que la etapa SFT off-policy degrada la abstención (live_irrelevance cae al 57,6 %), mientras que el RLVR puro on-policy equilibrado (50.000 rollouts, sin SFT) alcanza 79,65 % de media, y la combinación SFT + RLVR colapsa el rendimiento en live_simple (3,5 %). El modelo final corresponde al régimen de RLVR equilibrado con reducción de verbosidad.

## Capacidades

- Llamada nativa a funciones y herramientas en formato `<tool_call>`: llamadas simples, múltiples, paralelas y paralelas múltiples.
- Abstención estricta ante irrelevancia, parámetros faltantes y consultas no soportadas del mismo dominio.
- Cumplimiento estricto de JSON Schema (Draft-4, Draft-7, Draft-2020-12) con salida JSON cruda sin envoltorio markdown.
- Generación de SQL ejecutable verificado en SQLite: joins, CTEs, subconsultas, agregaciones y funciones de ventana.
- Síntesis de código Python ejecutable, verificada contra las suites ocultas de EvalPlus.
- Modo de ejecución rápido y no verboso mediante `/no_think` (etiquetas think desactivadas).
- Capacidades multilingües en inglés, chino, coreano, español, francés, alemán y japonés.
- Soporte de razonamiento multi-paso y pipelines de agentes con tool calling.
- Compatible con text-generation-inference y endpoints compatibles.

## Casos de uso

- Orquestación de agentes locales: el modelo emite llamadas a herramientas en formato nativo `<tool_call>` con emparejamiento correcto de argumentos, lo que permite encadenar pasos en frameworks de agentes sin post-procesado frágil.
- Integración de APIs externas: con soporte de llamadas simples, múltiples y paralelas, puede resolver peticiones que requieren invocar varias herramientas en una sola turno, reduciendo la latencia de orquestación.
- Guardarraíles de abstención: ante peticiones con parámetros faltantes o fuera de dominio, el modelo se abstiene de invocar herramientas, lo que evita efectos secundarios no deseados en producción.
- Generación de respuestas estructuradas: validación contra JSON Schema real de GitHub, OpenAPI o Kubernetes, útil para rellenar formularios, configuraciones o payloads de API con salida JSON cruda sin markdown.
- Analítica sobre bases de datos: generación de consultas SQL ejecutables en SQLite con joins, CTEs y funciones de ventana, verificadas por equivalencia de conjunto de resultados, para asistentes de BI o text-to-SQL en producción.
- Generación de código verificable: síntesis de funciones Python que pasan suites de tests ocultas de EvalPlus, adecuada para pipelines de CI/CD que validan el código generado antes de integrarlo.
- Asistente multilingüe de atención al cliente: cobertura de siete idiomas con abstención controlada ante consultas no soportadas, lo que reduce respuestas alucinadas en dominios acotados.
- Despliegue en hardware de consumo: con cuantizaciones GGUF desde 4,7 GB, puede ejecutarse en portátiles y estaciones de trabajo para agentes de escritorio con Ollama, llama.cpp o LM Studio.

## Benchmarks y rendimiento

Evaluación con decodificación greedy determinista (`temperature=0`, `enable_thinking=False`) sobre 4.775 tareas de ejecución estrictamente reservadas y sin solapamiento con el entrenamiento.

| Modelo (7B–8B, modo rápido) | Media 5-bench | BFCL v3 Live (2.233) | JSONSchema (1.000) | SQLite SQL (1.000) | HumanEval+ (164) | MBPP+ (378) | Tokens salida (BFCL / JSON) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Hermes-3-Llama-3.1-8B | 62,65 % | 61,98 % | 86,00 % | 77,90 % | 46,34 % | 41,01 % | 50,0 / 120,5 |
| Qwen2.5-7B-Instruct | 76,93 % | 71,47 % | 89,40 % | 78,80 % | 76,22 % | 68,78 % | 66,3 / 105,1 |
| Qwen3-8B (base, `/no_think`) | 78,59 % | 75,77 % | 86,20 % | 80,40 % | 76,22 % | 74,34 % | 51,9 / 134,6 |
| PrismAgent-8B | 80,11 % | 77,43 % | 91,70 % | 82,10 % | 76,83 % | 72,49 % | 42,9 / 110,3 |
| Ganancia vs. base Qwen3-8B | +1,52 pts | +1,66 pts | +5,50 pts | +1,70 pts | +0,61 pts | -1,85 pts | -17,3 % / -18,1 % |

Desglose de BFCL v3 Live (2.233 tareas):

| Modelo | Micro avg | Macro avg | live_simple (258) | live_multiple (1.053) | live_parallel (16) | live_par_mult (24) | live_irrelevance (882) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Hermes-3-Llama-3.1-8B | 61,98 % | 53,61 % | 69,38 % | 68,85 % | 43,75 % | 33,33 % | 52,72 % |
| Qwen2.5-7B-Instruct | 71,47 % | 67,90 % | 68,60 % | 73,50 % | 68,75 % | 58,33 % | 70,29 % |
| Qwen3-8B (base) | 75,77 % | 72,79 % | 68,60 % | 76,45 % | 62,50 % | 79,17 % | 77,21 % |
| PrismAgent-8B | 77,43 % | 73,73 % | 69,38 % | 76,64 % | 62,50 % | 79,17 % | 80,95 % |

Ablación de etapas de entrenamiento:

| Etapa | Media 5-bench | BFCL Live | live_simple | live_irrel | JSONSchema | SQLite | HumanEval+ | MBPP+ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-8B (`/no_think`) | 78,59 % | 75,77 % | 68,6 % | 77,2 % | 86,20 % | 80,40 % | 76,22 % | 74,34 % |
| SFT off-policy (37,5K) | 77,67 % | 69,50 % | 76,4 % | 57,6 % | 91,20 % | 81,20 % | 75,00 % | 71,43 % |
| RLVR puro on-policy (50K) | 79,65 % | 76,49 % | 67,8 % | 79,0 % | 88,80 % | 80,50 % | 78,66 % | 73,81 % |
| SFT + RLVR (40K) | 73,14 % | 44,20 % | 3,5 % | 99,0 % | 92,00 % | 81,30 % | 76,22 % | 71,96 % |

## Requisitos de hardware

- VRAM estimada en precisión completa (bf16): aproximadamente 16,4 GB para los pesos, más overhead de activaciones y KV cache.
- Cuantización GGUF: desde 4,7 GB según el repositorio flintglass/PrismAgent-8B-GGUF, lo que permite ejecución en GPU de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia en bf16; RTX 4090 (24 GB) para bf16 en una sola GPU; RTX 3090/4080 (16–24 GB) para cuantizaciones de 8 bits; GPUs de 8 GB para cuantizaciones Q4.
- Cabe en GPU de consumo: sí, mediante GGUF en llama.cpp, Ollama o LM Studio.
- Opciones de despliegue: vLLM y TGI para safetensors; llama.cpp, Ollama y LM Studio para GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 5-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAgent-8B | 8,19B | no disponible | 80,11 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-8B | 8,19B | no disponible | 78,59 % | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B aprox. | no disponible | 76,93 % | Apache-2.0 | Hugging Face |
| Hermes-3-Llama-3.1-8B | 8B | no disponible | 62,65 % | Llama 3.1 Community | Hugging Face |

PrismAgent-8B supera al modelo base Qwen3-8B en media agregada y en tres de las cinco pruebas, con menor verbosidad, a costa de una caída de 1,85 puntos en MBPP+. Frente a Qwen2.5-7B-Instruct y Hermes-3 gana en todas las categorías salvo en llamadas paralelas simples, donde Qwen2.5-7B-Instruct obtiene 68,75 % frente a 62,50 %.

## Limitaciones y advertencias

- La abstención en `live_irrelevance` mejora al 80,95 %, pero aún hay un 19 % de casos de irrelevancia mal gestionados.
- El rendimiento en MBPP+ cae 1,85 puntos respecto al modelo base, lo que indica una ligera regresión en generación de código Python fuera del régimen de verificación.
- El modelo está optimizado para el modo `/no_think`; el comportamiento con razonamiento extendido (etiquetas think activas) no está documentado.
- La longitud de contexto no está especificada; debe verificarse contra el modelo base antes de desplegar en escenarios de contexto largo.
- Riesgo de alucinación en consultas SQL o JSON fuera de los dominios cubiertos por los verificadores de entrenamiento.
- Sesgos heredados del corpus de Qwen3-8B y de los datasets permisivos utilizados; no se documenta una evaluación de sesgos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B y de los datasets de entrenamiento.
- La cobertura multilingüe se limita a siete idiomas declarados; el rendimiento fuera de ellos no está evaluado.
- El modelo tiene 129 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismAgent-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismAgent-8B-GGUF
- Dataset RLVR: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Hermes-3-Llama-3.1-8B: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
