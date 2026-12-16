# flintglass/PrismRerank-Clean-Multilingual

## Resumen

PrismRerank-Clean-Multilingual es un cross-encoder de reordenamiento (reranking) de 307 millones de parametros desarrollado por Flintglass Labs, afinado a partir del encoder MLM `jhu-clsp/mmBERT-base`. Su funcion es puntuar pares consulta-documento para reordenar los resultados de un sistema de recuperacion (RAG, busqueda semantica, motores documentales) y mejorar la precision de los candidatos devueltos por un retriever inicial.

El modelo destaca por su procedencia limpia: se entreno exclusivamente sobre 39.494 grupos de recuperacion sinteticos con licencia Apache-2.0 de los corpus PrismRetrieve (General, Clean y Hard), sin datos de MS MARCO ni destilacion de profesores como Qwen3-Reranker. Soporta 1.800+ idiomas y una longitud de contexto de 8K tokens, y se distribuye tambien en formato ONNX (FP32 e INT8) para inferencia en CPU.

Es relevante ahora porque ofrece una alternativa con trazabilidad de licencia completa (Apache-2.0) para pipelines de recuperacion en entornos comerciales, un nicho donde muchos rerankers populares arrastran restricciones derivadas de MS MARCO o de modelos base con licencias mas limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer encoder (modernbert / mmBERT) |
| Parametros totales | 307.531.009 (~307M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K tokens (evaluado a max_length=4096 en Clean y 1024 en Hard) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 (QUInt8 per-channel); safetensors en el repo |
| Idiomas soportados | Ingles y multilingue (1.800+ idiomas segun la model card) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre `jhu-clsp/mmBERT-base`, un encoder preentrenado solo con objetivo MLM (sin datos de MS MARCO). Sobre esa base, Flintglass Labs aplico un fine-tuning de reordenamiento con dos funciones de perdida combinadas: Listwise Cross-Entropy y Calibrated BCE, con `label_smoothing=0.05` y sin destilacion de ningun profesor.

Los datos de entrenamiento son 39.494 grupos de recuperacion extraidos de los splits de train de `PrismRetrieve-General-Corpus`, `PrismRetrieve-Clean-Corpus` y `PrismRetrieve-Hard-Corpus`, combinando negativos duros por tema con negativos faciles aleatorios del propio corpus. La seleccion de checkpoint se hizo exclusivamente sobre validacion (1.753 grupos, step 411, epoca 0.33, `val sel_score=0.9995`), sin mirar BEIR ni conjuntos de test.

Como innovacion destacable, el autor publica una evaluacion "apples-to-apples" con `BAAI/bge-reranker-v2-m3` y `cross-encoder/ms-marco-MiniLM-L-6-v2` bajo identicas condiciones de `max_length` y pools de candidatos Top-20 generados con `bge-m3`, y ofrece exportaciones ONNX verificadas numericamente (diferencia maxima absoluta de 3e-06 en FP32 y correlacion de Pearson de 0.98572 en INT8).

## Capacidades

- Reordenamiento de pares consulta-documento (text-ranking) para pipelines de recuperacion.
- Puntuacion de relevancia calibrada mediante cross-encoder.
- Manejo de documentos largos gracias a la ventana de 8K tokens.
- Soporte multilingue amplio (1.800+ idiomas declarados).
- Inferencia en CPU mediante exportaciones ONNX FP32 e INT8.
- Integracion como etapa de reranking tras un retriever denso o lexico (por ejemplo, `bge-m3`).
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.
- No se declara soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- RAG en produccion: reordenar los Top-20 o Top-50 documentos recuperados por un retriever vectorial antes de pasarlos al LLM generador, reduciendo ruido en el contexto y mejorando la fidelidad de las respuestas.
- Busqueda documental empresarial multilingue: puntuar fragmentos en varios idiomas dentro de un mismo indice para ordenar resultados por relevancia real respecto a la consulta.
- Atencion al cliente automatizada: seleccionar los articulos de base de conocimiento mas relevantes para una consulta del usuario antes de que el modelo generativo componga la respuesta.
- Reordenamiento de resultados legales o cientificos: con documentos largos (hasta 8K tokens), el modelo puede puntuar pasajes extensos sin truncar en exceso, util en dominios con textos densos.
- Despliegue en CPU para entornos sin GPU: la exportacion ONNX INT8 (900,8 MB) permite servir reranking con latencias de ~61 ms por par de 256 tokens en CPU, adecuado para servicios con trafico moderado.
- Evaluacion de calidad de recuperacion: usar el modelo como juez de relevancia en pipelines internos de evaluacion offline de sistemas de busqueda.
- Filtrado previo en pipelines de datos: descartar pares consulta-documento irrelevantes en la construccion de datasets de entrenamiento o en tareas de deduplicacion semantica.

## Benchmarks y rendimiento

Resultados publicados por el autor en `eval_suite_results.json` (evaluacion apples-to-apples):

| Modelo | Clean Top-1 | Clean Multi | Clean LongDoc | Hard Top-1 | Hard MRR | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-reranker-v2-m3` | 96,99% | 97,03% | 96,94% | 98,50% | 99,25% | 71,86 | 33,82 | 43,77 | **49,82** |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | 53,51% | 62,38% | 39,80% | 70,38% | 84,64% | 69,10 | 34,16 | 39,66 | **47,64** |
| `flintglass/PrismRerank-Clean-Small` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 61,11 | 27,55 | 27,98 | **38,88** |
| `flintglass/PrismRerank-Clean-Multilingual` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 56,23 | 26,35 | 25,94 | **36,17** |
| `flintglass/PrismRerank-Clean-Large` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 68,20 | 28,44 | 29,27 | **41,97** |

Rendimiento ONNX en CPU (256 tokens):

| Formato | Tamano | Metrica | Latencia CPU |
|---|---|---:|---:|
| `onnx/model.onnx` (FP32) | 1230,7 MB | max abs diff 3e-06 | 127,52 ms |
| `onnx/model_quantized.onnx` (INT8) | 900,8 MB | Pearson 0,98572, rank parity True | 60,95 ms |

Observacion: el modelo obtiene 100% en los conjuntos derivados de sus propios corpus de entrenamiento, pero cae por debajo de `bge-reranker-v2-m3` y `ms-marco-MiniLM-L-6-v2` en los benchmarks zero-shot de BEIR-3 (36,17 frente a 49,82 y 47,64). La generalizacion fuera de distribucion es, por tanto, su punto debil segun los propios datos del autor.

## Requisitos de hardware

- Inferencia en FP32 (safetensors u ONNX): ~1,2 GB de pesos; con overhead de activaciones, ~2-3 GB de VRAM para lotes pequenos.
- Inferencia ONNX INT8: 900,8 MB de pesos, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM (RTX 3060, RTX 4090) es suficiente; para alto throughput, A100/H100 o L4 permiten lotes grandes.
- Cabe en GPU consumer sin problema dado el tamano de 307M parametros.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), vLLM/TGI no aplican directamente por ser cross-encoder no generativo; se integra en frameworks de retrieval como Sentence-Transformers, FlagEmbedding o pipelines personalizados con Transformers.
- Latencia estimada: ~61 ms por par de 256 tokens en CPU con INT8; ~127 ms en FP32. Throughput en GPU no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-3 Avg (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRerank-Clean-Multilingual | ~307M | 8K | 36,17 | Apache-2.0 | Hugging Face (safetensors + ONNX) |
| `BAAI/bge-reranker-v2-m3` | ~568M | 8K | 49,82 | MIT (segun repo) | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | ~22M | 512 | 47,64 | Apache-2.0 | Hugging Face |
| PrismRerank-Clean-Large (misma familia) | no disponible | 8K | 41,97 | Apache-2.0 | Hugging Face |

La ventaja diferencial de PrismRerank-Clean-Multilingual es la trazabilidad de licencia y la ausencia de MS MARCO, no el rendimiento zero-shot, donde queda por detras de `bge-reranker-v2-m3` y del pequeno `ms-marco-MiniLM-L-6-v2`.

## Limitaciones y advertencias

- Generalizacion zero-shot limitada: en BEIR-3 obtiene 36,17 de media, por debajo de alternativas establecidas; el 100% en los conjuntos Clean/Hard refleja ajuste a su propia distribucion de datos.
- Riesgo de sobreajuste a los corpus PrismRetrieve: los resultados perfectos en esos conjuntos no deben interpretarse como rendimiento real en dominios nuevos.
- Sesgos conocidos: no se documentan analisis de sesgo; al ser un modelo multilingue entrenado sobre datos sinteticos, el comportamiento en idiomas de bajos recursos no esta verificado.
- No es generativo: no puede usarse para responder preguntas ni generar texto, solo para puntuar relevancia.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso MIT del modelo base `jhu-clsp/mmBERT-base` (archivos `LICENSE-mmBERT` y `NOTICE`).
- El modelo tiene muy poca traccion en el Hub (38 descargas, 0 likes) y fue publicado en diciembre de 2026; no hay validacion independiente de terceros.
- El contexto de 8K es declarado, pero la evaluacion se realizo a 4096 tokens en Clean y 1024 en Hard; el rendimiento a 8K completos no esta verificado.
- La cuantizacion INT8 introduce una correlacion de 0,98572 frente a FP32; para aplicaciones sensibles al ranking exacto conviene validar el impacto.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismRerank-Clean-Multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Alternativa comparable: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Alternativa comparable: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
