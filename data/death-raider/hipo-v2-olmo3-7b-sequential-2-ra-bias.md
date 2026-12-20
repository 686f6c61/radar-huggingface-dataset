# Death-Raider/HiPO-v2-Olmo3-7B-sequential-2-Ra-bias

## Resumen

HiPO-v2-Olmo3-7B-sequential-2-Ra-bias es un checkpoint de investigacion de 7.298 millones de parametros desarrollado por el usuario Death-Raider, perteneciente a una serie de 10 modelos entrenados para HiPO (Hierarchical Preference Optimization), un metodo de optimizacion de preferencias por segmentos aplicado sobre razonamiento matematico. El modelo parte de `allenai/Olmo-3-7B-Instruct-SFT` y encadena etapas secuenciales de DPO: esta es la segunda etapa de la rama secuencial, centrada en sesgar la generacion hacia el segmento Ra (respuesta final) con pesos de perdida 0.15/0.2/0.5/0.15 para Rq/Mt/Ra/full.

El modelo resuelve un problema de investigacion concreto: como afecta la optimizacion de preferencias segmento a segmento (pregunta reformulada, razonamiento y respuesta) al rendimiento en tareas de matematicas. Es relevante porque publica resultados negativos de forma transparente: rinde por debajo de su modelo base en la evaluacion principal (44.5 frente a 48.9 de media en cinco benchmarks) y sufre colapso de formato, lo que lo convierte en un caso de estudio sobre los limites del DPO segmentado mas que en un asistente listo para produccion.

Se trata de un checkpoint de investigacion con licencia Apache 2.0, solo en ingles, sin datos publicados de longitud de contexto ni de cuantizaciones, y con un uso practico muy limitado fuera de la reproducibilidad del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de allenai/Olmo-3-7B-Instruct-SFT; detalles internos no disponibles) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `allenai/Olmo-3-7B-Instruct-SFT`, un transformer de 7.298 millones de parametros, que actua tambien como modelo de referencia congelado en las perdidas de preferencia. El entrenamiento se realiza con DPO (beta = 0.2) aplicado por segmentos y a la respuesta completa, con pesos de etapa para Rq (0.15), Mt (0.2), Ra (0.5) y full (0.15). Las etiquetas de segmento (`Rq:`, `Mt:`, `Ra:`) no intervienen en ninguna termino de la perdida, lo que explica el colapso de formato observado.

Los datos consisten en 1.995 pares de preferencia (mas 399 en hold-out) de preguntas de matematicas, cada respuesta dividida en tres segmentos (Rq, Mt, Ra) con version elegida y rechazada. Una auditoria posterior estima que entre un 10% y un 15% de las filas emparejan una consulta con la respuesta a otra pregunta distinta. El entrenamiento usa batch 4, hasta 5 epocas por etapa, plantilla de chat, learning rate 5e-06 y seleccion de la epoca con menor perdida en hold-out. En esta etapa se ejecutaron 3 epocas y se conservo la epoca 2 (perdidas en hold-out por epoca: 0.256, 0.249, 0.250). Perdida en hold-out por segmento en la epoca conservada: Rq 0.221, Mt 0.334, Ra 0.203, full 0.320.

## Capacidades

- Generacion de texto y razonamiento matematico en ingles, orientado a problemas de aritmetica y competicion (GSM8K, MATH-500, Gaokao-2023-EN, MinervaMath, AIME-24).
- Resolucion de problemas paso a paso en prosa, con respuesta final marcada como "Answer:".
- Capacidad de seguir, de forma parcial, instrucciones de formato estructurado Rq/Mt/Ra (aunque en la practica no las cumple; ver limitaciones).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio matematico.
- Multilingue: solo ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Reproducibilidad de investigacion en optimizacion de preferencias: el checkpoint permite replicar las etapas secuenciales de HiPO y comparar perdidas por segmento (Rq, Mt, Ra y full) frente a las otras ramas de la serie de 10 modelos.
- Estudio de colapso de formato en DPO segmentado: sirve para analizar por que un modelo entrenado con etiquetas de segmento sin peso en la perdida deja de producirlas (0.0% de respuestas con formato Rq/Mt/Ra en el prompt few-shot).
- Analisis de deriva respecto al modelo base: util para medir con pruebas de signo emparejadas (por ejemplo, +36/-56, p = 0.047 en el prompt few-shot) el efecto de cada etapa secuencial sobre `allenai/Olmo-3-7B-Instruct-SFT`.
- Evaluacion de robustez ante datos ruidosos: con un 10-15% de pares mal emparejados en el dataset, el modelo es un banco de pruebas para estudiar el impacto de ruido de etiquetado en DPO.
- Generacion de respuestas matematicas en ingles para entornos de investigacion sin requisitos de produccion, donde la exactitud media de 44.5 en five-shot y 49.5 en zero-shot sea aceptable para analisis comparativo.
- Benchmarking de pipelines de evaluacion matematica (math_verify mas comprobacion numerica, juez Claude Sonnet con rubrica de 11 metricas) usando este checkpoint como uno de los puntos de la curva de la serie HiPO.

## Benchmarks y rendimiento

Evaluacion sobre 430 preguntas: primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, mas las 30 de AIME-24. Decodificacion greedy, 1.024 tokens nuevos, plantilla de chat, una semilla.

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| few-shot con ejemplos resueltos (evaluacion principal) | 84.0 | 66.0 | 45.0 | 24.0 | 3.3 | 44.5 | 38.7 |
| zero-shot (solo pregunta) | 81.0 | 72.0 | 55.0 | 36.0 | 3.3 | 49.5 | 44.3 |
| instruccion pidiendo formato Rq/Mt/Ra | 78.0 | 69.0 | 49.0 | 32.0 | 6.7 | 46.9 | 36.9 |

Comparacion emparejada contra `allenai/Olmo-3-7B-Instruct-SFT` en las mismas 430 preguntas (aciertos de este modelo que el base falla / viceversa, prueba de signos):

| Prompt | Ganados / perdidos | p |
|---|---|---|
| few-shot con ejemplos resueltos | +36 / -56 | 0.047 |
| zero-shot | +35 / -42 | 0.494 |
| instruccion de formato Rq/Mt/Ra | +47 / -44 | 0.834 |

Forma de las respuestas (prompt few-shot): uso del formato Rq/Mt/Ra en el 0.0% de las respuestas, longitud mediana de 1.230 caracteres, 9.3% truncadas por limite de tokens, 3.0% atrapadas en bucle de repeticion. Juez Claude Sonnet (rubrica de 11 metricas, correcto si Final Answer Correctness >= 5): 48.7% correctas, media de rubrica 6.68/10.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14.6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para inferencia en bf16 sin cuantizar.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con margen ajustado; en GPUs de 16 GB seria necesaria cuantizacion, pero el repositorio no publica versiones cuantizadas.
- Opciones de despliegue: transformers (libreria declarada); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion de la serie | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-sequential-2-Ra-bias (este) | 7.298 M | no disponible | 44.5 (few-shot), 49.5 (zero-shot), 46.9 (formato) | Apache 2.0 | Hugging Face |
| allenai/Olmo-3-7B-Instruct-SFT (base) | 7.298 M (mismo base) | no disponible | 48.9 (few-shot) | no disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie HiPO-v2-Olmo3-7B (10 modelos) | 7.298 M | no disponible | no disponible por checkpoint | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Rendimiento inferior al modelo base: 44.5 frente a 48.9 en la evaluacion principal few-shot; la diferencia emparejada es significativa (p = 0.047) en contra de este checkpoint.
- Colapso de formato: produce el formato Rq/Mt/Ra en el 0.0% de las respuestas few-shot, incluso cuando se le pide explicitamente. Las etiquetas de segmento no reciben perdida, por lo que nada en el entrenamiento mantiene el formato.
- Respuestas largas: alrededor del 9.3% alcanza el limite de 1.024 tokens y el 3.0% entra en bucles de repeticion.
- Ruido en datos: entre un 10% y un 15% de las filas del dataset emparejan una consulta con la respuesta a otra pregunta.
- Evaluacion limitada: una sola semilla, 100 preguntas por benchmark (30 en AIME-24), sin busqueda de learning rate; diferencias de pocos puntos entre modelos de la serie no son significativas.
- Solo ingles; no se documenta soporte multilingue.
- Es un checkpoint de investigacion, no un asistente de proposito general; no se recomienda su uso en produccion sin evaluacion adicional.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base `allenai/Olmo-3-7B-Instruct-SFT`, cuyos terminos no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-2-Ra-bias
- Modelo base de la etapa anterior: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-1-Mt-bias
- Modelo de partida de la serie: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Paper HiPO: https://arxiv.org/abs/2604.20140
- Codigo: https://github.com/Death-Raider/MetaCognition
