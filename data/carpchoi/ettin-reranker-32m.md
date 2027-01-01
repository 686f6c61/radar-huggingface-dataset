# CarpChoi/ettin-reranker-32m

## Resumen

CarpChoi/ettin-reranker-32m es un modelo cross-encoder de reordenamiento (reranker) de frases, derivado del encoder Ettin-32m de JHU-CLSP (Johns Hopkins University Computational Linguistics and Speech Processing Lab). Con 32 millones de parámetros, está diseñado para la segunda etapa de pipelines de recuperación de información: recibe una consulta y un documento candidato y devuelve una puntuación de relevancia calibrada. Su arquitectura ModernBERT permite ventanas de contexto largas, algo poco habitual en modelos de su tamaño.

Su relevancia radica en la combinación de tamaño mínimo (apto para CPU y GPUs de gama baja) con soporte de instrucciones en el reordenamiento, cuantización INT8/ONNX y probabilidades calibradas, lo que facilita su integración en sistemas RAG y motores de búsqueda con requisitos estrictos de latencia y coste. Está publicado bajo licencia Apache 2.0, aunque solo tiene soporte declarado para inglés y su adopción en el Hub es todavía incipiente (108 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, cross-encoder) |
| Parametros totales | 32.031.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | INT8 (ONNX), safetensors en precisión original no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/ettin-encoder-32m, un encoder de la familia ModernBERT con 32 millones de parámetros. Como cross-encoder de reordenamiento, procesa conjuntamente la consulta y el documento candidato en una única pasada para producir una puntuación de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. La model card menciona soporte de instrucciones de reordenamiento (instruction-following) y probabilidades calibradas, orientado a benchmarks como NanoBEIR, MTEB, FollowIR, CoREB y HUME.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detalla el procedimiento de calibración de probabilidades ni el mecanismo concreto de seguimiento de instrucciones.

## Capacidades

- Reordenamiento de documentos candidatos para consultas de búsqueda (cross-encoder).
- Generación de puntuaciones de relevancia con probabilidades calibradas.
- Seguimiento de instrucciones en el reordenamiento (instruction-following reranking).
- Procesamiento de contexto largo (etiquetado long-context, longitud exacta no disponible).
- Ejecución con cuantización INT8 y exportación a ONNX para despliegue eficiente.
- Integración con sentence-transformers y text-embeddings-inference (endpoints_compatible).
- Soporte declarado únicamente en inglés.

## Casos de uso

- Segunda etapa en pipelines RAG: tras una recuperación inicial con BM25 o un bi-encoder, el modelo reordena los 100 candidatos para seleccionar los 10 más relevantes; el NDCG@10 medio de 0,6342 en NanoBEIR-en indica una calidad sólida para su tamaño.
- Búsqueda documental en aplicaciones con recursos limitados: su tamaño de 32M parámetros permite ejecutarlo en CPU o en una única GPU de gama baja, reduciendo el coste de infraestructura frente a rerankers de cientos de millones de parámetros.
- Ordenación de resultados en foros y comunidades técnicas: los resultados en AskUbuntuDupQuestions (MAP 0,5878) y StackOverflowDupQuestions (MAP 0,5110) lo hacen útil para detectar preguntas duplicadas o relacionadas.
- Generación aumentada en entornos con requisitos de latencia estrictos: la cuantización INT8 y ONNX reducen el coste por consulta, adecuado para servicios de búsqueda en tiempo real.
- Reordenamiento con instrucciones: su naturaleza instruction-following permite ajustar el criterio de relevancia en la propia consulta, aunque los resultados en FollowIR son bajos y requieren validación.
- Filtrado en bases de conocimiento científicas: resultados como SciFact (NDCG@10 de 0,7884) y HotpotQA (0,8949) en NanoBEIR indican utilidad en dominios con documentación técnica y preguntas multi-salto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Conjunto / metrica | Valor |
|---|---|
| NanoBEIR-en Macro Average NDCG@10 (BM25 R@100 -> Top-10) | 0,6342 |
| NanoBEIR-en Macro Average MRR@10 | 0,6925 |
| NanoBEIR-en Macro Average MAP | 0,5546 |
| NanoClimateFEVER NDCG@10 | 0,3390 |
| NanoDBPedia NDCG@10 | 0,6254 |
| NanoFEVER NDCG@10 | 0,9245 |
| NanoFiQA2018 NDCG@10 | 0,5124 |
| NanoHotpotQA NDCG@10 | 0,8949 |
| NanoMSMARCO NDCG@10 | 0,6594 |
| NanoNFCorpus NDCG@10 | 0,3049 |
| NanoNQ NDCG@10 | 0,7072 |
| NanoQuoraRetrieval NDCG@10 | 0,9320 |
| NanoSCIDOCS NDCG@10 | 0,3620 |
| NanoArguAna NDCG@10 | 0,6009 |
| NanoSciFact NDCG@10 | 0,7884 |
| NanoTouche2020 NDCG@10 | 0,5942 |
| AskUbuntuDupQuestions MAP@1000 | 0,5878 |
| SciDocsRR MAP@1000 | 0,7495 |
| StackOverflowDupQuestions MAP@1000 | 0,5110 |
| NevIR Paired Accuracy | 0,2249 |
| BuiltBenchReranking MAP@1000 | 0,6600 |
| ColDeRReranking NDCG@10 | 0,2726 |
| ERESSReranking NDCG@5 | 0,7786 |
| Core17InstructionRetrieval p-MRR (FollowIR) | 0,0066 |
| News21InstructionRetrieval p-MRR (FollowIR) | -0,0082 |
| Robust04InstructionRetrieval p-MRR (FollowIR) | -0,0809 |
| HUMECore17InstructionReranking MAP@1000 | 0,9917 |
| HUMENews21InstructionReranking MAP@1000 | 0,9860 |

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 128 MB de pesos (32M parámetros), con decenas o cientos de MB adicionales según el tamaño del lote; ejecuta en CPU de forma viable.
- Con cuantización INT8/ONNX: los pesos se reducen a decenas de MB, lo que facilita despliegues en contenedores pequeños.
- GPU: cabe en cualquier GPU de consumo, incluso integradas; no requiere A100, H100 ni RTX 4090, aunque estas aceleran el procesamiento de lotes grandes.
- Despliegues: sentence-transformers (Python), ONNX Runtime, text-embeddings-inference (endpoints_compatible) y vLLM/llama.cpp/TGI no están confirmados como soportados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CarpChoi/ettin-reranker-32m | 32M | no disponible (long-context) | Apache 2.0 | Hugging Face (108 descargas) | Cross-encoder con INT8/ONNX; solo ingles |
| jhu-clsp/ettin-encoder-32m | 32M | no disponible | no disponible | Hugging Face | Modelo base; encoder, no reranker |
| Otros rerankers tipo BGE/MiniLM | decenas de millones a cientos de millones | variable | variable | Hugging Face | Comparativa cuantitativa no disponible en la información proporcionada |

No se han publicado en la información disponible comparaciones directas con otros rerankers de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no se recomienda para contenido en castellano u otros idiomas.
- Los resultados de instruction-following en FollowIR son muy bajos (p-MRR cercano a cero o negativo en News21 y Robust04), lo que indica que el seguimiento de instrucciones no está resuelto.
- Los benchmarks presentados son declarados por el autor y no están verificados en el Hub.
- Riesgo de alucinación no aplicable en sentido generativo (es un reranker), pero la calibración de probabilidades no está documentada.
- No se dispone de información sobre sesgos, datos de entrenamiento ni longitud de contexto exacta.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación externa aconseja evaluar en tareas propias antes de producción.
- Posible dependencia de la calidad de la primera etapa de recuperación (BM25 o bi-encoder) para obtener candidatos.

## Enlaces

- Hugging Face: https://huggingface.co/CarpChoi/ettin-reranker-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- NanoBEIR: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
