# 96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul

## Resumen

Qwen3-4B-Multilingual-Reasoning-RL-Mul es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B, desarrollado por el usuario 96kevinli29. Parte de un checkpoint intermedio propio (Qwen3-4B-Multilingual-Reasoning-SFT) y se entrena con PPO sobre problemas matematicos localizados, con el objetivo de que el modelo razone en el idioma en que se le plantea la pregunta y no derive al ingles. El modelo resuelve un problema concreto de los modelos de razonamiento abiertos: muchos responden correctamente a un problema en frances, espanol o arabe pero desarrollan la cadena de pensamiento en ingles, lo que impide al usuario verificar los pasos.

El modelo tiene 4.411.424.256 parametros, arquitectura transformer causal derivada de Qwen3-4B y licencia Apache 2.0. Cubre seis idiomas (ingles, chino, espanol, frances, arabe y ruso) y esta disenado especificamente para razonamiento matematico multilingue con cadenas de pensamiento visibles en el idioma solicitado.

La relevancia actual del modelo radica en su enfoque de recompensa: la funcion `R = C · (0.7 + 0.3 · ℓ)` hace que la correccion de la respuesta condicione la puntuacion de idioma, de modo que una respuesta incorrecta no obtiene nada. Esto reduce drasticamente las respuestas que no terminan (del 21,1% del modelo SFT al 1,8%) y mantiene el razonamiento en el idioma pedido en el 99,7% de los casos. El trabajo esta asociado a un paper en arXiv (2609.37104) y aceptado en AAAI 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (presupuesto de evaluacion de 24.576 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 4.400 millones de parametros, heredado de Qwen3-4B, sobre el que se aplica un pipeline de post-entrenamiento en dos fases: primero un ajuste supervisado (SFT) que da lugar a Qwen3-4B-Multilingual-Reasoning-SFT, y despues 200 pasos de PPO con aprendizaje por refuerzo verificable (RLVR) sobre prompts matematicos localizados. El entrenamiento se realiza con la libreria verl y el dataset 96kevinli29/DAPO-Math-17K-Multilingual, una version multilingue de DAPO-Math-17K.

La innovacion tecnica principal es la funcion de recompensa con compuerta: `R = C · (0.7 + 0.3 · ℓ)`, donde `C` es la correccion de la respuesta y `ℓ` la puntuacion de idioma. Al multiplicar en lugar de sumar, una respuesta incorrecta obtiene recompensa cero independientemente de si el razonamiento esta en el idioma adecuado, lo que evita que el modelo aprenda a razonar en el idioma pedido a costa de resolver peor. El autor publica dos ejecuciones emparejadas que solo difieren en la recompensa (aditiva frente a compuerta), lo que permite aislar el efecto del diseno de la recompensa. Una tercera ejecucion premiada solo por correccion tambien elimina el bucle infinito, pero vuelve a derivar al ingles.

## Capacidades

- Generacion de texto y razonamiento matematico con cadenas de pensamiento visibles en el idioma de la consulta (chino, espanol, frances, arabe y ruso, ademas del ingles).
- Razonamiento de competicion: problemas de AIME y AMC resueltos con exactitud del 61,7% de media en los cinco idiomas no ingleses.
- Terminacion fiable de la respuesta: solo el 1,8% de las respuestas no inglesas no terminan, frente al 21,1% del modelo SFT de partida.
- Control de la longitud del razonamiento: la mediana de respuesta baja de 7.673 a 4.463 tokens respecto al SFT.
- Capacidad de resolver el problema en la lengua solicitada en el 99,7% de los casos (metrica "reasoning in the requested language").
- Soporte de conversacion multi-turno (tag conversational en la model card).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito en la informacion proporcionada.

## Casos de uso

- Tutoria matematica en espanol: un estudiante que plantea un problema en castellano recibe la resolucion paso a paso en castellano, de modo que puede seguir y verificar cada paso del razonamiento en lugar de recibir una cadena de pensamiento en ingles.
- Evaluacion educativa multilingue: el modelo puede corregir y explicar ejercicios de matematicas en cinco idiomas no ingleses con razonamiento trazable, util para plataformas que operan en varios mercados linguisticos.
- Investigacion sobre post-entrenamiento con RL: el par de ejecuciones emparejadas (recompensa aditiva frente a compuerta) sirve como caso de estudio reproducible para disenar funciones de recompensa en RLVR multilingue.
- Generacion de soluciones verificables en produccion: la metrica "delivered" (correcta, en el idioma pedido y terminada) del 61,4% permite filtrar respuestas de forma automatica sin revisar manualmente el idioma del razonamiento.
- Asistentes de estudio para lenguas no inglesas: con 4.400 millones de parametros el modelo se puede desplegar en infraestructura modesta, lo que facilita ofrecer razonamiento matematico en arabe o ruso sin depender de APIs externas.
- Benchmarking de modelos multilingues: el dataset Multilingual-Math-Reasoning-Eval y las metricas J@1/J@16 permiten comparar modelos de razonamiento por idioma con un protocolo comun.
- Sistemas de respuesta con presupuesto de tokens: el 56,7% de respuestas entregadas dentro de 8.000 tokens lo hace adecuado para entornos con limites estrictos de longitud de salida.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 70 problemas de competicion (30 de AIME-2026 y 40 de AMC-2023) por idioma, 16 muestras cada uno, temperatura 0,7 y presupuesto de 24.576 tokens. La tabla muestra la media de chino, espanol, frances, arabe y ruso.

| Metrica | Released | SFT | RL aditiva | RL compuerta |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma pedido | 39,8% | 99,4% | 99,6% | 99,7% |
| No termina | 4,7% | 21,1% | 1,2% | 1,8% |
| Delivered (J@1) | 28,6% | 60,2% | 59,8% | 61,4% |
| Delivered, mejor de 16 (J@16) | 35,7% | 84,6% | 83,1% | 83,7% |
| Delivered dentro de 8K tokens | 22,0% | 47,0% | 55,9% | 56,7% |
| Mediana de respuesta (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma del modelo RL compuerta:

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Ingles | 67,1% | 100,0% | 0,4% | 67,1% | 87,1% | 3.591 |
| Chino | 60,5% | 100,0% | 2,3% | 60,5% | 82,9% | 3.758 |
| Espanol | 62,4% | 99,8% | 1,1% | 62,3% | 84,3% | 4.306 |
| Frances | 63,0% | 99,7% | 0,4% | 62,9% | 82,9% | 4.244 |
| Arabe | 59,1% | 98,8% | 2,3% | 57,9% | 84,3% | 4.904 |
| Ruso | 63,4% | 100,0% | 2,9% | 63,3% | 84,3% | 5.102 |

Otras evaluaciones (media no inglesa, metrica delivered):

| Benchmark | Released | SFT | RL aditiva | RL compuerta |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite (588 preguntas) | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9 GB solo para pesos, mas cache KV; en la practica conviene contar con 12-16 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 5-6 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 3-4 GB de pesos.
- GPU de centro de datos: A100 (40/80 GB), H100, L40S; sobredimensionadas para el modelo, utiles para alto throughput por lotes.
- GPU de consumo: cabe en RTX 4090 (24 GB) sin cuantizar y en RTX 3090, RTX 4070 Ti o superiores con cuantizacion; en GPUs de 8 GB es viable con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag text-generation-inference), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no se confirma su disponibilidad en la informacion proporcionada).
- Latencia y throughput: no disponibles en la informacion proporcionada; a modo de referencia, la mediana de respuesta es de 4.463 tokens en los idiomas no ingleses, lo que condiciona el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento en idioma pedido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4,4 B | no disponible | 99,7% (5 idiomas no ingleses) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4 B | no disponible | 99,4% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4,4 B | no disponible | 99,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4,4 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparacion con modelos de otros autores (por ejemplo, otros Qwen3-4B ajustados o modelos de razonamiento de 4 B como Phi-4-mini o Gemma 3 4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- El ajuste se centra en matematicas de competicion; el rendimiento en otras tareas de razonamiento o en codigo no se documenta.
- El modelo SFT de partida era peor resolviendo (61,4% de acierto) que el modelo liberado original (76,2%): el RL mejora la terminacion y el idioma, pero no recupera la exactitud original, un compromiso que conviene tener en cuenta.
- El arabe es el idioma con peor rendimiento (57,9% J@1, 2,3% de respuestas sin terminar) y el ruso el que genera respuestas mas largas (mediana de 5.102 tokens).
- Riesgo de alucinacion en pasos intermedios del razonamiento: una respuesta final correcta no garantiza que la cadena de pensamiento sea valida.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial; aun asi, conviene revisar las condiciones del modelo base Qwen3-4B y de los datos de entrenamiento.
- El tag region:us y la dependencia de transformers limitan el ecosistema de despliegue; no se confirma la existencia de pesos GGUF para llama.cpp u Ollama.
- La fecha de creacion del repositorio (2026) y las referencias a AIME-2026 y AAAI 2027 indican que se trata de un trabajo reciente; la validacion externa es aun escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Modelo SFT de partida: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Ejecucion emparejada con recompensa aditiva: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper (arXiv 2609.37104): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
