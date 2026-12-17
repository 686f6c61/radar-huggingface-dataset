# encoder-lab/mmarco-mMiniLMv2-L12-H384-v1-onnx-q8

## Resumen

`encoder-lab/mmarco-mMiniLMv2-L12-H384-v1-onnx-q8` es una exportación a ONNX con cuantización dinámica INT8 del cross-encoder `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, un modelo de reranking de pasajes basado en la arquitectura mMiniLMv2 (familia MiniLM derivada de XLM-RoBERTa, 12 capas y dimensión oculta 384). El modelo original está entrenado para la tarea de reordenar documentos recuperados en sistemas de búsqueda y recuperación de información multilingüe (MMARCO), y esta variante lo empaqueta para inferencia en navegador mediante `@huggingface/transformers` (Transformers.js).

El problema que resuelve es la reordenación (reranking) de candidatos devueltos por un retriever de primera etapa, asignando una puntuación de relevancia a cada par consulta-pasaje. Su relevancia ahora radica en que permite ejecutar ese reranking íntegramente en el cliente (navegador o Node.js) sin servidor, gracias a la cuantización INT8 que reduce el artefacto a 113,16 MB con una fidelidad muy alta respecto al modelo en FP32 (MAE de logits de 0,1034 y correlación de Pearson de 0,99944).

El repositorio tiene un tamaño de 0,1 GB, licencia Apache 2.0 y está publicado por EncoderLab como parte de su Retrieval Playground interactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mMiniLMv2, derivado de XLM-RoBERTa), 12 capas, dimensión oculta 384 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámico per-channel (q8, AVX2) mediante `optimum.onnxruntime` |
| Idiomas soportados | no disponible (el modelo base mMARCO está orientado a multilingüe, pero la ficha no detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 113,16 MB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en mMiniLMv2-L12-H384, una variante compacta de MiniLM con 12 capas y dimensión oculta 384, derivada de la familia XLM-RoBERTa. Al ser un cross-encoder, procesa conjuntamente la consulta y el pasaje candidato como un par de secuencias y produce un logit de relevancia por par, en lugar de generar representaciones independientes como haría un bi-encoder.

El modelo base `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` fue entrenado sobre el conjunto de datos MMARCO (Multilingual MS MARCO) para la tarea de reranking multilingüe. Esta variante concreta no ha sido reentrenada: es una conversión a ONNX con cuantización dinámica INT8 realizada con `optimum.onnxruntime`. La fidelidad respecto al modelo original en FP32 se documenta con un MAE de logits de 0,1034 y una correlación de Pearson de 0,99944. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de pares consulta-pasaje para reranking en recuperación de información.
- Puntuación de relevancia (logit) para cada par (query, passage).
- Ejecución en navegador y en JavaScript/TypeScript mediante `@huggingface/transformers` (Transformers.js).
- Inferencia en cliente sin servidor gracias al formato ONNX cuantizado INT8.
- Soporte multilingüe heredado del modelo base mMARCO (la ficha no detalla los idiomas concretos).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Reranking en búsqueda web del lado del cliente: el modelo puntúa los pasajes candidatos devueltos por un retriever y los reordena por relevancia directamente en el navegador, eliminando la necesidad de un servidor de inferencia.
- Búsqueda semántica en aplicaciones offline o de privacidad: al ejecutarse en el cliente, los datos de consulta no salen del dispositivo, lo que resulta adecuado para aplicaciones con requisitos de privacidad estrictos.
- Playground interactivo de recuperación: EncoderLab lo utiliza en su Retrieval Playground para demostrar reranking en vivo con modelos de 113 MB.
- Asistentes de documentación y bases de conocimiento locales: integrado en extensiones de navegador o aplicaciones Electron para reordenar resultados de búsqueda sobre documentación técnica.
- Sistemas de preguntas y respuestas extractivas: como segunda etapa de un pipeline de QA, seleccionando el pasaje más relevante antes de extraer la respuesta.
- Prototipado rápido de pipelines RAG en JavaScript: permite validar la calidad de un reranker sin desplegar infraestructura de GPU ni servidores Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la fidelidad de la cuantización frente al modelo FP32: MAE de logits de 0,1034 y correlación de Pearson de 0,99944.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ONNX INT8 ocupa 113,16 MB, por lo que la huella en memoria es reducida y apta para CPU y navegador.
- GPU recomendadas: no aplica de forma específica; el modelo está pensado para ejecución en CPU (AVX2) y en navegador.
- Cabe en GPU consumer: sí, con un consumo de memoria muy bajo (del orden de cientos de MB incluyendo tokenizador y buffers).
- Opciones de despliegue: `@huggingface/transformers` (Transformers.js) en navegador o Node.js; ONNX Runtime; cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| encoder-lab/mmarco-mMiniLMv2-L12-H384-v1-onnx-q8 | no disponible (12 capas, dim. 384) | no disponible | Reranking (cross-encoder) | Apache 2.0 | Hugging Face, ONNX INT8 |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | no disponible (12 capas, dim. 384) | no disponible | Reranking (cross-encoder) | Apache 2.0 | Hugging Face, PyTorch |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | no disponible (6 capas) | no disponible | Reranking (cross-encoder) | Apache 2.0 | Hugging Face, PyTorch |

La diferencia principal frente al modelo base es el formato (ONNX INT8 frente a PyTorch FP32) y el objetivo de despliegue (navegador frente a servidor). Frente a alternativas como `ms-marco-MiniLM-L-6-v2`, el modelo mMARCO está orientado a multilingüe y tiene 12 capas frente a 6.

## Limitaciones y advertencias

- Es un modelo de clasificación de pares, no generativo: no puede usarse para generar texto, responder preguntas ni ejecutar agentes.
- La cuantización INT8 introduce una pequeña degradación en los logits (MAE de 0,1034), aunque la correlación con FP32 es muy alta (0,99944).
- No se detalla la lista de idiomas soportados en la ficha; el soporte multilingüe se hereda del modelo base mMARCO pero no está verificado aquí.
- No se dispone de información sobre sesgos, riesgo de alucinación (limitado al ser un clasificador) ni longitud máxima de contexto.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.
- Al ser una conversión de terceros (EncoderLab), la responsabilidad sobre los pesos y la arquitectura recae en los autores originales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/encoder-lab/mmarco-mMiniLMv2-L12-H384-v1-onnx-q8
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- EncoderLab Retrieval Playground: https://encoderlab.dev/playground
- Sitio de EncoderLab: https://encoderlab.dev/
