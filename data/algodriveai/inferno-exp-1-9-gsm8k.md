# AlgoDriveAI/Inferno-Exp-1.9-GSM8K

## Resumen

Inferno-Exp-1.9-GSM8K es un modelo de lenguaje de 796 millones de parámetros desarrollado por AlgoDriveAI, entrenado desde cero y especializado en problemas matemáticos escolares de tipo GSM8K. Se trata de un transformer decoder-only con atención de consultas agrupadas (GQA), 32 capas, ancho 1280 y una ventana de contexto de 2048 tokens, con licencia Apache 2.0 y pesos en safetensors.

El modelo está pensado como una línea de investigación sobre razonamiento en modelos pequeños, no como un asistente general. Su resultado principal es un 67,85 % de precisión estricta en el test de GSM8K (895 de 1319 problemas), en modo zero-shot y decodificación greedy, con la respuesta final en un bloque `\boxed{}` y razonamiento dentro de etiquetas think. La comparación clave que publica el autor es que, partiendo del mismo checkpoint preentrenado y con el mismo presupuesto de ajuste fino (3 épocas, unos 700 pasos), el ajuste con trazas de razonamiento explícitas añade 23,5 puntos frente al ajuste con las soluciones de referencia de GSM8K (44,35 %).

Es relevante ahora porque ofrece un caso aislado y reproducible de cuánto puede aportar el SFT con trazas de razonamiento en un modelo de menos de mil millones de parámetros, y porque publica además una evaluación sobre GSM-Symbolic que cuantifica la caída de rendimiento al reformular las preguntas: 58,5 % frente al 72,0 % en las 100 preguntas originales, una diferencia de −13,5 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grouped-query attention (inferno_v1_gqa) |
| Parametros totales | 796.099.840 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 32 capas y ancho 1280. Usa atención de consultas agrupadas con 20 cabezas de consulta y 4 cabezas clave-valor (agrupación 5:1), con dimensión de cabeza 64. La capa de feed-forward es SwiGLU con tamaño interno 5120, la normalización es RMSNorm pre-norm junto con una QK-norm sin parámetros aplicada después de RoPE, y las posiciones se codifican con RoPE de base 10.000 en convención intercalada par/impar. Los embeddings de entrada y la cabeza LM están atados. El tokenizador es el SentencePiece de Mistral-7B-v0.1, ampliado a 32.064 tokens, con token de fin de documento en el id 32000.

Se entrenó originalmente desde cero como *The Mathematician V1 (GQA)* y se publica como Inferno-Exp-1.9-GSM8K dentro de la línea experimental Inferno. El ajuste fino publicado se realizó con el dataset openai/gsm8k como origen y con trazas de razonamiento docentes más largas que incluyen etiquetas think, en un presupuesto de 3 épocas y unos 700 pasos de optimizador (aproximadamente 5 minutos en una GPU). El autor no detalla la composición completa del dataset de preentrenamiento, ni el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con razonamiento de cadena de pensamiento dentro de etiquetas think.
- Resolución de problemas matemáticos de palabras de nivel escolar (GSM8K) con respuesta final en `\boxed{}`.
- Ajuste al formato de prompt propio del modelo.
- Funcionamiento zero-shot con decodificación greedy.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso fuera del dominio matemático: no disponible; el autor lo desaconseja.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: bloque de razonamiento explícito (modo thinking), sin intérprete de código, calculadora, verificador ni votación por mayoría.

## Casos de uso

- Investigación sobre razonamiento en modelos pequeños: sirve como caso controlado para comparar SFT con trazas de razonamiento frente a SFT con soluciones de referencia, dado que el autor documenta ambos resultados con el mismo checkpoint base y el mismo presupuesto.
- Línea base de GSM8K inspeccionable: con 796 millones de parámetros y licencia Apache 2.0, se puede usar como referencia reproducible para nuevas técnicas de ajuste o de decodificación.
- Punto de partida para experimentos de RL: el autor lo propone como base para experimentos de aprendizaje por refuerzo sobre problemas matemáticos de palabras.
- Evaluación de robustez ante reformulaciones: su informe sobre GSM-Symbolic (58,5 % frente a 72,0 %) lo convierte en un caso útil para estudiar la sensibilidad al fraseado en problemas aritméticos.
- Extracción de razonamientos estructurados: el formato con etiquetas think y `\boxed{}` facilita la creación de conjuntos de datos de cadenas de pensamiento cortas en inglés para destilación.
- Filtrado y clasificación de problemas matemáticos: aplicable a la preanotación de enunciados cortos del estilo GSM8K en pipelines internos, siempre con revisión humana.
- Pruebas de cuantización y despliegue en hardware modesto: al ser un modelo de 796 millones de parámetros con pesos safetensors, sirve para validar pipelines de inferencia en GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre el conjunto de test completo de GSM8K (1.319 problemas), zero-shot y decodificación greedy con puntuación estricta:

| Metrica | SFT con soluciones de referencia | SFT con razonamiento (este modelo) |
|---|---|---|
| Precisión estricta (último `\boxed{}` tras la etiqueta think de cierre) | 44,35 % (585/1319) | 67,85 % (895/1319) |
| Flexible (último número de la salida), diagnóstico | 44,35 % | 68,23 % |
| `extract_answer` de GSM8K, diagnóstico | 43,44 % | 68,08 % |
| Sin respuesta estricta encontrada | 4 | 57 |
| Alcanzó el límite de longitud de generación | 4 | 57 |
| No cerró la etiqueta think | no aplica | 41 |

Intervalo de confianza del 95 % para la precisión estricta: 41,7–47,0 % en la variante de referencia y 65,3–70,4 % en este modelo.

Evaluación sobre GSM-Symbolic (100 originales y los primeros 10 variantes de cada plantilla, 1.000 de las 5.000 de la configuración `main`, mismo prompt, greedy, límite de 1.024 tokens):

| Metrica | Preguntas originales (100) | Preguntas reformuladas (1.000) |
|---|---|---|
| Correctas | 72,0 % | 58,5 % |
| Terminó con respuesta incorrecta | 22,0 % | 32,9 % |
| Sin respuesta en caja (mayoritariamente cortadas a mitad de solución) | 6,0 % | 8,6 % |

Caída de −13,5 puntos (IC del 95 %: −20,3 a −6,9, bootstrap sobre 100 plantillas). El artículo de Apple citado en la model card reporta aproximadamente −6 para Gemma 2 2B y −12 para Phi-2 en los mismos 100 originales con prompts de 8 ejemplos. En 267 de las 329 respuestas incorrectas no se detectó ningún error de cálculo en las ecuaciones escritas. En las 256 variantes cuyos números no eran mayores de media que los originales, la precisión fue del 52,7 % frente al 68,8 % en los originales correspondientes. De 320 respuestas incorrectas a variantes con nueva respuesta correcta, 8 coincidieron con la respuesta de la pregunta original.

## Requisitos de hardware

- Inferencia en precisión completa (fp32): 796 millones de parámetros, aproximadamente 3,2 GB de pesos, con un requisito de VRAM cercano a 4 GB más la memoria del contexto.
- Inferencia en fp16/bf16: unos 1,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; en fp32 conviene una GPU de 8 GB o más. El autor no recomienda modelos concretos.
- GPU de consumo: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 y superiores; también en equipos de gama integrada con suficiente memoria compartida, aunque el autor no publica mediciones.
- Opciones de despliegue: al usar la librería transformers con código personalizado (`custom_code`), requiere confiar en código remoto; el autor no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, y no se han publicado pesos GGUF.
- Latencia y throughput: no disponible en la información proporcionada. Como referencia, el ajuste fino documentado empleó 3 épocas en unos 5 minutos en una sola GPU, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.9-GSM8K | 796 M | 2048 | 67,85 % (zero-shot, greedy, estricto; declarado por el autor) | Apache 2.0 | Hugging Face |
| Gemma 2 2B | no disponible | no disponible | no disponible como cifra directa; el autor cita una caída de ~6 puntos en GSM-Symbolic | no disponible en la informacion | no disponible en la informacion |
| Phi-2 | no disponible | no disponible | no disponible como cifra directa; el autor cita una caída de ~12 puntos en GSM-Symbolic | no disponible en la informacion | no disponible en la informacion |
| Inferno-Exp-1.9-GSM8K, SFT con soluciones de referencia | 796 M | 2048 | 44,35 % (mismo protocolo) | Apache 2.0 | no publicado como checkpoint |

Solo se dispone de datos comparativos completos frente a la variante del mismo checkpoint ajustada con soluciones de referencia; los datos de Gemma 2 2B y Phi-2 son referencias parciales citadas por el autor sobre GSM-Symbolic.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor indica explícitamente que no sirve como asistente general, ni para preguntas de cultura general, ni para programación, ni para tutorizar a estudiantes reales sin revisar su trabajo.
- Riesgo de alucinación: en el dominio matemático los errores son mayoritariamente de lectura o de omisión de hechos (267 de 329 respuestas incorrectas en GSM-Symbolic sin error aritmético aparente), pero fuera del dominio no hay evaluación publicada.
- Caída de rendimiento ante reformulaciones: −13,5 puntos al reescribir los enunciados, cambio mayor que el reportado por el propio artículo de Apple para Gemma 2 2B y Phi-2.
- Problemas de formato y truncado: 57 de 1319 salidas en GSM8K no producen respuesta en caja, todas por alcanzar el límite de generación; 41 de ellas siguen dentro del bloque de razonamiento sin cerrar la etiqueta think.
- Ventana de contexto de 2048 tokens y solo inglés: insuficiente para problemas largos o para conversaciones multi-turno extensas.
- Dependencia del formato de prompt: el autor advierte que rinde mejor en su propio formato de prompt y con problemas cortos de estilo GSM8K.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es una versión experimental sin garantías de calidad.
- Código personalizado: el repositorio emplea `custom_code` en transformers, lo que exige confiar en código remoto al cargarlo.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- Faltan datos de sesgo, de datos de preentrenamiento y de seguridad, no documentados en la model card disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.9-GSM8K
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset GSM-Symbolic: https://huggingface.co/datasets/apple/GSM-Symbolic
- Artículo de GSM-Symbolic: https://arxiv.org/abs/2410.05229
