# Death-Raider/HiPO-v2-Olmo3-7B-sequential-3-full-bias

## Resumen

HiPO-v2-Olmo3-7B-sequential-3-full-bias es un checkpoint de investigación de 7.298 millones de parámetros publicado por el usuario Death-Raider, perteneciente a una serie de diez modelos entrenados para HiPO (Hierarchical Preference Optimization), un método de optimización de preferencias por segmentos documentado en el preprint arXiv 2604.20140. El modelo parte de allenai/Olmo-3-7B-Instruct-SFT y encadena tres etapas de entrenamiento DPO secuencial sobre 1.995 pares de preferencia de preguntas de matemáticas, donde cada respuesta se divide en tres segmentos: reformulación de la pregunta (Rq), método o razonamiento (Mt) y respuesta final (Ra).

Se trata de un checkpoint experimental, no de un asistente de propósito general: el propio autor advierte que rinde por debajo de su modelo base en la evaluación principal (45,4 frente a 48,9 de media en cinco benchmarks de matemáticas con prompting few-shot). Su interés es metodológico, para estudiar cómo el entrenamiento DPO por segmentos con pesos jerárquicos afecta al comportamiento de formato y razonamiento, más que como modelo listo para producción. La arquitectura subyacente es la de OLMo 3 de 7B en su variante Instruct-SFT, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia OLMo 3, variante Instruct-SFT de allenai) |
| Parámetros totales | 7.298.011.136 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 14,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de OLMo 3 de 7B en su versión Instruct-SFT, que actúa tanto como punto de partida como modelo de referencia congelado para las pérdidas de preferencia. El entrenamiento es una etapa (la tercera) de una cadena secuencial HiPO: arranca del checkpoint Death-Raider/HiPO-v2-Olmo3-7B-sequential-2-Ra-bias y aplica DPO con β = 0,2 de forma simultánea por segmento (Rq, Mt, Ra) y sobre la respuesta completa, con pesos de pérdida 0,1 / 0,2 / 0,2 / 0,5 respectivamente. Las etiquetas de segmento (`Rq:`, `Mt:`, `Ra:`) no entran en ningún término de pérdida.

Los datos son 1.995 pares de preferencia de preguntas de matemáticas (399 adicionales reservados para validación), con versión elegida y rechazada de cada segmento. Una auditoría posterior estima que entre un 10 y un 15 % de las filas emparejan una pregunta con la respuesta de otra pregunta distinta. El entrenamiento usa batch 4, hasta 5 épocas por etapa, plantilla de chat y una tasa de aprendizaje de 1e-06 en esta etapa; se ejecutaron 2 épocas y se conservó la época 1 (pérdida de validación por época: 0,289 y 0,290). La pérdida de validación por segmento en la época conservada fue Rq 0,220, Mt 0,334, Ra 0,202 y full 0,319.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat.
- Resolución de problemas matemáticos de nivel escolar y de competición (GSM8K, MATH-500, Gaokao-2023-EN, MinervaMath, AIME-24).
- Razonamiento paso a paso en formato de prosa; el modelo tiende a responder en texto plano en lugar de la estructura Rq/Mt/Ra solicitada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado más allá del razonamiento matemático.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en optimización de preferencias: el modelo sirve como punto de comparación en experimentos sobre DPO por segmentos, ya que el autor publica pérdidas de validación por segmento y comparaciones pareadas frente al modelo base.
- Estudio de colapso de formato: útil para analizar por qué un modelo entrenado con segmentos etiquetados deja de reproducir la estructura solicitada (0 % de uso del formato Rq/Mt/Ra en respuestas few-shot), un fenómeno relevante para quienes diseñan pérdidas con etiquetas fuera del término de pérdida.
- Evaluación de robustez ante prompts estructurados: permite medir cómo distintos formatos de instrucción (zero-shot, chain-of-thought, reflexión, socrático, self-consistency) alteran la precisión en matemáticas, con datos publicados de exactitud y emparejamiento por pregunta.
- Banco de pruebas de evaluación matemática: el conjunto de 430 preguntas y el re-grader con math_verify descritos por el autor pueden reproducirse para validar pipelines de evaluación antes de usarlos con modelos mayores.
- Generación de soluciones matemáticas en inglés para conjuntos de datos sintéticos: con un 49,6 % de respuestas correctas según el juez Claude Sonnet y una longitud mediana de 1227 caracteres, puede usarse para generar borradores que luego se filtran con verificadores simbólicos.
- Análisis de fallos de generación: el 11,2 % de respuestas truncadas en el límite de 1.024 tokens y el 3,3 % de bucles de repetición lo convierten en un caso de estudio para detectar y mitigar degeneraciones en decodificación voraz.

## Benchmarks y rendimiento

Evaluación sobre 430 preguntas (primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, más las 30 de AIME-24), decodificación voraz, 1.024 tokens nuevos, plantilla de chat, una semilla. Precisión calculada con re-grader (math_verify más comprobación numérica de la respuesta final).

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Few-shot con ejemplos resueltos (evaluación principal) | 80,0 | 66,0 | 46,0 | 35,0 | 0,0 | 45,4 | 38,8 |
| Zero-shot (solo pregunta) | 84,0 | 73,0 | 58,0 | 32,0 | 6,7 | 50,7 | 46,5 |
| Instrucción pidiendo formato Rq/Mt/Ra | 87,0 | 69,0 | 49,0 | 31,0 | 3,3 | 47,9 | 36,3 |
| Instrucción chain-of-thought | 76,0 | 61,0 | 38,0 | 25,0 | 0,0 | 40,0 | 31,6 |
| Instrucción de reflexión | 79,0 | 66,0 | 47,0 | 29,0 | 6,7 | 45,5 | 35,1 |
| Instrucción self-consistency (Rq/Mt/Ra, 3 rutas) | 56,0 | 60,0 | 47,0 | 28,0 | 3,3 | 38,9 | 31,1 |
| Instrucción socrática (Rq/Mt/Ra, preguntas guía) | 77,0 | 67,0 | 43,0 | 33,0 | 3,3 | 44,7 | 37,5 |

Comparación pareada frente a allenai/Olmo-3-7B-Instruct-SFT en las mismas 430 preguntas (aciertos de este modelo que el base falla / viceversa, test de signos):

| Prompt | Aciertos / fallos frente al base | p |
|---|---|---|
| Few-shot con ejemplos resueltos | +37 / -50 | 0,198 |
| Zero-shot | +32 / -35 | 0,807 |
| Instrucción de formato Rq/Mt/Ra | +50 / -40 | 0,343 |
| Chain-of-thought | +48 / -60 | 0,29 |
| Reflexión | +39 / -54 | 0,146 |
| Self-consistency (Rq/Mt/Ra, 3 rutas) | +80 / -50 | 0,0107 |
| Socrática (Rq/Mt/Ra, preguntas guía) | +141 / -19 | 3,22e-24 |

Forma de la respuesta con el prompt few-shot: uso del formato Rq/Mt/Ra en el 0,0 % de las respuestas, longitud mediana de 1227 caracteres, 11,2 % truncadas en el límite de tokens (estimación), 3,3 % atrapadas en bucle de repetición. Juez Claude Sonnet (rúbrica de 11 métricas, correcto si Final Answer Correctness ≥ 5): 49,6 % correctas, media de rúbrica 6,69 / 10.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 14,6 GB solo para pesos, más caché KV y activaciones; el tamaño del repo (14,6 GB) coincide con pesos en precisión completa.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa con margen; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 aunque con margen ajustado para contexto largo.
- Cuantización: no se publican variantes GGUF ni cuantizadas en la información disponible; sería necesario generarlas con llama.cpp o similar para caber en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada en el Hub), endpoints_compatible según las etiquetas del Hub; vLLM, TGI, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático (few-shot, media 5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-sequential-3-full-bias | 7,298B | no disponible | 45,4 | Apache 2.0 | Hugging Face (Death-Raider) |
| allenai/Olmo-3-7B-Instruct-SFT (modelo base) | ~7B | no disponible | 48,9 | no disponible en la información | Hugging Face (allenai) |
| HiPO-v2-Olmo3-7B-sequential-2-Ra-bias (etapa previa) | ~7B | no disponible | no disponible | Apache 2.0 | Hugging Face (Death-Raider) |

El modelo base supera a este checkpoint en la evaluación principal (48,9 frente a 45,4), y el autor señala que esto ocurre en toda la serie. Las diferencias de pocos puntos entre modelos de la serie no son significativas con una sola semilla y 100 preguntas por benchmark (30 en AIME).

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo declara explícitamente no apto como asistente de propósito general.
- Rendimiento inferior al modelo base en la evaluación principal (45,4 frente a 48,9 de media con few-shot).
- Colapso de formato: escribe el formato Rq/Mt/Ra en el 0 % de las respuestas few-shot y responde en prosa incluso cuando se le pide la estructura; las etiquetas de segmento no reciben pérdida, por lo que nada en el entrenamiento sostiene el formato.
- Respuestas largas: aproximadamente el 11 % alcanza el límite de 1.024 tokens y el 3,3 % entra en bucles de repetición.
- Las puntuaciones altas en prompts socráticos y de self-consistency no reflejan mejor razonamiento: el modelo base copia literalmente las líneas de marcador del prompt, mientras que este modelo ignora la estructura solicitada (0-5 % de uso del formato, sin preguntas guía, 2 % con tres rutas) y responde como en zero-shot.
- Ruido en los datos: entre el 10 y el 15 % de las filas de preferencia emparejan una pregunta con la respuesta de otra pregunta distinta, según la auditoría del propio autor.
- Evaluación limitada: una semilla, 100 preguntas por benchmark (30 en AIME), sin búsqueda de tasa de aprendizaje; las diferencias de pocos puntos no son significativas.
- Idioma: solo inglés documentado.
- Riesgo de alucinación en razonamiento matemático: no se reportan métricas de calibración ni de abstención; el 49,6 % de respuestas correctas según el juez indica que aproximadamente la mitad de las salidas evaluadas no son correctas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de preferencia pueden tener condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-3-full-bias
- Modelo base de la cadena: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-2-Ra-bias
- Modelo de partida y referencia: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Preprint HiPO: https://arxiv.org/abs/2604.20140
- Código: https://github.com/Death-Raider/MetaCognition
