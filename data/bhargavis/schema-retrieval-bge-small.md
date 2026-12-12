# bhargavis/schema-retrieval-bge-small

## Resumen

Schema-retrieval-bge-small es un modelo de embeddings de frases obtenido por ajuste fino de BAAI/bge-small-en-v1.5 (33,36 millones de parámetros) para una tarea muy concreta: ordenar las tablas de un esquema de base de datos según la probabilidad de que una pregunta en lenguaje natural las necesite. El objetivo es que un modelo text-to-SQL reciba únicamente un puñado de tablas relevantes en lugar de un esquema ancho completo, reduciendo el coste en tokens y el ruido del contexto. Lo desarrolla el usuario bhargavis como parte del proyecto schema-retrieval, que mide este paso de forma aislada antes de integrarlo en duckdb-text2sql.

La arquitectura subyacente es un transformer BERT pequeño (bge-small-en-v1.5) con pooling para similitud semántica, entrenado con la librería sentence-transformers. El ajuste fino consistió en una única época sobre 28.393 tripletas con MultipleNegativesRankingLoss, 444 pasos y 94 segundos en una T4 de Kaggle, con los hiperparámetros fijados de antemano. El resultado es un modelo que se ejecuta en CPU, con un repositorio de 0,1 GB y licencia MIT.

Su relevancia es metodológica más que de rendimiento bruto: cuantifica cuánto se gana en recuperación de tablas (complete@k) frente al modelo sin ajustar y frente a BM25, y documenta con honestidad estadística que esa mejora en recall no se traduce en una mejora significativa de exactitud de ejecución en text-to-SQL con un modelo de 0,8B. Es, por tanto, una pieza útil para pipelines de recuperación de esquemas y un caso ejemplar de evaluación rigurosa de un paso intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (bge-small-en-v1.5), encoder de frases con pooling para similitud |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-small-en-v1.5, un encoder BERT pequeño afinado para similitud de frases, fijado en el commit `5c38ec7`. Sobre esa base se aplica un ajuste fino con SentenceTransformer y la función de pérdida MultipleNegativesRankingLoss, que usa el negativo duro de cada tripleta más los positivos del resto del lote como negativos en batch. La configuración fue: una época sobre 28.393 tripletas, batch de 64, learning rate 2e-5, 10% de warmup, semilla 0, 444 pasos y 94 segundos en una única GPU T4 de Kaggle. La pérdida de entrenamiento pasó de 2,21 en el paso 10 a 0,25 al final.

Las tripletas se generan a partir del split de entrenamiento de Spider-DuckDB: para cada pregunta y cada tabla que usa su SQL de referencia, el ancla es la pregunta, el positivo es esa tabla y los negativos son las 3 tablas mejor rankeadas por BM25 entre las que la pregunta no utiliza. Las bases de datos de entrenamiento se fusionan de 10 en 10, de modo que los negativos incluyen tablas parecidas de otras bases de datos, que es donde el modelo sin ajustar fallaba más. Nunca se usa como negativo otra tabla de la misma pregunta y se evita que filas con la misma pregunta caigan en el mismo lote. El texto de cada tabla se serializa en una línea con el nombre seguido de sus columnas, con los identificadores separados en palabras; la pregunta se codifica con el prompt de consulta guardado en el modelo.

## Capacidades

- Recuperación de tablas: ordena las tablas de un esquema por relevancia para una pregunta dada, mediante similitud coseno entre embeddings normalizados.
- Recuperación de columnas: puede rankear columnas con los mismos embeddings, aunque no fue entrenado específicamente para ello.
- Generación de embeddings de frases para similitud semántica (pipeline sentence-similarity).
- Ejecución en CPU, sin necesidad de GPU para inferencia.
- Integración con text-embeddings-inference y endpoints compatibles.
- Soporte de serialización de esquemas a partir de sentencias `CREATE TABLE` mediante la utilidad `schema_retrieval.embed.table_text`.
- Evaluación reproducible con `python -m schema_retrieval.evaluate --model-path bhargavis/schema-retrieval-bge-small`.
- No soporta tool calling, agentes, visión ni audio: es un encoder de recuperación, no un modelo generativo.

## Casos de uso

- Selección de tablas en pipelines text-to-SQL: dado un esquema ancho (decenas de tablas), el modelo devuelve el top-k de tablas relevantes para la pregunta, que se inyecta en el prompt de un modelo generador de SQL en lugar del esquema completo. Es adecuado porque reduce tokens de contexto y se ejecuta en CPU con latencia mínima.
- Expansión por joins: tras recuperar las 3 mejores tablas, se añaden las tablas a las que apuntan por nombre de clave; con esta expansión el modelo alcanza 98,3% de complete@5 en el conjunto wide10, frente a 97,7% de all-MiniLM-L6-v2 y 93,0% de BM25.
- Enrutado de consultas en asistentes de datos: clasificar una pregunta de usuario hacia el subconjunto de tablas de un dominio concreto (ventas, inventario, clientes) antes de invocar un agente de análisis.
- Preprocesado en herramientas de BI conversacional: integrar el modelo como paso previo a la generación de SQL en un cuadro de mando que permita preguntas en lenguaje natural sobre un almacén de datos.
- Evaluación de calidad de recuperación de esquemas: usar el modelo y el conjunto bhargavis/schema-retrieval-eval como referencia para medir el paso de recuperación de forma aislada en un sistema propio.
- Búsqueda semántica de metadatos: indexar descripciones de tablas y columnas de un catálogo de datos y recuperar las entradas relevantes para una consulta del equipo de analítica.
- Despliegue ligero en el borde o en contenedores: al ocupar 0,1 GB y correr en CPU, encaja en servicios con presupuesto de memoria reducido o en demos en navegador donde descargar un modelo grande es un coste.

## Benchmarks y rendimiento

Resultados de complete@k (proporción de preguntas cuyas tablas gold están todas en el top k) frente al modelo sin ajustar, sobre bhargavis/schema-retrieval-eval:

| Conjunto | Tablas por esquema | Métrica | bge-small | este modelo |
|---|---|---|---|---|
| spider | 4 de media | complete@3 | 96,4% | 97,1% |
| spider | 4 de media | complete@5 | 99,4% | 99,7% |
| wide5 | ~20 | complete@3 | 92,4% | 94,2% |
| wide5 | ~20 | complete@5 | 97,0% | 99,0% |
| wide10 | ~40 | complete@3 | 89,6% | 92,6% |
| wide10 | ~40 | complete@5 | 96,0% | 98,1% |

En wide10, 25 preguntas pasaron a ser completas en k=5 y 6 dejaron de serlo (test exacto de McNemar, p < 0,001). La mejora se concentra en preguntas que necesitan varias tablas: complete@5 para 3 o más tablas sube de 75,4% a 83,6%. Con la expansión por joins del proyecto alcanza 98,3% en wide10, frente a 97,7% de all-MiniLM-L6-v2 (diferencia dentro del ruido: 13 ganadas, 7 perdidas, p = 0,26) y 93,0% de BM25 con la misma expansión.

En text-to-SQL con el modelo duckdb-text2sql-qwen3.5-0.8b-lora sobre wide10, la exactitud de ejecución es 54,0% con el esquema completo en el prompt, 62,7% con el top 5 de este modelo (con expansión por joins), 61,5% con BM25 y 62,1% con MiniLM; las tres diferencias no son significativas (frente a BM25: 44 ganadas, 33 perdidas, p = 0,25).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (33M de parámetros); ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer sirve para acelerar el encoding por lotes (T4, RTX 3060, RTX 4090).
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el propio autor lo entrenó en una T4 de Kaggle en 94 segundos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles; no se mencionan integraciones con vLLM, llama.cpp ni Ollama (son para modelos generativos).
- Latencia y throughput: no se publican cifras de latencia; el entrenamiento completo de 444 pasos con batch 64 en una T4 da una idea del orden de magnitud del coste de encoding, pero no se proporcionan medidas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Complete@5 (wide10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schema-retrieval-bge-small | 33,36M | no disponible | 98,1% (98,3% con expansión) | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 (sin ajustar) | 33,36M | no disponible | 96,0% | MIT | Hugging Face |
| all-MiniLM-L6-v2 | no disponible en la información | no disponible | 97,0% (97,7% con expansión) | Apache 2.0 (no confirmado en la información) | Hugging Face |
| BM25 (recuperación léxica) | no aplica | no aplica | 96,0% (93,0% con expansión) | no aplica | Implementaciones múltiples |

La comparativa se limita a los datos publicados en la model card; no se dispone de cifras de otros modelos de recuperación de esquemas.

## Limitaciones y advertencias

- Entrenado y evaluado sobre Spider, cuyas preguntas fueron escritas por personas que veían el esquema y a menudo reutilizan sus palabras; preguntas de usuarios reales y almacenes con cientos de tablas y nombres parecidos serán más difíciles.
- Una mejor recuperación de tablas que BM25 no produjo una mejora significativa del SQL generado con un modelo text-to-SQL de 0,8B; el autor recomienda preferir BM25 cuando descargar un modelo supone un coste, como en la demo de navegador de duckdb-text2sql.
- Solo tablas: rankea columnas con los mismos embeddings, pero no fue entrenado para ello.
- Solo inglés, igual que Spider.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder), pero sí puede recuperar tablas irrelevantes si la pregunta es ambigua o el esquema contiene nombres muy similares.
- Sesgos: no se documentan sesgos específicos; al derivar de un corpus de preguntas humanas sobre esquemas, puede heredar sesgos de vocabulario de ese corpus.
- Licencia MIT para el modelo; los datos de entrenamiento (Spider-DuckDB) son CC BY-SA 4.0, lo que conviene verificar si se redistribuyen derivados.
- El conjunto de evaluación usa las 895 preguntas de validación de Spider y bases de datos de validación que nunca aparecen en entrenamiento, lo que da una estimación razonable pero limitada a ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhargavis/schema-retrieval-bge-small
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Proyecto schema-retrieval: https://github.com/bhargaviHQ/huggingface-projects/tree/main/schema-retrieval
- Proyecto duckdb-text2sql: https://github.com/bhargaviHQ/huggingface-projects/tree/main/duckdb-text2sql
- Modelo text-to-SQL asociado: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/bhargavis/spider-duckdb
- Dataset de evaluación: https://huggingface.co/datasets/bhargavis/schema-retrieval-eval
