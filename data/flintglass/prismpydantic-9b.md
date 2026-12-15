# flintglass/PrismPydantic-9B

## Resumen

PrismPydantic-9B es un ajuste fino (LoRA SFT) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario flintglass, especializado en la generacion de modelos de datos y validadores de Pydantic v2 para Python. El modelo se entrena exclusivamente sobre el corpus sintetico flintglass/PrismPydantic-Hard-Corpus, compuesto por datos verificados por ejecucion en 14 dominios de entrenamiento, con el objetivo de resolver un problema concreto: la produccion fiable de codigo Pydantic v2 moderno, rechazando sintaxis obsoleta de Pydantic v1.

Con 8.953.803.264 parametros (aproximadamente 9B), el modelo se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF disponibles en un repositorio separado. Su relevancia radica en que, segun la evaluacion publicada por el autor, mejora al modelo base en tareas de generacion de esquemas Pydantic v2 verificados por ejecucion (83,60% frente a 22,60% en All-12 v2 Pass@1), acercandose a modelos mucho mayores como Qwen3.8-27B o Gemma-4-31B-IT con un coste computacional menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA SFT sobre Qwen/Qwen3.5-9B, un transformer de aproximadamente 9 mil millones de parametros. El entrenamiento se realizo exclusivamente sobre el dataset flintglass/PrismPydantic-Hard-Corpus, un corpus 100% sintetico generado por un pipeline dual-model con oraculo de ejecucion de Pydantic v2 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), con datos verificados por ejecucion en 14 dominios de entrenamiento. Los splits de entrenamiento y evaluacion usan dominios de software y API estrictamente disjuntos.

El checkpoint seleccionado fue el Epoch 3, elegido estrictamente sobre validation.jsonl (300 tareas, mejor val All-12 v2 Pass@1 de 60,33%). El autor declara que el modelo rechaza estrictamente sintaxis deprecada de Pydantic v1 y genera codigo Pydantic v2 moderno. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de modelos de datos Pydantic v2 (clases BaseModel, validadores, tipos anotados, Field, etc.).
- Generacion de codigo Python orientado a validacion de datos y esquemas.
- Rechazo de sintaxis deprecada de Pydantic v1 (segun la evaluacion del autor).
- Generacion de texto y conversacion (pipeline text-generation, tags conversational).
- Soporte de structured outputs en el dominio especifico de Pydantic.
- Integracion con frameworks como FastAPI (tag declarado por el autor).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Tool calling, agentes, vision, audio, modo thinking: no disponibles segun la informacion proporcionada.

## Casos de uso

- Generacion de modelos Pydantic v2 en pipelines de backend: el modelo produce clases BaseModel y validadores verificados por ejecucion, adecuado para equipos que necesitan esquemas de validacion correctos sin revisar manualmente sintaxis v1 obsoleta.
- Integracion con FastAPI: el modelo genera modelos de request/response y validadores compatibles con FastAPI, reduciendo el tiempo de definicion de contratos de API.
- Migracion de codigo Pydantic v1 a v2: al rechazar sintaxis deprecada y generar codigo v2 moderno, puede asistir en la actualizacion de bases de codigo existentes.
- Generacion de validadores personalizados: el corpus de entrenamiento incluye validadores en 14 dominios, lo que permite generar validadores complejos (rangos, formatos, reglas cruzadas) verificados por ejecucion.
- Asistencia en entornos de structured output: el modelo puede usarse como generador de payloads JSON conformes a esquemas Pydantic en pipelines de extraccion de datos.
- Evaluacion y testing de esquemas: el modelo puede generar casos validos e invalidos para probar modelos Pydantic, util en suites de tests de validacion.
- Generacion de codigo en produccion con cuantizacion GGUF: al disponer de cuantizaciones GGUF, puede desplegarse en entornos con recursos limitados para tareas de generacion de esquemas.

## Benchmarks y rendimiento

Evaluacion en PrismPydantic-Hard (hard_test, n = 500 tareas / 6.000 payloads JSON, 4 dominios no vistos), con temperatura 0.0 y max_tokens 1024, en ejecucion aislada de Pydantic v2:

| Modelo | All-12 v2 Pass@1 | Visible-6 | Hidden-6 | v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismPydantic-9B (Ep 3) | 83,60% | 91,20% | 85,00% | 99,80% | 427,8 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 22,60% | 30,20% | 28,00% | 67,20% | 663,7 |
| Qwen3.8-27B | 87,40% | 91,40% | 90,20% | 98,00% | 503,2 |
| Gemma-4-31B-IT | 86,40% | 90,00% | 87,40% | 98,20% | 506,1 |
| DeepSeek-V3.2 | 71,40% | 78,80% | 75,40% | 92,00% | 492,0 |
| GPT-OSS-120B | 50,00% | 56,20% | 53,20% | 70,40% | 580,6 |
| Qwen3.6-35B-A3B | 43,40% | 51,80% | 48,00% | 61,00% | 533,3 |

Nota del autor: los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste fino sobre este corpus. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8,95B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas en BF16: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado.
- Cuantizaciones GGUF (repositorio flintglass/PrismPydantic-9B-GGUF): permiten despliegue en GPUs consumer de 8-16 GB segun el nivel de cuantizacion (no se detallan los niveles disponibles).
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; para BF16, vLLM o TGI son opciones habituales para transformers (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 v2 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPydantic-9B | ~9B | no disponible | 83,60% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 22,60% | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 87,40% | no disponible en la informacion | OpenRouter |
| Gemma-4-31B-IT | 31B | no disponible | 86,40% | no disponible en la informacion | OpenRouter |

PrismPydantic-9B iguala o supera en la tarea especifica de Pydantic v2 a modelos de 27B y 31B con un tercio de los parametros, aunque su ventaja esta acotada al dominio de generacion de esquemas Pydantic.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: el corpus es 100% sintetico, generado por un pipeline dual-model; puede no cubrir patrones de codigo reales fuera de los 14 dominios de entrenamiento.
- Idioma: solo ingles segun los metadatos; no se garantiza rendimiento en castellano u otros idiomas.
- Especializacion estrecha: el modelo esta ajustado para Pydantic v2 y Python; su rendimiento en tareas generales de generacion de texto o codigo fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo Pydantic sintacticamente valido pero semanticamente incorrecto; la evaluacion del autor se basa en verificacion por ejecucion, pero en produccion se recomienda validar siempre el codigo generado.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveat de produccion: el modelo base Qwen/Qwen3.5-9B tiene su propia licencia (no detallada en la informacion proporcionada); verificar compatibilidad antes de uso comercial.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o codigo extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPydantic-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPydantic-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Dataset PrismExtract: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Dataset PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
