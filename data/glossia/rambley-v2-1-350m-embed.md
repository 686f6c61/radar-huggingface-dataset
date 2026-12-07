# glossia/Rambley-V2.1-350M-Embed

## Resumen

Rambley-V2.1-350M-Embed es un modelo de embeddings de frases obtenido por fine-tuning del modelo base glossia/Rambley-V2.1-350M, un transformer de aproximadamente 348 millones de parametros. Lo desarrolla el usuario glossia y esta publicado en Hugging Face bajo la libreria sentence-transformers. Su proposito es convertir texto en vectores densos de 896 dimensiones utiles para similitud semantica, recuperacion de informacion, clustering y clasificacion de textos.

El modelo se ha afinado sobre un subconjunto de los datos de entrenamiento de nomic-embed (nomic-ai/nomic-embed-unsupervised-data y nomic-ai/nomic-embed-supervised-data), lo que lo situa en la estirpe de los modelos de embeddings orientados a tareas de recuperacion y similitud. Emplea pooling del ultimo token seguido de normalizacion L2, una eleccion menos habitual que el mean pooling y que conviene tener en cuenta al integrarlo en pipelines existentes.

Es relevante por su tamano contenido (unos 0,7 GB en safetensors), que permite desplegarlo en hardware modesto, y porque publica resultados MTEB detallados sobre 41 tareas. No obstante, carece de Matryoshka Representation Learning y de entrenamiento consciente de cuantizacion, lo que limita el truncado de dimensiones y el uso de embeddings cuantizados sin perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de Rambley-V2.1-350M); pooling del ultimo token + normalizacion L2 |
| Parametros totales | 348.583.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor advierte que no hay entrenamiento consciente de cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria sentence-transformers; requiere trust_remote_code) |
| Dimension del embedding | 896 |
| Modelo base | glossia/Rambley-V2.1-350M |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del backbone Rambley-V2.1-350M (no se detalla en la informacion disponible la arquitectura interna del backbone mas alla de que es un transformer). La capa de embedding se obtiene mediante pooling del ultimo token y normalizacion L2, produciendo vectores de 896 dimensiones. Esta eleccion de pooling difiere del mean pooling habitual en modelos sentence-transformers y puede afectar a la compatibilidad con utilidades que asumen pooling medio.

El entrenamiento se realizo sobre un subconjunto de los datasets de nomic-embed, tanto la parte no supervisada como la supervisada. No se especifican el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de embeddings). Tampoco se documentan innovaciones como atencion lineal o decodificacion especulativa. El autor indica explicitamente dos ausencias relevantes: no hay Matryoshka Representation Learning (los embeddings no mantienen relevancia semantica al truncarse) y no hay entrenamiento consciente de cuantizacion (los embeddings pueden degradarse al cuantizarse).

## Capacidades

- Generacion de embeddings de frases y parrafos de 896 dimensiones para similitud semantica.
- Recuperacion de informacion (retrieval) en corpus documentales, con resultados MTEB medidos en 10 tareas de retrieval.
- Clustering de textos: agrupacion de documentos, noticias o preguntas por similitud (8 tareas MTEB evaluadas).
- Clasificacion de textos mediante embeddings como caracteristicas (8 tareas MTEB, incluyendo dominios bancario, intent y escenario).
- Reranking de pares pregunta-respuesta o documento-consulta (2 tareas MTEB).
- Pair classification: deteccion de duplicados y similitud entre pares de frases.
- Semantic textual similarity (9 tareas MTEB).
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente de embeddings.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar manuales y articulos con embeddings de 896 dimensiones y recuperar por similitud coseno; el tamano de 350M permite indexar y consultar en CPU o GPU modesta.
- Deteccion de duplicados y near-duplicates en tickets de soporte: usar pair classification (puntuacion de 91,64 en SprintDuplicateQuestions) para agrupar incidencias repetidas antes de asignarlas a agentes.
- Clustering de feedback de usuarios: agrupar resenas o encuestas por tematica usando los embeddings y un algoritmo como HDBSCAN o k-means; el modelo obtiene 56,99 en StackExchangeClustering.v2.
- Reranking en un pipeline RAG: recuperar candidatos con un retriever ligero y reordenarlos con este modelo; su puntuacion de 59,13 en AskUbuntuDupQuestions lo hace util para esa etapa.
- Clasificacion de intenciones en asistentes conversacionales: entrenar un clasificador ligero sobre los embeddings; obtiene 90,78 en MTOPDomainClassification y 77,05 en Banking77Classification.
- Moderacion de contenido y analisis de toxicidad: usar los embeddings como entrada a un clasificador de toxicidad; la tarea ToxicConversationsClassification alcanza 65,88.
- Similitud semantica para matching de curriculos y ofertas: comparar descripciones de puesto y CVs mediante similitud coseno, con soporte para textos cortos (STSBenchmark 78,52).

## Benchmarks y rendimiento

Resultados MTEB publicados por el autor:

| Tipo de tarea | Tareas | Media |
|---|---:|---:|
| Classification | 8 | 72,79 |
| Clustering | 8 | 44,83 |
| Pair classification | 3 | 78,93 |
| Reranking | 2 | 45,16 |
| Retrieval | 10 | 43,28 |
| Semantic textual similarity | 9 | 75,81 |
| Summarization | 1 | 28,63 |
| Media entre tareas | 41 | 58,83 |
| Media entre tipos de tarea | 7 | 55,63 |

Tareas destacadas:

| Tarea | Puntuacion |
|---|---:|
| MTOPDomainClassification | 90,78 |
| SprintDuplicateQuestions | 91,64 |
| STS17 | 86,60 |
| TwitterURLCorpus | 84,21 |
| STS15 | 82,00 |
| ImdbClassification | 81,14 |
| BIOSSES | 81,10 |
| STS13 | 79,81 |
| STSBenchmark | 78,52 |
| Banking77Classification | 77,05 |
| FEVERHardNegatives | 68,32 |
| SCIDOCS | 16,66 |
| MindSmallReranking | 31,18 |
| SummEvalSummarization.v2 | 28,63 |

No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB (348M parametros x 4 bytes); en fp16/bf16: unos 0,7 GB. Sumar memoria para activaciones y batch.
- Cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), y en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100, L40S o RTX 4090; para desarrollo y pruebas, RTX 3060 o superior.
- Despliegue: sentence-transformers (libreria nativa, requiere trust_remote_code=True), y potencialmente integrable en vLLM/TEI solo si se adapta el pooling; llama.cpp/Ollama no son la via natural para un modelo de embeddings con custom_code.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de embeddings en la informacion proporcionada. Como referencia de categoria, este modelo compite con embeddings de tamano similar (por ejemplo, familias de 300-400M parametros como all-MiniLM, bge-small o nomic-embed-text), pero no se han aportado puntuaciones de esos modelos en esta ficha, por lo que la comparacion cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | MTEB medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rambley-V2.1-350M-Embed | 348,6M | no disponible | 58,83 (41 tareas) | no disponible | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin Matryoshka Representation Learning: truncar los embeddings de 896 dimensiones rompe la relevancia semantica; no usar dimensiones reducidas.
- Sin entrenamiento consciente de cuantizacion: cuantizar los embeddings (int8, binario) puede degradar la similitud; validar antes de produccion.
- Rendimiento debil en retrieval de dominios cientificos y medicos: SCIDOCS 16,66, ClimateFEVERHardNegatives 26,31, FiQA2018 27,98; no es adecuado para busqueda especializada sin evaluacion previa.
- Summarization muy baja (28,63 en SummEvalSummarization.v2); no usar para evaluar resumenes.
- Licencia no disponible: no se puede confirmar el uso comercial; contactar con el autor antes de desplegar en produccion.
- Idiomas no declarados: no asumir multilingue sin probar; los benchmarks MTEB son mayoritariamente en ingles.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; revisar el codigo antes de usarlo en entornos sensibles.
- Modelo con muy pocas descargas (61) y sin likes: poca validacion comunitaria; tratar los resultados como preliminares.
- Riesgo de sesgos y alucinacion: al ser un modelo de embeddings no genera texto, pero los sesgos de los datos de entrenamiento pueden reflejarse en similitudes y clasificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/glossia/Rambley-V2.1-350M-Embed
- Modelo base: https://huggingface.co/glossia/Rambley-V2.1-350M
- Resultados MTEB detallados: https://huggingface.co/datasets/glossia/Rambley-V2.1-350M-Embed-mteb-results
- Dataset no supervisado: https://huggingface.co/datasets/nomic-ai/nomic-embed-unsupervised-data
- Dataset supervisado: https://huggingface.co/datasets/nomic-ai/nomic-embed-supervised-data
- Discord del autor: https://discord.gg/6acXmq3yx2
