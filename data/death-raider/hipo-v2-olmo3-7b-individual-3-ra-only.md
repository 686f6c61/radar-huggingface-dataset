# Death-Raider/HiPO-v2-Olmo3-7B-individual-3-Ra-only

## Resumen

HiPO-v2-Olmo3-7B-individual-3-Ra-only es un checkpoint de investigación de ajuste fino mediante optimización de preferencias (DPO) sobre `allenai/Olmo-3-7B-Instruct-SFT`, desarrollado por el usuario Death-Raider como parte de una serie de diez modelos que exploran HiPO (Hierarchical Preference Optimization). El modelo aplica DPO con un peso de pérdida concentrado exclusivamente en el segmento Ra (respuesta final), dentro de un esquema que descompone cada respuesta matemática en tres segmentos: Rq (pregunta reformulada), Mt (método/razonamiento) y Ra (respuesta).

Con 7.298.011.136 parámetros y un tamaño de repositorio de 14,6 GB en formato safetensors, el modelo está pensado para evaluación de investigación en razonamiento matemático y no como asistente generalista. Su relevancia es metodológica: documenta de forma transparente los resultados obtenidos, incluidos los negativos, y muestra la sensibilidad extrema al formato del prompt (31,7 de media con few-shot frente a 51,2 en zero-shot en el conjunto de evaluación del autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Olmo 3, familia allenai) |
| Parámetros totales | 7.298.011.136 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; cuantizaciones estándar como 4/8 bits no documentadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/Olmo-3-7B-Instruct-SFT`, que actúa a la vez como punto de inicio y como modelo de referencia congelado para la pérdida de preferencias. El entrenamiento utiliza 1.995 pares de preferencia (con 399 adicionales reservados para validación) de preguntas matemáticas. Cada respuesta se divide en tres segmentos —Rq (pregunta reformulada), Mt (método/razonamiento) y Ra (respuesta)— con una versión elegida y otra rechazada de cada uno. La pérdida es DPO con β = 0,2 aplicada por segmento y a la respuesta completa, ponderada por pesos de etapa; en este checkpoint los pesos son 0,0 / 0,0 / 1,0 / 0,0 (Rq / Mt / Ra / full), es decir, solo se optimiza el segmento Ra. Las etiquetas de segmento (`Rq:`, `Mt:`, `Ra:`) no intervienen en ningún término de pérdida.

El entrenamiento usó batch de 4, hasta 5 épocas por etapa, plantilla de chat y tasa de aprendizaje 1e-06. Se ejecutaron 4 épocas y se conservó la época 3 (pérdida en validación por época: 0,234, 0,173, 0,144, 0,144). En la época conservada, la pérdida de validación por segmento fue Rq 1,075, Mt 0,503, Ra 0,144 y full 0,287. Una auditoría posterior estima que entre el 10 y el 15 % de las filas emparejan una pregunta con una respuesta de otra pregunta distinta.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat.
- Razonamiento matemático de varios pasos, orientado a problemas de tipo GSM8K, MATH-500, Gaokao y MinervaMath.
- Producción estructurada en formato Rq/Mt/Ra cuando se solicita explícitamente (97,2 % de las respuestas con el prompt few-shot del autor).
- Razonamiento en modo zero-shot (sin ejemplos) con rendimiento notablemente superior al modo few-shot en la evaluación del autor.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Investigación en optimización de preferencias: el checkpoint sirve como punto de comparación controlado para estudiar el efecto de aplicar DPO únicamente al segmento de respuesta final (Ra) frente a DPO completo o a variantes por segmento.
- Evaluación de sensibilidad al prompt: permite medir cómo un mismo modelo pasa de 31,7 a 51,2 de precisión media según el formato del prompt, útil para diseñar protocolos de evaluación robustos.
- Análisis de desalineación de segmentos: con una pérdida de validación de Rq de 1,075 (frente a 0,69 de un modelo sin entrenar), el checkpoint es un caso de estudio de degradación de segmentos no optimizados.
- Reproducción de experimentos de razonamiento matemático: el autor publica código en el repositorio MetaCognition, lo que facilita replicar el pipeline de datos y pérdidas.
- Generación de soluciones matemáticas estructuradas en inglés: cuando se necesita una salida con pregunta reformulada, razonamiento y respuesta final separados, el modelo produce ese formato de forma consistente.
- Línea base para ablaciones: al ser una ejecución individual desde el modelo base (no secuencial), sirve como referencia para comparar con las cinco etapas secuenciales de HiPO de la misma serie.

## Benchmarks y rendimiento

Evaluación del autor sobre 430 preguntas (primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, más las 30 de AIME-24), decodificación greedy, 1.024 tokens nuevos, una semilla:

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Few-shot con ejemplos resueltos (evaluación principal) | 70,0 | 42,0 | 24,0 | 19,0 | 3,3 | 31,7 | 23,7 |
| Zero-shot (solo pregunta) | 75,0 | 75,0 | 58,0 | 38,0 | 10,0 | 51,2 | 47,2 |
| Instrucción pidiendo formato Rq/Mt/Ra | 77,0 | 63,0 | 42,0 | 34,0 | 3,3 | 43,9 | 35,5 |

Comparación pareada frente al modelo base `allenai/Olmo-3-7B-Instruct-SFT` en las mismas 430 preguntas (aciertos de este modelo que el base falla / viceversa, test de signos):

| Prompt | Aciertos / fallos frente al base | p |
|---|---|---|
| Few-shot con ejemplos resueltos | +31 / -115 | 1,49e-12 |
| Zero-shot | +10 / -13 | 0,678 |
| Instrucción de formato Rq/Mt/Ra | +39 / -49 | 0,337 |

Forma de las respuestas con el prompt few-shot: 97,2 % usan el formato Rq/Mt/Ra, longitud mediana de 540 caracteres, 0,5 % cortadas por límite de tokens y 0,2 % atrapadas en bucles de repetición.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14,6 GB de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda una GPU de 24 GB o superior para contexto moderado.
- Cuantización a 8 bits: alrededor de 7-8 GB de pesos; a 4 bits: alrededor de 4 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala; RTX 4090 (24 GB) para inferencia en fp16 con contexto limitado; GPUs consumer de 8-12 GB solo con cuantización.
- Opciones de despliegue: transformers (documentado por el autor con `AutoModelForCausalLM` y `device_map="auto"`); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible, aunque al ser un modelo transformers estándar deberían ser compatibles tras conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-individual-3-Ra-only | 7,3 B | No disponible | 31,7 (few-shot) / 51,2 (zero-shot) | Apache 2.0 | Hugging Face (1 descarga, 0 likes) |
| allenai/Olmo-3-7B-Instruct-SFT (base) | 7,3 B | No disponible | 48,9 (few-shot, según el autor) | Apache 2.0 | Hugging Face |
| Otros modelos de la serie HiPO (Rq-only, Mt-only, full-response DPO, etapas secuenciales) | 7,3 B | No disponible | No disponible en la información proporcionada | Apache 2.0 (según la serie) | Hugging Face |

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en la evaluación principal: 31,7 frente a 48,9 con el prompt few-shot, con una diferencia pareada de +31 / -115 (p = 1,49e-12).
- Sensibilidad extrema al prompt: 31,7 con few-shot frente a 51,2 en zero-shot; el resultado depende fuertemente del formato de entrada.
- Degradación del segmento no optimizado: la pérdida de validación de Rq subió a 1,08 (un modelo sin entrenar obtiene 0,69) mientras la pérdida de entrenamiento bajaba a 0,001, indicando sobreajuste y olvido del formato de pregunta reformulada.
- Ruido en los datos: entre el 10 y el 15 % de las filas emparejan una pregunta con una respuesta de otra pregunta distinta, según la auditoría del propio autor.
- Evaluación limitada: una sola semilla, 100 preguntas por benchmark (30 en AIME-24) y sin búsqueda de tasa de aprendizaje; diferencias de pocos puntos entre modelos de la serie no son significativas.
- No es un asistente generalista: el autor lo declara explícitamente como checkpoint de investigación.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación y de bucles de repetición (0,2 % de respuestas atrapadas en repetición en la evaluación).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para producción.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-individual-3-Ra-only
- Paper HiPO (arXiv 2604.20140): https://arxiv.org/abs/2604.20140
- Código MetaCognition: https://github.com/Death-Raider/MetaCognition
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
