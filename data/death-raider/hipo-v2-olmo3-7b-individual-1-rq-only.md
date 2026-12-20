# Death-Raider/HiPO-v2-Olmo3-7B-individual-1-Rq-only

## Resumen

HiPO-v2-Olmo3-7B-individual-1-Rq-only es un checkpoint de investigacion de 7.298.011.136 parametros, derivado mediante optimizacion de preferencias (DPO) de `allenai/Olmo-3-7B-Instruct-SFT`. Forma parte de una serie de diez modelos entrenados para HiPO (Hierarchical Preference Optimization, arXiv 2604.20140), un marco que descompone cada respuesta en tres segmentos —Rq (pregunta reformulada), Mt (razonamiento o metodo) y Ra (respuesta final)— y aplica la perdida de preferencia por segmento y sobre la respuesta completa. Este checkpoint concreto es una ejecucion de objetivo unico en la que solo se optimiza el segmento Rq (pesos Rq/Mt/Ra/full = 1.0/0.0/0.0/0.0).

El modelo esta pensado como material de investigacion reproducible, no como asistente generalista. El autor publica los resultados tal cual, incluidos los negativos: en la evaluacion principal con prompt few-shot obtiene una media de 42,7 frente a 48,9 de su modelo base, y el analisis emparejado indica un empeoramiento estadisticamente significativo (+31 / -60, p = 0.00311). Su interes radica en documentar el efecto de aislar un unico segmento en el proceso de alineamiento, no en ofrecer mejoras de rendimiento.

La relevancia actual es metodologica: la serie HiPO proporciona un conjunto controlado de ablaciones (SFT, cuatro ejecuciones de objetivo unico y cinco etapas secuenciales) sobre el mismo modelo base y el mismo dataset de matematicas, lo que permite estudiar como cada componente de la descomposicion Rq/Mt/Ra afecta al comportamiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3); detalles internos no disponibles |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `allenai/Olmo-3-7B-Instruct-SFT`, un transformer decoder-only de 7.298.011.136 parametros. Sobre esa base se aplica DPO con beta = 0.2, calculado por segmento (Rq, Mt, Ra) y sobre la respuesta completa, combinados con pesos por etapa. En este checkpoint los pesos son 1.0 para Rq y 0.0 para el resto, de modo que unicamente el segmento de reformulacion de la pregunta recibe gradiente de preferencia.

Los datos de entrenamiento son 1.995 pares de preferencia de preguntas de matematicas (399 adicionales reservados para validacion). Cada respuesta se divide en los tres segmentos Rq, Mt y Ra, con una version elegida y otra rechazada para cada uno; las etiquetas de segmento (`Rq:`, `Mt:`, `Ra:`) no participan en ningun termino de la perdida. Una auditoria posterior estima que entre el 10% y el 15% de las filas emparejan una consulta con la respuesta de otra pregunta distinta. El entrenamiento usa batch 4, hasta 5 epocas por etapa, plantilla de chat y tasa de aprendizaje 1e-06; en esta ejecucion se corrieron 3 epocas y se conservo la epoca 2, con perdidas de validacion por epoca de 0.124, 0.122 y 0.126. La perdida de validacion por segmento en la epoca conservada fue Rq 0.122, Mt 0.759, Ra 0.744 y full 0.112.

El modelo base tambien actua como referencia congelada para la perdida de preferencia. Las ejecuciones secuenciales de la serie encadenan etapas: cada una parte del checkpoint conservado de la anterior.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Razonamiento matematico de varios pasos, orientado a problemas de aritmetica y competicion (GSM8K, MATH-500, Gaokao-2023-EN, MinervaMath, AIME-24 en la evaluacion del autor).
- Produccion del formato estructurado Rq/Mt/Ra cuando se solicita por instruccion: 97,7% de las respuestas lo usan en el prompt few-shot.
- Reformulacion de preguntas (segmento Rq), que es el unico objetivo optimizado en este checkpoint.
- Generacion con decodificacion greedy estable: 0,0% de bucles de repeticion y 1,9% de respuestas truncadas por limite de tokens (estimacion) en la evaluacion few-shot.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible; el modelo esta documentado como checkpoint de investigacion, no como asistente generalista.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision, audio o modo de pensamiento explicito: no disponibles.

## Casos de uso

- Investigacion en optimizacion de preferencias: el checkpoint sirve como punto de comparacion dentro de la serie HiPO para medir el efecto aislado de optimizar solo el segmento Rq frente a Mt, Ra, respuesta completa o las etapas secuenciales.
- Estudio de descomposicion de respuestas: permite analizar como el modelo reformula preguntas (Rq) antes de razonar, util para disenar esquemas de prompting estructurado en tareas de matematicas.
- Reproduccion de experimentos: con 1.995 pares de preferencia, batch 4 y 3 epocas documentadas, es viable reproducir el entrenamiento en una GPU unica de 24 GB o superior con transformers y DPO.
- Generacion de conjuntos sinteticos de reformulaciones de preguntas: el segmento Rq puede emplearse para parafrasear enunciados matematicos en ingles y construir variantes de un dataset de evaluacion.
- Analisis de degradacion por alineamiento: al estar documentado el empeoramiento frente al base (+31 / -60 en few-shot), es un caso de estudio para medir regresion de capacidades tras DPO con datos ruidosos.
- Evaluacion de pipelines de re-grading matematico: los resultados publicados usan un re-grader basado en math_verify mas comprobacion numerica de la respuesta final, y el modelo sirve para validar ese tipo de evaluadores con respuestas en formato Rq/Mt/Ra.
- Docencia y formacion: ejemplo practico de DPO por segmentos, con hiperparametros, curvas de perdida de validacion y resultados negativos publicados de forma transparente.

## Benchmarks y rendimiento

Evaluacion del autor sobre 430 preguntas (primeras 100 de GSM8K, MATH-500, Gaokao-2023-EN y MinervaMath, mas las 30 de AIME-24), decodificacion greedy, 1.024 tokens nuevos, una semilla. La exactitud usa un re-grader (math_verify mas comprobacion numerica de la respuesta final).

| Prompt | GSM8K | MATH-500 | Gaokao-2023-EN | MinervaMath | AIME-24 | Media | Media exact-match |
|---|---|---|---|---|---|---|---|
| Few-shot con ejemplos resueltos (evaluacion principal) | 82,0 | 61,0 | 38,0 | 29,0 | 3,3 | 42,7 | 30,7 |
| Zero-shot (solo pregunta) | 74,0 | 74,0 | 60,0 | 38,0 | 10,0 | 51,2 | 46,2 |
| Instruccion pidiendo formato Rq/Mt/Ra | 71,0 | 65,0 | 37,0 | 33,0 | 13,3 | 43,9 | 32,2 |

Comparacion emparejada frente al modelo base `allenai/Olmo-3-7B-Instruct-SFT` en las mismas 430 preguntas (aciertos de este modelo que el base falla / viceversa, test de signos):

| Prompt | A favor / en contra | p |
|---|---|---|
| Few-shot con ejemplos resueltos | +31 / -60 | 0.00311 |
| Zero-shot (solo pregunta) | +15 / -18 | 0.728 |
| Instruccion pidiendo formato Rq/Mt/Ra | +33 / -50 | 0.0784 |

Forma de las respuestas con prompt few-shot: 97,7% usan el formato Rq/Mt/Ra; longitud mediana de respuesta de 1.028 caracteres; 1,9% truncadas por limite de tokens (estimacion); 0,0% en bucle de repeticion.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 14,6 GB en fp16/bf16 (pesos de 7,3 mil millones de parametros a 2 bytes, mas cache KV y overhead); alrededor de 8 GB en cuantizacion de 8 bits y 4-5 GB en cuantizacion de 4 bits, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servir en bf16 con lotes; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 de una sola peticion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"` (uso documentado por el autor); vLLM, TGI o llama.cpp son compatibles a nivel de arquitectura OLMo, aunque no estan verificados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; el autor solo documenta generacion greedy con 1.024 tokens nuevos por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (few-shot, media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPO-v2-Olmo3-7B-individual-1-Rq-only (este) | 7,30 B | no disponible | 42,7 | apache-2.0 | Hugging Face, 9 descargas |
| allenai/Olmo-3-7B-Instruct-SFT (base) | 7,30 B | no disponible | 48,9 | apache-2.0 | Hugging Face |
| Resto de la serie HiPO (9 checkpoints) | 7,30 B | no disponible | no disponible en la informacion proporcionada | apache-2.0 | GitHub Death-Raider/MetaCognition |

No se dispone de datos de benchmarks de otros modelos de 7B comparables (por ejemplo, familias Llama o Qwen) en la informacion proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Empeora a su modelo base en la evaluacion principal: 42,7 frente a 48,9 en few-shot, con diferencia significativa (+31 / -60, p = 0.00311). No debe usarse como sustituto del base.
- Es un checkpoint de investigacion, no un asistente generalista; el propio autor lo advierte.
- Datos ruidosos: entre el 10% y el 15% de los pares de preferencia emparejan una consulta con la respuesta de otra pregunta distinta.
- Evaluacion limitada: una sola semilla, 100 preguntas por benchmark (30 en AIME-24) y sin busqueda de tasa de aprendizaje; diferencias de pocos puntos entre modelos de la serie no son significativas.
- Solo ingles; sin soporte multilingue documentado.
- Riesgo de alucinacion en problemas matematicos fuera de la distribucion del dataset de preferencias (preguntas de matematicas en ingles).
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones que deben revisarse.
- No hay cuantizaciones oficiales ni datos de contexto maximo publicados, lo que complica el despliegue en produccion.
- El formato Rq/Mt/Ra puede aparecer aunque no se solicite, lo que afecta a integraciones que esperen texto plano.

## Enlaces

- Hugging Face: https://huggingface.co/Death-Raider/HiPO-v2-Olmo3-7B-individual-1-Rq-only
- Paper HiPO: https://arxiv.org/abs/2604.20140
- Codigo: https://github.com/Death-Raider/MetaCognition
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
