# 96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul

## Resumen

Qwen3-4B-Multilingual-Reasoning-RL-Mul es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B de Alibaba, desarrollado por el usuario 96kevinli29. El modelo parte de un checkpoint intermedio entrenado con supervisión (SFT) y aplica 200 pasos de PPO sobre problemas matematicos localizados a cinco idiomas no ingleses (chino, espanol, frances, arabe y ruso). Su objetivo es corregir un fallo concreto del modelo SFT: aunque razonaba en el idioma solicitado, un 21,1% de sus respuestas no terminaban nunca, entrando en bucles de generacion.

La innovacion principal es la funcion de recompensa con compuerta, `R = C · (0.7 + 0.3 · ℓ)`, donde la correccion de la respuesta (`C`) multiplica a una puntuacion de idioma (`ℓ`). De este modo, una respuesta incorrecta no obtiene ninguna recompensa aunque razone en el idioma pedido, lo que evita el atajo de "razonar bien en el idioma pero responder mal". El resultado es un modelo de 4.411 millones de parametros con licencia Apache 2.0 que reduce las respuestas sin terminar al 1,8% y mantiene el razonamiento en el idioma solicitado en el 99,7% de los casos.

El modelo es relevante para quienes necesitan razonamiento matematico multilingue fiable en produccion con un presupuesto de hardware modesto, y como caso de estudio de diseno de recompensas en RLVR (reinforcement learning with verifiable rewards). Forma parte de un conjunto de tres ejecuciones comparables que difieren solo en la recompensa, lo que permite aislar el efecto del diseno de esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (presupuesto de evaluacion de 24.576 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer causal decoder-only de Qwen3-4B. El entrenamiento se estructura en dos fases: primero un ajuste supervisado (SFT) sobre el checkpoint Qwen3-4B-Multilingual-Reasoning-SFT, y despues 200 pasos de PPO (optimizacion de politica proximal) con el framework verl sobre el dataset 96kevinli29/DAPO-Math-17K-Multilingual, compuesto por problemas matematicos localizados a los cinco idiomas no ingleses. Se trata, por tanto, de RLVR: el refuerzo se guia por una recompensa verificable (la correccion de la respuesta final).

La innovacion tecnica central es la recompensa con compuerta `R = C · (0.7 + 0.3 · ℓ)`. La correccion `C` actua como puerta: si la respuesta es incorrecta, la recompensa es cero con independencia de la calidad linguistica. La puntuacion de idioma `ℓ` modula hasta un 30% adicional. El autor publica dos ejecuciones emparejadas mas: una con recompensa aditiva (RL-Sum) y otra solo con correccion, que deja de entrar en bucles pero deriva de vuelta al ingles. Esto permite atribuir la mejora en terminacion y adherencia linguistica al diseno de la recompensa y no a otros factores.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, AMC) con cadena de pensamiento visible.
- Razonamiento en el idioma de la instruccion: chino, espanol, frances, arabe y ruso, ademas de ingles, con una tasa de adherencia del 99,7% en la media no inglesa.
- Terminacion fiable de la respuesta: solo un 1,8% de respuestas sin terminar en la media no inglesa (frente al 21,1% del SFT).
- Reduccion de la longitud de respuesta: mediana de 4.463 tokens frente a 7.673 del SFT.
- Capacidad multilingue evaluada en cinco idiomas no ingleses con prompts localizados.
- Soporte de plantilla de chat conversacional (apply_chat_template) para uso multi-turno.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria matematica multilingue: el modelo resuelve problemas de competicion razonando en el idioma del estudiante (espanol, frances, arabe, ruso o chino), lo que lo hace adecuado para plataformas educativas que atienden a varios mercados sin reentrenar por idioma.
- Generacion de soluciones paso a paso en produccion: la baja tasa de respuestas sin terminar (1,8%) y la mediana de 4.463 tokens reducen costes de inferencia y evitan timeouts en pipelines automatizados.
- Evaluacion y benchmarking de razonamiento multilingue: sirve como referencia para medir la adherencia linguistica y la terminacion en tareas de matemáticas, gracias a su metrica J@1 documentada.
- Asistencia en investigacion: es un caso de estudio reproducible de diseno de recompensas en RLVR, con ejecuciones emparejadas publicadas (gated, additive, correctness-only) para comparar efectos.
- Despliegue en hardware modesto: con 4.411 millones de parametros y licencia Apache 2.0, puede servirse en una unica GPU de consumo para prototipos y aplicaciones internas.
- Localizacion de contenido tecnico-matematico: genera explicaciones y derivaciones en el idioma solicitado, util para documentacion o materiales didacticos multilingues.
- Filtrado y validacion de respuestas: su capacidad de terminar y mantenerse en el idioma permite usarlo como generador de candidatos en sistemas de verificacion de soluciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. Media sobre chino, espanol, frances, arabe y ruso:

| Metrica | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma solicitado | 39,8% | 99,4% | 99,6% | 99,7% |
| Sin terminar | 4,7% | 21,1% | 1,2% | 1,8% |
| Entregada (J@1) | 28,6% | 60,2% | 59,8% | 61,4% |
| Entregada, mejor de 16 (J@16) | 35,7% | 84,6% | 83,1% | 83,7% |
| Mediana de respuesta (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma (RL gated):

| Idioma | Correcta | En idioma | Sin terminar | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 67,1% | 100,0% | 0,4% | 67,1% | 87,1% | 3.591 |
| Chino | 60,5% | 100,0% | 2,3% | 60,5% | 82,9% | 3.758 |
| Espanol | 62,4% | 99,8% | 1,1% | 62,3% | 84,3% | 4.306 |
| Frances | 63,0% | 99,7% | 0,4% | 62,9% | 82,9% | 4.244 |
| Arabe | 59,1% | 98,8% | 2,3% | 57,9% | 84,3% | 4.904 |
| Ruso | 63,4% | 100,0% | 2,9% | 63,3% | 84,3% | 5.102 |

Otros benchmarks (media no inglesa, metrica J):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite (588 preguntas) | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9 GB para los pesos (4.411 millones de parametros), mas memoria para KV cache y activaciones; en la practica, entre 12 y 16 GB segun longitud de contexto.
- Cabe en GPUs de consumo: RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) con margen. En GPUs de 8 GB seria necesario cuantizar, pero no se documentan cuantizaciones oficiales.
- GPUs profesionales recomendadas para mayor throughput: A100, H100 o L40S, especialmente con lotes grandes y contexto largo.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag text-generation-inference) y endpoints compatibles; vLLM, llama.cpp y Ollama no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4.411 M | no disponible | RLVR multilingue (recompensa con compuerta) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4.411 M | no disponible | RLVR multilingue (recompensa aditiva) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4.411 M | no disponible | SFT multilingue (fase previa) | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4.000 M aprox. | no disponible | Modelo base de Alibaba | Apache 2.0 | Hugging Face |

Las tres variantes del autor comparten arquitectura y datos; difieren unicamente en la recompensa. Segun los resultados del autor, RL gated y RL additive rinden de forma comparable (J@1 de 61,4% frente a 59,8%), mientras que SFT tiene mas respuestas sin terminar (21,1%). No se dispone de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El ajuste se centra en matematicas de competicion; no hay evidencia de mejora en otras tareas de razonamiento.
- Solo se evaluan seis idiomas (en, zh, es, fr, ar, ru); el rendimiento en otros idiomas no esta documentado.
- La adherencia linguistica en arabe es la mas baja (98,8%) y la tasa de respuestas sin terminar en ruso la mas alta (2,9%) entre los idiomas evaluados.
- La correccion media en no ingles (61,7%) es inferior a la del modelo "Released" (76,2%), lo que sugiere una posible perdida de precision en matematicas a cambio de terminacion y adherencia linguistica.
- Riesgo de alucinacion en razonamiento matematico: el modelo puede producir derivaciones plausibles con resultados incorrectos, especialmente fuera de los dominios de entrenamiento.
- No se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene sus propias condiciones que conviene revisar.
- No se documentan cuantizaciones oficiales, tool calling ni soporte de agentes; verificar antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Modelo base SFT: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Variante con recompensa aditiva: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper (arXiv:2609.37104): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
