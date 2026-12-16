# flintglass/PrismSQLAlchemy-4B

## Resumen

PrismSQLAlchemy-4B es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el autor flintglass. Su especialidad es la generacion de codigo SQLAlchemy 2.0 moderno, incluyendo consultas ORM, modelos, relaciones y patrones de backend con FastAPI, todo ello verificado mediante ejecucion real contra bases de datos duales.

El modelo se entrena exclusivamente con el corpus sintetico flintglass/PrismSQLAlchemy-Hard-Corpus, compuesto por tareas de 14 dominios de backend con verificacion de ejecucion. Su relevancia radica en que un modelo de 4B parametros supera en la tarea especifica de generacion de SQLAlchemy 2.0 a modelos frontier de decenas de miles de millones de parametros (DeepSeek-V3.2, GPT-OSS-120B), con una tasa de acierto del 78,80% frente al 2,20% del modelo base sin ajustar.

El repositorio distribuye unicamente el adaptador LoRA (0,4 GB), no los pesos completos. Para inferencia local independiente existe una version GGUF publicada por el mismo autor. La licencia es Apache-2.0 tanto para el adaptador como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); el adaptador LoRA es compacto (repo de 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (flintglass/PrismSQLAlchemy-4B-GGUF); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) en formato PEFT montado sobre el transformer Qwen/Qwen3.5-4B. El entrenamiento consiste en un SFT (supervised fine-tuning) realizado exclusivamente sobre el dataset flintglass/PrismSQLAlchemy-Hard-Corpus, un corpus 100% sintetico generado por un pipeline oraculo de ejecucion dual (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b) que verifica cada consulta SQLAlchemy 2.0 contra dos bases de datos.

El corpus cubre 14 dominios de backend con splits estrictamente disjuntos. El checkpoint seleccionado (Epoch 2) se eligio unicamente por rendimiento en validation.jsonl (300 tareas, mejor Both-DB SA2 Pass@1 del 80,00%). La evaluacion rechaza explicitamente el uso de la API deprecada 1.x session.query() y los bypass con text() crudo, forzando patrones ORM modernos de SQLAlchemy 2.0. No se mencionan tecnicas de RLHF, DPO ni innovaciones de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de codigo Python especializado en SQLAlchemy 2.0: consultas ORM, definicion de modelos, relaciones, migraciones y patrones de sesion modernos.
- Generacion de codigo backend con FastAPI y patrones de integracion ORM.
- Razonamiento sobre esquemas de bases de datos y traduccion de requisitos a consultas ejecutables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidad especial: ajuste fino orientado a ejecucion verificada contra bases de datos duales, con rechazo de patrones deprecados de SQLAlchemy 1.x.

## Casos de uso

- Generacion de consultas ORM en produccion: el modelo produce codigo SQLAlchemy 2.0 verificado por ejecucion, adecuado para pipelines de CI/CD que validen consultas contra bases de datos reales antes de desplegar.
- Asistente de desarrollo backend: integrado en un IDE o chat de codigo, ayuda a desarrolladores a migrar consultas de SQLAlchemy 1.x a la API 2.0 moderna con session.query() deprecado rechazado por el entrenamiento.
- Generacion de modelos y relaciones: crea definiciones de modelos ORM, relaciones uno-a-muchos y muchos-a-muchos, y configuraciones de sesion para aplicaciones FastAPI.
- Automatizacion de tareas de backend: genera endpoints FastAPI que consultan bases de datos mediante SQLAlchemy 2.0, con un promedio de 370,2 tokens por respuesta (un 34% menos que el modelo base).
- Evaluacion y benchmarking interno: sirve como referencia para medir la calidad de generacion de codigo ORM en equipos que construyen sus propios conjuntos de prueba.
- Prototipado rapido de esquemas: traduce requisitos en lenguaje natural a esquemas de base de datos y consultas de ejemplo ejecutables.
- Educacion y documentacion tecnica: genera ejemplos de SQLAlchemy 2.0 correctos y modernos para guias y tutoriales.

## Benchmarks y rendimiento

Evaluacion en PrismSQLAlchemy-Hard (hard_test, n = 500 tareas / 1.000 ejecuciones SQLAlchemy 2.0, 4 dominios no vistos), temperatura 0.0, max_tokens 768, ejecucion aislada contra bases de datos visibles y ocultas:

| Modelo | Both-DB SA2 Pass@1 | Sample Exact | Hidden Exact | SA2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismSQLAlchemy-4B (Trained, Ep 2) | 78,80% | 82,60% | 80,00% | 97,60% | 370,2 |
| Qwen/Qwen3.5-4B (Untuned Base) | 2,20% | 2,20% | 2,20% | 71,40% | 560,9 |
| DeepSeek-V3.2 | 75,60% | 81,00% | 77,00% | 96,20% | 481,0 |
| GPT-OSS-120B | 63,60% | 68,60% | 64,60% | 85,20% | 551,6 |
| Gemma-4-31B-IT | 60,80% | 63,80% | 62,00% | 90,00% | 562,7 |
| Qwen3.8-27B | 51,20% | 54,00% | 52,00% | 71,20% | 570,1 |
| Qwen3.6-35B-A3B | 44,40% | 47,80% | 44,80% | 62,80% | 629,2 |

Nota del autor: todos los splits usan dominios de backend estrictamente disjuntos sintetizados por el mismo pipeline oraculo; los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA se monta sobre Qwen/Qwen3.5-4B; en precision completa (fp16/bf16) el modelo base de 4B requiere aproximadamente 8-10 GB de VRAM; en cuantizacion GGUF (4 bits) puede bajar a 2,5-4 GB, aunque las cuantizaciones concretas no estan detalladas.
- GPU recomendadas: el modelo cabe en GPUs consumer como RTX 4090 (24 GB) con margen amplio; tambien es viable en RTX 3090, RTX 4080 y GPUs de 8 GB o mas con cuantizacion. Para despliegue en servidor, A100 o H100 son opciones sobredimensionadas para 4B.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas de VRAM (con cuantizacion) o 16 GB o mas en precision completa.
- Opciones de despliegue: PEFT + transformers (carga del adaptador), llama.cpp y Ollama mediante el repositorio GGUF (flintglass/PrismSQLAlchemy-4B-GGUF), vLLM y TGI no confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DB SA2 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQLAlchemy-4B | 4B (base) + LoRA | No disponible | 78,80% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 2,20% | Apache-2.0 (segun base) | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 75,60% | No disponible | API / Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 63,60% | No disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 60,80% | No disponible | Hugging Face |

La comparativa muestra que el ajuste fino especifico permite a un modelo de 4B superar en la tarea objetivo a modelos frontier de 31B a 120B parametros, con menor consumo de tokens por respuesta.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el corpus de entrenamiento es 100% sintetico, lo que puede introducir sesgos derivados del pipeline generador.
- Riesgo de alucinacion: el modelo esta especializado en una tarea muy concreta (SQLAlchemy 2.0) y su rendimiento fuera de ese dominio no esta evaluado; puede generar codigo incorrecto en contextos no cubiertos por el corpus.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Caveat importante: el repositorio contiene solo el adaptador LoRA, no los pesos completos; para produccion es necesario cargar el modelo base o usar el repositorio GGUF. El modelo se entrena con datos sinteticos y su generalizacion a dominios de backend reales no evaluados es incierta. Los benchmarks comparan contra baselines zero-shot, lo que favorece al modelo ajustado en su tarea especifica.

## Enlaces

- Repositorio del modelo: https://huggingface.co/flintglass/PrismSQLAlchemy-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQLAlchemy-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Dataset PrismPydantic (triada): https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Dataset PrismGraphQL (triada): https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
