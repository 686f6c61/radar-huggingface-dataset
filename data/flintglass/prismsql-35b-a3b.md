# flintglass/PrismSQL-35B-A3B

## Resumen

PrismSQL-35B-A3B es un ajuste fino especializado en text-to-SQL desarrollado por flintglass sobre el modelo base Qwen/Qwen3.6-35B-A3B, un transformer de arquitectura MoE con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token. El modelo resuelve el problema de la traducción de lenguaje natural a consultas SQL ejecutables, con especial énfasis en esquemas SQLite y en consultas de complejidad media y alta (joins, subconsultas, agregaciones).

La relevancia del modelo reside en su método de entrenamiento: un ajuste mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO on-policy, donde la recompensa proviene de la ejecución real de cada predicción contra una base de datos SQLite en memoria y la comparación del conjunto de resultados con el SQL de referencia. Esto produce mejoras medibles en precisión de ejecución sobre el modelo base, especialmente en joins múltiples (+11,77 puntos) y joins simples (+5,00 puntos), manteniendo la velocidad de inferencia de un modelo de 3B activos.

El modelo se publica bajo licencia Apache-2.0, con pesos en safetensors y cuantizaciones GGUF (Q4_K_M, Q6_K) disponibles en un repositorio separado. Está integrado en la colección Flintglass Prism Open-Source Agent & RAG Stack y su idioma declarado es únicamente el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (aproximado, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (repo separado); bfloat16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen3.6-35B-A3B: un transformer con mezcla de expertos que activa aproximadamente 3B parámetros por token sobre un total de 35,95B, lo que permite velocidad de inferencia de clase 3B con capacidad de representación de un modelo mucho mayor. No se detallan en la información disponible el número de tokens de entrenamiento del base, la composición del dataset original ni innovaciones de atención específicas.

El ajuste fino se realizó con PPO-Clipped GRPO on-policy puro, con r=32, 50 pasos de entrenamiento y K=8 rollouts por prompt, usando como recompensa la ejecución en vivo contra SQLite en memoria. La model card declara explícitamente cero SFT sintético y cero destilación de modelos propietarios. El entrenamiento se orienta a producir SQL limpio y ejecutable, con una reducción del 13% en tokens de salida medios (27,1 frente a 31,3 del base) y una tasa de SQL limpio del 88,4% frente al 86,4% del base.

## Capacidades

- Generación de consultas SQLite a partir de esquemas DDL y preguntas en lenguaje natural.
- Razonamiento sobre esquemas relacionales: joins simples y múltiples, subconsultas, agregaciones, operaciones de conjuntos y funciones de ventana.
- Modo de generación sin razonamiento explícito (enable_thinking=False) para respuestas cortas y deterministas.
- Salida de SQL limpio en el 88,4% de los casos evaluados, sin envoltorios ni texto adicional.
- Conversación multi-turno mediante plantilla de chat (pipeline text-generation, conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y con la librería transformers.
- No se declaran capacidades de tool calling, agentes autónomos, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistentes de analítica de datos internos: el modelo traduce preguntas de negocio en inglés a consultas SQLite ejecutables sobre esquemas locales, con una media de 27,1 tokens de salida que reduce la latencia y el coste por consulta.
- Generación de SQL en pipelines de BI: integrado como paso previo a la ejecución, produce consultas con alta tasa de SQL limpio (88,4%), lo que simplifica el parseo y la validación automática en producción.
- Herramientas de exploración de bases de datos para desarrolladores: dado un DDL y una pregunta, genera joins y subconsultas correctas, con mejora demostrada de +11,77 puntos en joins múltiples frente al base.
- Automatización de informes con agregaciones: las categorías de agregación (224 tareas evaluadas, 75,45% de precisión) lo hacen adecuado para consultas de totales, medias y agrupaciones sobre tablas de ventas o métricas.
- Evaluación y corrección de esquemas: el modelo puede usarse para generar consultas de verificación sobre tablas recién creadas y detectar inconsistencias en el diseño relacional.
- Componente de un stack RAG/agente: al formar parte de la colección Flintglass Prism, encaja como módulo de traducción NL-a-SQL dentro de pipelines mayores de recuperación y respuesta, con despliegue vía transformers o GGUF.
- Entornos con recursos limitados: gracias a sus ~3B parámetros activos y a las cuantizaciones Q4_K_M y Q6_K, puede desplegarse en infraestructura modesta manteniendo la calidad de un modelo de 35B totales.

## Benchmarks y rendimiento

Resultados de ejecución verificada contra SQLite en 1.000 esquemas reservados (enable_thinking=False, decodificación greedy), comparados con el modelo base Qwen/Qwen3.6-35B-A3B:

| Categoria SQL | Tareas | Base | PrismSQL-35B-A3B | Delta |
|---|---:|---:|---:|---:|
| Precisión de ejecución global | 1.000 | 81,10% | 82,00% | +0,90 pts |
| SQL complejo (no básico) | 459 | 72,11% | 74,73% | +2,62 pts |
| Media macro de complejidad (7 cat.) | 1.000 | 61,99% | 64,14% | +2,15 pts |
| single join | 140 | 79,29% | 84,29% | +5,00 pts |
| multiple_joins | 17 | 52,94% | 64,71% | +11,77 pts |
| subqueries | 49 | 69,39% | 71,43% | +2,04 pts |
| aggregation | 224 | 74,11% | 75,45% | +1,34 pts |
| set operations | 7 | 28,57% | 28,57% | 0,00 pts |
| basic SQL | 541 | 88,72% | 88,17% | -0,55 pts |
| window functions | 22 | 40,91% | 36,36% | -4,55 pts |
| Tasa de SQL limpio | 1.000 | 86,4% | 88,4% | +2,0 pts |
| Tokens de salida medios | 1.000 | 31,3 | 27,1 | -13% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 72 GB para los pesos completos (repo de 71,9 GB), más overhead de activaciones y KV cache; requiere GPUs de 80 GB o múltiples GPUs.
- Cuantización Q4_K_M: estimación de ~20-22 GB, desplegable en una RTX 4090 (24 GB) o A6000.
- Cuantización Q6_K: estimación de ~28-30 GB, requiere A100 40 GB, L40S o dos GPUs consumer.
- GPU recomendadas: A100 80 GB y H100 para bfloat16; RTX 4090, RTX 5090 o A6000 para Q4_K_M.
- Despliegue: transformers (dtype bfloat16, device_map auto), llama.cpp u Ollama con los GGUF, vLLM y TGI para bfloat16 en servidor.
- Latencia y throughput: no disponibles de forma explícita; la model card destaca velocidad de inferencia de clase 3B por los ~3B parámetros activos y una reducción del 13% en tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SQL (evaluación propia) | Licencia |
|---|---|---|---|---|
| PrismSQL-35B-A3B | 35,95B totales / ~3B activos | no disponible | 82,00% global; 74,73% complejo | Apache-2.0 |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / ~3B activos | no disponible | 81,10% global; 72,11% complejo | Apache-2.0 |
| PrismSQL-35B-A3B-GGUF | 35,95B totales / ~3B activos | no disponible | mismos resultados (cuantizado) | Apache-2.0 |

No se dispone en la información proporcionada de comparaciones con otros especialistas text-to-SQL de la misma categoría (por ejemplo, modelos ajustados sobre bases densas o MoE de otros tamaños); dicha comparativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; las preguntas en otros idiomas pueden degradar la precisión.
- Entrenado específicamente para SQLite; el SQL generado puede no ser portable a PostgreSQL, MySQL u otros dialectos sin validación.
- Rendimiento inferior al base en funciones de ventana (-4,55 puntos, 36,36%) y ligeramente inferior en SQL básico (-0,55 puntos): el ajuste prioriza complejidad media-alta.
- Las operaciones de conjuntos no mejoran (28,57% en ambos modelos), lo que indica una debilidad persistente en esa categoría.
- El 11,6% de las salidas no son SQL limpio, por lo que en producción es necesario un validador o parser previo a la ejecución.
- Riesgo de alucinación de columnas o tablas inexistentes en esquemas no vistos; se recomienda ejecutar contra una base de datos aislada y con permisos de solo lectura.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al ser un ajuste sobre un modelo base, hereda los sesgos de este.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía alguna ni soporte del autor.
- El modelo tiene pocas descargas (221) y ninguna interacción (0 likes) en el momento de la ficha, por lo que su validación por la comunidad es aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-35B-A3B-GGUF
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
