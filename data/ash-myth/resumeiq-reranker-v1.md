# ash-myth/resumeiq-reranker-v1

## Resumen

`ash-myth/resumeiq-reranker-v1` es un cross-encoder de reranking en inglés (etiquetado como `text-ranking`) desarrollado por el usuario ash-myth y publicado bajo licencia Apache 2.0. Está afinado a partir de `BAAI/bge-reranker-base`, un XLM-RoBERTa de 278 millones de parámetros, y su propósito concreto es puntuar la adecuación entre un currículum y una descripción de puesto (resume-job description fit), tanto en clasificación de tres clases (Good / Potential / No Fit) como en puntuación continua.

La model card lo presenta como el "teacher" calibrado de un pipeline interno denominado ResumeIQ v4.0. El entrenamiento se realizó con destilación de conocimiento y minería de tripletas duras sobre dos datasets públicos: `cnamuangtoun/resume-job-description-fit` y `netsol/resume-score-details`, con particiones deduplicadas mediante SHA-256 y sin fugas entre train y test. La calibración se aplicó mediante Platt scaling sobre un conjunto de validación reservado (temperatura 2,7998, sesgo −0,5253).

El modelo es relevante para quienes construyen sistemas de filtrado de candidatos o motores de búsqueda semántica sobre ofertas de empleo, porque ofrece una mejora sustancial frente al modelo base en métricas de ranking y calibración (ECE de 0,044 frente a 0,6517), algo crítico si las puntuaciones se usan para umbrales de decisión en producción. No obstante, es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin documentación sobre idiomas distintos del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (fine-tune de `BAAI/bge-reranker-base`) |
| Parametros totales | 278.044.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length=512` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base XLM-RoBERTa es multilingüe, pero la model card no documenta idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`, tamaño de repo 1,1 GB) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder estándar: recibe un par (consulta, documento) y produce un logit de relevancia. La arquitectura subyacente es XLM-RoBERTa con 278 millones de parámetros, heredada de `BAAI/bge-reranker-base`. En el ejemplo de uso se instancia con `activation_fn=torch.nn.Identity()` y `max_length=512`, lo que indica que la salida es un logit crudo que el usuario debe calibrar o transformar según su caso.

El entrenamiento se organizó en un pipeline versionado (v4.0) con particiones de 5.421 ejemplos de entrenamiento, 813 de validación, 1.759 de test de tres clases y 153 de validación para el dataset Netsol. Se eliminaron 243 duplicados filtrados por fuga en el conjunto Netsol. La minería de tripletas duras produjo 5.451 tripletas repartidas en cuatro categorías: `same_jd_no` (1.401), `same_jd_pot` (1.267), `bm25_hard` (1.403) y `dense_hard` (1.380). La calibración final se aplicó con Platt scaling sobre validación reservada, con temperatura 2,7998 y sesgo −0,5253.

## Capacidades

- Puntuación de adecuación currículum–oferta mediante cross-encoding de pares (texto de currículum, texto de descripción de puesto).
- Clasificación ordinal en tres clases: Good, Potential y No Fit.
- Puntuación continua calibrada (dataset Netsol) con MAE de 0,158 sobre validación reservada.
- Reranking de listas de candidatos: mejora el NDCG@5 de 0,1279 a 0,3985 en escenarios duros 1-vs-15 con BM25.
- Salida en logits crudos (con `Identity` como función de activación), apta para umbrales personalizados tras calibración.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe explícita, aunque el backbone XLM-RoBERTa es multilingüe por construcción.

## Casos de uso

- Filtrado inicial de candidatos en un ATS: el modelo puntúa cada par currículum–oferta y permite ordenar los candidatos por probabilidad calibrada, con ECE de 0,044 para fijar umbrales de descarte con fiabilidad.
- Reranking de resultados de búsqueda semántica: tras una recuperación inicial con BM25 o embeddings densos, el cross-encoder reordena los 15–50 mejores candidatos; en escenarios duros 1-vs-15 con BM25 el MRR sube de 0,1747 a 0,3677.
- Sistemas de recomendación de empleo: dado un currículum, puntuar decenas de ofertas y devolver las de mayor adecuación; la calibración permite mostrar una probabilidad interpretable al usuario.
- Priorización de colas de revisión manual: en lugar de revisar todos los currículums, el reclutador revisa primero los que superan un umbral de probabilidad calibrada, reduciendo el volumen de revisión.
- Evaluación de calidad de descripciones de puesto: comparar cómo cambia la puntuación de un mismo currículum frente a distintas redacciones de la oferta para detectar descripciones demasiado restrictivas o ambiguas.
- Investigación sobre ranking de texto: el modelo sirve como referencia reproducible (pipeline v4.0, splits deduplicados) para experimentos de destilación y minería de negativos duros en dominios de RR. HH.
- Integración en pipelines de extracción de información: combinado con un NER de currículums, el reranker decide qué fragmentos son relevantes para una oferta concreta y alimenta un resumen estructurado del candidato.

## Benchmarks y rendimiento

Resultados de la evaluación reservada de cuatro suites publicados en la model card (base frente a fine-tuned):

| Suite / Metrica | Base (`bge_reranker_base`) | Fine-Tuned (`resumeiq_reranker_v1`) |
|---|---:|---:|
| Binary Fit ROC-AUC | 0,5366 | 0,7437 |
| Binary Fit PR-AUC | 0,4011 | 0,5944 |
| Good vs No-Fit Margin | 0,6985 | 2,4932 |
| Calibrated ECE (10-bin) | 0,6517 | 0,044 |
| 3-Class Ordinal Spearman rho | 0,0573 | 0,3863 |
| 3-Class Ordinal Kendall tau | 0,0454 | 0,3026 |
| Pairwise Accuracy (G>P / P>N / G>N) | 0,5075 | 0,6278 |
| Netsol Spearman rho | −0,2135 | 0,5335 |
| Netsol Pearson r | −0,2212 | 0,7229 |
| Netsol MAE | 0,5442 | 0,158 |
| Hard 1v15 BM25 NDCG@5 | 0,1279 | 0,3985 |
| Hard 1v15 BM25 NDCG@10 | 0,2343 | 0,4669 |
| Hard 1v15 BM25 MRR | 0,1747 | 0,3677 |
| Hard 1v15 BM25 Recall@3 | 0,14 | 0,42 |
| v3-Compat 1v7 Random NDCG@5 | 0,4452 | 0,6661 |
| v3-Compat 1v7 Random MRR | 0,4063 | 0,6035 |
| Composite Score | 0,2871 | 0,5496 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos (278 millones de parámetros × 4 bytes) más overhead de activaciones; en fp16/bf16, en torno a 0,55 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM libre; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM, incluida una GTX 1650 o superior.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), Text Embeddings Inference (el tag `text-embeddings-inference` está presente en el repo), y cualquier runtime que cargue safetensors con arquitectura XLM-RoBERTa.
- Latencia y throughput: no disponibles; el modelo es un cross-encoder de 278 millones de parámetros con contexto de 512 tokens, por lo que el coste por par es lineal con el número de pares a puntuar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| `ash-myth/resumeiq-reranker-v1` | 278 M | 512 tokens | Apache 2.0 | Cross-encoder especializado en currículum–oferta, calibrado |
| `BAAI/bge-reranker-base` | 278 M | 512 tokens | MIT (según el repo original) | Modelo base generalista de reranking; ROC-AUC de 0,5366 en el dominio de currículums frente a 0,7437 del fine-tune |
| `BAAI/bge-reranker-large` | 560 M | 512 tokens | MIT (según el repo original) | Versión grande del mismo backbone; no evaluada en la model card |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | ~22 M | 512 tokens | Apache 2.0 | Cross-encoder generalista de reranking, mucho más ligero; no especializado en RR. HH. |

La comparativa con `BAAI/bge-reranker-large` y `ms-marco-MiniLM-L-6-v2` no está respaldada por datos de la model card; los datos de parámetros y licencia provienen de los repositorios públicos de esos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre datasets de RR. HH. puede heredar sesgos de género, edad o etnia presentes en los datos de origen.
- Riesgo de alucinación: al ser un cross-encoder de clasificación, no genera texto; el riesgo de alucinación es bajo, pero las puntuaciones pueden ser erróneas en dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto o idioma: contexto máximo de 512 tokens, insuficiente para currículums o descripciones de puesto largas sin truncado previo; los idiomas soportados no están documentados y el entrenamiento se realizó sobre datasets en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; verificar la licencia del modelo base `BAAI/bge-reranker-base` antes de redistribuir.
- Caveats para producción: el modelo tiene cero descargas y cero likes, sin validación independiente por parte de la comunidad; el pipeline v4.0 y los umbrales de calibración son específicos del proyecto ResumeIQ y pueden no transferirse a otros dominios; la calibración Platt (temperatura 2,7998, sesgo −0,5253) debe aplicarse explícitamente si se quieren probabilidades interpretables.

## Enlaces

- Hugging Face: https://huggingface.co/ash-myth/resumeiq-reranker-v1
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Dataset `cnamuangtoun/resume-job-description-fit`: https://huggingface.co/datasets/cnamuangtoun/resume-job-description-fit
- Dataset `netsol/resume-score-details`: https://huggingface.co/datasets/netsol/resume-score-details
- Librería `sentence-transformers`: https://www.sbert.net/
