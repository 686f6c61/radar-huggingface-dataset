# axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1

## Resumen

Axiomorph-EmbeddingGemma2-99M-v1 es un checkpoint de embeddings derivado de google/embeddinggemma-2, publicado por Axiomorph Research bajo licencia Apache-2.0. Su principal particularidad es que reduce los parametros activos de texto a 99,04M (un 27,6 % menos que los 136,78M activos del modelo base), manteniendo intactas las torres de vision y audio, lo que da un total multimodal de 706,62M de parametros. Conserva la compatibilidad directa con AutoModel y SentenceTransformer (trust_remote_code=False, safetensors en bfloat16).

El modelo produce embeddings de 768 dimensiones compatibles con Matryoshka y soporta una ventana de contexto de 8.192 tokens. Esta pensado para tareas de recuperacion, similitud semantica y clasificacion, tanto en texto como en modalidades adicionales (imagen, audio y video), y resulta relevante porque demuestra que es posible reducir el coste de inferencia por debajo de los 100M de parametros activos sin perder practicamente calidad respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding Gemma 2 (encoder transformer con torres multimodales de vision y audio) |
| Parametros totales | 706,62M (multimodal completo); 233,25M en el componente de texto |
| Parametros activos | 99,04M activos en texto |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | No disponible (el modelo base es multilingue, pero la ficha no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de embeddings derivado por reduccion de parametros activos del componente de texto de google/embeddinggemma-2, un encoder multimodal que combina un backbone de texto con torres de vision y audio. La salida son embeddings de 768 dimensiones con soporte de representaciones Matryoshka (subespacios anidados de dimensiones reducidas), lo que permite truncar la dimension del vector sin reentrenar.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. La model card indica que la evaluacion se realizo zero-shot con cero solapamiento con los benchmarks (MTEB(eng, v2) y MIEB), usando mteb 2.28.6, bfloat16, contexto de 8.192 tokens y los prompts oficiales de EmbeddingGemma2Wrapper. Se requiere transformers >= 5.18.0 y sentence-transformers >= 6.0.0.

## Capacidades

- Generacion de embeddings de texto para recuperacion, similitud semantica, clasificacion, clustering, reranking y resumen.
- Embeddings multimodales: imagen, audio y video, con torres intactas respecto al base.
- Compatibilidad con Matryoshka: permite truncar la dimension de 768 a dimensiones menores.
- Ventana de contexto de 8.192 tokens, adecuada para documentos largos.
- Compatibilidad drop-in con AutoModel y SentenceTransformer sin trust_remote_code.
- Recuperacion de codigo (evaluada en SyntheticText2SQL y CosQA).
- No dispone de generacion de texto ni de tool calling: es un modelo puramente de extraccion de caracteristicas (pipeline feature-extraction).

## Casos de uso

- Recuperacion aumentada (RAG): el modelo genera embeddings de consultas y documentos con 8.192 tokens de contexto, lo que permite indexar fragmentos largos sin trocear en exceso y mantener coherencia semantica en la recuperacion.
- Busqueda semantica en produccion: con 99,04M de parametros activos en texto, el coste de inferencia por embedding es bajo y cabe en GPU consumer, lo que lo hace adecuado para indexar y consultar grandes volumenes de documentos.
- Clasificacion y clustering de textos: sus resultados en MTEB (Classification 85,09; Clustering 48,41) lo hacen util para agrupar tickets, correos o articulos por tematica sin entrenamiento adicional.
- Reranking de resultados de busqueda: la puntuacion de PairClassification (84,92) y Reranking (45,05) permite reordenar candidatos recuperados por un buscador lexico o denso.
- Recuperacion multimodal: al conservar las torres de vision y audio, puede indexar imagenes (CIFAR100ZeroShot 72,03), audio (FER2013ZeroShot 59,43) y video (VidoreTabfquadRetrieval 84,32) en el mismo espacio de embeddings que el texto.
- Recuperacion de codigo y texto-a-SQL: SyntheticText2SQL 62,27 supera al base de 136,8M, por lo que es adecuado para buscar fragmentos de codigo o emparejar preguntas en lenguaje natural con consultas SQL.
- Deduplicacion y deteccion de near-duplicates: la similitud coseno sobre embeddings normalizados permite detectar documentos casi identicos en corpus grandes con bajo coste computacional.

## Benchmarks y rendimiento

Resultados en MTEB(eng, v2), 41/41 tareas oficiales, bfloat16, contexto de 8.192 tokens:

| Modelo | Parametros activos texto | Modalidades | Mean (Task) | Mean (Type) | Classification | Clustering | PairCls | Reranking | Retrieval | STS | Summarization |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| google/embeddinggemma-2 (base) | 136,8M | Texto, imagen, audio, video | 67,53 | 63,16 | 88,82 | 51,70 | 86,39 | 46,03 | 51,33 | 82,75 | 35,09 |
| codefuse-ai/F2LLM-v2-160M | 62,0M | Solo texto | 65,93 | 60,82 | 87,13 | 52,55 | 82,08 | 45,26 | 49,33 | 80,76 | 28,63 |
| avsolatorio/GIST-Embedding-v0 | 86,0M | Solo texto | 65,50 | 61,40 | 78,16 | 48,50 | 86,33 | 47,52 | 53,59 | 83,35 | 32,32 |
| Axiomorph-EmbeddingGemma2-99M-v1 | 99,0M | Texto, imagen, audio, video | 65,53 | 61,45 | 85,09 | 48,41 | 84,92 | 45,05 | 50,45 | 81,62 | 34,62 |

Retencion respecto al base: 97,04 % en Mean (Task) y 97,30 % en Mean (Type); entre 98,3 % y 98,7 % en Retrieval, STS, PairClassification y Summarization. Supera al base en 6 de las 41 tareas (ClimateFEVERHardNegatives +4,52, ArguAna +4,22, Touche2020Retrieval.v3 +3,38, MindSmallReranking +0,17, TweetSentimentExtraction +0,14, AmazonCounterfactual +0,06).

Evaluacion multimodal (MIEB, suite de 5 tareas, media 67,88):

| Tarea MIEB | Resultado | Retencion vs base |
|---|---:|---:|
| CIFAR100ZeroShot | 72,03 | 95,4 % |
| STS13VisualSTS | 75,23 | 97,3 % |
| VidoreTabfquadRetrieval | 84,32 | 92,2 % |
| FER2013ZeroShot | 59,43 | no disponible |
| OxfordPetsZeroShot | 48,41 | no disponible |

Recuperacion de codigo: SyntheticText2SQL 62,27 (supera al base, 61,10); CosQA 40,13.

## Requisitos de hardware

- VRAM estimada para inferencia: con 706,62M de parametros totales en bfloat16, el peso completo ocupa aproximadamente 1,4 GB; en el componente de texto (233,25M) ronda los 0,47 GB. La VRAM real depende del tamano de lote y del contexto (8.192 tokens incrementan la memoria de activaciones).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para texto; para multimodal con lotes grandes se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4070 o superiores para texto; el modo multimodal completo requiere algo mas de margen.
- Opciones de despliegue: SentenceTransformer y AutoModel (transformers >= 5.18.0), con posibilidad de servir mediante endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros activos texto | Contexto | Mean (Task) MTEB(eng, v2) | Modalidades | Licencia |
|---|---:|---|---:|---|---|
| Axiomorph-EmbeddingGemma2-99M-v1 | 99,0M | 8.192 | 65,53 | Texto, imagen, audio, video | Apache-2.0 |
| google/embeddinggemma-2 (base) | 136,8M | 8.192 | 67,53 | Texto, imagen, audio, video | Apache-2.0 |
| codefuse-ai/F2LLM-v2-160M | 62,0M | no disponible | 65,93 | Solo texto | no disponible |
| avsolatorio/GIST-Embedding-v0 | 86,0M | no disponible | 65,50 | Solo texto | no disponible |

El modelo de Axiomorph es el unico de la comparativa que combina menos de 100M de parametros activos en texto con soporte multimodal completo, a costa de unos 2 puntos de Mean (Task) respecto al base de 136,8M.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto ni soporta tool calling.
- La reduccion de parametros activos implica una perdida de en torno al 3 % en Mean (Task) respecto al base; en tareas concretas como Classification baja de 88,82 a 85,09.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero los embeddings pueden producir recuperaciones erroneas en dominios muy especializados; conviene validar con datos propios.
- No se detallan los idiomas soportados en la ficha; aunque el base es multilingue, el rendimiento fuera del ingles no esta verificado en la informacion disponible.
- La evaluacion se realizo zero-shot y sin solapamiento con benchmarks, pero no se documentan sesgos conocidos ni analisis de robustez.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base google/embeddinggemma-2.
- Requiere versiones recientes de transformers (>= 5.18.0) y sentence-transformers (>= 6.0.0), lo que puede limitar entornos con dependencias antiguas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-EmbeddingGemma2-99M-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Organizacion: https://huggingface.co/axiomorph-research
- Contacto de evaluacion: evals@axiomorph-research.org
- Modelo comparable F2LLM-v2-160M: https://huggingface.co/codefuse-ai/F2LLM-v2-160M
- Modelo comparable GIST-Embedding-v0: https://huggingface.co/avsolatorio/GIST-Embedding-v0
