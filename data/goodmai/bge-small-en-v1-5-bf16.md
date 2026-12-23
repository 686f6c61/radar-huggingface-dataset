# goodmai/bge-small-en-v1.5-bf16

## Resumen

`goodmai/bge-small-en-v1.5-bf16` es una conversión a bf16 del modelo de embeddings BGE-small-en-v1.5, publicado por el usuario goodmai en Hugging Face. Se trata de un modelo de tipo sentence-transformer basado en arquitectura BERT que convierte texto en vectores densos de 384 dimensiones, orientado a tareas de similitud semántica, recuperación de información y clasificación de texto. El modelo original fue desarrollado por BAAI (Beijing Academy of Artificial Intelligence) y esta variante mantiene la misma arquitectura y pesos en precisión bfloat16.

El modelo resuelve el problema de representar texto en el espacio vectorial de forma que textos semánticamente similares queden próximos, lo que permite construir sistemas de búsqueda semántica, RAG (retrieval-augmented generation) y clustering de documentos sin necesidad de un modelo generativo. Su relevancia actual radica en que es una de las opciones más ligeras y rápidas dentro de la familia BGE, con 33,36 millones de parámetros y un repositorio de apenas 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados, incluidos dispositivos Apple Silicon (los tags incluyen `mlx`, `basalt` y `apple-silicon`).

El modelo está especializado exclusivamente en inglés (`language: en`) y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. La variante bf16 reduce el peso en disco y memoria frente a la versión fp32 original, manteniendo la calidad de los embeddings en la mayoría de escenarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (variante publicada); el modelo base admite fp32, fp16 y cuantizaciones GGUF/ONNX no documentadas aqui |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT, un transformer encoder con atención bidireccional, tal como indican los tags `bert` y `transformers`. Se utiliza como sentence-transformer para generar embeddings de frases y pasajes mediante pooling sobre las representaciones del encoder. El número de parámetros (33,36 millones) es consistente con la configuración small de BERT (12 capas, dimensión oculta 384, 12 cabezas de atención), aunque la model card no detalla explícitamente estos hiperparámetros.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o fine-tuning contrastivo específico. El modelo original BGE-small-en-v1.5 de BAAI se entrenó con objetivos de similitud contrastiva y datos de recuperación, pero estos detalles no aparecen en la model card de esta variante. La innovación técnica destacable de esta publicación concreta es la conversión a bfloat16, que reduce el uso de memoria y el tamaño del repositorio (0,1 GB) manteniendo la precisión numérica adecuada para inferencia en hardware moderno.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Clasificación de texto mediante representaciones vectoriales (los benchmarks incluyen tareas de classification).
- Clustering de documentos y frases (tareas de clustering en MTEB).
- Reranking de resultados de búsqueda (tarea de reranking en MTEB).
- Evaluación de similitud semántica entre pares de frases (tareas STS en MTEB).
- Soporte de pipeline `feature-extraction` y `sentence-similarity` en la librería `sentence-transformers`.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles (según los tags).
- Capacidades multilingües: no, únicamente inglés.
- Tool calling / function calling: no aplica (no es un modelo generativo).
- Agentes y razonamiento multi-paso: no aplica.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Búsqueda semántica en bases de conocimiento: el modelo genera embeddings de consultas y documentos para recuperar los pasajes más relevantes por similitud coseno. Es adecuado por su bajo coste computacional y su buen rendimiento en tareas de retrieval (por ejemplo, recall@10 de 85,42 en ArguAna).
- Sistemas RAG (retrieval-augmented generation): se usa como componente de recuperación para alimentar a un LLM generativo con contexto relevante. Su tamaño reducido permite indexar grandes corpus en memoria y baja latencia en consulta.
- Clasificación de tickets o correos: los embeddings se pasan a un clasificador ligero (regresión logística, SVM) para categorizar texto. El modelo obtiene 85,74 de accuracy en Banking77Classification, lo que lo hace viable para dominios con categorías bien definidas.
- Deduplicación y agrupamiento de documentos: mediante clustering de embeddings (por ejemplo, k-means) se agrupan noticias, reseñas o artículos similares. Los resultados de clustering en Arxiv y Biorxiv (v-measure entre 34,7 y 47,4) indican un rendimiento moderado pero útil para exploración.
- Reranking en pipelines de búsqueda: tras una recuperación inicial con BM25, el modelo reordena los candidatos por similitud semántica. El resultado de 62,59 de MAP en AskUbuntuDupQuestions sugiere que es útil como reranker ligero.
- Análisis de similitud en textos biomédicos: el resultado de 85,19 de Pearson coseno en BIOSSES muestra que el modelo captura relaciones semánticas en dominios científicos, aunque su entrenamiento generalista puede requerir fine-tuning para dominios muy específicos.
- Detección de duplicados en catálogos o bases de datos: comparando embeddings de descripciones de productos se identifican entradas redundantes sin necesidad de reglas manuales.

## Benchmarks y rendimiento

Los siguientes resultados provienen del `model-index` declarado por el autor en la model card (no verificados, `verified: false`). Se listan solo los datos completos disponibles en la información proporcionada.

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
| Retrieval | MTEB ArguAna | map_at_1 | 35,85 |
| Retrieval | MTEB ArguAna | map_at_10 | 51,39 |
| Retrieval | MTEB ArguAna | ndcg_at_10 | 59,55 |
| Retrieval | MTEB ArguAna | recall_at_10 | 85,42 |
| Retrieval | MTEB ArguAna | recall_at_100 | 98,43 |
| Clustering | MTEB ArxivClusteringP2P | v_measure | 47,40 |
| Clustering | MTEB ArxivClusteringS2S | v_measure | 40,02 |
| Reranking | MTEB AskUbuntuDupQuestions | map | 62,59 |
| Reranking | MTEB AskUbuntuDupQuestions | mrr | 74,42 |
| STS | MTEB BIOSSES | cos_sim_pearson | 85,19 |
| STS | MTEB BIOSSES | cos_sim_spearman | 83,75 |
| Classification | MTEB Banking77Classification | accuracy | 85,74 |
| Classification | MTEB Banking77Classification | f1 | 85,71 |
| Clustering | MTEB BiorxivClusteringP2P | v_measure | 38,47 |
| Clustering | MTEB BiorxivClusteringS2S | v_measure | 34,72 |
| Retrieval | MTEB CQADupstackAndroidRetrieval | map_at_10 | 41,11 |
| Retrieval | MTEB CQADupstackAndroidRetrieval | mrr_at_10 | 46,76 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en bf16 (33,36 M de parámetros × 2 bytes), más el overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte bf16 (Ampere o superior, como A100, H100, RTX 3090, RTX 4090). En GPUs sin bf16 nativo (Turing o anteriores) puede requerir conversión a fp16 o fp32.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 1 GB de VRAM, incluidas GTX 1650, RTX 3060, RTX 4090, etc. También funciona en CPU sin problema.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `text-embeddings-inference`, `mlx` (Apple Silicon), `basalt`, y potencialmente `llama.cpp` u ONNX Runtime si se convierte el formato. Los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada. Dado el tamaño (33 M de parámetros), se espera una latencia de milisegundos por frase en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/bge-small-en-v1.5-bf16 | 33,36 M | no disponible | MIT | en | Hugging Face (este repo) |
| BAAI/bge-small-en-v1.5 (original) | 33,36 M | 512 tokens (según documentación de BAAI, no en esta ficha) | MIT | en | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | MIT | en | Hugging Face |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Apache 2.0 | en | Hugging Face |

La comparativa se limita a modelos de la misma categoría (embeddings de texto en inglés de tamaño small). No se dispone en la información proporcionada de resultados comparativos directos entre estos modelos; los datos de rendimiento de las alternativas no están incluidos en la búsqueda. La ventaja principal de esta variante es el formato bf16, que reduce el tamaño del repositorio a 0,1 GB y facilita el despliegue en Apple Silicon mediante `mlx` y `basalt`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al ser un modelo entrenado principalmente con datos en inglés, puede reflejar sesgos culturales y lingüísticos de esos datos.
- Riesgo de alucinación: no aplica directamente, ya que el modelo no genera texto; sin embargo, los embeddings pueden producir similitudes engañosas en dominios muy especializados o con vocabulario fuera de distribución.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés (`language: en`). No se recomienda su uso en castellano u otros idiomas sin fine-tuning. La longitud máxima de contexto no está documentada en esta ficha; el modelo base BGE-small-en-v1.5 suele limitarse a 512 tokens, pero este dato no se confirma en la información disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No hay restricciones conocidas para producción.
- Caveats para producción: los resultados de benchmarks declarados por el autor no están verificados (`verified: false`), por lo que deben tomarse como orientativos. La variante bf16 puede presentar diferencias numéricas mínimas frente a fp32 en algunos casos. El modelo no es generativo, por lo que no debe usarse para tareas de generación de texto, razonamiento o diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/bge-small-en-v1.5-bf16
- Modelo original BAAI/bge-small-en-v1.5: no incluido en la información proporcionada, pero referenciado como base.
- Paper de BGE: no disponible en la información proporcionada.
- Repositorio de sentence-transformers: no disponible en la información proporcionada.
- Demo o blog: no disponible en la información proporcionada.
