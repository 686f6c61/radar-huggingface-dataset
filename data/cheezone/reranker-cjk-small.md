# CheezOne/reranker-cjk-small

## Resumen

CheezOne/reranker-cjk-small es un cross-encoder de reordenamiento (reranker) de 141 millones de parametros, desarrollado por el usuario independiente CheezOne y publicado bajo licencia Apache-2.0. Su funcion es reordenar una lista de pasajes recuperados por un buscador previo (BM25 o un modelo de embeddings) en funcion de su relevancia real respecto a una consulta, una pieza clave en pipelines de RAG y busqueda semantica. Esta especializado en chino, japones y coreano, aunque tambien cubre tailandes, indonesio e ingles.

El modelo se construye por destilacion a partir de BAAI/bge-reranker-v2-m3 (568M parametros) sobre el backbone jhu-clsp/mmBERT-small, un transformer de tipo ModernBERT adaptado a multilingue. El resultado es un modelo 4 veces mas pequeno que su profesor, con una perdida media de 2,2 puntos de nDCG@10 en MIRACL, pero 3,7 veces mas rapido y ejecutable en CPU. Esa combinacion de tamano reducido, licencia permisiva y soporte ONNX int8 lo hace atractivo para despliegues de bajo coste en produccion.

Su relevancia actual radica en que cubre un hueco poco atendido: rerankers de calidad para idiomas CJK en entornos con recursos limitados. La mayoria de alternativas pequenas estan optimizadas para ingles, y las que funcionan bien en chino, japones o coreano suelen superar los 500M de parametros. Este modelo ofrece un equilibrio razonable para stacks RAG multilingues que necesitan latencia baja y no pueden asumir el coste de un reranker grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer ModernBERT (mmBERT-small) |
| Parametros totales | 140.641.921 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens (entrenado a 384) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 (ONNX cuantizado, 230 MB) |
| Idiomas soportados | zh, ja, ko, th, id, en, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par (consulta, pasaje) y produce un logit de relevancia. Se apoya en jhu-clsp/mmBERT-small, un backbone de la familia ModernBERT adaptado a contextos multilingues, con atencion eficiente y soporte de secuencias largas. La cabeza de clasificacion es la habitual en rerankers de sentence-transformers (AutoModelForSequenceClassification), lo que permite cargarlo con `CrossEncoder` y con `transformers.js`.

El entrenamiento es por destilacion del profesor BAAI/bge-reranker-v2-m3 sobre 551.000 pares consulta-pasaje. Los datos provienen del dataset CheezOne/reranker-train-chinese-japanese-korean, compuesto por T2Ranking (chino) y Mr. TyDi (japones, coreano, tailandes, ingles), con 51.858 grupos de consulta y licencia Apache-2.0. La perdida combina KL listwise hacia las puntuaciones del profesor y un termino MSE con peso 0,05. Se entrenaron 2 epocas con learning rate 5e-5, longitud maxima 384 y una sola GPU L40. El 77% de los grupos de entrenamiento son en chino, lo que explica el sesgo de dominio hacia ese idioma.

## Capacidades

- Reordenamiento de pasajes para RAG y busqueda: asigna una puntuacion de relevancia a cada par consulta-documento.
- Multilingue real en chino, japones, coreano, tailandes, indonesio e ingles; el indonesio es zero-shot (no estaba en el entrenamiento).
- Integracion con los principales frameworks de orquestacion: LangChain, LlamaIndex y Haystack 3.
- Ejecucion en navegador y Node mediante transformers.js con ONNX int8.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No es un generador: no produce texto, solo puntuaciones. No soporta tool calling ni razonamiento multi-paso.
- Aplicacion de sigmoide sobre los logits para obtener probabilidades en rango 0-1.

## Casos de uso

- RAG multilingue en produccion: se coloca como segunda etapa tras un retriever (BM25 o embeddings) para reordenar los top-k pasajes y mejorar la precision del contexto que se pasa al LLM. Su tamano y velocidad lo hacen viable en CPU.
- Busqueda interna en empresas con documentacion en chino, japones y coreano: permite mejorar el orden de resultados sin desplegar un reranker grande ni GPUs dedicadas.
- Atencion al cliente automatizada: reordena respuestas candidatas de una base de conocimiento antes de que el LLM genere la respuesta final, reduciendo alucinaciones por contexto irrelevante.
- Despliegue en el navegador: con transformers.js e INT8 ONNX se puede ofrecer busqueda con reranking en cliente, sin servidor, para aplicaciones web de documentacion o wikis.
- Filtrado de candidatos en pipelines de moderacion o clasificacion: puntua pares consulta-texto para descartar contenido irrelevante antes de etapas mas costosas.
- Prototipado rapido en notebooks o entornos sin GPU: al ejecutarse en CPU con latencia baja, permite iterar sobre datasets pequenos sin infraestructura.
- Sistemas de soporte en tailandes o indonesio: aunque el entrenamiento se centro en CJK, el modelo cubre ambos idiomas con resultados competitivos en MIRACL.

## Benchmarks y rendimiento

Resultados en MIRACL reranking (nDCG@10), segun la model card:

| Modelo | zh | ja | ko | th | id | en | avg |
|---|---|---|---|---|---|---|---|
| Este modelo (141M) | 0.525 | 0.716 | 0.727 | 0.788 | 0.608 | 0.629 | 0.666 |
| BAAI/bge-reranker-v2-m3 (568M, profesor) | 0.546 | 0.738 | 0.722 | 0.813 | 0.658 | 0.649 | 0.688 |
| hotchpotch/japanese-reranker-cross-encoder-small-v1 (118M) | 0.510 | 0.678 | 0.696 | 0.785 | 0.580 | 0.609 | 0.643 |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (118M) | 0.498 | 0.640 | 0.679 | 0.768 | 0.552 | 0.580 | 0.620 |
| BAAI/bge-reranker-base (278M) | 0.460 | 0.561 | 0.586 | 0.686 | 0.508 | 0.552 | 0.559 |

Comparacion directa con el otro reranker pequeno basado en mmBERT (100 consultas por idioma, CPU):

| Modelo | zh | ja | ko | th | id | en | avg |
|---|---|---|---|---|---|---|---|
| Este modelo | 0.534 | 0.707 | 0.719 | 0.786 | 0.567 | 0.650 | 0.661 |
| Horizon-Labs/multilingual-reranker-small | 0.527 | 0.701 | 0.693 | 0.779 | 0.567 | 0.649 | 0.653 |

Segun el autor, ambos modelos estan practicamente empatados; solo la diferencia en coreano supera el ruido estadistico con 100 consultas. El modelo de Horizon-Labs se entreno con el split de entrenamiento de MIRACL, mientras que este no.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP32 para inferencia (141M parametros), en torno a 250-300 MB en INT8.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 o superior es mas que suficiente. En entornos profesionales, L40, A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Despliegue: sentence-transformers, transformers.js (ONNX int8), text-embeddings-inference, vLLM (solo si se adapta como cross-encoder), y los wrappers de LangChain, LlamaIndex y Haystack.
- Latencia y throughput: segun el autor, 3,7 veces mas rapido que el profesor bge-reranker-v2-m3. No se publican cifras absolutas de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (MIRACL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CheezOne/reranker-cjk-small | 141M | 8k (entrenado a 384) | 0.666 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| BAAI/bge-reranker-v2-m3 | 568M | 8k | 0.688 | Apache-2.0 | Hugging Face |
| hotchpotch/japanese-reranker-cross-encoder-small-v1 | 118M | no disponible | 0.643 | Apache-2.0 | Hugging Face |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118M | 512 | 0.620 | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-base | 278M | 512 | 0.559 | MIT | Hugging Face |

El modelo se situa como una alternativa intermedia: mejor que rerankers pequenos genericos en CJK, a 2,2 puntos del profesor con 4 veces menos parametros.

## Limitaciones y advertencias

- Sesgo de dominio hacia el chino: el 77% de los grupos de entrenamiento son en chino, lo que puede penalizar el rendimiento relativo en japones y coreano frente a modelos especializados.
- Indonesia es zero-shot: no estaba en los datos de entrenamiento, por lo que su rendimiento en ese idioma no esta garantizado fuera de MIRACL.
- No evaluado en dominios legal, medico o de codigo: el autor advierte explicitamente de que no hay evidencia de calidad en esos ambitos.
- Es un reranker, no un retriever: debe usarse sobre candidatos ya recuperados por BM25 o un modelo de embeddings.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero las puntuaciones pueden ser poco fiables en pares fuera de distribucion.
- Contexto de entrenamiento limitado a 384 tokens: aunque soporta hasta 8k, el rendimiento en pasajes largos puede degradarse.
- Rendimiento en MIRACL medido con listas de candidatos de mteb/MIRACLReranking; los resultados pueden variar en otros conjuntos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de origen (T2Ranking y Mr. TyDi) si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/reranker-cjk-small
- Demo en navegador (transformers.js, int8): https://huggingface.co/spaces/CheezOne/reranker-cjk-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/CheezOne/reranker-train-chinese-japanese-korean
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Otros modelos del autor: https://huggingface.co/CheezOne/prompt-injection-guard-chinese-japanese-korean-english-small, https://huggingface.co/CheezOne/paraphrase-multilingual-MiniLM-L12-v2-zh-ja-ko-en, https://huggingface.co/CheezOne/pixel-art-sprite-generator-16x16
