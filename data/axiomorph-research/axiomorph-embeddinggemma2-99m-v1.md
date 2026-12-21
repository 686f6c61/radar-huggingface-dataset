# axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1

## Resumen

Axiomorph-EmbeddingGemma2-99M-v1 es un modelo de embeddings derivado de google/embeddinggemma-2, desarrollado por Axiomorph Research y publicado bajo licencia Apache-2.0. Se trata de un checkpoint ajustado que reduce los parámetros activos de texto a 99,04 millones (un 27,6 % menos que los 136,78 millones del modelo base), manteniendo intactas las torres de visión y audio del modelo original. El resultado es un modelo multimodal (texto, imagen, audio y vídeo) que produce embeddings de 768 dimensiones compatibles con Matryoshka y conserva la ventana de contexto completa de 8.192 tokens.

El modelo resuelve el problema de desplegar un encoder multimodal de alta calidad en entornos con restricciones de memoria, al tiempo que mantiene una retención del 97,04 % en Mean (Task) y del 97,30 % en Mean (Type) respecto al modelo base en la suite oficial MTEB(eng, v2). Es relevante ahora porque demuestra que es posible reducir el coste computacional de un encoder multimodal por debajo de los 100 millones de parámetros activos sin sacrificar capacidades de recuperación, clasificación o búsqueda multimodal, y con compatibilidad directa con AutoModel y SentenceTransformer sin necesidad de código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer derivado de google/embeddinggemma-2, con torres de visión y audio |
| Parametros totales | 706.622.520 (metadatos del Hub); 233,25M en el módulo de texto; 99,04M activos de texto |
| Parametros activos | 99,04M (texto); el modelo base tenía 136,78M activos |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Dimension de embedding | 768 (compatible con Matryoshka) |
| Libreria | sentence-transformers |
| Modelo base | google/embeddinggemma-2 |

## Arquitectura y entrenamiento

El modelo es un checkpoint derivado de google/embeddinggemma-2, un encoder multimodal que integra torres de visión y audio junto con el codificador de texto. Axiomorph Research ha reducido el módulo de texto hasta 99,04M parámetros activos (233,25M totales en texto), conservando las torres de visión y audio intactas, lo que da un total multimodal de 706,62M parámetros. La salida son embeddings de 768 dimensiones compatibles con Matryoshka, lo que permite truncar la dimensión sin reentrenar.

El entrenamiento hereda los datos de GECKO de google/embeddinggemma-2, que incluyen conjuntos como FEVERHardNegatives y HotpotQAHardNegatives, sin utilizar datos adicionales de MTEB. No se especifica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación, ni el número exacto de tokens de entrenamiento. La innovación principal es la reducción de parámetros activos manteniendo el rendimiento multimodal y la compatibilidad drop-in con AutoModel y SentenceTransformer (trust_remote_code=False).

## Capacidades

- Generación de embeddings de texto para tareas de recuperación, clasificación, clustering, reranking, STS y sumarización.
- Capacidades multimodales: procesamiento de texto, imagen, audio y vídeo (hereda las torres del modelo base).
- Embeddings de 768 dimensiones compatibles con Matryoshka, truncables a dimensiones menores.
- Ventana de contexto de 8.192 tokens para documentos largos.
- Compatibilidad drop-in con AutoModel y SentenceTransformer, sin código remoto.
- Soporte de prompts de tarea oficiales de EmbeddingGemma2Wrapper para consultas y documentos.
- Capacidad de recuperación de código (evaluada en SyntheticText2SQL y CosQA).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento (no es un modelo generativo, sino de extracción de características).

## Casos de uso

- Búsqueda semántica en documentación técnica: el modelo genera embeddings de consultas y documentos con 8.192 tokens de contexto, lo que permite indexar manuales extensos sin fragmentarlos en exceso y recuperar pasajes relevantes con alta precisión (Mean Task 65,53 en MTEB).
- Recuperación multimodal en catálogos de producto: al conservar las torres de visión y audio, permite buscar productos por imagen, texto o audio en un mismo espacio de embeddings, útil en comercios electrónicos con inventario heterogéneo.
- Clasificación y clustering de contenido: con un rendimiento de 85,09 en Classification y 48,41 en Clustering en MTEB(eng, v2), es adecuado para organizar grandes volúmenes de tickets, artículos o reseñas por temática sin etiquetado previo.
- Reranking de resultados de búsqueda: su puntuación de 45,05 en Reranking permite reordenar candidatos recuperados por un motor BM25 o un índice vectorial, mejorando la precisión en pipelines de búsqueda híbrida.
- Recuperación de código y text-to-SQL: con 62,27 en SyntheticText2SQL (superando al modelo base de 136,8M), puede integrarse en asistentes de desarrollo que buscan fragmentos de código o consultas SQL a partir de descripciones en lenguaje natural.
- Detección de duplicados y similitud semántica: su rendimiento en STS (81,62) lo hace útil para deduplicar artículos, detectar plagios o agrupar consultas de soporte equivalentes en sistemas de atención al cliente.
- Sistemas de recomendación basados en contenido: los embeddings multimodales permiten representar ítems por su texto, imagen o audio y calcular similitudes para sugerir contenido relacionado.

## Benchmarks y rendimiento

Resultados en MTEB(eng, v2) (41/41 tareas, mteb 2.28.6, bfloat16, contexto de 8.192 tokens):

| Modelo | Params activos texto | Modalidades | Mean (Task) | Mean (Type) | Classification | Clustering | PairCls | Reranking | Retrieval | STS | Summarization |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/embeddinggemma-2 (base) | 136,8M | Texto, imagen, audio, vídeo | 67,53 | 63,16 | 88,82 | 51,70 | 86,39 | 46,03 | 51,33 | 82,75 | 35,09 |
| codefuse-ai/F2LLM-v2-160M | 62,0M | Solo texto | 65,93 | 60,82 | 87,13 | 52,55 | 82,08 | 45,26 | 49,33 | 80,76 | 28,63 |
| avsolatorio/GIST-Embedding-v0 | 86,0M | Solo texto | 65,50 | 61,40 | 78,16 | 48,50 | 86,33 | 47,52 | 53,59 | 83,35 | 32,32 |
| Axiomorph-EmbeddingGemma2-99M-v1 | 99,0M | Texto, imagen, audio, vídeo | 65,53 | 61,45 | 85,09 | 48,41 | 84,92 | 45,05 | 50,45 | 81,62 | 34,62 |

Resultados multimodales (MIEB, 5 tareas, zero-shot, media 67,88):

| Tarea | Puntuación | Retención vs. base |
|---|---:|---:|
| CIFAR100ZeroShot | 72,03 | 95,4 % |
| STS13VisualSTS | 75,23 | 97,3 % |
| VidoreTabfquadRetrieval | 84,32 | 92,2 % |
| FER2013ZeroShot | 59,43 | no disponible |
| OxfordPetsZeroShot | 48,41 | no disponible |

Recuperación de código: SyntheticText2SQL = 62,27 (supera al base, 61,10); CosQA = 40,13.

El modelo supera al base de 136,8M en 6 de las 41 tareas de MTEB(eng, v2): ClimateFEVERHardNegatives (+4,52), ArguAna (+4,22), Touche2020Retrieval.v3 (+3,38), MindSmallReranking (+0,17), TweetSentimentExtraction (+0,14) y AmazonCounterfactual (+0,06).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bfloat16 ocupa aproximadamente 1,5 GB (tamaño del repo), por lo que cabe en GPUs consumer con 4 GB o más de VRAM; el módulo de texto solo (233,25M parámetros) requiere menos de 1 GB en bfloat16.
- GPU recomendadas: cualquier GPU con soporte de bfloat16, como RTX 4090, RTX 3090, A100, H100 o L4; para despliegues de alto throughput se recomienda A100/H100.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y similares.
- Opciones de despliegue: sentence-transformers (recomendado), transformers con AutoModel, y servidores de inferencia compatibles con endpoints (el tag endpoints_compatible indica compatibilidad con Inference Endpoints de Hugging Face). No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de embeddings y no generativo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params activos | Contexto | Modalidades | Mean (Task) MTEB(eng, v2) | Licencia |
|---|---:|---:|---|---:|---|
| Axiomorph-EmbeddingGemma2-99M-v1 | 99,0M | 8.192 | Texto, imagen, audio, vídeo | 65,53 | Apache-2.0 |
| google/embeddinggemma-2 | 136,8M | 8.192 | Texto, imagen, audio, vídeo | 67,53 | Apache-2.0 |
| codefuse-ai/F2LLM-v2-160M | 62,0M | no disponible | Solo texto | 65,93 | no disponible |
| avsolatorio/GIST-Embedding-v0 | 86,0M | no disponible | Solo texto | 65,50 | no disponible |

Frente a F2LLM-v2-160M y GIST-Embedding-v0, el modelo de Axiomorph es el único que mantiene capacidades multimodales con parámetros activos por debajo de 100M, y supera a ambos en Mean (Type) (61,45 frente a 60,82 y 61,40). Frente al modelo base, sacrifica un 2,96 % en Mean (Task) a cambio de una reducción del 27,6 % en parámetros activos de texto.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar los datos de entrenamiento del modelo base, es previsible que arrastre los sesgos de google/embeddinggemma-2.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no produce texto; el riesgo se limita a recuperaciones o clasificaciones incorrectas en dominios fuera de distribución.
- Limitaciones de contexto o idioma: la ventana es de 8.192 tokens; no se especifican los idiomas soportados más allá de la evaluación en inglés (MTEB(eng, v2)), por lo que el rendimiento multilingüe no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; es necesario conservar la licencia y el aviso de copyright.
- Caveats para producción: requiere transformers >= 5.18.0 y sentence-transformers >= 6.0.0; el modelo se publica en bfloat16, por lo que en hardware sin soporte nativo de bfloat16 puede ser necesario convertir a float16 o float32. La evaluación se realizó con prompts oficiales de EmbeddingGemma2Wrapper, de modo que omitir esos prompts puede degradar el rendimiento. El modelo tiene 34 descargas y 0 likes en el momento de la ficha, por lo que su adopción en producción es todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Organización Axiomorph Research: https://huggingface.co/axiomorph-research
- Contacto de evaluación: evals@axiomorph-research.org
