# Death-Raider/HiPO-v2-Olmo3-7B-sequential-1-Mt-bias

## Resumen

HiPO-v2-Olmo3-7B-sequential-1-Mt-bias es un checkpoint de investigacion de 7.298.011.136 parametros desarrollado por el usuario Death-Raider, perteneciente a una serie de diez modelos entrenados para HiPO (Hierarchical Preference Optimization), un metodo de optimizacion de preferencias publicado en el paper arXiv 2604.20140. El modelo parte de allenai/Olmo-3-7B-Instruct-SFT y aplica una etapa de DPO (β = 0.2) con pesos ponderados por segmento sobre pares de preferencia de preguntas de matematicas.

Se trata de la segunda etapa de la variante secuencial de HiPO: el checkpoint anterior (sequential-0-Rq-bias) sirve como punto de partida y esta etapa enfatiza el segmento Mt (metodo/razonamiento) con un peso de 0.5 frente a 0.2 en Rq, 0.2 en Ra y 0.1 en la respuesta completa. No es un asistente de proposito general, sino una pieza experimental para estudiar como el DPO segmentado afecta al razonamiento matematico.

Su relevancia radica en que el propio autor publica resultados negativos: el modelo obtiene 45.1 de media en el conjunto de evaluacion principal frente a 48.9 de su modelo base, y muestra colapso de formato (0% de respuestas en formato Rq/Mt/Ra). Es util como referencia metodologica sobre los limites del DPO segmentado sin perdida sobre las etiquetas de segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de allenai/Olmo-3-7B-Instruct-SFT) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo pesa 14.6 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Olmo 3 7B Instruct SFT, un transformer decoder-only de 7.3 mil millones de parametros. Sobre ese punto de partida se aplica una etapa de entrenamiento con DPO (β = 0.2) sobre 1.995 pares de preferencia de preguntas de matematicas (399 adicionales reservados para validacion), donde cada respuesta se divide en tres segmentos: Rq (pregunta reformulada), Mt (metodo/razonamiento) y Ra (respuesta). La perdida se aplica por segmento y sobre la respuesta completa, con pesos 0.2 / 0.5 / 0.2 / 0.1 respectivamente; las etiquetas de segmento no reciben gradiente.

El entrenamiento uso batch 4, hasta 5 epocas por etapa, plantilla de chat y una tasa de aprendizaje de 8e-06. En esta etapa se ejecutaron 2 epocas y se conservo la epoca 1 (perdida de validacion por epoca: 0.244 y 0.386). Las perdidas de validacion por segmento en la epoca conservada fueron Rq 0.217, Mt 0.284, Ra 0.190 y full 0.202. Una auditoria posterior estima que entre el 10% y el 15% de las filas emparejan una pregunta con la respuesta de otra pregunta distinta, lo que introduce ruido en el objetivo de preferencia.

## Capacidades

- Generacion de texto en ingles con plantilla de chat.
- Razonamiento matematico de varios pasos: resolucion de problemas aritmeticos y algebraicos, con respuestas finales frecuentemente en formato `\boxed{}`.
- Capacidad de seguir instrucciones de formato en la peticion, aunque con fiabilidad baja (ver limitaciones).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes o razonamiento multi-paso estructurado mas alla del razonamiento matematico.
- Capacidades multilingues: solo ingles segun los metadatos (`language: en`).
- Capacidades especiales: no se documentan modo de pensamiento explicito, vision ni audio.

## Casos de uso

- Investigacion sobre optimizacion de preferencias segmentada: el modelo sirve como punto de comparacion controlado frente a las demas etapas de la serie HiPO para medir el efecto de los pesos por segmento en el razonamiento matematico.
- Evaluacion de colapso de formato: util para estudiar por que las etiquetas de segmento sin perdida no se aprenden, comparando la salida del modelo con el prompt estructurado Rq/Mt/Ra.
- Generacion de soluciones matematicas en ingles para conjuntos tipo GSM8K o MATH-500: con el prompt zero-shot obtiene 78.0 en GSM8K y 67.0 en MATH-500, adecuado para experimentos academicos con re-grader automatico (math_verify).
- Analisis de longitud de respuesta y bucles de repeticion: el 9.3% de las respuestas se cortan en el limite de 1024 tokens y el 2.6% entra en bucle, lo que lo convierte en un caso de estudio para tecnicas de control de repeticion y truncado.
- Reproduccion de resultados de un paper: el repositorio Death-Raider/MetaCognition contiene el codigo asociado, por lo que el checkpoint permite replicar la tabla de evaluacion del paper arXiv 2604.20140.
- Base para experimentos de destilacion o ajuste posterior: al ser un checkpoint intermedio de una cadena secuencial, puede usarse como punto de partida para estudiar la acumulacion de deriva entre etapas de DPO.

## Benchmarks y rendimiento

Evaluacion sobre 430 preguntas: primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, mas las 30 de AIME-24. Decodificacion greedy, 1024 tokens nuevos, plantilla de chat, una semilla.

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| few-shot con ejemplos resueltos (evaluacion principal) | 81.0 | 67.0 | 44.0 | 30.0 | 3.3 | 45.1 | 38.1 |
| zero-shot (solo pregunta) | 78.0 | 67.0 | 56.0 | 35.0 | 3.3 | 47.9 | 42.7 |
| instruccion pidiendo formato Rq/Mt/Ra | 73.0 | 63.0 | 48.0 | 25.0 | 0.0 | 41.8 | 31.8 |

Comparacion emparejada frente al modelo base allenai/Olmo-3-7B-Instruct-SFT (aciertos de este modelo que el base falla / viceversa, test de signos):

| Prompt | Ventaja / desventaja | p |
|---|---|---|
| few-shot con ejemplos resueltos | +37 / -54 | 0.0929 |
| zero-shot | +32 / -47 | 0.115 |
| instruccion de formato Rq/Mt/Ra | +44 / -62 | 0.0982 |

Forma de las respuestas con el prompt few-shot: 0.0% usa el formato Rq/Mt/Ra; longitud mediana de respuesta 1222 caracteres; 9.3% cortadas en el limite de tokens; 2.6% en bucle de repeticion; juez Claude Sonnet con rubrica de 11 metricas: 48.3% correctas, media de rubrica 6.59/10.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 14.6 GB de pesos, mas cache KV; en la practica se necesitan alrededor de 16-18 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8 GB; en 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 24 GB (esta ultima con margen ajustado).
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en bf16 con contexto moderado, y en GPUs de 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan documentados en la informacion disponible, aunque al ser un transformer estandar de 7B son compatibles en principio con las herramientas habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media evaluacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-sequential-1-Mt-bias | 7.298.011.136 | no disponible | 45.1 (few-shot) / 47.9 (zero-shot) | apache-2.0 | Hugging Face, 18 descargas |
| allenai/Olmo-3-7B-Instruct-SFT (modelo base) | 7B (aproximado) | no disponible | 48.9 (few-shot) | no disponible en la informacion | Hugging Face |
| HiPO-v2-Olmo3-7B-sequential-0-Rq-bias (etapa previa) | 7.298.011.136 (misma serie) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Resto de la serie HiPO (4 runs single-objective y 4 etapas secuenciales) | 7B (aproximado) | no disponible | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Rendimiento inferior a su propio modelo base: 45.1 frente a 48.9 en la evaluacion principal few-shot, con diferencias no significativas (p = 0.0929 en el test de signos).
- Colapso de formato: escribe el formato Rq/Mt/Ra en el 0% de las respuestas few-shot y responde mayoritariamente en prosa, incluso cuando se le pide el formato explicitamente. Las etiquetas de segmento no reciben perdida, por lo que nada en el entrenamiento sostiene el formato.
- Respuestas largas: aproximadamente el 9% alcanza el limite de 1024 tokens y el 2.6% entra en bucles de repeticion.
- Ruido en los datos: una auditoria estima que entre el 10% y el 15% de las filas emparejan una pregunta con la respuesta de otra pregunta distinta.
- Evaluacion debil: una sola semilla, 100 preguntas por benchmark (30 en AIME-24) y sin busqueda de tasa de aprendizaje, por lo que diferencias de pocos puntos no son significativas.
- Solo ingles; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion en problemas matematicos fuera de la distribucion de entrenamiento; en AIME-24 solo acierta 3.3 en few-shot y 0.0 con la instruccion de formato.
- Es un checkpoint de investigacion, no un asistente de proposito general; no se recomienda su uso en produccion sin evaluacion adicional.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y los datos de preferencia pueden tener condiciones propias no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-1-Mt-bias
- Modelo base (etapa previa): https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-sequential-0-Rq-bias
- Modelo de partida de la serie: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Paper: https://arxiv.org/abs/2604.20140
- Codigo: https://github.com/Death-Raider/MetaCognition
