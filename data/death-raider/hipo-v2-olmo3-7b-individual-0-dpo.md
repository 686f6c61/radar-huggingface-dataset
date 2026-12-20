# Death-Raider/HiPO-v2-Olmo3-7B-individual-0-DPO

## Resumen

HiPO-v2-Olmo3-7B-individual-0-DPO es un checkpoint de investigación publicado por el usuario Death-Raider como parte de una serie de diez modelos entrenados para HiPO (Hierarchical Preference Optimization), un método descrito en el preprint arXiv 2604.20140 con código asociado en el repositorio Death-Raider/MetaCognition. El modelo parte de allenai/Olmo-3-7B-Instruct-SFT y aplica una única ronda de DPO sobre respuestas completas, sin descomponer la pérdida por segmentos.

Se trata de un modelo de 7.298.011.136 parámetros (aproximadamente 7,3 mil millones) en formato safetensors, con licencia Apache 2.0 y soporte exclusivo para inglés. No es un asistente de propósito general: es un punto de control experimental cuyo objetivo es medir el efecto de una optimización de preferencias sobre un modelo base ya ajustado con SFT, con resultados de evaluación publicados de forma transparente, incluidas las métricas desfavorables.

Su relevancia radica en que documenta de forma reproducible un caso de estudio sobre DPO aplicado a dominios matemáticos con segmentación explícita de la respuesta (Rq, Mt, Ra) y muestra empíricamente que el ajuste de preferencias puede degradar el rendimiento respecto al modelo de partida en la evaluación principal, un hallazgo útil para quien diseñe pipelines de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de OLMo 3, familia olmo3 de AllenAI); detalles internos no disponibles |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión completa; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de allenai/Olmo-3-7B-Instruct-SFT, un transformer denso de aproximadamente 7,3 mil millones de parámetros. No se proporcionan en la información disponible detalles sobre número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto máxima del modelo base.

El entrenamiento consiste en una única etapa de DPO (Direct Preference Optimization) con β = 0,2 aplicada a la respuesta completa, con pesos de pérdida Rq/Mt/Ra/full = 0,0/0,0/0,0/1,0, es decir, sin descomposición por segmentos. El modelo de referencia congelado es el propio allenai/Olmo-3-7B-Instruct-SFT. Los datos son 1.995 pares de preferencia (más 399 reservados para validación) de preguntas matemáticas, donde cada respuesta se divide en tres segmentos: Rq (pregunta reformulada), Mt (método o razonamiento) y Ra (respuesta), con versión elegida y rechazada de cada uno. Una auditoría posterior estima que entre el 10 % y el 15 % de las filas emparejan una consulta con la respuesta de otra pregunta distinta. El entrenamiento usó batch de 4, hasta 5 épocas por etapa, plantilla de chat y tasa de aprendizaje 1e-06; se conservó la época 5, con pérdida de validación de 0,069 (frente a 0,080, 0,073, 0,071 y 0,071 en las épocas 1 a 4). La pérdida de validación por segmento en la época conservada fue Rq 0,155, Mt 0,321, Ra 0,605 y full 0,069. Las etiquetas de segmento no intervienen en ningún término de pérdida.

## Capacidades

- Generación de texto en inglés con plantilla de conversación.
- Razonamiento matemático en formato estructurado Rq/Mt/Ra cuando se le solicita explícitamente.
- Resolución de problemas de aritmética y matemáticas de nivel escolar y de competición (GSM8K, MATH-500, Gaokao-2023-EN, MinervaMath, AIME-24).
- Seguimiento de instrucciones de formato, incluyendo cadenas de pensamiento y reflexión, con eficacia variable según el prompt.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento interno con etiquetas think.
- Capacidad multilingüe limitada al inglés (etiqueta de idioma `en`).
- Generación de respuestas largas: mediana de 866 caracteres en la evaluación con prompt few-shot.

## Casos de uso

- Investigación en alineamiento y optimización de preferencias: el checkpoint sirve como punto de comparación controlado frente a otros miembros de la serie HiPO (Rq-only, Mt-only, Ra-only y las cinco etapas secuenciales) para aislar el efecto de aplicar DPO solo a la respuesta completa.
- Reproducción de experimentos de DPO: permite replicar el protocolo descrito en el paper (β = 0,2, batch 4, tasa 1e-06, selección de época por pérdida de validación) y verificar los resultados publicados.
- Análisis de degradación por ajuste de preferencias: útil para estudiar por qué un modelo afinado con DPO puede rendir por debajo de su base en evaluación few-shot (43,1 frente a 48,9), un fenómeno relevante para el diseño de pipelines de alineamiento.
- Evaluación de formatos estructurados de respuesta: el modelo produce el formato Rq/Mt/Ra en el 96,7 % de las respuestas con prompt few-shot, lo que permite estudiar la adherencia a plantillas y su relación con la precisión.
- Estudio de robustez ante prompts: los datos publicados sobre el prompt socrático (120 de 430 respuestas copian las líneas de marcador del prompt) sirven para investigar fallos de seguimiento de instrucciones en modelos pequeños.
- Docencia y experimentación en modelos de lenguaje: como modelo de 7,3 mil millones de parámetros con licencia Apache 2.0, puede ejecutarse en hardware de consumo para prácticas de ajuste fino y evaluación.

## Benchmarks y rendimiento

Evaluación sobre 430 preguntas: las 100 primeras de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, más las 30 de AIME-24. Decodificación greedy, 1.024 tokens nuevos, plantilla de chat, una semilla. La precisión usa un re-evaluador (math_verify más comprobación numérica de la respuesta final).

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Ejemplos resueltos few-shot (evaluación principal) | 78,0 | 64,0 | 38,0 | 29,0 | 6,7 | 43,1 | 34,9 |
| Zero-shot (solo pregunta) | 75,0 | 76,0 | 59,0 | 37,0 | 10,0 | 51,4 | 47,4 |
| Instrucción de formato Rq/Mt/Ra | 69,0 | 59,0 | 36,0 | 33,0 | 10,0 | 41,4 | 30,9 |
| Instrucción de cadena de pensamiento | 80,0 | 69,0 | 55,0 | 30,0 | 0,0 | 46,8 | 36,4 |
| Instrucción de reflexión | 82,0 | 68,0 | 54,0 | 34,0 | 6,7 | 48,9 | 38,5 |
| Instrucción de autocoherencia (Rq/Mt/Ra, 3 rutas) | 74,0 | 60,0 | 30,0 | 18,0 | 0,0 | 36,4 | 25,4 |
| Instrucción socrática (Rq/Mt/Ra, preguntas guía) | 52,0 | 45,0 | 22,0 | 23,0 | 0,0 | 28,4 | 23,4 |

Comparación emparejada frente al modelo base allenai/Olmo-3-7B-Instruct-SFT en las mismas 430 preguntas (aciertos del modelo que el base falla / aciertos del base que el modelo falla, p del test de signos):

| Prompt | A favor / en contra | p |
|---|---|---|
| Few-shot (evaluación principal) | +34 / -63 | 0,00423 |
| Zero-shot | +14 / -16 | 0,856 |
| Formato Rq/Mt/Ra | +34 / -61 | 0,00731 |
| Cadena de pensamiento | +64 / -42 | 0,0409 |
| Reflexión | +33 / -31 | 0,901 |
| Autocoherencia (3 rutas) | +56 / -36 | 0,047 |
| Socrático | +78 / -35 | 6,45e-05 |

Forma de las respuestas con el prompt few-shot: usa el formato Rq/Mt/Ra en el 96,7 % de las respuestas, mediana de longitud 866 caracteres, 1,2 % truncadas por límite de tokens (estimación), 0,7 % atrapadas en bucle de repetición. Un juez Claude Sonnet con rúbrica de 11 métricas (correcto si Final Answer Correctness >= 5) otorga 48,7 % de respuestas correctas y una media de rúbrica de 6,96 sobre 10.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors en precisión completa (el repositorio ocupa 14,6 GB), se necesitan aproximadamente 15 GB solo para los pesos; en bf16/fp16, alrededor de 14,6 GB más memoria de activaciones y caché KV. Con cuantización de 8 bits, aproximadamente 8-9 GB; con 4 bits, aproximadamente 4-5 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa con margen; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- GPU de consumo: cabe en tarjetas de 16 GB o más en bf16 (RTX 4080, 4090, A4000); en cuantización de 4 bits puede ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: transformers (biblioteca declarada), vLLM y TGI para servidor, llama.cpp u Ollama si se generan cuantizaciones GGUF a partir de los safetensors (no se distribuyen oficialmente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-individual-0-DPO | 7,30 B | No disponible | Media 43,1 (few-shot), 51,4 (zero-shot) en la evaluación de 430 preguntas | Apache 2.0 | Hugging Face (12 descargas) |
| allenai/Olmo-3-7B-Instruct-SFT | ~7,3 B (mismo base) | No disponible | 48,9 en la evaluación few-shot (según la model card del HiPO) | Apache 2.0 | Hugging Face (modelo base) |
| Otros miembros de la serie HiPO (Rq-only, Mt-only, Ra-only y etapas secuenciales) | ~7,3 B | No disponible | No disponible en la información proporcionada | Apache 2.0 | Repositorio Death-Raider |

Los datos emparejados de la model card muestran que este checkpoint rinde por debajo de su modelo base en la evaluación principal (43,1 frente a 48,9), aunque lo supera en el prompt socrático (+78 / -35, p = 6,45e-05). No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un asistente de propósito general; el autor lo advierte explícitamente.
- Rinde por debajo de su modelo base en la evaluación principal few-shot (43,1 frente a 48,9) y en el prompt de formato Rq/Mt/Ra (+34 / -61, p = 0,00731).
- El 10-15 % de los pares de preferencia del conjunto de entrenamiento emparejan una consulta con la respuesta de otra pregunta distinta, según la auditoría citada en la model card.
- Con el prompt socrático, 120 de 430 respuestas copian las líneas de marcador del prompt en lugar de responder.
- Riesgo de bucles de repetición (0,7 % de respuestas) y de truncamiento por límite de tokens (1,2 % estimado).
- Evaluación con una sola semilla, 100 preguntas por benchmark (30 en AIME-24) y sin búsqueda de tasa de aprendizaje; el autor advierte que las diferencias de pocos puntos entre modelos de la serie no son significativas.
- Soporte limitado al inglés; no se documentan capacidades de tool calling, agentes, visión ni audio.
- Longitud de contexto no disponible; no se garantiza el comportamiento en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del checkpoint desaconseja su despliegue en producción sin evaluación propia.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-individual-0-DPO
- Paper HiPO (arXiv 2604.20140): https://arxiv.org/abs/2604.20140
- Código MetaCognition: https://github.com/Death-Raider/MetaCognition
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
