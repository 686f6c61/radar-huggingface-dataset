# kurolace/kurolace-embed-base-zh-v1

## Resumen

Kurolace Embed Base ZH v1 es un modelo de embeddings de frases en chino desarrollado por el autor independiente kurolace, obtenido mediante ajuste fino del conocido BAAI/bge-base-zh-v1.5 (arquitectura BERT de 102.267.648 parámetros). Su objetivo no es la generación de texto, sino producir representaciones vectoriales de 768 dimensiones optimizadas para recuperación semántica en el contexto específico de memoria a largo plazo de asistentes conversacionales y diálogo empático en chino.

La propuesta diferencial es el despliegue en dispositivo: el autor publica tres formatos de pesos (PyTorch FP32, ONNX FP16 y ONNX QAT-INT8) pensados para ejecutar la recuperación vectorial en CPU de móvil sin depender de una base de datos vectorial en la nube. El modelo INT8 ocupa 98 MB y, según la model card, procesa una consulta en unos 10 ms en una CPU de cuatro hilos.

El ajuste se orienta a dominios donde los embeddings genéricos rinden peor: conversaciones naturales, soporte emocional, preguntas psicológicas y asociación de contexto en diálogos multi-turno. La licencia es Apache-2.0, aunque el propio autor advierte de que la procedencia de los conjuntos de datos académicos empleados debe verificarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), derivado de BAAI/bge-base-zh-v1.5 |
| Parametros totales | 102.267.648 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base bge-base-zh-v1.5 admite 512 tokens; la model card no lo especifica para este ajuste) |
| Tipos de cuantizacion | FP32 (safetensors), ONNX FP16, ONNX QAT-INT8 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |
| Dimension del embedding | 768 |
| Tamano del repo | 0,7 GB |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-base-zh-v1.5, un encoder BERT de 12 capas y 768 dimensiones ocultas, y se ajusta como modelo de similitud de frases. La representación se obtiene tomando el token `[CLS]` (`last_hidden_state[:, 0, :]`) y aplicando normalización L2, tal como indica la model card para el uso con ONNX Runtime sin PyTorch.

El entrenamiento combina destilación desde dos profesores de reranking: Qwen/Qwen3-Reranker-4B y BAAI/bge-reranker-v2-m3. Además, según la model card, se incorporaron conjuntos de datos académicos chinos públicos: NaturalConv, SoulChat, PsyQA, LCQMC y LCCC. El autor menciona explícitamente el uso de cuantización consciente del entrenamiento (QAT) para producir la variante INT8, de modo que la pérdida de precisión respecto a FP16 sea reducida. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta de las mezclas.

## Capacidades

- Generación de embeddings de frases en chino para similitud semántica y recuperación densa.
- Extracción de características (`feature-extraction`) y uso directo con `sentence-transformers`.
- Recuperación de memoria a largo plazo en asistentes conversacionales: el benchmark "Future Dialogue Ctx R@1 / R@5" evalúa la capacidad de recuperar contexto relevante de conversaciones previas.
- Asociación semántica en diálogo empático y de soporte emocional (evaluado sobre SoulChat).
- Recuperación sobre preguntas psicológicas (PsyQA) y conversaciones naturales (NaturalConv).
- Detección de similitud de pares de frases (LCQMC, medida con AUC).
- Inferencia sin PyTorch mediante ONNX Runtime, incluida ejecución en CPU de Android.
- No soporta tool calling, agentes, visión ni audio: es un modelo de embeddings, no generativo.

## Casos de uso

- Memoria a largo plazo en asistentes de acompañamiento: el modelo indexa fragmentos de conversaciones pasadas y recupera los más relevantes para el turno actual; sus resultados en Future Dialogue Ctx (R@1 de 53,8 % en INT8 y 57,7 % en FP16) lo hacen adecuado para este escenario concreto.
- RAG en chino sobre documentación interna: se generan embeddings de los fragmentos y de la consulta para recuperación densa; el ajuste sobre LCQMC y NaturalConv respalda la similitud de pares y la recuperación conversacional.
- Búsqueda semántica en aplicaciones móviles offline: la variante ONNX QAT-INT8 de 98 MB permite ejecutar la recuperación en la CPU del teléfono sin enviar datos a la nube, con latencia declarada de unos 10 ms por consulta en cuatro hilos.
- Deduplicación y agrupación de mensajes: la similitud coseno entre embeddings permite detectar mensajes repetidos o casi idénticos en foros y chats.
- Moderación y triaje de consultas de salud mental: el rendimiento en PsyQA (R@1 de 80,7 % en INT8 y 82,7 % en FP16) permite enrutar consultas a recursos adecuados, siempre con supervisión humana.
- Pipeline de recuperación en dos etapas: combinado con el reranker `kurolace-reranker-tiny-zh-v1`, la model card reporta mejoras adicionales (R@1 de 37,0 % en NaturalConv y 61,5 % en Future Dialogue Ctx), útil en sistemas de búsqueda donde la precisión final importa.
- Extracción de temas y clustering de conversaciones: los embeddings de 768 dimensiones sirven para agrupar conversaciones por temática en herramientas de analítica.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en CPU con ONNX):

| Modelo | NaturalConv R@1 | SoulChat R@1 | PsyQA R@1 | LCQMC AUC | Future Dialogue Ctx R@1 / R@5 | FP Gate ROC-AUC |
|---|---|---|---|---|---|---|
| BAAI/bge-base-zh-v1.5 (INT8) | 24,7 % | 13,7 % | 69,3 % | 0,9248 | 46,2 % / 73,1 % | 0,8456 |
| kurolace-embed-base-zh-v1 (QAT-INT8, 98 MB) | 34,3 % | 16,0 % | 80,7 % | 0,9223 | 53,8 % / 80,8 % | 0,9107 |
| kurolace-embed-base-zh-v1 (FP16, 194 MB) | 31,3 % | 17,0 % | 82,7 % | 0,9250 | 57,7 % / 84,6 % | 0,9233 |
| + 3B-Sent + kurolace-reranker-tiny-zh-v1 | 37,0 % | 20,0 % | 84,3 % | no disponible | 61,5 % / 84,6 % | 0,9426 |

No se han publicado resultados de benchmarks estándar de la comunidad (MTEB, C-MTEB) en la información disponible.

## Requisitos de hardware

- Inferencia FP32 (safetensors): unos 390 MB de pesos; con activaciones, alrededor de 0,5-1 GB de VRAM/RAM.
- Inferencia ONNX FP16: 194 MB de pesos; apto para CPU de PC, Mac o servidor, y para GPU con soporte de FP16.
- Inferencia ONNX QAT-INT8: 98 MB de pesos; diseñado para CPU de Android y dispositivos móviles.
- GPU: cualquier GPU moderna sirve para este tamaño; una RTX 4090, A100 o H100 ejecutan el modelo con holgura, aunque no son necesarias para el caso de uso previsto.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU con suficiente RAM compartida.
- Opciones de despliegue: `sentence-transformers` con PyTorch, ONNX Runtime (recomendado para móvil), Text Embeddings Inference (el tag `text-embeddings-inference` está presente) y `endpoints_compatible`.
- Latencia declarada: aproximadamente 10 ms por consulta con la variante INT8 en CPU de cuatro hilos. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kurolace-embed-base-zh-v1 | 102,3 M | no disponible (base de 512) | zh | Apache-2.0 | Ajuste para memoria conversacional; variantes ONNX INT8/FP16 |
| BAAI/bge-base-zh-v1.5 | 102,3 M | 512 | zh | MIT | Modelo base; menor rendimiento en los benchmarks del autor |
| kurolace-embed-small-zh-v1 | no disponible | no disponible | zh | no disponible | Versión ligera de 23 MB del mismo autor |
| kurolace-reranker-tiny-zh-v1 | no disponible | no disponible | zh | no disponible | Reranker de 23 MB, complementario |

No se dispone de comparación con otros modelos de embeddings chinos (por ejemplo, variantes de BGE-M3 o text2vec) en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo chino; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo: los conjuntos de datos de entrenamiento (PsyQA, SoulChat, LCCC) pueden introducir sesgos propios del dominio psicológico y del diálogo chino de internet.
- La recuperación semántica puede devolver fragmentos plausibles pero irrelevantes; en aplicaciones de salud mental es imprescindible la revisión humana.
- Licencia Apache-2.0, pero el autor advierte de que la procedencia de los datasets académicos debe verificarse antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay validación independiente de los resultados reportados.
- La longitud de contexto no se especifica en la model card; se asume la del modelo base (512 tokens), lo que limita el tamaño de los fragmentos indexados.
- El benchmark FP Gate ROC-AUC sugiere una tarea de clasificación auxiliar no descrita en detalle; su significado exacto no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kurolace/kurolace-embed-base-zh-v1
- Repositorio del proyecto: https://github.com/bxybfy-hash/kurolace-memory-models
- Modelo base: https://huggingface.co/BAAI/bge-base-zh-v1.5
- Profesor de destilación 1: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Profesor de destilación 2: https://huggingface.co/BAAI/bge-reranker-v2-m3
