# flintglass/PrismSQL-35B-A3B

## Resumen

PrismSQL-35B-A3B es un ajuste fino especializado en text-to-SQL del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por flintglass. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token, lo que le permite operar a velocidades de inferencia propias de un modelo de clase 3B manteniendo la capacidad de un modelo de 35B. El objetivo del modelo es generar consultas SQLite correctas y ejecutables a partir de esquemas de base de datos y preguntas en lenguaje natural.

La relevancia del modelo radica en su enfoque de entrenamiento: utiliza exclusivamente aprendizaje por refuerzo (RLVR) mediante GRPO on-policy con recompensa basada en ejecución real contra SQLite, sin SFT sintético ni destilación de modelos propietarios. Esto produce un especialista que mejora al modelo base en consultas SQL complejas (+2,62 puntos en precisión de ejecución sobre 459 esquemas no básicos) y reduce la longitud media de salida un 13%, generando SQL más limpio y conciso.

El modelo se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial, y cuenta con cuantizaciones GGUF (Q4_K_M, Q6_K) publicadas por el mismo autor. Está disponible en formato safetensors para transformers y es compatible con endpoints de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3.5/Qwen3.6 |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | ~3B (MoE, aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M y Q6_K (repo separado); bfloat16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (repo flintglass/PrismSQL-35B-A3B-GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen3.6-35B-A3B, con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia a niveles de un modelo denso de 3B. El ajuste se realizó mediante PPO-Clipped GRPO on-policy puro (r=32, 50 pasos, K=8 rollouts por prompt), utilizando como recompensa la ejecución real de las consultas generadas contra una base de datos SQLite en memoria poblada con el DDL del esquema y filas de muestra. No se empleó SFT sintético ni destilación de modelos propietarios.

Los datos de entrenamiento provienen exclusivamente de datasets con licencia Apache-2.0: flintglass/PrismSQL-Hard-Corpus y gretelai/synthetic_text_to_sql. El autor advierte en la model card que el conjunto de test de PrismSQL-Hard comparte el mismo pipeline generador sintético que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD de autoría humana independiente), lo que debe tenerse en cuenta al interpretar los resultados. La evaluación principal se realizó sobre 1.000 esquemas retenidos con ejecución real contra SQLite y decodificación greedy con thinking desactivado.

## Capacidades

- Generación de consultas SQLite a partir de esquemas DDL y preguntas en lenguaje natural, con salida limpia y ejecutable (88,4% de tasa de SQL limpio sin formato adicional).
- Razonamiento sobre SQL complejo: joins simples y múltiples, subconsultas, agregaciones, operaciones de conjuntos y funciones de ventana.
- Modo de razonamiento opcional mediante etiquetas think (desactivable con `enable_thinking=False` para minimizar latencia y tokens de salida).
- Generación concisa: media de 27,1 tokens de salida por consulta, un 13% menos que el modelo base.
- Soporte de conversación multi-turno mediante plantilla de chat de transformers.
- Capacidad de ejecución verificable: las consultas generadas están pensadas para ejecutarse directamente contra SQLite.
- No se documentan capacidades de tool calling, agentes autónomos, visión o audio en la información disponible, aunque la arquitectura base es image-text-to-text según los tags del repositorio.

## Casos de uso

- Asistentes de consulta a bases de datos internas: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQLite ejecutables, integrándose en herramientas de BI o chatbots internos que operan sobre esquemas conocidos.
- Generación automática de informes analíticos: a partir de un esquema de tablas de ventas, pedidos y clientes, el modelo produce consultas de agregación y joins para extraer métricas como ingresos por país o top de clientes.
- Automatización de pipelines de datos: generación de SQL en etapas de transformación dentro de flujos ETL, aprovechando la alta tasa de SQL limpio (88,4%) para reducir pasos de post-procesado y validación.
- Herramientas de desarrollo y SQL IDE: autocompletado o generación de consultas a partir de descripciones en lenguaje natural, con latencia baja gracias a sus 3B parámetros activos.
- Educación y formación en SQL: generación de consultas de ejemplo sobre esquemas didácticos, con explicaciones opcionales si se activa el modo de razonamiento mediante etiquetas think.
- Evaluación y testeo de esquemas: generación de consultas de prueba sobre esquemas nuevos para validar la integridad y el rendimiento de bases de datos SQLite antes de desplegarlas.
- Migración y auditoría de consultas: reescritura de consultas existentes en formato SQLite, con validación por ejecución contra una copia en memoria de la base de datos.

## Benchmarks y rendimiento

Resultados de ejecución verificada contra SQLite sobre 1.000 esquemas retenidos (decodificación greedy, thinking desactivado):

| Categoría SQL | Tareas | Qwen3.6-35B-A3B (base) | PrismSQL-35B-A3B | Delta |
|---|---:|---:|---:|---:|
| Precisión de ejecución global | 1.000 | 81,10% | 82,00% | +0,90 pts |
| SQL complejo (no básico) | 459 | 72,11% | 74,73% | +2,62 pts |
| Media macro de complejidad (7 categorías) | 1.000 | 61,99% | 64,14% | +2,15 pts |
| Join simple | 140 | 79,29% | 84,29% | +5,00 pts |
| Múltiples joins | 17 | 52,94% | 64,71% | +11,77 pts |
| Subconsultas | 49 | 69,39% | 71,43% | +2,04 pts |
| Agregación | 224 | 74,11% | 75,45% | +1,34 pts |
| Operaciones de conjuntos | 7 | 28,57% | 28,57% | 0,00 pts |
| SQL básico | 541 | 88,72% | 88,17% | -0,55 pts |
| Funciones de ventana | 22 | 40,91% | 36,36% | -4,55 pts |
| Tasa de SQL limpio | 1.000 | 86,4% | 88,4% | +2,0 pts |
| Tokens medios de salida | 1.000 | 31,3 | 27,1 | -13% |

Baselines de referencia en el leaderboard PrismSQL-Hard citados en la model card: GPT-OSS-120B 92,61%, Qwen3.8-27B 91,91%, Gemma-4-31B-IT 91,49%, Qwen3.6-35B-A3B 90,38%, DeepSeek-V3.2 89,68%.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 72 GB para los pesos completos (el repo pesa 71,9 GB), más overhead de activaciones y KV cache.
- Cuantización GGUF Q4_K_M: aproximadamente 20-22 GB, apta para GPUs de consumo de gama alta con 24 GB (RTX 3090, RTX 4090) o superiores.
- Cuantización GGUF Q6_K: aproximadamente 28-30 GB, requiere GPUs de 32 GB o más, o descarga parcial en CPU.
- GPU recomendadas: A100 80GB o H100 para bfloat16 completo; RTX 4090 o RTX 3090 para Q4_K_M; múltiples GPUs consumer para Q6_K.
- Despliegue: transformers (safetensors), llama.cpp u Ollama con los GGUF publicados, y servidores compatibles con endpoints de inferencia. No se documenta soporte explícito para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; el modelo opera a velocidad de inferencia de clase 3B gracias a sus 3B parámetros activos, con una media de 27,1 tokens de salida por consulta, lo que reduce el tiempo total de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SQLite (complejo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-35B-A3B | 35B totales / 3B activos | no disponible | 74,73% (459 tareas) | Apache-2.0 | HF, GGUF |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | 72,11% (459 tareas) | Apache-2.0 | HF |
| Qwen3.8-27B | 27B | no disponible | 91,91% (leaderboard PrismSQL-Hard) | no disponible | HF |
| Gemma-4-31B-IT | 31B | no disponible | 91,49% (leaderboard PrismSQL-Hard) | no disponible | HF |

Nota: los resultados del leaderboard PrismSQL-Hard y los de la tabla de ejecución SQLite corresponden a conjuntos de evaluación distintos y no son directamente comparables entre sí; se presentan tal como los cita la model card.

## Limitaciones y advertencias

- El conjunto de test de PrismSQL-Hard comparte el pipeline generador sintético con el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD de autoría humana independiente), por lo que los resultados pueden sobreestimar el rendimiento en escenarios reales.
- Rendimiento inferior al modelo base en funciones de ventana (-4,55 pts) y ligeramente inferior en SQL básico (-0,55 pts); no es un especialista uniforme en todas las categorías.
- Las operaciones de conjuntos muestran un rendimiento bajo (28,57%) tanto en el modelo base como en el ajustado.
- Solo soporta inglés según la model card; no se documenta soporte multilingüe.
- Riesgo de alucinación de tablas, columnas o sintaxis SQL no presentes en el esquema proporcionado; se recomienda validación por ejecución antes de usar en producción.
- El modelo está especializado en SQLite; no se garantiza corrección en otros dialectos SQL (PostgreSQL, MySQL, etc.).
- No se documentan evaluaciones de sesgo ni de seguridad; al ser un especialista en SQL, el riesgo de sesgo se concentra en la cobertura de esquemas y patrones de consulta del corpus de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección de las consultas generadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-35B-A3B-GGUF
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset complementario: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
