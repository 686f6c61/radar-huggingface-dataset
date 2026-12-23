# naiss-se/e5-large-global-nordic

## Resumen

`naiss-se/e5-large-global-nordic` es un modelo de embeddings de texto densos de 560 millones de parámetros, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre la base de `intfloat/multilingual-e5-large-instruct`. Emplea la arquitectura XLM-RoBERTa Large con vectores de 1024 dimensiones y una longitud máxima de 512 tokens, orientado a búsqueda semántica, RAG, clustering de documentos y recuperación cross-lingüe en sueco, noruego, danés, inglés y más de 100 idiomas.

Su relevancia radica en que mejora simultáneamente el rendimiento en lenguas escandinavas (+1,06 en MTEB Scandinavian v1.1, 24 tareas) y en inglés (+1,58 en MTEB eng v2, 40 tareas) respecto al modelo base, sin cambiar arquitectura, tokenizador, dimensión de embeddings, formato de prompt ni latencia de servicio. Esto lo convierte en un reemplazo directo ("drop-in") para despliegues existentes de `multilingual-e5-large-instruct` en vLLM, Text Embeddings Inference o SentenceTransformers.

La ficha se basa únicamente en la información publicada en la model card y los metadatos del Hub; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Large (transformer encoder) |
| Parametros totales | 559.890.432 (~560M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en BF16/FP16; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | sv, da, nb, nn, en y multilingue (100+ idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension del embedding | 1024 (vectores L2-normalizados) |
| Tamano del repositorio | 1,1 GB |
| Modelo base | intfloat/multilingual-e5-large-instruct |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa Large de 560M de parámetros que produce embeddings densos de 1024 dimensiones, normalizados con L2, con una ventana máxima de 512 tokens. Mantiene el mismo tokenizador, arquitectura y formato de instruccion que `intfloat/multilingual-e5-large-instruct`: prefijo `Instruct: <task>\nQuery: <query>` para consultas y codificacion directa de pasajes.

El entrenamiento consistio en un ajuste fino contrastivo con negativos duros ("hard-negative contrastive fine-tuning") durante 2.000 pasos, equivalentes a 512.000 tripletas consulta-positivo-negativo-duro, sobre una mezcla equilibrada multilingue y nordica (sueco, noruego, danes e ingles), usando perdida InfoNCE en `bfloat16` sobre el sistema Berzelius Hopper (NVIDIA H200) de NAISS en la Universidad de Linkoping. Posteriormente se aplico un "weight-space souping" lineal 50/50 (`soup_a50`), interpolando `0,50 x Base + 0,50 x checkpoint-2000`. En el barrido de alfa realizado (`{0,00, 0,25, 0,35, 0,50, 1,00}`), alfa = 0,50 fue el que ofrecio la mejor frontera conjunta ingles + nordico (86,75 en STSBenchmark EN y 75,03 en SweFaqRetrieval SV), preservando la generalizacion multilingue amplia.

## Capacidades

- Generacion de embeddings densos de texto para similitud semantica y recuperacion.
- Recuperacion cross-lingue entre sueco, noruego (bokmal y nynorsk), danes, ingles y otros idiomas.
- Soporte de instrucciones en la consulta mediante el prefijo `Instruct: ...\nQuery: ...`.
- Codificacion de pasajes sin prefijo, compatible con el esquema E5.
- Búsqueda semantica, RAG (Retrieval-Augmented Generation) y reranking por similitud coseno.
- Clustering y deduplicacion de documentos.
- Clasificacion de textos por similitud con etiquetas.
- Compatibilidad directa con SentenceTransformers, vLLM (`--task embed`) y Text Embeddings Inference.
- No dispone de capacidades generativas, vision, audio ni tool calling: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en sueco y lenguas nordicas: indexar un corpus documental (por ejemplo, normativa municipal o textos administrativos) con embeddings de 1024 dimensiones y recuperar pasajes relevantes ante consultas en sueco, noruego o danes, aprovechando las mejoras de +5,62 en SweFaqRetrieval y +4,10 en NorQuadRetrieval frente al modelo base.
- RAG multilingue para asistencia publica: usar el modelo como recuperador en un pipeline RAG donde las consultas de usuarios en sueco o noruego recuperan pasajes en ingles o en otro idioma nordico, gracias a su capacidad cross-lingue y a la ventana de 512 tokens.
- Migracion sin friccion de despliegues existentes: sustituir el identificador de modelo de `intfloat/multilingual-e5-large-instruct` por `naiss-se/e5-large-global-nordic` en vLLM o TEI sin cambiar la dimension del indice (1024), el formato de prompt ni la latencia de servicio.
- Deduplicacion y clustering de articulos en redacciones nordicas: generar embeddings normalizados de noticias en sueco, noruego y danes y agrupar por similitud coseno; el modelo gana +7,76 en SprintDuplicateQuestions en ingles, lo que sugiere buena separacion de duplicados.
- Recuperacion de evidencia para verificacion de hechos en ingles: emplear el modelo en pipelines de fact-checking que recuperan pasajes de Wikipedia o documentos; las mejoras de +12,01 en FEVERHardNegatives y +6,40 en HotpotQAHardNegatives frente al base son directamente aplicables a este escenario.
- Clasificacion zero-shot por similitud: asignar categorias a tickets o documentos comparando el embedding de la consulta con embeddings de descripciones de categoria, aprovechando la mejora de +3,26 en MassiveScenarioClassification.
- Busqueda en literatura cientifica o medica en ingles: usar TRECCOVID como referencia (+11,60 frente al base) para recuperacion de pasajes biomedicos con consultas en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con MTEB v2 sobre NAISS Berzelius (NVIDIA H200), en `bfloat16` y con caches aisladas:

| Benchmark | multilingual-e5-large-instruct | e5-large-global-nordic | Ganancia | Tasa de victoria |
|---|---|---|---|---|
| MTEB(Scandinavian, v1.1) (24 tareas: SV, NO, DA) | 61,08 | 62,14 | +1,06 | 16/24 |
| MTEB(eng, v2) (40 tareas: EN) | 61,13 | 62,71 | +1,58 | 33/40 |
| Media combinada de 64 tareas | 61,11 | 62,43 | +1,32 | 49/64 (76,6%) |

Tareas destacadas:

| Tarea | Idioma | Base | e5-large-global-nordic | Delta |
|---|---|---|---|---|
| SweFaqRetrieval | Sueco | 69,41 | 75,03 | +5,62 |
| NorQuadRetrieval | Noruego | 20,79 | 24,89 | +4,10 |
| DanFeverRetrieval | Danes | 35,26 | 38,96 | +3,70 |
| MassiveScenarioClassification | Escandinavo | 68,79 | 72,05 | +3,26 |
| NoRecClassification | Noruego | 56,20 | 59,35 | +3,15 |
| FEVERHardNegatives | Ingles | 40,69 | 52,70 | +12,01 |
| TRECCOVID | Ingles | 41,11 | 52,71 | +11,60 |
| SprintDuplicateQuestions | Ingles | 86,03 | 93,79 | +7,76 |
| HotpotQAHardNegatives | Ingles | 58,14 | 64,54 | +6,40 |
| STSBenchmark | Ingles | 85,69 | 86,75 | +1,06 |

No se han publicado resultados de benchmarks en la informacion disponible sobre otros modelos comparables fuera del base indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en BF16/FP16 (560M de parametros), segun el tamano del repositorio. En cuantizacion a 8 bits cabe en torno a 0,6-0,7 GB y en 4 bits en torno a 0,3-0,4 GB, aunque la model card no publica cifras de cuantizacion.
- GPU recomendadas: el modelo se entreno y evaluo en NVIDIA H200 (Berzelius Hopper); para inferencia es suficiente cualquier GPU con mas de 1,5-2 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con memoria compartida suficiente; el cuello de botella sera el throughput de batch, no la memoria.
- Opciones de despliegue: SentenceTransformers (Python), vLLM (`vllm serve naiss-se/e5-large-global-nordic --task embed --dtype bfloat16`), Text Embeddings Inference (tag `text-embeddings-inference` en el Hub) y endpoints compatibles. No se menciona soporte GGUF/llama.cpp en la informacion disponible.
- Latencia y throughput: no se han publicado cifras concretas; la model card afirma que la latencia de servicio no cambia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | MTEB Scandinavian | MTEB eng v2 | Licencia |
|---|---|---|---|---|---|---|
| naiss-se/e5-large-global-nordic | 560M | 512 | 1024 | 62,14 | 62,71 | MIT |
| intfloat/multilingual-e5-large-instruct | 560M | 512 | 1024 | 61,08 | 61,13 | MIT |

No se dispone de datos en la informacion proporcionada para comparar con otras alternativas como `intfloat/multilingual-e5-large`, `BAAI/bge-m3` o `Snowflake/snowflake-arctic-embed`; dichos datos se marcan como no disponibles.

## Limitaciones y advertencias

- Ventana de contexto limitada a 512 tokens: los documentos mas largos deben dividirse en fragmentos antes de la codificacion.
- Es un modelo exclusivamente de embeddings; no genera texto ni admite tool calling.
- Riesgo de alucinacion no aplicable directamente (no genera texto), pero la calidad de la recuperacion depende de la calidad de los pasajes indexados.
- El modelo se evaluo en MTEB con prompts y caches aisladas; los resultados pueden variar segun el pipeline de recuperacion y la normalizacion de embeddings.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de XLM-RoBERTa hereda los sesgos del corpus de entrenamiento del modelo base.
- La cobertura de idiomas nordicos se centra en sueco, noruego (bokmal y nynorsk) y danes; el rendimiento en fines o islandes no se ha evaluado en la informacion disponible.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones adicionales, igual que el modelo base.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub; conviene verificar la vigencia de los resultados y del repositorio.
- No se documenta soporte de cuantizacion GGUF ni de despliegue en llama.cpp; para entornos sin GPU puede requerirse conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/e5-large-global-nordic
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- NAISS (National Academic Infrastructure for Supercomputing in Sweden): no se proporciona URL en la informacion disponible
- Paper o blog tecnico del modelo: no disponible
- Repositorio de codigo o demo: no disponible
