# Death-Raider/HiPO-v2-Olmo3-7B-sft-0-SFT

## Resumen

HiPO-v2-Olmo3-7B-sft-0-SFT es un checkpoint de investigación de 7.298.011.136 parámetros publicado por el usuario Death-Raider, desarrollado como parte de una serie de 10 modelos entrenados para HiPO (Hierarchical Preference Optimization, arXiv 2604.20140). Se trata de un ajuste supervisado (SFT) sobre el modelo base allenai/Olmo-3-7B-Instruct-SFT, entrenado con pérdida de máxima verosimilitud sobre respuestas elegidas en un formato estructurado de tres segmentos: Rq (pregunta reformulada), Mt (método/razonamiento) y Ra (respuesta final).

El modelo no es un asistente de propósito general, sino una pieza experimental dentro de un estudio sobre optimización de preferencias segmentada aplicada a problemas matemáticos. El conjunto de datos empleado consta de 1.995 pares de preferencia (más 399 reservados para validación) de preguntas de matemáticas, con una auditoría posterior que estima que entre el 10 y el 15 % de las filas emparejan una consulta con la respuesta de otra pregunta distinta.

Su relevancia es metodológica más que práctica: documenta de forma transparente resultados negativos (el modelo rinde por debajo de su base en la evaluación principal) y sirve como referencia reproducible para investigar cómo el SFT sobre segmentos estructurados afecta al razonamiento matemático y a la adherencia al formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia OLMo 3), no disponible el detalle exacto |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de allenai/Olmo-3-7B-Instruct-SFT y aplica un ajuste supervisado con pérdida de log-verosimilitud negativa media de tokens sobre las respuestas elegidas (Rq/Mt/Ra). El entrenamiento usó una tasa de aprendizaje de 1e-05, batch de 4, hasta 5 épocas por etapa con plantilla de chat, conservando la época con menor pérdida en validación. En este checkpoint se ejecutaron 2 épocas y se conservó la época 1 (pérdida en held-out por época: 0,686 y 0,825).

Los datos proceden de un conjunto de 1.995 pares de preferencia matemáticos (399 adicionales en held-out), donde cada respuesta se descompone en tres segmentos (Rq, Mt, Ra) con versión elegida y rechazada. La serie completa incluye 1 modelo SFT, 4 ejecuciones de preferencia de objetivo único (DPO de respuesta completa, solo Rq, solo Mt, solo Ra) y 5 etapas secuenciales HiPO (sesgo Rq, sesgo Mt, sesgo Ra, sesgo completo y equilibrado). La pérdida DPO (β = 0,2) se aplica por segmento y a la respuesta completa con pesos por etapa; las etiquetas de segmento (`Rq:`, `Mt:`, `Ra:`) no intervienen en ningún término de pérdida. No se documenta RLHF adicional ni innovaciones de decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en inglés con plantilla de chat.
- Razonamiento matemático estructurado en el formato Rq/Mt/Ra (pregunta reformulada, razonamiento paso a paso, respuesta final).
- Resolución de problemas aritméticos y de competición (GSM8K, MATH-500, Gaokao-2023-EN, MinervaMath, AIME-24 en la evaluación).
- Adherencia alta al formato solicitado: 98,8 % de respuestas usan Rq/Mt/Ra con el prompt few-shot.
- Soporte de instrucciones alternativas: zero-shot, cadena de pensamiento, reflexión, autoconsistencia (3 rutas) e instrucción socrática.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Investigación en optimización de preferencias: el checkpoint sirve como línea base SFT dentro de la serie HiPO para comparar el efecto de DPO segmentado (Rq/Mt/Ra) frente a DPO de respuesta completa en tareas matemáticas.
- Reproducción de experimentos de razonamiento estructurado: permite validar el formato Rq/Mt/Ra como andamiaje de razonamiento y medir su impacto en exactitud frente a zero-shot o cadena de pensamiento.
- Evaluación de adherencia a formato en modelos pequeños: útil para estudiar hasta qué punto un SFT de 2 épocas con 1.995 pares impone una estructura de salida fija (98,8 % de cumplimiento) y qué coste tiene en precisión.
- Generación de explicaciones matemáticas paso a paso: el modelo produce soluciones con razonamiento explícito (mediana de 752 caracteres por respuesta) aprovechables en materiales didácticos o datasets sintéticos de tutoría.
- Estudio de artefactos de datos en preferencias: con un 10-15 % estimado de filas mal emparejadas, el modelo es un caso práctico para analizar cómo el ruido en pares de preferencia afecta al rendimiento final.
- Análisis de degradación respecto al base: como caso documentado de un fine-tuning que reduce la exactitud media (42,1 frente a 48,9 del base en el prompt principal), sirve para diseñar protocolos de regresión antes de desplegar ajustes en producción.
- Benchmarking de evaluación matemática con re-grader: el conjunto de 430 preguntas y el pipeline math_verify descritos pueden reutilizarse para comparar checkpoints de la misma familia.

## Benchmarks y rendimiento

Evaluación sobre 430 preguntas (primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, más las 30 de AIME-24), decodificación greedy, 1.024 tokens nuevos, plantilla de chat, una semilla. Exactitud con re-grader (math_verify más comprobación numérica de la respuesta final).

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Few-shot con ejemplos resueltos (evaluación principal) | 80,0 | 61,0 | 40,0 | 26,0 | 3,3 | 42,1 | 31,3 |
| Zero-shot (solo pregunta) | 78,0 | 68,0 | 50,0 | 29,0 | 6,7 | 46,3 | 43,5 |
| Instrucción pidiendo formato Rq/Mt/Ra | 75,0 | 61,0 | 40,0 | 28,0 | 0,0 | 40,8 | 30,4 |
| Instrucción de cadena de pensamiento | 83,0 | 63,0 | 38,0 | 29,0 | 3,3 | 43,3 | 32,1 |
| Instrucción de reflexión | 76,0 | 57,0 | 36,0 | 27,0 | 3,3 | 39,9 | 29,5 |
| Autoconsistencia (Rq/Mt/Ra, 3 rutas) | 77,0 | 55,0 | 39,0 | 23,0 | 0,0 | 38,8 | 28,2 |
| Instrucción socrática (Rq/Mt/Ra, preguntas guía) | 67,0 | 58,0 | 40,0 | 33,0 | 0,0 | 39,6 | 29,6 |

Comparación pareada frente al base allenai/Olmo-3-7B-Instruct-SFT en las mismas 430 preguntas (aciertos de este modelo que el base falla / viceversa, test de signos):

| Prompt | Aciertos nuevos / perdidos | p |
|---|---|---|
| Few-shot con ejemplos resueltos | +36 / -68 | 0,00221 |
| Zero-shot | +23 / -48 | 0,00407 |
| Instrucción de formato Rq/Mt/Ra | +32 / -55 | 0,0178 |
| Cadena de pensamiento | +52 / -50 | 0,921 |
| Reflexión | +27 / -68 | 3,11e-05 |
| Autoconsistencia (3 rutas) | +67 / -35 | 0,00199 |
| Instrucción socrática | +129 / -30 | 7,92e-16 |

Forma de las respuestas (prompt few-shot): 98,8 % usan formato Rq/Mt/Ra; mediana de longitud 752 caracteres; 0,9 % cortadas por límite de tokens (estimación); 0,0 % atascadas en bucle de repetición. Juez Claude Sonnet (rúbrica de 11 métricas, correcto si Final Answer Correctness ≥ 5): 45,7 % correctas, media de rúbrica 6,68 / 10.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14,6 GB para los pesos (tamaño del repo) más overhead de activaciones y KV cache; en la práctica, 16-18 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 7,3 GB de pesos; cuantización a 4 bits: alrededor de 3,7 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas para fp16: A100 40 GB, H100 80 GB, L40S 48 GB; para cuantización 8/4 bits cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB); en 4 bits puede caber en GPUs consumer de 8-12 GB con contexto reducido.
- Opciones de despliegue: transformers (librería declarada en el repo), además de servidores compatibles con safetensors como vLLM o TGI; no hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-sft-0-SFT (este) | 7,30 B | No disponible | Media 42,1 (few-shot), 46,3 (zero-shot) en la evaluación del autor | Apache 2.0 | Hugging Face, 19 descargas |
| allenai/Olmo-3-7B-Instruct-SFT (base) | 7,30 B (mismo linaje) | No disponible | 48,9 en la evaluación principal según el autor | Apache 2.0 | Hugging Face, modelo de referencia de AllenAI |
| Otros checkpoints de la serie HiPO (4 DPO de objetivo único y 5 etapas secuenciales) | 7,30 B | No disponible | No disponible en la información proporcionada | Apache 2.0 (asumida por herencia del repo) | Hugging Face, cuenta Death-Raider |

El modelo se compara únicamente con su base y con los demás miembros de la serie; no se dispone de datos frente a modelos de 7 B de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un asistente de propósito general; el autor lo declara explícitamente.
- Rinde por debajo de su modelo base en la evaluación principal: 42,1 frente a 48,9 (few-shot), con diferencias pareadas estadísticamente significativas en contra en casi todos los prompts (p < 0,05), salvo cadena de pensamiento (p = 0,921).
- Calidad de datos: entre el 10 y el 15 % de las filas de preferencia emparejan una consulta con la respuesta de otra pregunta, según la auditoría del autor.
- Evaluación limitada: una sola semilla, 100 preguntas por benchmark (30 en AIME-24) y sin búsqueda de tasa de aprendizaje; diferencias de pocos puntos entre modelos de la serie no son significativas.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en problemas matemáticos fuera de distribución: AIME-24 con 0-6,7 % de acierto y 0,9 % de respuestas truncadas por límite de tokens.
- Sesgo de formato: el entrenamiento impone Rq/Mt/Ra y puede degradar el rendimiento cuando se pide otro estilo (la instrucción socrática obtiene 39,6 de media).
- Longitud de contexto no documentada; no asumir ventanas largas en producción.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de un modelo base de AllenAI conviene verificar las condiciones del modelo original.
- Sin soporte documentado de tool calling, agentes ni modalidades distintas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sft-0-SFT
- Paper HiPO: https://arxiv.org/abs/2604.20140
- Código: https://github.com/Death-Raider/MetaCognition
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
