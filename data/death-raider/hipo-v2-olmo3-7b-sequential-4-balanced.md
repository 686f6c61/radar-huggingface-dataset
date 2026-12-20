# Death-Raider/HiPO-v2-Olmo3-7B-sequential-4-balanced

## Resumen

HiPO-v2-Olmo3-7B-sequential-4-balanced es un checkpoint de investigacion de la serie HiPO (Hierarchical Preference Optimization) publicada por el usuario Death-Raider junto al articulo arXiv 2604.20140 y el repositorio MetaCognition. Se trata de un ajuste fino por preferencias (DPO con beta 0.2) sobre el modelo base allenai/Olmo-3-7B-Instruct-SFT, con 7.298.011.136 parametros, orientado especificamente a razonamiento matematico en ingles.

El modelo representa la cuarta etapa de una cadena secuencial de cinco etapas HiPO, en la que cada etapa parte del checkpoint conservado de la anterior. El entrenamiento utiliza 1.995 pares de preferencia de preguntas matematicas segmentados en tres bloques (Rq: pregunta reformulada, Mt: metodo o razonamiento, Ra: respuesta), con pesos de perdida 0.35 / 0.3 / 0.15 / 0.25 respectivamente. No es un asistente de proposito general: es un artefacto de investigacion cuyos resultados, incluidos los negativos, se reportan de forma explicita.

Su relevancia radica en que documenta un caso de estudio reproducible sobre optimizacion jerarquica de preferencias, con evaluacion detallada frente al modelo base y con advertencias explicitas sobre colapso de formato y regresion de rendimiento respecto al modelo de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3, segun tag olmo3) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base allenai/Olmo-3-7B-Instruct-SFT, un transformer decoder-only de 7.298.011.136 parametros. El ajuste se realiza mediante DPO (beta = 0.2) aplicado de forma simultanea a cada segmento de la respuesta (Rq, Mt, Ra) y a la respuesta completa, combinando las perdidas con pesos por etapa. Las etiquetas de segmento (Rq:, Mt:, Ra:) no reciben termino de perdida, lo que explica el colapso de formato observado en evaluacion.

El conjunto de datos consta de 1.995 pares de preferencia de preguntas matematicas, con 399 pares adicionales reservados para validacion. Cada respuesta se divide en pregunta reformulada (Rq), metodo o razonamiento (Mt) y respuesta final (Ra), con una version elegida y otra rechazada por segmento. Una auditoria posterior estima que entre el 10 % y el 15 % de las filas emparejan una consulta con una respuesta de otra pregunta. El entrenamiento usa batch 4, hasta 5 epocas por etapa, plantilla de chat y seleccion del epoch con menor perdida en validacion. En esta etapa concreta se ejecutaron 2 epocas con tasa de aprendizaje 5e-06, conservando la epoca 1 (perdida de validacion 0.288 frente a 0.289 en la epoca 2). Las perdidas de validacion por segmento en la epoca conservada son Rq 0.219, Mt 0.333, Ra 0.203 y full 0.324.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Razonamiento matematico paso a paso sobre problemas de aritmetica y competicion (GSM8K, MATH-500, Gaokao, MinervaMath, AIME).
- Produccion de respuestas en prosa con formato de respuesta final explicito ("Answer: ...").
- Capacidad teorica de emitir el formato estructurado Rq/Mt/Ra, aunque en la practica no lo hace (0 % de las respuestas en evaluacion few-shot).
- No dispone de soporte documentado de tool calling, function calling ni uso de agentes.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre optimizacion de preferencias: el checkpoint sirve como punto intermedio reproducible de una cadena secuencial HiPO para estudiar el efecto de los pesos por segmento (Rq/Mt/Ra/full) sobre el rendimiento final.
- Evaluacion comparativa de DPO segmentado frente a DPO de respuesta completa: permite medir con el mismo protocolo (430 preguntas, decodificacion greedy, 1.024 tokens nuevos) la contribucion de cada etapa de la serie.
- Generacion de soluciones matematicas en modo zero-shot: con el prompt de solo pregunta obtiene una media de 51,7 en el conjunto de evaluacion, el mejor resultado de sus tres configuraciones de prompt, por lo que es util como generador de borradores de solucion en ese regimen.
- Analisis de fallos de alineacion: el modelo documenta de forma cuantificada fenomenos de colapso de formato (0 % de uso del formato solicitado), truncamiento por limite de tokens (7,9 %) y bucles de repeticion (3,5 %), lo que lo convierte en un caso de estudio para diagnosticar estos modos de fallo.
- Banco de pruebas de pipelines de evaluacion matematica: su salida en prosa con linea "Answer: ..." facilita probar re-graders basados en math_verify y comprobacion numerica de la respuesta final.
- Experimentos de destilacion o continuacion de la cadena: al ser la cuarta de cinco etapas secuenciales, puede usarse como punto de partida para reproducir o extender la etapa balanced con otros hiperparametros.

## Benchmarks y rendimiento

Evaluacion sobre 430 preguntas (primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, mas las 30 de AIME-24), decodificacion greedy, 1.024 tokens nuevos, plantilla de chat y una sola semilla. La exactitud usa un re-grader con math_verify y comprobacion numerica de la respuesta final.

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Ejemplos resueltos few-shot (evaluacion principal) | 84.0 | 66.0 | 44.0 | 26.0 | 3.3 | 44.7 | 38.9 |
| Zero-shot (solo pregunta) | 86.0 | 72.0 | 60.0 | 34.0 | 6.7 | 51.7 | 46.3 |
| Instruccion pidiendo formato Rq/Mt/Ra | 82.0 | 65.0 | 46.0 | 30.0 | 3.3 | 45.3 | 35.9 |

Comparacion emparejada frente al modelo base allenai/Olmo-3-7B-Instruct-SFT en las mismas 430 preguntas (aciertos del modelo que el base falla / viceversa, test de signos):

| Prompt | Aciertos nuevos / perdidos | p-valor |
|---|---|---|
| Ejemplos resueltos few-shot (evaluacion principal) | +31 / -50 | 0.0448 |
| Zero-shot (solo pregunta) | +38 / -36 | 0.908 |
| Instruccion pidiendo formato Rq/Mt/Ra | +50 / -53 | 0.844 |

Forma de las respuestas con el prompt few-shot: uso del formato Rq/Mt/Ra en el 0,0 % de las respuestas, longitud mediana de 1.240 caracteres, truncamiento por limite de tokens estimado en el 7,9 % y bucles de repeticion en el 3,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 14,6 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- GPU de datacenter recomendadas: A100 40/80 GB, H100, L40S; tambien cabe en GPUs de 24 GB con cuantizacion de 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 16 GB solo con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers con AutoModelForCausalLM y device_map="auto" (metodo documentado en la model card); vLLM, TGI, llama.cpp u Ollama no estan documentados para este checkpoint, aunque al ser safetensors de arquitectura OLMo 3 son compatibles con servidores que soporten esa familia.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-sequential-4-balanced | 7.298.011.136 | no disponible | Media 44,7 (few-shot) / 51,7 (zero-shot) | Apache 2.0 | Hugging Face (8 descargas) |
| allenai/Olmo-3-7B-Instruct-SFT (modelo base) | ~7B | no disponible | Media 48,9 (few-shot) | Apache 2.0 (segun el modelo base) | Hugging Face |
| Resto de la serie HiPO v2 (10 modelos) | ~7B | no disponible | No detallado en la informacion disponible | Apache 2.0 | Hugging Face |

El modelo evaluado queda por debajo de su propio modelo base en la evaluacion principal few-shot (44,7 frente a 48,9), con una diferencia estadisticamente significativa a favor del base (p = 0,0448). En zero-shot y en prompt con formato las diferencias no son significativas (p = 0,908 y p = 0,844).

## Limitaciones y advertencias

- Regresion respecto al modelo base: obtiene 44,7 en la evaluacion principal frente a 48,9 del modelo allenai/Olmo-3-7B-Instruct-SFT del que parte.
- Colapso de formato: emite el formato Rq/Mt/Ra en el 0 % de las respuestas few-shot y responde en prosa plana incluso cuando se solicita el formato, porque las etiquetas de segmento no reciben termino de perdida.
- Respuestas largas: alrededor del 8 % alcanza el limite de 1.024 tokens y el 3,5 % entra en bucles de repeticion.
- Ruido en los datos: se estima que entre el 10 % y el 15 % de los pares de preferencia emparejan una pregunta con la respuesta de otra pregunta.
- Evaluacion limitada: una sola semilla, 100 preguntas por benchmark (30 en AIME-24) y sin busqueda de tasa de aprendizaje; las diferencias de pocos puntos entre modelos de la serie no son significativas.
- Solo ingles: no hay soporte multilingue documentado.
- No es un asistente de proposito general: la propia model card lo califica como checkpoint de investigacion.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad; el ambito evaluado se limita a matematicas.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluacion fuera de matematicas desaconseja su despliegue en produccion sin validacion adicional.
- Longitud de contexto no documentada, lo que impide garantizar el comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-4-balanced
- Modelo base del checkpoint: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-3-full-bias
- Modelo de partida original de la serie: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Articulo: https://arxiv.org/abs/2604.20140
- Codigo: https://github.com/Death-Raider/MetaCognition
