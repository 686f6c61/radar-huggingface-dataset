# ash-myth/resumeiq-minilm-reranker-v1

## Resumen

`ash-myth/resumeiq-minilm-reranker-v1` es un cross-encoder de tipo reranker desarrollado por el usuario ash-myth, afinado a partir de `cross-encoder/ms-marco-MiniLM-L-6-v2` y entrenado especificamente para la tarea de emparejamiento entre curriculos y descripciones de puesto (resume-job description fit). El modelo forma parte del pipeline interno "ResumeIQ v4.0" y se distribuye como un student destilado pensado para ejecutarse en CPU, con 22,7 millones de parametros y una ventana de 512 tokens.

Su relevancia radica en que aplica knowledge distillation sobre un modelo base de recuperacion generalista para especializarlo en una tarea vertical (ranking de candidatos frente a ofertas), con un conjunto de evaluacion held-out que muestra mejoras sustanciales frente al modelo base en todas las metricas reportadas, incluyendo un salto en ROC-AUC binario de 0,4944 a 0,721 y en Spearman rho de tres clases de 0,0118 a 0,3514.

La ficha se basa unicamente en la informacion publicada en la model card y los metadatos del Hub; los datos no disponibles se marcan explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (MiniLM-L6), derivado de `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| Parametros totales | 22.713.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length=512` en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder transformer de tipo BERT, concretamente la variante MiniLM-L6 de 6 capas y 22,7 M de parametros, tomada como base de `cross-encoder/ms-marco-MiniLM-L-6-v2`. En lugar de generar embeddings separados para consulta y documento, el cross-encoder procesa el par (curriculo, descripcion de puesto) de forma conjunta y devuelve un logit de relevancia, lo que permite una puntuacion mas precisa a costa de un mayor coste por par evaluado.

El entrenamiento se realizo con un pipeline etiquetado como "ResumeIQ v4.0" sobre dos conjuntos de datos: `cnamuangtoun/resume-job-description-fit` (tres clases: Good, Potential, No Fit) y `netsol/resume-score-details` (puntuaciones continuas). Los splits reportados son 5.421 de entrenamiento, 813 de validacion, 1.759 de test de tres clases y 153 de validacion de Netsol, con deduplicacion SHA-256 y eliminacion de 243 duplicados filtrados del test de Netsol. Se minaron 5.451 tripletas duras (1.401 `same_jd_no`, 1.267 `same_jd_pot`, 1.403 `bm25_hard`, 1.380 `dense_hard`). La calibracion se aplico mediante Platt scaling sobre validacion held-out con `temperature=1.493` y `bias=-0.2071`. La model card menciona knowledge distillation como tecnica principal, aunque no detalla la funcion de perdida ni el profesor utilizado.

## Capacidades

- Puntuacion de relevancia par a par entre un curriculo y una descripcion de puesto mediante cross-encoder.
- Clasificacion ordinal en tres niveles (Good / Potential / No Fit) segun el esquema del dataset de entrenamiento.
- Regresion de puntuacion continua calibrada (Platt) compatible con el dataset Netsol.
- Reranking dentro de pipelines de recuperacion en dos fases (recuperacion con BM25 o densa y reordenacion con el cross-encoder).
- Ejecucion en CPU gracias a su tamano reducido (22,7 M de parametros).
- Compatible con la libreria `sentence-transformers` (clase `CrossEncoder`) y con `text-embeddings-inference`.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Reranking de candidatos en un ATS: tras una recuperacion inicial con BM25 o un modelo denso, el cross-encoder reordena los curriculos recuperados para una oferta concreta; su NDCG@10 de 0,3568 en el conjunto duro 1v15 BM25 indica que mejora el orden respecto al modelo base (0,1766).
- Filtrado de candidatos en procesos de seleccion de alto volumen: la clasificacion en tres clases (Good / Potential / No Fit) permite descartar rapidamente candidatos No Fit antes de la revision humana, con un ROC-AUC binario de 0,721.
- Puntuacion continua de ajuste en plataformas de empleo: la regresion calibrada (MAE de 0,1408 en Netsol) permite mostrar una puntuacion numerica de compatibilidad entre candidato y oferta.
- Sistemas de recomendacion de empleo: el modelo puede puntuar pares (curriculo, oferta) en tiempo de consulta para ordenar recomendaciones personalizadas por relevancia.
- Evaluacion de calidad de descripciones de puesto: al comparar un mismo curriculo contra varias versiones de una oferta se puede medir que redaccion atrae mejor a un perfil objetivo, usando el margen Good vs No-Fit de 1,1338.
- Despliegue en entornos sin GPU: al ser un modelo de 22,7 M de parametros y 0,1 GB de repositorio, es viable ejecutarlo en CPU en servicios de backend con requisitos de latencia moderados.
- Investigacion en ranking de texto: el pipeline de destilacion, tripletas duras y calibracion Platt documentado sirve como referencia reproducible para afinar cross-encoders en dominios verticales.

## Benchmarks y rendimiento

Resultados held-out reportados en la model card, comparando el modelo base (`minilm_reranker_base`) con el afinado (`resumeiq_minilm_reranker_v1`):

| Suite / Metrica | Base | Fine-Tuned |
|---|---:|---:|
| Binary Fit ROC-AUC | 0,4944 | 0,721 |
| Binary Fit PR-AUC | 0,3434 | 0,5304 |
| Good vs No-Fit Margin | -0,0962 | 1,1338 |
| Calibrated ECE (10-bin) | 0,0539 | 0,0747 |
| 3-Class Ordinal Spearman rho | 0,0118 | 0,3514 |
| 3-Class Ordinal Kendall tau | 0,0091 | 0,2696 |
| Pairwise Accuracy (G>P / P>N / G>N) | 0,5211 | 0,6528 |
| Netsol Spearman rho | 0,0218 | 0,7002 |
| Netsol Pearson r | -0,2485 | 0,6766 |
| Netsol MAE | 0,248 | 0,1408 |
| Hard 1v15 BM25 NDCG@5 | 0,0914 | 0,2436 |
| Hard 1v15 BM25 NDCG@10 | 0,1766 | 0,3568 |
| Hard 1v15 BM25 MRR | 0,146 | 0,2701 |
| Hard 1v15 BM25 Recall@3 | 0,08 | 0,29 |
| v3-Compat 1v7 Random NDCG@5 | 0,5094 | 0,6938 |
| v3-Compat 1v7 Random MRR | 0,477 | 0,6154 |
| Composite Score | 0,2449 | 0,4962 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores corresponden a las suites internas de evaluacion del pipeline.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 M de parametros, ~91 MB de pesos) y en torno a 0,3-0,5 GB con overhead de runtime; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU moderna es suficiente. En GPU el cuello de botella sera el batching, no la memoria.
- Cabe en cualquier GPU consumer y en CPU; el autor lo describe explicitamente como "Distilled CPU Cross-Encoder student".
- Opciones de despliegue: `sentence-transformers` (clase `CrossEncoder`), `text-embeddings-inference` (el Hub lo marca como `endpoints_compatible`), y despliegue manual con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con `max_length=512` y 6 capas, el coste por par es bajo, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---:|---|---|---|---|
| `ash-myth/resumeiq-minilm-reranker-v1` | 22,7 M | 512 | Reranking curriculo-oferta (3 clases + regresion) | Apache 2.0 | Afinado sobre el siguiente |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | ~22,7 M | 512 | Reranking generalista MS MARCO | Apache 2.0 | Modelo base; ROC-AUC 0,4944 en la suite del autor |
| `cross-encoder/ms-marco-MiniLM-L-12-v2` | ~33 M | 512 | Reranking generalista MS MARCO | Apache 2.0 | Mas capaz pero no especializado en curriculos |
| `BAAI/bge-reranker-base` | ~278 M | 512 | Reranking multilingue | MIT | Mayor tamano y cobertura multilingue, no especifico de RRHH |

La comparativa directa con `ms-marco-MiniLM-L-6-v2` es la mas informativa porque comparte arquitectura y pesos de partida; las cifras de mejora estan en la tabla de benchmarks. Para los demas modelos no se dispone de evaluacion en las mismas suites, por lo que la comparacion es cualitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; el modelo se entrena con datasets de curriculos y ofertas reales, por lo que puede heredar sesgos de esos corpus (genero, edad, origen, tipo de empresa).
- Riesgo de alucinacion: al ser un cross-encoder de puntuacion no genera texto, pero sus puntuaciones pueden ser incorrectas en pares fuera de distribucion (curriculos no ingleses, formatos atipicos, ofertas muy tecnicas).
- Limitaciones de contexto e idioma: ventana fija de 512 tokens, insuficiente para curriculos extensos o descripciones de puesto largas sin truncado; la model card no declara idiomas soportados, y el dataset base es mayoritariamente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo base `ms-marco-MiniLM-L-6-v2` tambien es Apache 2.0, por lo que no hay conflicto de licencias conocido.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que carece de validacion externa; la calibracion Platt (temperature=1,493, bias=-0,2071) esta ajustada a la distribucion de validacion del autor y puede no transferirse a otros dominios; el ECE empeora ligeramente respecto al base (0,0747 frente a 0,0539), asi que las probabilidades calibradas deben tratarse con cautela; no se publican detalles del profesor de destilacion ni de la funcion de perdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash-myth/resumeiq-minilm-reranker-v1
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Dataset `cnamuangtoun/resume-job-description-fit`: https://huggingface.co/datasets/cnamuangtoun/resume-job-description-fit
- Dataset `netsol/resume-score-details`: https://huggingface.co/datasets/netsol/resume-score-details
