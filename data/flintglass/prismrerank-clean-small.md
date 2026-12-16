# flintglass/PrismRerank-Clean-Small

## Resumen

PrismRerank-Clean-Small es un modelo cross-encoder de reordenacion (reranking) de documentos desarrollado por Flintglass Labs, afinado a partir del encoder `jhu-clsp/mmBERT-small` (140,6 millones de parametros). Su funcion es puntuar pares consulta-documento para reordenar los resultados de un sistema de recuperacion (RAG, busqueda semantica, motores documentales), una etapa clave para mejorar la precision de los pipelines de retrieval.

La propuesta diferencial del modelo es su procedencia de datos: se ha entrenado exclusivamente sobre corpus sinteticos de negativos duros bajo licencia Apache-2.0 (`PrismRetrieve-General-Corpus`, `PrismRetrieve-Clean-Corpus` y `PrismRetrieve-Hard-Corpus`), sin usar MS MARCO ni destilacion de profesores, lo que facilita su uso comercial sin restricciones de licencia heredadas. Emplea una funcion de perdida combinada de entropia cruzada listwise y BCE calibrada, con seleccion de checkpoint unicamente sobre validacion.

El modelo se distribuye en safetensors y ONNX (FP32 e INT8), con una ventana de contexto de hasta 8192 tokens y soporte declarado para mas de 1800 idiomas. Es relevante ahora porque ofrece una alternativa de reranking con trazabilidad de licencia limpia y exportacion ONNX lista para despliegue en CPU, aunque sus resultados en benchmarks publicos independientes (BEIR) quedan por debajo de los rerankers establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer ModernBERT (`jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.641.921 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens (evaluado a `max_length=4096` en el conjunto Clean) |
| Tipos de cuantizacion | FP32 y INT8 (QUInt8 per-channel) en ONNX |
| Idiomas soportados | Ingles y multilingue (declara 1800+ idiomas) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors y ONNX (`model.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de tipo ModernBERT afinado desde `jhu-clsp/mmBERT-small`, un encoder preentrenado solo con objetivo MLM (sin datos de MS MARCO). La tarea de afinado es el ranking de pares consulta-documento mediante una cabeza de puntuacion que produce un score de relevancia.

El entrenamiento se realizo sobre 39.494 grupos de retrieval extraidos de los splits de entrenamiento de los tres corpus sinteticos de Flintglass, combinando negativos duros por topicidad con negativos faciles aleatorios dentro del corpus, y con `label_smoothing=0.05`. La perdida combina entropia cruzada listwise con BCE calibrada. No se empleo destilacion de profesores ni datos de MS MARCO, GooAQ o RepliQA. El checkpoint seleccionado corresponde al paso 1233 (epoca 1.0), elegido unicamente sobre 1753 grupos de validacion (`val sel_score=0.9995`), sin uso de conjuntos de test o BEIR durante la seleccion.

## Capacidades

- Reordenacion (reranking) de pares consulta-documento mediante puntuacion cross-encoder.
- Integracion en pipelines de recuperacion en dos etapas (retriever + reranker).
- Manejo de documentos largos gracias a una ventana de hasta 8192 tokens.
- Soporte multilingue declarado (1800+ idiomas), aunque el entrenamiento se centra en ingles.
- Exportacion ONNX con cuantizacion INT8 para inferencia en CPU.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision: es un modelo de puntuacion, no un modelo generativo.

## Casos de uso

- RAG empresarial: reordenar los candidatos devueltos por un retriever vectorial o BM25 antes de pasarlos al LLM generador, mejorando la precision del contexto recuperado con un coste de inferencia bajo.
- Busqueda documental interna: puntuar pares consulta-documento en un motor de busqueda corporativo para colocar primero los resultados mas relevantes, aprovechando la ventana de 8192 tokens para documentos largos.
- Filtrado de contexto para agentes: seleccionar los fragmentos mas relevantes de un corpus grande antes de construir el prompt de un agente, reduciendo tokens y ruido.
- Despliegue en CPU sin GPU: usar la variante ONNX INT8 (latencia de 66,8 ms para 256 tokens en CPU) en entornos con restricciones de hardware.
- Pipelines con requisitos de licencia estricta: al estar entrenado sin MS MARCO ni destilacion, encaja en productos comerciales donde la trazabilidad de la licencia de los datos de entrenamiento es un requisito.
- Evaluacion y benchmarking interno: servir como baseline reproducible para comparar estrategias de retrieval sobre corpus propios.

## Benchmarks y rendimiento

Resultados de la evaluacion apples-to-apples publicada por el autor (`eval_suite_results.json`). Todos los rerankers se evaluaron con `max_length=4096` en `PrismRetrieve-Clean/test`, `max_length=1024` en `PrismRetrieve-Hard/hard_test` y pools Top-20 de `bge-m3` (`max_length=512`) en BEIR-3:

| Modelo | Clean Top-1 | Clean Multi | Clean LongDoc | Hard Top-1 | Hard MRR | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-reranker-v2-m3` | 96,99% | 97,03% | 96,94% | 98,50% | 99,25% | 71,86 | 33,82 | 43,77 | 49,82 |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | 53,51% | 62,38% | 39,80% | 70,38% | 84,64% | 69,10 | 34,16 | 39,66 | 47,64 |
| `flintglass/PrismRerank-Clean-Small` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 61,11 | 27,55 | 27,98 | 38,88 |
| `flintglass/PrismRerank-Clean-Multilingual` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 56,23 | 26,35 | 25,94 | 36,17 |
| `flintglass/PrismRerank-Clean-Large` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 68,20 | 28,44 | 29,27 | 41,97 |

Rendimiento ONNX en CPU (256 tokens):

| Exportacion | Tamano | Fidelidad | Latencia CPU |
|---|---:|---|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | max abs diff 3e-06 | 91,33 ms |
| `onnx/model_quantized.onnx` (INT8) | 534,3 MB | Pearson 0,99884, rank parity True | 66,8 ms |

## Requisitos de hardware

- Inferencia en CPU viable: la exportacion ONNX INT8 rinde a 66,8 ms por par de 256 tokens, adecuada para reranking en produccion sin GPU.
- En GPU, un modelo de 140M parametros en FP32 ocupa aproximadamente 0,6 GB de pesos; en FP16 alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter como A100 o H100, aunque no las necesita.
- Despliegue mediante ONNX Runtime (CPU o GPU) o frameworks de inferencia de transformers; el repo incluye pesos safetensors para cargar con la libreria `transformers`.
- No se han publicado datos de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-3 Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismRerank-Clean-Small` | 140,6M | 8192 | 38,88 | Apache-2.0 | Hugging Face, ONNX |
| `BAAI/bge-reranker-v2-m3` | no disponible | 8192 | 49,82 | no disponible | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | no disponible | 512 | 47,64 | no disponible | Hugging Face |

En los conjuntos propios de Flintglass, PrismRerank-Clean-Small obtiene el 100% en todas las metricas, pero en BEIR-3 (datos humanos independientes) queda por debajo de `bge-reranker-v2-m3` y de `ms-marco-MiniLM-L-6-v2`. La comparativa de parametros de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados del 100% en los conjuntos Clean y Hard proceden de corpus sinteticos del propio autor; en BEIR-3, con datos humanos independientes, el rendimiento cae a 38,88 de media, muy por debajo de los rerankers establecidos.
- Riesgo de sobreajuste a la distribucion de los corpus sinteticos de entrenamiento; el rendimiento en dominios reales no esta validado en la informacion disponible.
- Aunque declara soporte para 1800+ idiomas, el entrenamiento se realizo sobre corpus en ingles; el rendimiento multilingue real no esta medido.
- Es un modelo de puntuacion, no generativo: no puede usarse para generacion de texto, agentes ni tool calling.
- Licencia Apache-2.0 para el modelo afinado, con atribucion MIT del modelo base `jhu-clsp/mmBERT-small` preservada en `LICENSE-mmBERT` y `NOTICE`; el uso comercial esta permitido.
- El modelo tiene muy poca traccion (43 descargas, 0 likes en el momento de la consulta), por lo que la comunidad y el soporte son limitados.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de los del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-Clean-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
