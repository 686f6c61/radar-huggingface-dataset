# flintglass/GPT-OSS-20B-PrismSQL

## Resumen

GPT-OSS-20B-PrismSQL es un ajuste fino del modelo `openai/gpt-oss-20b` (21B parámetros totales, 3,6B activos, arquitectura MoE) especializado en generación de consultas SQL a partir de lenguaje natural (text-to-SQL) sobre SQLite. Lo desarrolla el usuario de Hugging Face `flintglass`, dentro de su colección "Prism Open-Source Agent & RAG Stack". El modelo parte de una base Apache-2.0 y conserva esa misma licencia, lo que lo hace atractivo para integraciones comerciales sin restricciones adicionales.

El problema que aborda es la traducción fiable de preguntas en inglés a SQL ejecutable, con un énfasis explícito en la verificación por ejecución: el entrenamiento y la evaluación se realizan ejecutando cada predicción contra una base de datos SQLite en memoria y comparando los conjuntos de resultados normalizados con los de la consulta de referencia. Según la model card, el ajuste logra una precisión global de ejecución del 82,20% en 1.000 esquemas retenidos, con mejoras notables en joins múltiples (+11,76 puntos) y subconsultas (+6,12 puntos), además de una reducción del 36% en tokens de salida.

La relevancia actual radica en dos factores: por un lado, demuestra que el RLVR (reinforcement learning with verifiable rewards) aplicado sobre un modelo abierto de tamaño medio puede producir mejoras medibles en una tarea estructurada como text-to-SQL; por otro, mantiene la licencia permisiva del modelo base y ofrece cuantizaciones GGUF publicadas aparte, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | 3,6B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; cuantizaciones GGUF `Q4_K_M` y `Q5_K_M` publicadas en repo separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en `flintglass/GPT-OSS-20B-PrismSQL-GGUF` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del GPT-OSS-20B de OpenAI, con 21B parámetros totales y 3,6B activos por token. El autor indica que los pesos se de-cuantizaron limpiamente desde MXFP4 a BF16 nativo y que se fusionaron los 336 tensores LoRA (336/336) antes del ajuste fino, de modo que el resultado es un modelo denso en BF16 listo para `transformers`.

El entrenamiento se realizó con GRPO on-policy con recorte tipo PPO (parámetros `r=32`, `alpha=32`, 40 pasos, `K=8` rollouts por prompt). La recompensa es la ejecución verificada contra una base de datos SQLite en memoria: se ejecuta la consulta generada sobre un esquema con DDL y filas de muestra, y se compara el conjunto de resultados normalizado con el de la consulta de referencia. La model card enfatiza que se trata de un pipeline "zero-leakage" sobre 1.000 esquemas retenidos. No se detalla en la información disponible el volumen total de datos de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de consultas SQLite a partir de esquemas DDL y preguntas en lenguaje natural.
- Razonamiento multi-paso implícito en la construcción de joins, subconsultas, agregaciones y operaciones de conjuntos.
- Soporte de plantilla de chat con parámetro `reasoning_effort` (por ejemplo, `"low"` en el ejemplo de la model card), heredado del modelo base.
- Reducción de verbosidad: la model card reporta una media de 42,1 tokens de salida frente a 65,6 del modelo base, lo que indica respuestas más concisas.
- Capacidad de ejecución verificable: las predicciones están pensadas para ejecutarse directamente sobre SQLite.
- Idiomas: únicamente inglés según los metadatos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión o audio específicas de este ajuste.

## Casos de uso

- Asistentes de analítica de datos internos: el modelo traduce preguntas de negocio en inglés a consultas SQLite ejecutables sobre esquemas con tablas relacionales, lo que permite integrarlo en paneles de BI o chatbots de datos donde el usuario no escribe SQL.
- Generación de consultas en pipelines de ETL y validación: dado un DDL y una pregunta, produce una consulta que puede ejecutarse contra una base de datos de pruebas antes de desplegarse, aprovechando la verificación por ejecución que guió su entrenamiento.
- Herramientas de exploración de bases de datos para desarrolladores: integrado en un IDE o CLI, permite generar consultas de agregación y joins a partir de descripciones en lenguaje natural, con una reducción del 36% en tokens de salida que abarata la inferencia.
- Módulo de text-to-SQL en agentes RAG: el modelo puede actuar como componente de generación de consultas dentro de un agente que recupera datos de una base SQLite y luego redacta respuestas, dado su ajuste específico sobre esa tarea.
- Evaluación y benchmarking de pipelines text-to-SQL: sirve como referencia reproducible (1.000 esquemas retenidos, métricas por categoría) para comparar otras aproximaciones sobre SQLite.
- Automatización de informes ad hoc: a partir de esquemas de tablas de ventas, clientes o pedidos, genera consultas de revenue por país, top-N o filtros temporales, como el ejemplo de la model card.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF `Q4_K_M` y `Q5_K_M` permiten ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama, útil para prototipos locales de text-to-SQL.

## Benchmarks y rendimiento

Resultados de ejecución verificada sobre 1.000 esquemas SQLite retenidos, según la model card:

| Categoria SQL | Tareas | `openai/gpt-oss-20b` (base) | PrismSQL | Delta |
|---|---:|---:|---:|---:|
| Precisión global de ejecución | 1.000 | 80,30% | 82,20% | +1,90 pts |
| SQL complejo (no básico) | 459 | 70,15% | 73,64% | +3,49 pts |
| Media de complejidad macro (7 categorías) | 1.000 | 60,87% | 63,89% | +3,02 pts |
| SQL básico | 541 | 88,91% | 89,46% | +0,55 pts |
| Agregación | 224 | 72,32% | 74,55% | +2,23 pts |
| Join simple | 140 | 76,43% | 81,43% | +5,00 pts |
| Subconsultas | 49 | 67,35% | 73,47% | +6,12 pts |
| Joins múltiples | 17 | 47,06% | 58,82% | +11,76 pts |
| Operaciones de conjuntos | 7 | 28,57% | 28,57% | 0,00 pts |
| Funciones de ventana | 22 | 45,45% | 40,91% | -4,54 pts |
| Tokens de salida medios | 1.000 | 65,6 | 42,1 | -36% (1,56× más rápido) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este ajuste.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 42 GB solo para pesos (21B parámetros × 2 bytes), más overhead de activaciones y caché KV; requiere GPUs de 80 GB (A100, H100) o multi-GPU con `device_map="auto"`.
- Cuantización `Q5_K_M`: en torno a 14-15 GB estimados para pesos, viable en una RTX 4090 (24 GB) o A6000.
- Cuantización `Q4_K_M`: en torno a 12-13 GB estimados para pesos, cabe en GPUs de consumo de 16 GB o más (RTX 4080, 4090, A4000) y en configuraciones con memoria unificada.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial), llama.cpp u Ollama para los GGUF, y potencialmente vLLM o TGI si se valida el soporte de la arquitectura `gpt_oss` en esas herramientas (no confirmado en la información disponible).
- Latencia y throughput: la model card reporta una mejora de 1,56× en velocidad de generación atribuida a la reducción de tokens de salida (65,6 a 42,1), pero no se publican cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismSQL | 21B totales / 3,6B activos | no disponible | Text-to-SQL SQLite con RLVR | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `openai/gpt-oss-20b` (base) | 21B totales / 3,6B activos | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| Alternativas text-to-SQL de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa y documentada es contra el modelo base, que obtiene 80,30% de precisión global frente al 82,20% de PrismSQL. No se dispone en la información proporcionada de comparaciones con otros ajustes text-to-SQL de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente sobre SQLite; no hay evidencia en la información disponible de que generalice a otros dialectos (PostgreSQL, MySQL, BigQuery) sin ajuste adicional.
- Solo soporta inglés según los metadatos; las preguntas en castellano u otros idiomas no están cubiertas por el entrenamiento declarado.
- Las funciones de ventana empeoran respecto al modelo base (-4,54 puntos), por lo que no es recomendable para consultas analíticas avanzadas de ese tipo.
- Las operaciones de conjuntos no mejoran (0,00 puntos de delta) y los joins múltiples, aunque mejoran, siguen por debajo del 60% de precisión.
- Riesgo de alucinación de columnas, tablas o funciones SQL inexistentes en el esquema; la verificación por ejecución mitiga pero no elimina este riesgo en producción.
- No se documentan en la información disponible sesgos específicos, pero al derivar de un modelo base de propósito general puede heredar sesgos de su corpus de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` y de cualquier componente de terceros.
- El modelo tiene un volumen de descargas bajo (257) y ningún "like" en el momento de la consulta, lo que sugiere poca validación independiente por parte de la comunidad.
- La longitud de contexto no está documentada en la información disponible; debe consultarse la model card del modelo base antes de usarlo con esquemas muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-GGUF
- Colección Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
