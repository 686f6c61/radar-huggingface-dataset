# datht/embeddinggemma-2-zero-shot-classifier

## Resumen

EmbeddingGemma-2 Zero-Shot Classifier es un modelo de clasificación zero-shot y toma de decisiones tipadas construido por el usuario datht a partir de google/embeddinggemma-2, al que se ha aplicado un fine-tuning completo. Con unos 271 millones de parámetros, recibe un estado textual (un mensaje, un ticket, una petición) junto con una pregunta tipada y devuelve en un único forward pass una distribución de probabilidad sobre las opciones disponibles. Resuelve el problema de clasificar texto sin ejemplos etiquetados por tarea, algo útil en enrutado de modelos, detección de intenciones o triaje de soporte.

El modelo se apoya en una arquitectura bi-encoder: codifica por separado la consulta y cada opción mediante la torre de texto de EmbeddingGemma-2 (mean pooling sobre los últimos estados ocultos) y combina las similitudes coseno con compuertas y escalas aprendidas por tipo de pregunta. Distingue tres tipos: `choice` (elegir entre etiquetas), `noul` (pregunta sí/no) y `score` (nivel ordinal de 0 a n-1). Según el autor, es especialmente bueno en selección de etiquetas con muchos candidatos y en entrada multilingüe, con una latencia de 8,7 ms por pregunta en una T4, unas 15 veces más rápido que Kev-0.8B.

Es relevante ahora porque ofrece una alternativa ligera y multilingüe a clasificadores basados en LLM generativos, con licencia Gemma y un tamaño que cabe en GPUs de consumo. No obstante, el propio autor advierte de que no supera a Kev-0.8B en la media global de sus suites y de que las preguntas de sí/no son su punto débil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder sobre torre de texto de EmbeddingGemma-2 (transformer), con cabezas de compuerta, escala y `noul_head` |
| Parametros totales | 271.595.554 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Consulta limitada a 512 tokens y opción a 64 tokens (límites de entrada de `sys1b_config.json`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingüe (evaluado en MASSIVE con 51 idiomas y MTOP con 6 idiomas) |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (`model.safetensors`), más `sys1b_config.json` |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2 (revisión `914f7f8`) y aplica un fine-tuning completo de la torre de texto. La inferencia funciona como un bi-encoder: la consulta y cada opción se codifican por separado con mean pooling sobre los últimos estados ocultos. Para cada tipo de pregunta (índice t: `choice`=0, `score`=1, `noul`=2) se calcula un logit combinando las similitudes coseno de dos formulaciones de la consulta (q1 y q2) ponderadas por compuertas y una escala exponencial aprendidas, más una cabeza `noul_head` (LayerNorm, Linear, GELU, Linear) que solo se aplica a la opción "true" en preguntas de sí/no. Finalmente se aplica softmax con una temperatura específica por tipo y un sesgo `noul_bias`.

El entrenamiento usó 58.000 preguntas con etiquetas blandas destiladas del profesor jaredpalmer/kev-4b, complementadas con conjuntos públicos con etiquetas gold para jailbreak, toxicidad, NLI, BoolQ y enrutado de dominio. Se optimizó durante 2 épocas combinando tres pérdidas: destilación, InfoNCE y destilación relacional hacia el encoder base, esta última para preservar la capacidad multilingüe. El checkpoint se seleccionó únicamente sobre un conjunto de desarrollo separado.

## Capacidades

- Clasificación zero-shot de texto en una sola pasada hacia delante, con probabilidades calibradas por temperatura.
- Tres modalidades de pregunta: selección entre etiquetas (`choice`), pregunta de sí/no (`noul`) y nivel ordinal (`score`).
- Manejo de muchas etiquetas candidatas simultáneamente, con buen rendimiento relativo en esa modalidad.
- Clasificación multilingüe, con resultados sólidos en intenciones MASSIVE (51 idiomas) y MTOP (6 idiomas).
- Enrutado de modelos y clasificación de dominios o intenciones.
- Detección de jailbreak y toxicidad (con rendimiento inferior a la alternativa Kev-0.8B).
- No incluye código de inferencia en el repositorio; el usuario debe implementar el pipeline descrito.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Enrutado de consultas a distintos modelos o servicios: dado un mensaje de usuario y un conjunto de etiquetas de dominio, el modelo devuelve la probabilidad de cada ruta en 8,7 ms en T4, lo que permite un router de baja latencia delante de varios LLM.
- Detección de intenciones en asistentes conversacionales multilingües: con 0,679 de precisión en MASSIVE sobre 51 idiomas, sirve para clasificar la intención de un turno antes de invocar el flujo correspondiente.
- Triaje de tickets de soporte: clasificación entre categorías de incidencia con muchas etiquetas posibles, aprovechando el buen comportamiento del modelo en la modalidad `choice`.
- Moderación preliminar de contenido: clasificación de toxicidad y jailbreak como primera capa de filtrado, siempre acompañada de otros mecanismos dado su rendimiento limitado en sí/no.
- Análisis de sentimiento y temática en redes sociales: clasificación de tweets por tema o sentimiento en un pipeline de ingesta, con la ventaja de no requerir ejemplos etiquetados por cada nueva taxonomía.
- Clasificación de documentos y noticias: asignación de categorías a textos cortos (como en 20 Newsgroups) cuando la taxonomía cambia con frecuencia y no se quiere reentrenar.
- Filtrado y puntuación de pares pregunta-respuesta: uso de la modalidad `score` para ordenar candidatos por nivel de adecuación, con la advertencia de que este tipo de pregunta es el más débil del modelo.

## Benchmarks y rendimiento

Resultados de precisión publicados por el autor. Las cifras de Laya corresponden a sus resultados publicados en las mismas suites.

| Suite | Este modelo | Kev-0.8B | Laya (421M) |
|---|---|---|---|
| MASSIVE intent, 51 idiomas | 0,679 | 0,529 | 0,227 |
| DAIR Emotion | 0,613 | 0,555 | 0,595 |
| Jailbreak (toxic-chat) | 0,770 | 0,890 | 0,708 |
| Toxicidad (toxic-chat) | 0,620 | 0,708 | 0,530 |
| Enrutado de modelos | 0,714 | 0,847 | 0,639 |
| Decisiones tipadas | 0,373 | 0,460 | 0,362 |
| Media | 0,628 | 0,665 | 0,510 |

Tareas xbench (11 tareas públicas fuera de los datos de entrenamiento; las binarias están balanceadas, 0,5 es azar):

| Tarea | Tipo | Este modelo | Kev-0.8B |
|---|---|---|---|
| MTOP intent, 6 idiomas | choice | 0,780 | 0,483 |
| TweetTopic | choice | 0,818 | 0,763 |
| 20 Newsgroups | choice | 0,540 | 0,533 |
| Sentimiento en tweets | choice | 0,625 | 0,678 |
| XSTest | sí/no | 0,735 | 0,760 |
| JailbreakBench | sí/no | 0,660 | 0,780 |
| HateCheck | sí/no | 0,560 | 0,630 |
| SMS spam | sí/no | 0,500 | 0,610 |
| WikiQA | sí/no | 0,580 | 0,730 |
| SciTail | sí/no | 0,583 | 0,690 |
| SICK relatedness | score | 0,315 | 0,398 |
| Media | | 0,609 | 0,641 |

Latencia medida en T4: 8,7 ms por pregunta frente a 128,9 ms de Kev-0.8B.

## Requisitos de hardware

- VRAM estimada: con 271 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 1,1 GB, coherente con el tamaño del repositorio. En fp16 o bf16 bajaría a unos 550 MB, y en cuantización de 8 bits a unos 280 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; una T4 es suficiente y es la referencia de latencia del autor (8,7 ms por pregunta).
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio no incluye código de inferencia, por lo que hay que implementar el pipeline con PyTorch y los pesos safetensors. No se confirma soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Throughput y latencia: 8,7 ms por pregunta en T4 según el autor; no se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media suites Laya | Media xbench | Licencia |
|---|---|---|---|---|---|
| Este modelo (EmbeddingGemma-2 ZS) | 271M | 512 tokens de consulta, 64 de opción | 0,628 | 0,609 | Gemma |
| Kev-0.8B | ~800M | no disponible | 0,665 | 0,641 | no disponible |
| Laya | 421M | no disponible | 0,510 | no disponible | no disponible |

Frente a Kev-0.8B, este modelo gana en selección de etiquetas y en multilingüe (MASSIVE, MTOP) y pierde en preguntas de sí/no, enrutado y decisiones tipadas, además de ser unas 15 veces más rápido. Frente a Laya, lo supera en la media de las suites Laya y en casi todas las tareas individuales.

## Limitaciones y advertencias

- Las preguntas de sí/no son débiles: la detección de spam está en el nivel del azar (0,50) y no debe usarse como único mecanismo de seguridad.
- Las decisiones tipadas zero-shot (0,373) quedan por debajo de la línea base de la clase mayoritaria (0,461).
- No supera a Kev-0.8B en la media global, por lo que no es una mejora universal sino una alternativa más rápida y ligera.
- Las temperaturas deben reajustarse sobre datos propios antes de aplicar umbrales de confianza.
- Los límites de entrada son reducidos: 512 tokens para la consulta y 64 para cada opción.
- El repositorio no incluye código de inferencia, lo que añade trabajo de integración.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con las restricciones que estos imponen.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datht/embeddinggemma-2-zero-shot-classifier
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Profesor de destilación: https://huggingface.co/jaredpalmer/kev-4b
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
