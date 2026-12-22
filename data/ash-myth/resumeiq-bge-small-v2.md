# ash-myth/resumeiq-bge-small-v2

## Resumen

`ash-myth/resumeiq-bge-small-v2` es un modelo de embeddings de frases (bi-encoder) derivado de `BAAI/bge-small-en-v1.5`, afinado por el usuario `ash-myth` para la tarea especifica de emparejamiento y ranking de curriculos frente a descripciones de puesto (resume-job description fit). Forma parte del pipeline denominado ResumeIQ v4.0 y resuelve el problema de recuperar y ordenar candidatos relevantes para una oferta concreta, una tarea de information retrieval donde los embeddings genericos rinden de forma pobre.

El modelo parte de una arquitectura BERT con 33,36 millones de parametros y se entrena en dos fases: primero con Multiple Negatives Ranking Loss (MNRL) y negativos duros minados, y despues mediante destilacion de conocimiento con CoSENT y MarginMSE desde un reranker propio (`resumeiq-reranker-v1`). El resultado es un encoder ligero (repo de 0,1 GB) que mejora de forma sustancial las metricas de recuperacion frente al modelo base, con una licencia Apache 2.0 permisiva para uso comercial.

Su relevancia practica radica en que demuestra como un modelo de 33 M de parametros, ejecutable en CPU y en GPUs de consumo, puede especializarse en un dominio concreto (reclutamiento) superando a su base en todas las suites de evaluacion publicadas, lo que lo hace atractivo para sistemas ATS y pipelines de seleccion de candidatos con requisitos de coste y latencia bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (bi-encoder, sentence-transformers) |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base en ingles: `bge-small-en-v1.5`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en `BAAI/bge-small-en-v1.5`, un transformer BERT de 33,36 M de parametros. El entrenamiento sigue un curriculum de dos pasadas: una primera fase con Multiple Negatives Ranking Loss (MNRL) empleando negativos duros minados, y una segunda fase de destilacion de conocimiento desde `resumeiq-reranker-v1` usando las funciones de perdida CoSENT y MarginMSE. Se minaron 5.451 tripletas duras, distribuidas en cuatro categorias: `same_jd_no` (1.401), `same_jd_pot` (1.267), `bm25_hard` (1.403) y `dense_hard` (1.380).

Los datos provienen de dos conjuntos: `cnamuangtoun/resume-job-description-fit` (tres clases: Good, Potential y No Fit) y `netsol/resume-score-details` (puntuaciones continuas). La particion es libre de fugas y deduplicada mediante SHA-256: 5.421 ejemplos de entrenamiento, 813 de validacion, 1.759 de test de tres clases y 153 de validacion Netsol. Se eliminaron 243 duplicados filtrados en el test de Netsol. Ademas, se aplico una calibracion de Platt sobre validacion retenida con `temperature=0.1796` y `bias=-0.8612`.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion.
- Ranking de curriculos frente a descripciones de puesto, con soporte para clasificacion binaria (fit / no fit) y ordinal de tres clases (Good / Potential / No Fit).
- Recuperacion densa (dense retrieval) y reordenacion (reranking) en pipelines de information retrieval.
- Puntuacion continua calibrada mediante los parametros de Platt incluidos en el pipeline.
- Integracion directa con la libreria `sentence-transformers` y con Text Embeddings Inference (TEI).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado inicial de candidatos en un ATS: el modelo codifica cada curriculo y la descripcion del puesto y ordena por similitud, reduciendo el volumen antes de una revision humana. Su tamano de 33 M permite procesar miles de curriculos en CPU.
- Reordenacion (reranking) en pipelines de busqueda de empleo: tras una recuperacion lexica con BM25, el modelo reordena los resultados; en la suite Hard 1v15 BM25 logra NDCG@10 de 0,3591 frente a 0,2078 del base.
- Clasificacion de ajuste candidato-puesto: usando la calibracion de Platt incluida, se obtiene una probabilidad de ajuste util para triage automatico con un ECE calibrado de 0,0612.
- Deduplicacion y agrupacion de curriculos: los embeddings permiten detectar perfiles casi identicos en una base de candidatos mediante similitud coseno.
- Sistemas de recomendacion de ofertas: dado el perfil de un candidato, recuperar las ofertas mas afines del catalogo empleando busqueda vectorial.
- Analisis de brechas de cualificacion: comparar la descripcion del puesto con el curriculo para identificar areas de desajuste, apoyandose en la puntuacion ordinal de tres clases.
- Evaluacion de calidad de descripciones de puesto: medir la afinidad media de una oferta frente a un corpus de curriculos para detectar descripciones demasiado genericas o sesgadas.

## Benchmarks y rendimiento

Resultados de la evaluacion held-out de cuatro suites publicados en la model card, comparando el modelo base (`bge_small_base`) con el afinado (`resumeiq_bge_small_v2`):

| Suite / Metrica | Base | Fine-Tuned |
|---|---:|---:|
| Binary Fit ROC-AUC | 0,5384 | 0,7137 |
| Binary Fit PR-AUC | 0,3714 | 0,5498 |
| Good vs No-Fit Margin | 0,009 | 0,1138 |
| Calibrated ECE (10-bin) | 0,1368 | 0,0612 |
| 3-Class Ordinal Spearman rho | 0,0945 | 0,3374 |
| 3-Class Ordinal Kendall tau | 0,0715 | 0,2614 |
| Pairwise Accuracy (G>P / P>N / G>N) | 0,5388 | 0,5835 |
| Netsol Spearman rho | -0,1334 | -0,0111 |
| Netsol Pearson r | -0,429 | -0,244 |
| Netsol MAE | 0,3689 | 0,2931 |
| Hard 1v15 BM25 NDCG@5 | 0,1473 | 0,2555 |
| Hard 1v15 BM25 NDCG@10 | 0,2078 | 0,3591 |
| Hard 1v15 BM25 MRR | 0,1734 | 0,2679 |
| Hard 1v15 BM25 Recall@3 | 0,18 | 0,32 |
| v3-Compat 1v7 Random NDCG@5 | 0,5535 | 0,6157 |
| v3-Compat 1v7 Random MRR | 0,5178 | 0,5304 |
| Composite Score | 0,3048 | 0,4904 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,13 GB solo para pesos (33,36 M de parametros); con overhead de activaciones y batch pequeno, menos de 1 GB.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso en CPU; el repo ocupa 0,1 GB.
- GPUs recomendadas para alto throughput: A100, H100 o L4 con TEI o vLLM para servir embeddings a gran escala; para uso moderado, cualquier GPU con 4 GB o mas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints (tag `endpoints_compatible`); llama.cpp y Ollama no son aplicables directamente al ser un encoder BERT para embeddings.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ash-myth/resumeiq-bge-small-v2` | 33,36 M | no disponible | Composite 0,4904; NDCG@10 BM25 0,3591 | Apache 2.0 | Hugging Face |
| `BAAI/bge-small-en-v1.5` (base) | 33,36 M | no disponible | Composite 0,3048; NDCG@10 BM25 0,2078 | MIT | Hugging Face |
| `resumeiq-reranker-v1` | no disponible | no disponible | Usado como profesor en la destilacion; no es bi-encoder | no disponible | no disponible |
| Otros modelos de embeddings de proposito general (p. ej. familia BGE) | no disponible | no disponible | no evaluados en las suites de la model card | no disponible | Hugging Face |

La comparativa directa solo es posible frente al modelo base, ya que la model card no incluye resultados de otros sistemas de embeddings en las mismas suites.

## Limitaciones y advertencias

- El modelo base es en ingles (`bge-small-en-v1.5`); los idiomas soportados no estan declarados y el rendimiento en castellano u otros idiomas no esta evaluado.
- Los resultados en la suite Netsol son debiles: Spearman rho de -0,0111 y Pearson r de -0,244, lo que indica que la prediccion de puntuaciones continuas de ese conjunto no es fiable.
- El margen Good vs No-Fit (0,1138) y el pairwise accuracy (0,5835) son modestos, por lo que el modelo no debe usarse como unico criterio de decision en seleccion de personal.
- Riesgo de sesgo en datos de reclutamiento: los curriculos y descripciones de puesto pueden contener sesgos de genero, edad o etnia que el modelo puede amplificar al ordenar candidatos.
- El modelo no genera texto ni razona; solo produce embeddings, por lo que no sirve para tareas generativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `BAAI/bge-small-en-v1.5` tiene licencia MIT; conviene verificar el cumplimiento de ambas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-22), por lo que carece de validacion independiente de la comunidad.
- Los parametros de calibracion de Platt (`temperature=0.1796`, `bias=-0.8612`) estan ajustados a la distribucion de validacion concreta y pueden no generalizar a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/ash-myth/resumeiq-bge-small-v2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset 1: https://huggingface.co/datasets/cnamuangtoun/resume-job-description-fit
- Dataset 2: https://huggingface.co/datasets/netsol/resume-score-details
- Libreria sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
