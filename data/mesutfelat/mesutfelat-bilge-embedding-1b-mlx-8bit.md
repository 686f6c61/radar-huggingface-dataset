# mesutfelat/mesutfelat-Bilge-embedding-1B-MLX-8bit

## Resumen

mesutfelat-Bilge-embedding-1B-MLX-8bit es una conversión comunitaria a formato MLX del modelo de embeddings de texto BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. El modelo base es un encoder bidireccional de tipo transformer (arquitectura Llama adaptada a embeddings) con 1.268.058.112 parámetros, orientado prioritariamente al turco y con soporte de inglés. Esta conversión cuantiza los pesos a 8 bits (group size 64) para ejecutarse en Apple Silicon sin necesidad de PyTorch.

El modelo resuelve tareas de similitud semántica, recuperación de información (retrieval), clasificación y clustering mediante embeddings densos de 2048 dimensiones con normalización L2. Su relevancia radica en que permite desplegar un modelo de embeddings turco-first de gran tamaño (1B) en hardware de consumo Mac mediante MLX, manteniendo una fidelidad prácticamente idéntica al modelo original en float32.

La conversión es independiente y no está avalada ni certificada por TÜBİTAK ni TÜBİTAK BİLGEM. Se distribuye bajo la licencia bilge-community-1.0, que incorpora Apache 2.0 con términos adicionales de uso aceptable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (sin máscara causal), mean pooling, normalización L2 |
| Parámetros totales | 1.268.058.112 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (entradas más largas se truncan) |
| Tipos de cuantización | 8 bits, group size 64 (capas lineales y token embedding) |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (Apache 2.0 con términos adicionales) |
| Formato de pesos | safetensors en formato MLX (repo de 1,4 GB) |
| Dimensión del embedding | 2048 |
| Librería | mlx |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional derivado de la arquitectura Llama, sin máscara causal, que aplica mean pooling sobre las representaciones de los tokens y normalización L2 para producir embeddings de 2048 dimensiones. La conversión sustituye el fichero de modelado PyTorch por `bilge_embedding_mlx.py`, una implementación MLX del mismo encoder. El tokenizador, los prompts de tarea y los ficheros de licencia se mantienen sin cambios respecto al original.

La cuantización a 8 bits con group size 64 cubre las capas lineales y el token embedding. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Los prompts de tarea admiten los modos `query`, `document`, `sts`, `classification` y `clustering`, además de instrucciones personalizadas mediante `encode(texts, prompt=...)`.

## Capacidades

- Generación de embeddings de texto para similitud semántica (STS) en turco e inglés.
- Recuperación de información (retrieval) con codificación diferenciada de consultas y documentos.
- Clasificación de textos mediante embeddings (protocolo de regresión logística).
- Clustering de documentos (evaluado con k-means sobre 30 semillas).
- Clasificación de pares de frases (pair classification).
- Soporte de prompts de tarea específicos: query, document, sts, classification, clustering.
- Soporte de instrucciones personalizadas para adaptar el embedding a una tarea concreta.
- Manejo de entradas largas de hasta 8192 tokens.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en turco sobre corpus documentales: el modelo codifica consultas con `encode_query` y documentos con `encode_document`, permitiendo recuperación por similitud coseno con contexto de hasta 8192 tokens por fragmento.
- Sistemas RAG (retrieval-augmented generation) para asistentes en turco: los embeddings alimentan un índice vectorial que recupera pasajes relevantes antes de pasarlos a un LLM generativo.
- Clasificación de noticias y contenidos: los embeddings se usan como features de entrada a un clasificador ligero; el modelo reporta 96,80 de accuracy en `trmteb/news-cat`.
- Deduplicación y agrupación de documentos: el clustering sobre embeddings permite agrupar artículos o registros similares, útil en pipelines de limpieza de datos.
- Detección de paráfrasis y similitud de frases: la tarea STS permite comparar pares de textos para control de calidad o moderación de contenido.
- Búsqueda en bases de conocimiento históricas o especializadas: el modelo obtiene 50,11 nDCG@10 en `mteb/TurHistQuadRetrieval`, adecuado para dominios con vocabulario específico.
- Despliegue local en Mac con Apple Silicon: al ejecutarse en MLX sin PyTorch, permite prototipar sistemas de recuperación en un portátil con 8 bits de cuantización.

## Benchmarks y rendimiento

Resultados en siete datasets públicos de la colección TR-MTEB (puntuaciones multiplicadas por 100). La columna bfloat16 corresponde a los pesos sin cuantizar ejecutados con el mismo código MLX.

| Tarea | Dataset | Métrica | Este modelo (8 bits) | bfloat16 |
|---|---|---|---:|---:|
| STS | trmteb/stsb-tr | Spearman | 84,07 | 84,04 |
| Retrieval | trmteb/tquad | nDCG@10 | 86,46 | 86,42 |
| Retrieval | mteb/TurHistQuadRetrieval | nDCG@10 | 50,11 | 50,14 |
| Retrieval | trmteb/scifact-tr | nDCG@10 | 65,62 | 65,68 |
| Classification | trmteb/news-cat | accuracy | 96,80 | 96,80 |
| Clustering | trmteb/75haber | V-measure | 80,60 | 80,85 |
| Pair classification | trmteb/xnli_tr | average precision | 65,41 | 65,39 |

Acuerdo con el modelo original PyTorch (float32, CPU) sobre 157 textos turcos, ingleses, de código y casos límite, incluidos inputs en el límite de 8192 tokens:

| Medida | Valor |
|---|---:|
| Similitud coseno con el embedding original, media | 0,99988 |
| Similitud coseno con el embedding original, peor texto | 0,99974 |
| Mayor cambio en una puntuación query-document | 0,0041 |
| Mismo documento top-1 (20 consultas, 60 documentos) | 100% |
| Solapamiento de los cinco documentos top | 99% |

Los ids de token coinciden con el tokenizador original en todos los textos. Estas cifras miden el acuerdo con el modelo original, no la calidad de recuperación. Las filas de clasificación y clustering usan un protocolo más simple que MTEB (una regresión logística sobre el split completo de entrenamiento; k-means promediado sobre 30 semillas), por lo que no son comparables con un leaderboard. El conjunto de clustering tiene solo 75 documentos, por lo que diferencias de uno o dos puntos son ruido.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3 GB de pesos en 8 bits; el repo completo ocupa 1,4 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada ni CUDA.
- No está pensado para GPU NVIDIA; el formato MLX no es compatible con CUDA de forma nativa.
- Opciones de despliegue: MLX con el loader incluido en el repositorio (`bilge_embedding_mlx.py`), dependencias `mlx`, `mlx-lm`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| mesutfelat-Bilge-embedding-1B-MLX-8bit | 1.268 M | 8192 | tr, en | bilge-community-1.0 | MLX safetensors 8 bits |
| BILGEM-AI/Bilge-embedding-1B (original) | 1.268 M | 8192 | tr, en | bilge-community-1.0 | PyTorch safetensors |
| Versión bfloat16 en MLX (referencia del autor) | 1.268 M | 8192 | tr, en | bilge-community-1.0 | MLX safetensors bf16 |

No se dispone en la información proporcionada de comparativas con otros modelos de embeddings de la misma categoría (por ejemplo, modelos multilingües de 1B o alternativas turco-first). Los datos de rendimiento del modelo original PyTorch en los datasets TR-MTEB no están publicados en la model card.

## Limitaciones y advertencias

- Es una conversión comunitaria independiente: no ha sido aprobada, probada, certificada ni avalada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Solo soporta turco e inglés; el rendimiento en otros idiomas no está documentado.
- Las entradas superiores a 8192 tokens se truncan, lo que puede perder información en documentos largos.
- Los benchmarks de clasificación y clustering usan protocolos simplificados no comparables con MTEB; el conjunto de clustering tiene solo 75 documentos.
- Las métricas de acuerdo con el original miden fidelidad de la conversión, no calidad de recuperación.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento originales; no se documentan en la información disponible.
- La licencia bilge-community-1.0 incorpora Apache 2.0 con términos adicionales de uso aceptable; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- El código de carga (`bilge_embedding_mlx.py`) se importa desde el propio repositorio; conviene revisarlo antes de ejecutarlo.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversión.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-embedding-1B-MLX-8bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Colección TR-MTEB en Hugging Face: https://huggingface.co/trmteb
- Dataset STS turco: https://huggingface.co/datasets/trmteb/stsb-tr
- Dataset de retrieval TQuad: https://huggingface.co/datasets/trmteb/tquad
- Dataset de retrieval histórico: https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
- Dataset SciFact turco: https://huggingface.co/datasets/trmteb/scifact-tr
- Dataset de clasificación de noticias: https://huggingface.co/datasets/trmteb/news-cat
- Dataset de clustering 75haber: https://huggingface.co/datasets/trmteb/75haber
- Dataset XNLI turco: https://huggingface.co/datasets/trmteb/xnli_tr
- Librería MLX: https://github.com/ml-explore/mlx
