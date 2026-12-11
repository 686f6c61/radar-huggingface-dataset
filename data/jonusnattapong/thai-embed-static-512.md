# JonusNattapong/thai-embed-static-512

## Resumen

thai-embed-static-512 es un modelo de embeddings de texto en tailandés de tipo estático desarrollado por JonusNattapong. A diferencia de los modelos transformer habituales, no ejecuta atención en tiempo de inferencia: representa cada palabra con un vector de 512 dimensiones y compone el vector de un texto mediante una suma ponderada de los vectores de sus palabras. Esto lo hace extremadamente rápido en CPU y adecuado para escenarios de recuperación a gran escala donde la latencia y el coste computacional son críticos.

El modelo se ha destilado a partir de F2LLM-v2-330M (Apache-2.0) sobre aproximadamente 0,95 millones de pasajes en tailandés (FineWeb-2 Thai y Wikipedia en tailandés) y se ha afinado con pérdidas contrastivas sobre 1,97 millones de pares consulta-documento. Según la model card, es el mejor modelo estático conocido en el benchmark `MTEB(tha, v1)` con una media de 54,1 en 14 tareas (52,9 en 15 tareas), superando a alternativas como bekko-static-embedding-v1 (51,6) y potion-multilingual-128M (45,0).

Con 256.023.552 parámetros declarados en safetensors y un repositorio de 2,4 GB, el modelo está pensado para búsqueda semántica, clustering y clasificación en tailandés, con licencia CC BY-SA 4.0. Es relevante ahora porque demuestra que los embeddings estáticos, mucho más baratos de desplegar, pueden acercarse a modelos transformer pequeños en tareas de recuperación en idiomas de bajos recursos como el tailandés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (bolsa de palabras ponderada con n-gramas de caracteres hasheados); sin transformer en inferencia |
| Parámetros totales | 256.023.552 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estático sin ventana de atención) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería sentence-transformers); también disponible como `thai-embed-j512.temb` para el motor Rust thai-embed-rs |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilación profesor-alumno. El profesor es F2LLM-v2-330M (Apache-2.0), que codificó unos 0,95 millones de pasajes en tailandés: 700.000 de FineWeb-2 Thai (ODC-By) y 250.000 de Wikipedia en tailandés (CC BY-SA). El alumno asigna a cada palabra un vector `E[w]` más vectores de n-gramas de caracteres de 2 a 4 hasheados en 131.072 cubos. El vector de un texto es la suma de sus vectores de palabra, cada uno ponderado por un `softplus(a_w)` aprendido, y posteriormente normalizado. El vocabulario cubre las 500.000 palabras más frecuentes.

El entrenamiento consta de 6.000 pasos que combinan dos pérdidas: destilación (pérdida coseno más InfoNCE con τ 0,05 frente a los vectores del profesor, batch 2.048) y contrastiva (in-batch y negativos duros con τ 0,03 sobre 1,97 millones de pares consulta-documento en tailandés, batch 1.024). Los pares provienen de MIRACL y Mr. TyDi (Apache-2.0), MLDR (MIT), WebFAQ (CC BY 4.0), MQA FAQ (CC0), iapp_wiki_qa_squad (MIT), pares título-lead y sección de Wikipedia tailandesa (CC BY-SA 4.0) y ParaCrawl inglés-tailandés (CC0). Para esta versión de sentence-transformers, el vector ponderado final de cada palabra del vocabulario se precalcula en una tabla `StaticEmbedding`; un tokenizador Unigram sobre el mismo vocabulario, puntuado por frecuencia de palabra, realiza la segmentación, con caracteres individuales como respaldo. Esta aproximación al segmentador de thai-nlp cuesta unos 0,3 puntos de media (52,9 frente a 53,2).

## Capacidades

- Generación de embeddings de frases y pasajes en tailandés para similitud semántica y recuperación.
- Extracción de características (feature extraction) y sentence similarity.
- Clustering y clasificación de textos en tailandés (evaluado en SIB200ClusteringS2S, SIB200Classification, MTOPDomainClassification).
- Recuperación de documentos (retrieval) y reranking, evaluado en MIRACL, MKQA, XQuAD, Belebele y WebFAQ.
- Ejecución muy rápida en CPU al no requerir transformer en inferencia.
- Soporte de dos vías de despliegue: sentence-transformers (Python) y el motor Rust thai-embed-rs sin Python ni ONNX.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones tailandesas: el modelo permite indexar y recuperar pasajes en tailandés con un coste de inferencia mínimo, adecuado para motores de búsqueda internos o bases de conocimiento.
- Clasificación de tickets y atención al cliente: se pueden generar embeddings de consultas entrantes y clasificarlas por dominio o intención (evaluado en MTOPDomainClassification con 84,67), encajando en un pipeline de enrutamiento.
- Deduplicación y clustering de documentos: agrupar noticias o artículos similares mediante similitud coseno sobre los vectores de 512 dimensiones, aprovechando la velocidad en CPU para grandes volúmenes.
- Reranking de resultados de búsqueda: usar el modelo como segunda etapa de reranking sobre candidatos recuperados por un sistema léxico (evaluado en MIRACL Reranking con 47,62).
- Filtrado de contenido y moderación: calcular similitud frente a vectores de referencia de contenido prohibido o spam en tailandés.
- Sistemas de recomendación de contenido: generar embeddings de artículos y perfiles de usuario para similitud de ítems en un servicio de noticias o vídeo en tailandés.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU sin transformer, puede integrarse en funciones serverless o dispositivos edge para tareas de similitud en tailandés.

## Benchmarks y rendimiento

Resultados en `MTEB(tha, v1)` según la model card (puntuación principal de cada tarea, ×100):

| Modelo | Tipo | Media (14 tareas, sin MrTidy) | Media (15 tareas) |
|---|---|---:|---:|
| thai-embed-static-512 (este modelo, sentence-transformers) | estático | 54,1 | 52,9 |
| thai-embed-j512 (mismos pesos en Rust, segmentación thai-nlp) | estático | 54,4 | 53,2 |
| bekko-static-embedding-v1 | estático | 51,6 | no disponible |
| potion-multilingual-128M | estático | 45,0 (12 tareas) | no disponible |
| bekko-embedding-v1-a8m | transformer | 59,0 | 59,0 |
| bge-m3 | transformer | no disponible | 64,4 |

Resultados por tarea de este modelo:

| Tarea | Puntuación | Tarea | Puntuación |
|---|---:|---|---:|
| MTOPDomainClassification | 84,67 | MultiLongDocReranking | 93,39 |
| MTOPIntentClassification | 56,05 | BelebeleRetrieval | 63,96 |
| SIB200Classification | 62,85 | MIRACLRetrievalHardNegatives.v2 | 44,66 |
| WisesightSentimentClassification.v2 | 29,52 | MKQARetrieval | 4,61 |
| SIB200ClusteringS2S | 32,12 | MrTidyRetrieval | 36,08 |
| XNLI | 62,49 | MultiLongDocRetrieval | 24,06 |
| MIRACLReranking | 47,62 | WebFAQRetrieval | 61,05 |
| | | XQuADRetrieval | 90,73 |

Advertencia de la model card: el modelo no es totalmente zero-shot. Se usaron los splits de entrenamiento de MIRACL, Mr. TyDi, MLDR y WebFAQ (origen de 6 de las 15 tareas), y el profesor declara MTOP, XNLI, MIRACL y Mr. TyDi entre sus datos de entrenamiento. Contando ambos factores, 9 de las 15 tareas son in-domain, por lo que el modelo es un 40 % zero-shot; bekko-static-embedding-v1 declara 4 tareas in-domain, lo que lo hace un 73 % zero-shot.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un modelo estático con 256 millones de parámetros, la inferencia puede ejecutarse en CPU y en GPU con requisitos de memoria moderados (el repositorio ocupa 2,4 GB).
- GPU recomendadas: no disponible; el modelo está diseñado para CPU y no depende de GPU para su funcionamiento.
- Cabe en GPU consumer: sí, por su naturaleza estática y su tamaño; no requiere GPU para operar.
- Opciones de despliegue: sentence-transformers (Python), motor Rust thai-embed-rs (sin Python ni ONNX), con CLI `thai-embed embed-lines`.
- Latencia y throughput: no se publican cifras concretas; la model card destaca que "runs fast on CPU" por no ejecutar transformer en inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | MTEB(tha, v1) | Licencia |
|---|---|---|---:|---:|---|
| thai-embed-static-512 | estático | 256 M | no disponible | 52,9 (15 tareas) | CC BY-SA 4.0 |
| bekko-static-embedding-v1 | estático | no disponible | no disponible | 51,6 (14 tareas) | no disponible |
| potion-multilingual-128M | estático | 128 M | no disponible | 45,0 (12 tareas) | no disponible |
| bekko-embedding-v1-a8m | transformer | no disponible | no disponible | 59,0 (15 tareas) | no disponible |
| bge-m3 | transformer | no disponible | no disponible | 64,4 (15 tareas) | no disponible |

## Limitaciones y advertencias

- Un modelo estático carece de contexto: el orden de las palabras y la negación se pierden en gran medida. Para tareas que dependan de ellos es necesario un transformer.
- La recuperación en MKQA es débil para todos los sistemas evaluados (por debajo de 15); este modelo obtiene 4,61.
- El sentimiento en Wisesight es débil (29,52), porque el sentimiento no es una señal de tema.
- El modelo no es completamente zero-shot: 9 de las 15 tareas son in-domain por el uso de splits de entrenamiento y por los datos del profesor, lo que infla la comparación frente a modelos con mayor proporción zero-shot.
- La segmentación con tokenizador Unigram aproxima al segmentador thai-nlp y pierde unos 0,3 puntos de media (52,9 frente a 53,2).
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartir igual; parte del texto de entrenamiento es Wikipedia tailandesa (CC BY-SA) y WebFAQ exige atribución. Revisar compatibilidad para uso comercial.
- Solo soporta tailandés; no es multilingüe.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud semántica puede producir falsos positivos en recuperación por la pérdida de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/JonusNattapong/thai-embed-static-512
- Modelo profesor F2LLM-v2-330M: https://huggingface.co/codefuse-ai/F2LLM-v2-330M
- Motor Rust thai-embed-rs: https://github.com/dek1billiontoken/thai-embed-rs
- Segmentador thai-nlp: https://github.com/dek1billiontoken/thai-nlp
