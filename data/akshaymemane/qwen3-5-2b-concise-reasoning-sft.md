# akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT

## Resumen

Qwen3.5-2B-Concise-Reasoning-SFT es un ajuste fino (fine-tune) de texto del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario akshaymemane. El objetivo del modelo es reducir el numero de tokens de razonamiento que genera en problemas matematicos y en preguntas de ciencia de opcion multiple, de forma que complete mas respuestas dentro de un presupuesto fijo de tokens. Se entrena mediante rejection-sampling fine-tuning (SFT sobre las respuestas correctas mas cortas del propio modelo padre).

El modelo base Qwen3.5-2B es un modelo vision-lenguaje; este checkpoint elimina el codificador de vision y conserva unicamente el modelo de lenguaje (`Qwen3_5ForCausalLM`), por lo que no acepta imagenes. Cuenta con 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y un repositorio de 3,8 GB en safetensors.

El modelo es relevante porque demuestra que un fine-tune pequeno y barato puede mejorar de forma significativa las metricas agregadas en tareas de razonamiento simplemente haciendo que el modelo "piense menos" y termine antes, sin aumentar su precision cuando ambos modelos completan el razonamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), sin codificador de vision |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3.5-2B no se detalla en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo de lenguaje de Qwen3.5-2B, un transformer decoder-only. El checkpoint se publica bajo la clase `Qwen3_5ForCausalLM` y el codificador de vision del modelo padre ha sido eliminado, por lo que la arquitectura resultante es exclusivamente de texto. No se detalla en la informacion el numero de capas, dimensiones ocultas ni el mecanismo de atencion exacto (el modelo padre parece incorporar atencion lineal opcional, segun se menciona en la seccion de latencia).

El entrenamiento emplea rejection-sampling fine-tuning: se generan respuestas con el modelo padre, se filtran las correctas y se seleccionan las mas cortas como objetivo de entrenamiento. Los prompts de entrenamiento provienen de los splits de entrenamiento de GSM8K y ARC (con solapamiento con test eliminado). No se menciona el uso de RLHF ni DPO en este run (el run S2 con DPO empeoro los resultados). Corresponde al run "B2" de un experimento sobre eficiencia de razonamiento. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento paso a paso en modo thinking.
- Razonamiento matematico (problemas de aritmetica tipo GSM8K) con respuesta final en `\boxed{}`.
- Razonamiento cientifico de opcion multiple (tipo ARC-Challenge y MMLU-Redux).
- Capacidad de seguir instrucciones basicas (evaluado con IFEval, aunque sin datos de entrenamiento especificos de instruction-following).
- Modo de razonamiento conciso: genera menos tokens de razonamiento que el modelo padre.
- No soporta vision (codificador eliminado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning mas alla del razonamiento interno.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Resolucion de problemas matematicos en produccion: el modelo reduce el consumo de tokens de razonamiento y termina mas respuestas dentro de un presupuesto fijo, lo que abarata la inferencia en pipelines de resolucion de problemas aritmeticos.
- Preguntas de ciencia de opcion multiple: adecuado para sistemas de evaluacion automatica o tutoria que necesitan respuestas con letra en `\boxed{}` y latencia controlada.
- Evaluacion de eficiencia de razonamiento: util como referencia en experimentos academicos sobre destilacion y rejection sampling aplicados a modelos pequenos.
- Despliegue en hardware modesto: con ~1,88 B de parametros cabe en GPU de consumo (una GPU de 16 GB se usa en la evaluacion), lo que permite servir el modelo en entornos con recursos limitados.
- Generacion de respuestas con presupuesto de tokens acotado: util en aplicaciones donde el coste por token es critico y se prefiere una respuesta mas corta a una cadena de razonamiento larga.
- Prototipado de asistentes de estudio en ingles: para preguntas de matematicas y ciencia con razonamiento breve y respuesta final verificable.
- Base para nuevos fine-tunes: al ser Apache 2.0 y de tamano pequeno, sirve como punto de partida para ajustes especificos en dominios cientificos o matematicos.

## Benchmarks y rendimiento

Resultados en conjuntos de test reservados, una muestra por pregunta, modo thinking, maximo 16.384 tokens nuevos; una respuesta que alcanza el limite cuenta como incorrecta.

| Modelo | All (3.032) | ARC-Challenge (1.172) | GSM8K (1.319) | IFEval (541) | Tokens de razonamiento medios | Alcanza el limite de 16.384 |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (padre) | 74,80% | 85,24% | 65,05% | 75,97% | 7.417 | 595 (19,6%) |
| Padre + system prompt conciso | 76,75% | 86,09% | 68,16% | 77,45% | 7.120 | 533 (17,6%) |
| Self-distillation (S1) | 77,11% | 87,29% | 67,93% | 77,45% | 7.161 | 515 (17,0%) |
| S1 + DPO (S2) | 71,70% | 82,34% | 59,89% | 77,45% | 8.241 | 696 (23,0%) |
| Este modelo (B2) | 84,33% | 91,30% | 81,27% | 76,71% | 5.050 | 271 (8,9%) |

Intervalos de confianza del 95% (Wilson) para padre frente a B2:

| Benchmark | Padre | B2 | IC 95% padre | IC 95% B2 |
|---|---|---|---|---|
| All | 74,80% (2268/3032) | 84,33% (2557/3032) | 73,2–76,3 | 83,0–85,6 |
| ARC-Challenge | 85,24% (999/1172) | 91,30% (1070/1172) | 83,1–87,2 | 89,5–92,8 |
| GSM8K | 65,05% (858/1319) | 81,27% (1072/1319) | 62,4–67,6 | 79,1–83,3 |
| IFEval | 75,97% (411/541) | 76,71% (415/541) | 72,2–79,4 | 73,0–80,1 |

Comprobacion de conocimiento general (MMLU-Redux 2.0, 1.140 preguntas):

| Modelo | MMLU-Redux (1.140) | IC 95% | Tokens de razonamiento medios |
|---|---|---|---|
| Qwen3.5-2B (padre) | 60,79% (693/1140) | 57,9–63,6 | 9.674 |
| Este modelo (B2) | 72,54% (827/1140) | 69,9–75,1 | 6.877 |

Comparacion pareada en MMLU-Redux: solo acierta el padre 34, solo acierta B2 168, McNemar exacto p = 1,67e-22.

Latencia por pregunta (transformers, batch 1, bf16, una GPU de 16 GB, sin kernels de atencion lineal opcionales; primeras 50 preguntas de GSM8K):

| Modelo | Preguntas | Mediana | Percentil 95 |
|---|---|---|---|
| Qwen3.5-2B (padre) | 50 | 335 s | 388 s |
| Este modelo (B2) | 50 | 120 s | 384 s |

## Requisitos de hardware

- VRAM estimada: con ~1,88 B de parametros, en bf16 requiere aproximadamente 3,8 GB de pesos mas memoria de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits cabria en GPUs de 4–8 GB.
- GPU recomendadas: la evaluacion se realizo en una unica GPU de 16 GB; tambien cabe en RTX 4090, RTX 4080, A100, H100 y GPUs de consumo con al menos 8 GB en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8–16 GB de VRAM.
- Opciones de despliegue: transformers (usado en la evaluacion), vLLM 0.34 (usado para los benchmarks), y presumiblemente llama.cpp y Ollama si se generan pesos GGUF (no se documenta en la informacion).
- Latencia y throughput: mediana de 120 s por pregunta en las 50 primeras de GSM8K con transformers, batch 1 y bf16 en una GPU de 16 GB; el throughput absoluto depende del hardware y del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | ARC-Challenge | Licencia |
|---|---|---|---|---|---|
| Este modelo (B2) | ~1,88 B | no disponible | 81,27% | 91,30% | Apache 2.0 |
| Qwen3.5-2B (padre) | ~1,88 B | no disponible | 65,05% | 85,24% | Apache 2.0 |
| Self-distillation (S1) | ~1,88 B | no disponible | 67,93% | 87,29% | Apache 2.0 |
| S1 + DPO (S2) | ~1,88 B | no disponible | 59,89% | 82,34% | Apache 2.0 |

No se dispone de datos de otros modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es mas preciso que su padre cuando ambos completan el razonamiento; la mejora agregada proviene de terminar mas respuestas dentro del presupuesto de tokens. Con un presupuesto mayor, la brecha se reduciria.
- En IFEval el modelo es ligeramente peor que el padre cuando ambos terminan (395 frente a 405 aciertos de 495), aunque la diferencia global esta dentro del ruido.
- No acepta imagenes: el codificador de vision ha sido eliminado.
- Solo soporta ingles segun la model card.
- No se ha entrenado con datos de instruction-following, por lo que su comportamiento en tareas de seguimiento de instrucciones genericas es limitado.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad; el modelo puede generar respuestas plausibles pero incorrectas, especialmente fuera de matematicas y ciencia de opcion multiple.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-2B.
- Los resultados de benchmarks son del harness propio del autor y no son comparables con puntuaciones de terceros.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshaymemane/Qwen3.5-2B-Concise-Reasoning-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
