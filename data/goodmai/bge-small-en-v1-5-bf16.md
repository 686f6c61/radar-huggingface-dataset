# goodmai/bge-small-en-v1.5-bf16

## Resumen

bge-small-en-v1.5-bf16 es una conversión a precisión bf16 del modelo de embeddings de frases bge-small-en-v1.5, publicada por el usuario goodmai en Hugging Face. Se trata de un encoder BERT pequeño (33,36 millones de parámetros) especializado en generar representaciones vectoriales densas para tareas de similitud semántica, recuperación de información y clasificación de texto. El modelo original procede de la familia BGE (BAAI General Embedding) desarrollada por el Beijing Academy of Artificial Intelligence; esta ficha describe la variante bf16 alojada en el repositorio goodmai/bge-small-en-v1.5-bf16.

El modelo resuelve el problema de transformar texto en vectores de 384 dimensiones útiles para búsqueda semántica, clustering, reranking y clasificación por similitud. Su tamaño reducido (repo de 0,1 GB) lo hace adecuado para despliegues con recursos limitados, incluyendo inferencia en CPU y en GPUs de consumo. La variante bf16 busca reducir el uso de memoria y acelerar la inferencia en hardware que soporta bfloat16 (GPU modernas, Apple Silicon vía MLX) manteniendo una precisión numérica cercana a la del modelo original en fp32.

Es relevante ahora porque los embeddings compactos de alta calidad son la base de pipelines RAG y de búsqueda semántica en producción, donde el coste por consulta y la latencia importan tanto como la calidad. La etiqueta mlx sugiere compatibilidad con el ecosistema de Apple MLX, y la integración con text-embeddings-inference y endpoints_compatible facilita su despliegue como servicio de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, tipo sentence-transformers) |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (variante publicada); el modelo base admite cuantizaciones estandar de sentence-transformers, pero no se detallan en la informacion disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible en la informacion proporcionada (el modelo base bge-small-en-v1.5 usa 384 dimensiones, dato no confirmado en esta ficha) |
| Libreria | sentence-transformers, transformers |
| Pipeline | feature-extraction |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT con 33,36 millones de parámetros, empaquetado para la librería sentence-transformers y orientado a la extracción de características (feature-extraction). Esta variante concreta es una conversión a bfloat16 del checkpoint bge-small-en-v1.5 original; no se documenta en la información disponible un reentrenamiento ni un ajuste adicional por parte del autor de esta conversión. La arquitectura subyacente produce embeddings de frase mediante pooling sobre las representaciones del encoder, siguiendo el paradigma estándar de sentence-transformers.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá de la propia conversión a bf16, que reduce el peso en memoria a la mitad respecto a fp32 y aprovecha las unidades de cómputo bfloat16 de GPUs modernas y del ecosistema MLX de Apple. La model card incluye un model-index con resultados MTEB, lo que indica que el modelo ha sido evaluado con el benchmark estándar de embeddings.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda vectorial.
- Extracción de características (feature-extraction) a partir de texto en inglés.
- Clasificación de texto por similitud (por ejemplo, análisis de sentimiento implícito vía embeddings y clasificador posterior).
- Clustering de documentos y frases mediante agrupamiento de vectores.
- Reranking de resultados de búsqueda (evaluado en MTEB AskUbuntuDupQuestions).
- Recuperación de información (retrieval) para pipelines RAG y motores de búsqueda semántica.
- Soporte de la librería sentence-transformers y de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles para despliegue como servicio.
- Etiqueta mlx, lo que sugiere soporte para inferencia en Apple Silicon mediante MLX.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento; es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de documentación en inglés y recuperar los más relevantes para una consulta mediante similitud coseno, aprovechando el bajo coste de un encoder de 33 millones de parámetros para indexar grandes volúmenes.
- Pipeline RAG (generación aumentada por recuperación): usar el modelo como recuperador denso que alimenta a un LLM generador, con embeddings de 384 dimensiones (según el modelo base) que caben en índices vectoriales ligeros como FAISS o Qdrant.
- Deduplicación y clustering de tickets de soporte: agrupar consultas de clientes por similitud semántica para detectar temas recurrentes y reducir el volumen de tickets manuales.
- Clasificación de reseñas y opiniones: combinar los embeddings con un clasificador ligero para tareas de análisis de polaridad, como reflejan los resultados en AmazonPolarityClassification y AmazonReviewsClassification.
- Reranking en motores de búsqueda: reordenar los resultados de una búsqueda léxica inicial usando la similitud semántica del modelo, mejorando la precisión en dominios como preguntas técnicas (AskUbuntuDupQuestions).
- Detección de similitud entre textos científicos o biomédicos: comparar resúmenes o pares de frases en dominios especializados, con resultados documentados en BIOSSES y ArxivClustering.
- Despliegue en edge o en CPU: al ser un modelo de 0,1 GB en bf16, puede ejecutarse en entornos con poca memoria, incluyendo portátiles Apple Silicon mediante MLX o servidores sin GPU dedicada.
- Moderación de contenido basada en similitud: comparar mensajes entrantes con una base de ejemplos etiquetados para detectar contenido similar a casos conocidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Classification | MTEB AmazonCounterfactualClassification (en) | accuracy | 73,79 |
| Classification | MTEB AmazonCounterfactualClassification (en) | ap | 37,22 |
| Classification | MTEB AmazonCounterfactualClassification (en) | f1 | 68,09 |
| Classification | MTEB AmazonPolarityClassification | accuracy | 92,75 |
| Classification | MTEB AmazonPolarityClassification | ap | 89,47 |
| Classification | MTEB AmazonPolarityClassification | f1 | 92,74 |
| Classification | MTEB AmazonReviewsClassification (en) | accuracy | 46,99 |
| Classification | MTEB AmazonReviewsClassification (en) | f1 | 46,56 |
| Retrieval | MTEB ArguAna | map_at_10 | 51,39 |
| Retrieval | MTEB ArguAna | ndcg_at_10 | 59,55 |
| Retrieval | MTEB ArguAna | recall_at_10 | 85,42 |
| Retrieval | MTEB ArguAna | recall_at_100 | 98,43 |
| Clustering | MTEB ArxivClusteringP2P | v_measure | 47,40 |
| Clustering | MTEB ArxivClusteringS2S | v_measure | 40,02 |
| Reranking | MTEB AskUbuntuDupQuestions | map | 62,59 |
| Reranking | MTEB AskUbuntuDupQuestions | mrr | 74,42 |
| STS | MTEB BIOSSES | cos_sim_spearman | 83,75 |
| Classification | MTEB Banking77Classification | accuracy | 85,74 |
| Clustering | MTEB BiorxivClusteringP2P | v_measure | 38,47 |
| Clustering | MTEB BiorxivClusteringS2S | v_measure | 34,72 |
| Retrieval | MTEB CQADupstackAndroidRetrieval | map_at_10 | 41,11 |
| Retrieval | MTEB CQADupstackAndroidRetrieval | mrr_at_10 | 46,76 |

La información proporcionada incluye resultados parciales de MTEB; no se dispone de la media agregada de MTEB ni de comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (33,36 millones de parámetros a 2 bytes por parámetro ≈ 67 MB de pesos), más memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (Ampere en adelante: A100, H100, RTX 3090/4090, L4, etc.). En GPUs sin bf16 nativo puede requerir conversión a fp16 o fp32.
- Cabe holgadamente en GPUs de consumo, incluidas RTX 3060, RTX 4060 y superiores; también en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, transformers, text-embeddings-inference (etiqueta endpoints_compatible), y MLX en Apple Silicon (etiqueta mlx).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no se aportan cifras concretas.
- Almacenamiento: repo de 0,1 GB, trivial de desplegar en contenedores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| goodmai/bge-small-en-v1.5-bf16 | 33,36 M | no disponible | MIT | Hugging Face | Variante bf16 del BGE small; solo inglés |
| BAAI/bge-small-en-v1.5 (original) | 33,36 M | no disponible | MIT | Hugging Face | Modelo base en fp32; referencia de calidad |
| all-MiniLM-L6-v2 | ~22,7 M | no disponible | Apache 2.0 | Hugging Face | Alternativa muy extendida para embeddings ligeros en inglés |
| e5-small-v2 | ~33 M | no disponible | MIT | Hugging Face | Familia E5 de embeddings pequeños con buen rendimiento en MTEB |

No se dispone en la información proporcionada de resultados comparativos directos entre estos modelos; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`language: en`); no es adecuado para textos en castellano u otros idiomas sin un modelo multilingüe.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona de forma autónoma y no soporta tool calling ni agentes.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index; deben tomarse como declaraciones del autor.
- Al ser una conversión a bf16, puede haber diferencias numéricas mínimas respecto al modelo original en fp32; no se documenta una evaluación de la degradación introducida por la conversión.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud semántica puede producir falsos positivos en recuperación y clustering, especialmente en dominios muy especializados.
- No se documenta la longitud máxima de contexto en la información disponible; para textos largos conviene trocear en fragmentos.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base original (BAAI/bge-small-en-v1.5) antes de desplegar en producción.
- El repositorio tiene pocas descargas (209) y cero likes, lo que sugiere poca validación comunitaria de esta conversión concreta; para producción es más prudente partir del checkpoint oficial de BAAI.
- No se aportan datos sobre sesgos del modelo; al entrenarse presumiblemente con datos web en inglés, puede heredar sesgos de ese corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/bge-small-en-v1.5-bf16
- Modelo base original (referencia): https://huggingface.co/BAAI/bge-small-en-v1.5
- Paper de BGE (referencia de la familia): https://arxiv.org/abs/2309.07597
- Benchmark MTEB: https://huggingface.co/spaces/mteb/leaderboard
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- MLX (Apple): https://github.com/ml-explore/mlx
