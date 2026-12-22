# FangedSpectre/bge-small-en-v1.5

## Resumen

`bge-small-en-v1.5` es un modelo de embeddings de frases (sentence embedding) basado en una arquitectura BERT pequeña, publicado en el Hub de Hugging Face bajo el espacio de nombres del usuario `FangedSpectre`. Se trata de una réplica o redistribución del conocido modelo BGE-small-en-v1.5 de BAAI, orientada a tareas de extracción de características, similitud semántica y recuperación de información en inglés. El modelo cuenta con 33.360.512 parámetros y se distribuye en formatos PyTorch, ONNX y safetensors, con un tamaño de repositorio de 0,4 GB.

El problema que resuelve es la generación de representaciones vectoriales densas de alta calidad para frases y párrafos, lo que lo hace adecuado para motores de búsqueda semántica, sistemas RAG (retrieval-augmented generation), clustering de documentos y clasificación de textos. Su relevancia actual radica en que los modelos de embeddings compactos como este permiten desplegar búsqueda semántica y pipelines de recuperación en infraestructura modesta, manteniendo un rendimiento competitivo en los benchmarks de MTEB.

La ficha se basa en los metadatos del Hub y en los resultados de benchmarks declarados en la model card (model-index), que incluyen tareas de clasificación, recuperación, clustering, reranking y STS sobre conjuntos de datos de MTEB. El modelo está etiquetado como compatible con `text-embeddings-inference` y con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 33.360.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se distribuye en pytorch, onnx y safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, pytorch, onnx |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT (transformer encoder) de tamano pequeno, con 33.360.512 parametros totales. Esta disenado para producir embeddings de frases mediante pooling sobre las representaciones del encoder, tal como indica su integracion en la libreria `sentence-transformers` y su pipeline `feature-extraction`. Los tags del Hub incluyen `bert`, `sentence-transformers`, `mteb` y `text-embeddings-inference`, lo que confirma su orientacion a tareas de representacion vectorial y recuperacion.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, attention linear, etc.). La model card referencia varios articulos de arXiv (2401.03462, 2312.15503, 2311.13534, 2310.07554, 2309.07597), que probablemente corresponden a la metodologia de entrenamiento de la familia BGE, pero no se detalla su contenido en los datos disponibles.

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica.
- Extraccion de caracteristicas (`feature-extraction`) mediante el pipeline de transformers.
- Clasificacion de textos (se reportan resultados en tareas de clasificacion de MTEB).
- Recuperacion de informacion (retrieval) en conjuntos como ArguAna y CQADupstack.
- Clustering de documentos (ArxivClusteringP2P/S2S, BiorxivClusteringP2P/S2S).
- Reranking de candidatos (AskUbuntuDupQuestions).
- Evaluacion de similitud textual semantica (STS, por ejemplo BIOSSES).
- Soporte de inferencia optimizada mediante `text-embeddings-inference`.
- Compatibilidad con endpoints de Hugging Face.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo para ingles (`en`).
- No se reportan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Busqueda semantica en documentacion tecnica: el modelo genera embeddings de consultas y fragmentos de documentacion en ingles, permitiendo recuperar los pasajes mas relevantes por similitud coseno en un indice vectorial. Su tamano compacto (33M parametros) facilita la indexacion de corpus grandes en CPU o GPU modestas.
- Sistemas RAG (retrieval-augmented generation): se usa como retriever para seleccionar los fragmentos de contexto mas relevantes antes de pasarlos a un modelo generador. Los resultados de retrieval en ArguAna (recall@10 de 85,42) y CQADupstackAndroid (map@10 de 41,114) indican un rendimiento util para este proposito.
- Clasificacion de resenas y tickets: los embeddings pueden alimentar un clasificador lineal o un modelo ligero para categorizar resenas de Amazon (accuracy de 92,75 en AmazonPolarity) o intenciones bancarias (accuracy de 85,74 en Banking77).
- Deduplicacion y agrupamiento de documentos: las tareas de clustering en Arxiv y Biorxiv (v-measure de 47,40 y 40,02 en P2P; 40,02 y 34,72 en S2S) muestran su utilidad para agrupar articulos o documentos similares sin supervision.
- Reranking de resultados de busqueda: el modelo puede puntuar pares consulta-documento para reordenar candidatos devueltos por un buscador lexico, como indican los resultados en AskUbuntuDupQuestions (MRR de 74,42).
- Deteccion de similitud entre textos biomedicos: en BIOSSES alcanza una correlacion de Pearson de 85,19 con similitud coseno, lo que lo hace util para emparejar descripciones clinicas o resumenes cientificos.
- Filtrado de contenido y moderacion basica: la clasificacion de polaridad y la similitud semantica permiten construir filtros de contenido en ingles con infraestructura ligera.

## Benchmarks y rendimiento

Los siguientes resultados provienen del model-index declarado en la model card del autor (no verificados, `verified: false`). Se presentan tal cual, sin inventar datos adicionales.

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
| Retrieval | MTEB ArguAna | mrr_at_10 | 51,66 |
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
| Retrieval | MTEB CQADupstackAndroidRetrieval | ndcg_at_10 | no disponible en el extracto |

Nota: el extracto de la model card se interrumpe en la entrada de CQADupstackAndroidRetrieval, por lo que no se dispone de la lista completa de resultados de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,36 millones de parametros, el modelo en precision completa (fp32) ocupa aproximadamente 133 MB de pesos; en fp16/bf16, unos 67 MB. Sumando activaciones y buffers, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de forma eficiente. En GPU, cualquier tarjeta consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente. Para despliegues de alto throughput se pueden usar A100, H100 o L4, aunque el modelo no las necesita.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el Hub), ONNX Runtime (por la disponibilidad de pesos ONNX), y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano reducido, se espera baja latencia en CPU y muy alta en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de embeddings (como `all-MiniLM-L6-v2`, `e5-small` o `bge-base-en-v1.5`). La comparativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FangedSpectre/bge-small-en-v1.5 | 33.360.512 | no disponible | MIT | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no esta entrenado ni evaluado para otros idiomas.
- Los resultados de benchmarks declarados en la model card tienen `verified: false`, por lo que no han sido verificados de forma independiente.
- El modelo esta publicado bajo el espacio de nombres `FangedSpectre`, no bajo el espacio oficial de BAAI; conviene verificar la procedencia y posibles diferencias respecto al `bge-small-en-v1.5` original antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion (es un modelo de embeddings, no generativo) ni limitaciones de contexto especificas.
- La licencia MIT permite uso comercial, pero al ser una redistribucion conviene revisar los terminos del modelo original de BAAI.
- El numero de descargas (19) y likes (0) es muy bajo, lo que sugiere poca adopcion y escasa validacion comunitaria.
- No se dispone de informacion sobre la longitud maxima de secuencia soportada; en modelos BERT pequenos suele ser de 512 tokens, pero este dato no esta confirmado en la informacion proporcionada.
- Para produccion, se recomienda validar el rendimiento en el dominio concreto antes de sustituir al modelo original de BAAI.

## Enlaces

- Hugging Face: https://huggingface.co/FangedSpectre/bge-small-en-v1.5
- Articulos referenciados en los tags: arXiv:2401.03462, arXiv:2312.15503, arXiv:2311.13534, arXiv:2310.07554, arXiv:2309.07597
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
