# 96kevinli29/Qwen3-4B-MathRL-Multilingual-Gated

## Resumen

Qwen3-4B-MathRL-Multilingual-Gated es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B de Alibaba, desarrollado por el usuario independiente 96kevinli29. El modelo parte de un SFT previo (Qwen3-4B-Multilingual-Reasoning-SFT) y aplica 200 pasos de PPO con una recompensa condicionada ("gated") que penaliza las respuestas incorrectas y premia el razonamiento en el idioma de la pregunta. El objetivo es resolver un problema concreto de los modelos de razonamiento abiertos: razonan en inglés aunque se les pregunte en frances, espanol o arabe, lo que impide al usuario verificar el proceso.

El modelo mantiene la arquitectura transformer densa de Qwen3-4B, con 4.411.424.256 parametros totales y licencia Apache 2.0. Su innovacion principal es la recompensa `R = C · (0.7 + 0.3 · ℓ)`, donde la correccion `C` multiplica a la puntuacion de idioma `ℓ`, de modo que una respuesta incorrecta no obtiene ninguna recompensa. Segun el autor, esto reduce las respuestas que no terminan del 21,1% (modelo SFT) al 1,8% y mantiene el razonamiento en el idioma solicitado en el 99,7% de los casos sobre el conjunto de evaluacion multilingue.

Es relevante para desarrolladores que necesitan razonamiento matematico verificable en idiomas distintos del ingles, especialmente en espanol, frances, arabe, ruso y chino, con respuestas mas cortas (mediana de 4.463 tokens frente a 7.673 del SFT) y menor tasa de bucles infinitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (presupuesto de evaluacion de 24.576 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles, chino, espanol, frances, arabe, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3, con 4.411 millones de parametros, afinado a partir de Qwen3-4B-Multilingual-Reasoning-SFT. El entrenamiento por refuerzo se realizo con PPO durante 200 pasos sobre prompts matematicos localizados, empleando el framework verl y el dataset DAPO-Math-17K-Multilingual. La recompensa gated `R = C · (0.7 + 0.3 · ℓ)` combina la correccion de la respuesta (`C`) con una puntuacion de idioma (`ℓ`), de forma que solo las respuestas correctas reciben credito por razonar en el idioma solicitado.

El autor reporta que este diseno corrige dos fallos del SFT: las respuestas que nunca terminan (del 21,1% al 1,8%) y la deriva al ingles. El modelo forma parte de un conjunto de tres ejecuciones comparables que solo difieren en la recompensa: aditiva, gated y solo correccion. La variante solo correccion tambien elimina los bucles pero vuelve al ingles, lo que sugiere que la senal de idioma es necesaria para mantener el comportamiento multilingue.

## Capacidades

- Generacion de texto y razonamiento matematico con cadena de pensamiento visible.
- Razonamiento en el idioma de la pregunta: chino, espanol, frances, arabe y ruso, ademas de ingles.
- Resolucion de problemas de competicion (AIME, AMC) con respuestas que terminan en la mayoria de los casos.
- Generacion conversacional (etiqueta conversational en Hugging Face).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la cadena de pensamiento.
- No se documenta capacidad de vision ni audio.
- No se documenta un modo "thinking" explicito mas alla del razonamiento visible de la cadena de pensamiento.

## Casos de uso

- Tutoria de matematicas en espanol: el modelo razona y responde en espanol, lo que permite al estudiante seguir cada paso del razonamiento y detectar errores, algo imposible si el proceso estuviera en ingles.
- Evaluacion automatizada de problemas de competicion: con una tasa de finalizacion del 98,2% en idiomas no ingleses, es adecuado para pipelines que necesitan respuestas completas sin bucles infinitos.
- Generacion de soluciones para plataformas educativas multilingues: cubre cinco idiomas no ingleses con una tasa de razonamiento en el idioma solicitado del 99,7%, lo que reduce la necesidad de traduccion posterior.
- Investigacion en post-entrenamiento con RL: el modelo y sus ejecuciones hermanas (recompensa aditiva y solo correccion) sirven como caso de estudio reproducible para comparar disenos de recompensa en verl.
- Atencion a estudiantes arabohablantes o rusohablantes: idiomas con menos cobertura en modelos abiertos de razonamiento, donde el modelo mantiene el razonamiento en el idioma del usuario (98,8% en arabe, 100% en ruso).
- Prototipado de asistentes de resolucion de problemas con presupuesto de tokens ajustado: la mediana de respuesta baja a 4.463 tokens y el 56,7% de las respuestas se entregan dentro de 8K tokens, lo que abarata la inferencia frente al SFT.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras cada uno, temperatura 0,7 y presupuesto de 24.576 tokens. Media sobre chino, espanol, frances, arabe y ruso:

| Metrica | Released | SFT | RL aditiva | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma solicitado | 39,8% | 99,4% | 99,6% | 99,7% |
| No finaliza | 4,7% | 21,1% | 1,2% | 1,8% |
| Entregada (J@1) | 28,6% | 60,2% | 59,8% | 61,4% |
| Entregada, mejor de 16 (J@16) | 35,7% | 84,6% | 83,1% | 83,7% |
| Entregada en menos de 8K tokens | 22,0% | 47,0% | 55,9% | 56,7% |
| Mediana de respuesta (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma (RL gated):

| Idioma | Correcto | En idioma | No finaliza | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 67,1% | 100,0% | 0,4% | 67,1% | 87,1% | 3.591 |
| Chino | 60,5% | 100,0% | 2,3% | 60,5% | 82,9% | 3.758 |
| Espanol | 62,4% | 99,8% | 1,1% | 62,3% | 84,3% | 4.306 |
| Frances | 63,0% | 99,7% | 0,4% | 62,9% | 82,9% | 4.244 |
| Arabe | 59,1% | 98,8% | 2,3% | 57,9% | 84,3% | 4.904 |
| Ruso | 63,4% | 100,0% | 2,9% | 63,3% | 84,3% | 5.102 |

Otros benchmarks (media no inglesa):

| Entregada (J) | Released | SFT | RL aditiva | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite (588 preguntas) | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB.
- Cuantizacion a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB.
- GPU profesionales: A100, H100 o L40S para despliegue con throughput alto.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 y en RTX 3090/4080 con cuantizacion; en GPUs de 8 GB requiere cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente vLLM, llama.cpp y Ollama si se generan pesos GGUF, aunque esto no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento en idioma no ingles | Licencia |
|---|---|---|---|---|
| Qwen3-4B-MathRL-Multilingual-Gated | 4,41B | No disponible | 99,7% (media 5 idiomas) | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B | No disponible | 99,4% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4,41B | No disponible | 99,6% | Apache 2.0 |
| Qwen3-4B (base) | 4,41B | No disponible | 39,8% (referencia "Released") | Apache 2.0 |

Las tres variantes comparten arquitectura y tamano; la diferencia esta en la recompensa del RL. La variante gated obtiene la mayor tasa de entrega (61,4% J@1) y la menor tasa de no finalizacion (1,8%), mientras que la aditiva es ligeramente mejor en MMLU-ProX-Lite (56,2% frente a 55,5%) y ligeramente peor en PolyMath (35,4% frente a 36,8%).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; el model-index indica `verified: false`.
- El modelo esta especializado en matematicas de competicion; su rendimiento en otras tareas (codigo, conocimiento general) no se documenta y puede degradarse respecto al Qwen3-4B base.
- La tasa de respuestas que no finalizan sigue siendo del 1,8% en idiomas no ingleses y del 2,9% en ruso, lo que exige timeouts o truncado en produccion.
- El rendimiento en arabe es el mas bajo (57,9% J@1) y el que mas tarda en responder (mediana de 4.904 tokens).
- Riesgo de alucinacion en problemas fuera de distribucion: el entrenamiento se limita a DAPO-Math-17K-Multilingual y a problemas de competicion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del Qwen3-4B base, cuyos terminos conviene revisar.
- El autor solo proporciona pesos en safetensors; no hay confirmacion de cuantizaciones GGUF oficiales, lo que limita el despliegue en hardware modesto sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-MathRL-Multilingual-Gated
- Modelo base SFT: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Variante con recompensa aditiva: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper (arXiv): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Qwen3-4B base: https://huggingface.co/Qwen/Qwen3-4B
