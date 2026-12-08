# listeningpost/LP-Decision-400M

## Resumen

LP-Decision-400M es un modelo derivado del encoder ModernBERT Ettin-400M (395 millones de parámetros) publicado por Listening Post como release de investigación y comunidad. No se trata de un modelo entrenado desde cero, sino de una composición en el espacio de pesos (Weight-Space Programming) que combina vectores de tarea de varios modelos de 400M sobre el checkpoint base fastino/GLiDE-0.4B, sin ningún paso de entrenamiento con gradiente. El objetivo es mejorar la capacidad de decisión de un modelo pequeño en tareas de selección múltiple y juicio, manteniendo intactos el cabezal de lectura de 255 vías y los embeddings del modelo original.

El modelo está pensado para el benchmark Decision Index 0.3, un conjunto de 140.620 filas que evalúa conocimiento, lenguaje, recuperación, uso de herramientas y juicio. Según la model card, LP-Decision-400M alcanza 51,75 en el índice público (frente a 51,10 de GLiDE 0.4B) con una latencia de 13,43 ms p50 en una RTX PRO 6000 y 1,85 GiB de VRAM, lo que lo sitúa como una alternativa de muy bajo coste para clasificación y decisión dentro de la franja de hasta 500M parámetros.

Su relevancia actual reside en dos factores: por un lado, demuestra que la composición de vectores de tarea con preservación de norma puede mejorar un modelo sin reentrenar; por otro, su licencia combinada (Fastino Community + CC-BY-NC-4.0) lo restringe estrictamente a investigación y benchmarking no comercial, lo que limita su adopción en producción pese a su eficiencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), basado en jhu-clsp/ettin-encoder-400m |
| Parametros totales | 394.781.696 (395M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, probablemente fp32/fp16) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | fastino-community-and-cc-by-nc-4.0 (uso no comercial, investigación y benchmarking) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura ModernBERT del encoder Ettin-400M (28 capas, 395M parámetros) y hereda el checkpoint fastino/GLiDE-0.4B, que conserva un cabezal de lectura de 255 vías y sus embeddings originales. Sobre esa base se aplica Weight-Space Programming: se calculan vectores de tarea de amber-0.4b-v2, crivo-prumo-400m y crivo-400m relativos a cross-encoder/ettin-reranker-400m-v1 y se combinan sobre las 112 matrices 2D de MLP y atención (112/112) con alpha=0,50, mlp=1,0, attn=0,45, filtro no opuesto y preservación de la norma de Frobenius. No hay entrenamiento con gradiente ni ajuste fino supervisado en ninguna fase.

La segunda innovación es el Uncertainty-Gated Option-Order Reversal: en preguntas de selección múltiple con confianza inicial inferior a 0,85, el modelo ejecuta una segunda pasada con el orden de opciones invertido y promedia las probabilidades (tta_orders=2, tta_rev_thresh=0,85). La selección de la variante se hizo sobre DEV-24 y se verificó en 25.000 filas con cero olvido en las cinco áreas y los 37 benchmarks antes de lanzar la suite oficial completa de 140.620 filas. No se especifican datos de entrenamiento adicionales, número de tokens ni composición del dataset, ya que el proceso es de composición de pesos y no de preentrenamiento.

## Capacidades

- Clasificación y decisión en preguntas de selección múltiple, con énfasis en tareas de juicio y uso de herramientas.
- Recuperación y ranking dentro de pipelines de retrieval, heredado del encoder Ettin y del reranker de referencia.
- Evaluación de conocimiento factual y comprensión lingüística en el marco del Decision Index 0.3.
- Segunda pasada con reversión de opciones para preguntas de baja confianza (umbral 0,85), que actúa como mecanismo interno de calibración.
- Inferencia de muy baja latencia en GPU (13,43 ms p50, 27,36 ms de media por consulta con la doble pasada).
- No dispone de generación de texto libre, tool calling explícito, capacidades de agente multi-paso ni multimodalidad; es un encoder de decisión, no un modelo generativo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías y prioridades a incidencias en milisegundos gracias a su latencia p50 de 13,43 ms, adecuado para colas de alta concurrencia en las que un LLM generativo resultaría sobredimensionado.
- Reranking en pipelines de búsqueda: al derivar de Ettin y de un reranker de 400M, puede reordenar candidatos recuperados por un motor BM25 o un bi-encoder, mejorando la precisión de la recuperación con un coste de VRAM de 1,85 GiB.
- Evaluación automática de respuestas: útil para puntuar opciones en exámenes, encuestas o formularios con selección múltiple, aprovechando la reversión de opciones para reducir el sesgo posicional.
- Moderación y triaje de contenido: clasificación de textos en categorías predefinidas dentro de un sistema de revisión, con la ventaja de que el modelo es determinista y no genera texto libre.
- Benchmarking de investigación: reproducción del Decision Index 0.3 con el comando documentado en la model card, útil para comparar técnicas de composición de pesos frente a ajuste fino convencional.
- Filtrado previo en sistemas RAG: selección de los pasajes más relevantes antes de pasarlos a un LLM generativo, reduciendo el contexto enviado y el coste por consulta.
- Investigación sobre calibración: el mecanismo de reversión de opciones y el umbral de confianza sirven como caso de estudio para medir sesgos de orden en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el Decision Index 0.3 (140.620 filas, cobertura 100%):

| Metrica | LP-Decision-400M | GLiDE 0.4B | Delta |
|---|---:|---:|---:|
| Public Decision Index 0.3 | 51,75 | 51,10 | +0,65 |
| Raw Index | 64,23 | no disponible | — |
| Knowledge | 25,15 | 24,75 | +0,40 |
| Language | 57,55 | 57,51 | +0,04 |
| Retrieval | 58,95 | 58,57 | +0,38 |
| Tools | 75,14 | 73,07 | +2,07 |
| Judgment (Arts) | 48,31 | 47,50 | +0,81 |
| Latencia RTX PRO 6000 (bs=1) | 13,43 ms p50 / 27,36 ms media / 23,23 ms p80 | no disponible | — |
| VRAM | 1,85 GiB | no disponible | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,85 GiB en fp32/fp16 según la medición oficial en RTX PRO 6000 con batch size 1.
- GPU recomendadas: RTX PRO 6000 (medición oficial), A100, H100 para despliegues con mayor concurrencia; cualquier GPU consumer con al menos 4 GB de VRAM debería poder alojar el modelo.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes con 8 GB o más.
- Opciones de despliegue: al ser un encoder ModernBERT en safetensors, es compatible con Hugging Face Transformers, Text Embeddings Inference (TEI) y ONNX Runtime; no se documenta soporte específico para vLLM, llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput: 13,43 ms p50 y 27,36 ms de media por consulta con la doble pasada activada; el throughput agregado no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LP-Decision-400M | 395M | no disponible | 51,75 | Fastino Community + CC-BY-NC-4.0 | Hugging Face |
| fastino/GLiDE-0.4B | 394,8M | no disponible | 51,10 | Fastino Community | Hugging Face |
| jhu-clsp/ettin-encoder-400m | 395M | no disponible | no disponible | MIT | Hugging Face |
| MLukauskas/amber-0.4b-v2 | ~400M | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a los modelos de la misma familia y franja de parámetros, ya que no se dispone de resultados del Decision Index para los checkpoints intermedios. Frente a GLiDE 0.4B, la mejora es de +0,65 puntos globales, con el mayor avance en la categoría Tools (+2,07). Ettin-encoder-400m, con licencia MIT, es la alternativa más permisiva para uso comercial, aunque no se han publicado sus resultados en este índice.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la combinación Fastino Community + CC-BY-NC-4.0 impide el uso en producción comercial, publicidad o servicios de pago.
- Es un encoder de decisión, no un modelo generativo: no produce texto libre ni admite instrucciones en lenguaje natural fuera del formato de selección múltiple.
- Riesgo de alucinación bajo en generación (no genera), pero posible sobreconfianza en clasificaciones: el umbral de 0,85 para la doble pasada no garantiza calibración perfecta en dominios alejados del benchmark.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de checkpoints comunitarios, puede heredar sesgos de los datasets originales de Ettin y de los modelos de tarea.
- Idiomas soportados no especificados: no se puede asumir cobertura multilingüe más allá de la del encoder base.
- Longitud de contexto no documentada: conviene verificar el máximo de tokens del encoder Ettin antes de usarlo con documentos largos.
- Dependencia del benchmark: las mejoras se han medido exclusivamente en el Decision Index 0.3; el rendimiento en tareas fuera de esa distribución no está validado.
- Reproducibilidad: requiere el motor decision_index_engine y el comando documentado; no es un pipeline estándar de Transformers sin adaptación.
- El modelo tiene 46 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/LP-Decision-400M
- Resultados del benchmark: https://huggingface.co/datasets/listeningpost/decision-index-results
- Modelo base GLiDE-0.4B: https://huggingface.co/fastino/GLiDE-0.4B
- Encoder Ettin-400M: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Reranker de referencia: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
- Modelo de tarea amber-0.4b-v2: https://huggingface.co/MLukauskas/amber-0.4b-v2
- Modelo de tarea crivo-400m: https://huggingface.co/tardellirs/crivo-400m
- Modelo de tarea crivo-prumo-400m: https://huggingface.co/tardellirs/crivo-prumo-400m
