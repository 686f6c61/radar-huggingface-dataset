# drakenkaiser/docmmir-document-ranking-bge-small

## Resumen

`docmmir-document-ranking-bge-small` es un modelo de embeddings de frases publicado por el usuario drakenkaiser en Hugging Face, construido sobre la arquitectura BERT y derivado de `bge-small-en-v1.5` de BAAI. Su proposito es la extraccion de caracteristicas y el calculo de similitud semantica entre frases y documentos, tarea habitual en sistemas de recuperacion de informacion (RAG), ranking de documentos y busqueda semantica. El modelo se distribuye mediante la libreria `sentence-transformers` y es compatible con Text Embeddings Inference (TEI) y con los endpoints de Hugging Face.

Con 33,36 millones de parametros y un tamano de repositorio de aproximadamente 0,1 GB, es un modelo compacto pensado para despliegues con requisitos de latencia y memoria bajos. La model card declara resultados en tareas del benchmark MTEB (clasificacion, recuperacion, clustering, reranking y STS) bajo el identificador `bge-small-en-v1.5`, lo que sugiere que el autor reutiliza o replica la evaluacion del modelo base de BAAI.

Es relevante ahora porque los embeddings pequenos y eficientes son la pieza central de pipelines de busqueda semantica y RAG que deben ejecutarse en CPU o en GPU de consumo. La licencia MIT facilita su integracion comercial, y el soporte nativo de `sentence-transformers` y TEI simplifica el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, segun tags `bert` y `sentence-transformers`) |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no declarada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura BERT, un transformer encoder bidireccional, y se empaqueta como modelo de embeddings de frases mediante `sentence-transformers`. El tag `feature-extraction` y la tarea `sentence-similarity` indican que produce representaciones vectoriales densas para frases o documentos, no texto generativo. El identificador del model-index (`bge-small-en-v1.5`) apunta a que el autor parte del modelo base de BAAI, aunque la model card no detalla el proceso de entrenamiento propio ni si hubo ajuste fino adicional.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card incluye referencias a cuatro papers de arXiv (2401.03462, 2312.15503, 2311.13534, 2310.07554, 2309.07597) que probablemente documentan la metodologia de embeddings de BAAI, pero su contenido no se detalla en la informacion disponible.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Recuperacion de informacion (retrieval) para sistemas de busqueda semantica y RAG.
- Clasificacion de texto mediante representaciones vectoriales (evaluado en MTEB en tareas de clasificacion como AmazonPolarity y Banking77).
- Clustering de documentos y frases (evaluado en ArxivClustering y BiorxivClustering).
- Reranking de candidatos en pipelines de recuperacion (evaluado en AskUbuntuDupQuestions).
- Evaluacion de similitud textual semantica (STS, evaluado en BIOSSES).
- Soporte multilingue: no, solo ingles declarado.
- Tool calling / function calling: no aplica (no es un modelo generativo).
- Capacidades de agente o razonamiento multi-paso: no aplica.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: el modelo genera embeddings de fragmentos de documentacion y de la consulta del usuario, permitiendo recuperar los pasajes mas relevantes por similitud coseno. Su tamano reducido permite indexar corpus grandes con coste de almacenamiento bajo (vectores de dimension reducida frente a modelos mas grandes).
- Pipeline RAG para asistentes de codigo o soporte: se usa como retriever en la fase de recuperacion, alimentando al modelo generativo con los documentos mas relevantes. La compatibilidad con TEI y endpoints de Hugging Face facilita el despliegue como servicio de embeddings.
- Deduplicacion y clustering de articulos o tickets: agrupando documentos por similitud semantica para detectar duplicados o categorizar incidencias, aprovechando los resultados declarados en tareas de clustering de MTEB.
- Reranking en motores de busqueda internos: dado un conjunto de candidatos recuperados por un motor lexico (por ejemplo, BM25), el modelo reordena los resultados por relevancia semantica, mejorando la precision en la primera posicion.
- Moderacion y clasificacion de resenas: usando los embeddings como caracteristicas de entrada a un clasificador ligero para detectar sentimiento o polaridad, con resultados declarados de 92,75 % de accuracy en AmazonPolarity.
- Sistemas de recomendacion basados en contenido: calculando similitud entre la descripcion de un item y el perfil del usuario para generar recomendaciones, con inferencia en CPU viable gracias a los 33 millones de parametros.
- Deteccion de similitud en soporte al cliente: comparando la consulta entrante con una base de respuestas frecuentes para sugerir la respuesta mas adecuada antes de escalar a un agente humano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), bajo el identificador `bge-small-en-v1.5`:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion | MTEB AmazonCounterfactualClassification (en) | accuracy | 73,79 |
| Clasificacion | MTEB AmazonCounterfactualClassification (en) | f1 | 68,09 |
| Clasificacion | MTEB AmazonPolarityClassification | accuracy | 92,75 |
| Clasificacion | MTEB AmazonPolarityClassification | f1 | 92,74 |
| Clasificacion | MTEB AmazonReviewsClassification (en) | accuracy | 46,99 |
| Clasificacion | MTEB Banking77Classification | accuracy | 85,74 |
| Recuperacion | MTEB ArguAna | ndcg_at_10 | 59,55 |
| Recuperacion | MTEB ArguAna | recall_at_10 | 85,42 |
| Recuperacion | MTEB ArguAna | map_at_10 | 51,39 |
| Recuperacion | MTEB CQADupstackAndroidRetrieval | map_at_10 | 41,11 |
| Recuperacion | MTEB CQADupstackAndroidRetrieval | ndcg_at_10 | 36,34 (ndcg_at_1) |
| Clustering | MTEB ArxivClusteringP2P | v_measure | 47,40 |
| Clustering | MTEB ArxivClusteringS2S | v_measure | 40,02 |
| Clustering | MTEB BiorxivClusteringP2P | v_measure | 38,47 |
| Clustering | MTEB BiorxivClusteringS2S | v_measure | 34,72 |
| Reranking | MTEB AskUbuntuDupQuestions | map | 62,59 |
| Reranking | MTEB AskUbuntuDupQuestions | mrr | 74,42 |
| STS | MTEB BIOSSES | cos_sim_spearman | 83,75 |

No se han publicado en la informacion disponible resultados adicionales ni comparaciones con otros modelos dentro del model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (33 millones de parametros en fp32 ocupan aproximadamente 133 MB; en fp16, unos 67 MB). El cuello de botella real es el tamano del lote y la longitud de secuencia, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Para lotes grandes, una GPU con mayor ancho de banda (A100/H100) mejora el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints de Hugging Face, y exportacion a ONNX para inferencia en CPU. Compatible con `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| docmmir-document-ranking-bge-small (este) | 33,36 M | no disponible | MIT | en | Derivado de bge-small-en-v1.5, compatible TEI |
| BAAI bge-small-en-v1.5 | 33 M (aprox.) | 512 tokens (segun documentacion publica de BAAI) | MIT | en | Modelo base de referencia; mismo tamano y familia |
| BAAI bge-base-en-v1.5 | 109 M (aprox.) | 512 tokens (segun documentacion publica de BAAI) | MIT | en | Version mayor de la misma familia, mayor calidad a mayor coste |
| sentence-transformers all-MiniLM-L6-v2 | 22,7 M | 256 tokens (segun documentacion publica) | Apache 2.0 | en | Alternativa ligera muy extendida para embeddings |

Los datos de contexto y parametros de los modelos comparables provienen de documentacion publica de sus respectivos autores y no de la informacion proporcionada en esta ficha; se incluyen como referencia orientativa. No se dispone de resultados de benchmarks de este modelo frente a las alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles segun los tags del modelo; no se declara soporte multilingue.
- No es un modelo generativo: no produce texto, por lo que no sirve para chat, razonamiento ni generacion de codigo.
- Los resultados de benchmarks declarados tienen `verified: false`; no han sido validados de forma independiente y deben tomarse con cautela.
- La model card no documenta el proceso de entrenamiento propio ni el dataset utilizado, lo que dificulta evaluar sesgos y calidad fuera de los benchmarks declarados.
- Riesgo de sesgo inherrente a los datos de entrenamiento del modelo base de BAAI, no documentado en la informacion disponible.
- La longitud de contexto no esta declarada; si se hereda del modelo base, podria estar limitada a 512 tokens, lo que restringe documentos largos.
- Aunque la licencia es MIT y permite uso comercial, conviene verificar las condiciones del modelo base de BAAI del que deriva.
- El numero de descargas (21) y likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad; para produccion se recomienda evaluar contra el modelo base original de BAAI.

## Enlaces

- Hugging Face: https://huggingface.co/drakenkaiser/docmmir-document-ranking-bge-small
- Paper arXiv 2401.03462: https://arxiv.org/abs/2401.03462
- Paper arXiv 2312.15503: https://arxiv.org/abs/2312.15503
- Paper arXiv 2311.13534: https://arxiv.org/abs/2311.13534
- Paper arXiv 2310.07554: https://arxiv.org/abs/2310.07554
- Paper arXiv 2309.07597: https://arxiv.org/abs/2309.07597
