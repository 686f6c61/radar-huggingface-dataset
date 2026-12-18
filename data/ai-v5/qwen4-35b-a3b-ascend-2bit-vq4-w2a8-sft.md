# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT es un checkpoint de generacion de texto derivado del modelo Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos, arquitectura MoE) en su variante cuantizada VQ4-PTQ de 2,356 bits por peso en los expertos enrutados. Lo publica el usuario ai-v5 en Hugging Face bajo licencia Apache 2.0, y aplica 64 pasos de ajuste supervisado (SFT) de parametros completos sobre el checkpoint cuantizado, con un learning rate de 3e-6 para los parametros no expertos tras 8 pasos de warmup.

El modelo esta orientado a inferencia en hardware Ascend con un esquema de cuantizacion mixto: la rama W2 de los expertos enrutados usa pesos VQ4 empaquetados con activaciones MXFP8 (W2A8), mientras que el resto de ramas de los expertos y los parametros no expertos operan en BF16. Su relevancia radica en que demuestra que es posible recuperar capacidad de razonamiento simbolico tras una cuantizacion agresiva de 2 bits: en SemEval-2026 Task 11 (validez silogistica en ingles) sube de 78,53% a 95,81%, con un coste minimo en MMLU-Pro (-0,22 puntos porcentuales). Es un artefacto de investigacion, no un modelo de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible (la evaluacion usa un limite combinado de 16.384 tokens para razonamiento y respuesta final) |
| Tipos de cuantizacion | VQ4 (2,356 bits por peso en expertos enrutados), W2A8 con activaciones MXFP8 en la rama W2; BF16 en el resto de ramas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 56,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos, y hereda la cuantizacion VQ4-PTQ del checkpoint companion `ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8`. En la ruta de inferencia evaluada, la rama W2 de los expertos enrutados lee pesos VQ4 empaquetados con activaciones MXFP8 (W2A8), mientras que las demas ramas de los expertos y los parametros no expertos ejecutan la multiplicacion de matrices en BF16. El formato de expertos enrutados mantiene una media de 2,356 bits por peso.

El ajuste consiste en 64 pasos de SFT de parametros completos con 8 pasos de warmup y learning rate de 3e-6 para los parametros no expertos. No se detalla la composicion del dataset de SFT, el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Los resultados indican un ajuste muy dirigido a tareas de razonamiento logico/silogistico: la mejora en SemEval-2026 Task 11 es de +17,28 puntos porcentuales (36 respuestas pasan de incorrectas a correctas y 3 al contrario), mientras que MMLU-Pro permanece practicamente igual.

## Capacidades

- Generacion de texto en ingles y chino, con modo de razonamiento configurable: la evaluacion usa "default high thinking" con generacion libre y un limite combinado de 16.384 tokens para razonamiento y respuesta final, y tambien un modo "thinking off" con tope de 32 tokens.
- Razonamiento simbolico y logico: validez silogistica en ingles, con 95,81% de acierto en SemEval-2026 Task 11 Subtask 1 (183/191).
- Razonamiento de conocimiento general tipo MMLU-Pro: 52,57% en el test completo de 12.032 preguntas y 76,67% en el subconjunto de 150 preguntas con razonamiento activado.
- Respuesta a preguntas de opcion multiple con restricciones sobre las opciones disponibles (modo de respuesta corta sin razonamiento).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el unico multi-paso observado es el modo de razonamiento interno.
- Capacidades multimodales (vision, audio): no; el checkpoint es explicitamente text-only.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Evaluacion de razonamiento logico y silogistico en ingles: el modelo esta especificamente ajustado para tareas de validez silogistica (SemEval-2026 Task 11), por lo que es adecuado como referencia o baseline en investigacion sobre razonamiento formal con modelos cuantizados a 2 bits.
- Investigacion sobre cuantizacion extrema en MoE: sirve para estudiar como afecta un formato VQ4 de 2,356 bits por peso a la capacidad de razonamiento, comparando con el checkpoint PTQ sin SFT y con el Qwen4 FP8 oficial bajo prompts y decodificacion fijos.
- Experimentos de recuperacion de capacidad mediante SFT sobre modelos cuantizados: el caso demuestra que 64 pasos de SFT de parametros completos con learning rate bajo (3e-6) pueden recuperar +17,28 pp en una tarea concreta sin degradar MMLU-Pro de forma significativa (-0,22 pp).
- Despliegue en hardware Ascend con requisitos de memoria reducidos: el formato W2A8 con activaciones MXFP8 y BF16 en el resto de ramas esta pensado para entornos Ascend; el repo ocupa 56,1 GB, lo que permite cargar un MoE de 35B en aceleradores con memoria limitada frente a una version BF16 completa.
- Clasificacion y validacion de argumentos en chino o ingles: el modelo soporta ambos idiomas y puede usarse para tareas de respuesta a preguntas de opcion multiple con restricciones sobre las opciones, como en el protocolo de respuesta corta evaluado.
- Baseline academico reproducible: la model card documenta prompts, semillas (20261206), version del dataset MMLU-Pro (SHA-256 del panel) e intervalos de confianza por bootstrap, lo que facilita replicar comparaciones en papers sobre cuantizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparacion del checkpoint SFT frente al PTQ del que parte):

| Benchmark | VQ4-PTQ | Full SFT | Cambio |
|---|---:|---:|---:|
| SemEval-2026 Task 11, Subtask 1 | 78,53% (150/191) | 95,81% (183/191) | +17,28 pp |
| MMLU-Pro (test completo, 12.032 items) | 52,78% (6.351/12.032) | 52,57% (6.325/12.032) | -0,22 pp (IC 95% pareado: [-0,70, +0,27]) |

Repeticion de 150 preguntas de MMLU-Pro (prompts, decodificacion greedy y semilla 20261206 fijos; intervalos por bootstrap pareado de 10.000 remuestreos):

| Checkpoint | Respuesta larga con razonamiento por defecto | Respuesta corta sin razonamiento | Respuestas largas truncadas | Respuestas largas no parseables | Peticiones largas fallidas |
|---|---:|---:|---:|---:|---:|
| 2bit-VQ4-W2A8-SFT | 76,67% (115/150) | 58,00% (87/150) | 15 | 15 | 0 |
| 2bit-VQ4-W2A8 | 74,00% (111/150) | 51,33% (77/150) | 17 | 17 | 0 |
| Qwen4 FP8 oficial | 85,33% (128/150) | 49,33% (74/150) | 2 | 2 | 0 |

Diferencias en la repeticion de 150 preguntas: frente al Qwen4 FP8 oficial, -8,67 pp en respuestas largas (IC 95% pareado: [-14,67, -2,67]); frente al checkpoint sin SFT en el mismo formato, +2,67 pp (IC 95%: [-2,00, +7,33]), con 9 respuestas corregidas y 5 degradadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 56,1 GB; con el formato VQ4 de 2,356 bits en expertos enrutados y BF16 en el resto de ramas, el peso en memoria es sustancialmente menor que una version BF16 completa de un MoE de 35B, pero no se publica una cifra de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. El nombre y las etiquetas indican que el flujo evaluado es para hardware Ascend, no para GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no disponible. El tamano de 56,1 GB del repo excede la VRAM de las GPU de consumo actuales si se carga completo.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni motores equivalentes; el checkpoint depende de un formato VQ4/W2A8 especifico con activaciones MXFP8 y BF16 en el resto de ramas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (150 preguntas, respuesta larga) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT (este) | 35B totales / 3B activos | no disponible | 76,67% | apache-2.0 | Hugging Face (ai-v5) |
| Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8 (PTQ, sin SFT) | 35B totales / 3B activos | no disponible | 74,00% | apache-2.0 | Hugging Face (ai-v5) |
| Qwen4 FP8 oficial | 35B totales / 3B activos | no disponible | 85,33% | no disponible | Hugging Face (Qwen) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que los modelos y resultados son artefactos de investigacion y que las salidas pueden ser inexactas, incompletas o sesgadas; hay que validar de forma independiente antes de usarlos.
- Rendimiento inferior al Qwen4 FP8 oficial en MMLU-Pro con razonamiento activado: -8,67 pp en la repeticion de 150 preguntas, con un 10% de respuestas largas truncadas (15/150) y otro 10% no parseables (15/150), frente a 2 truncadas y 2 no parseables en el FP8 oficial.
- El ajuste SFT esta muy especializado en validez silogistica en ingles; no hay evidencia de mejora en otras tareas y MMLU-Pro no mejora de forma significativa.
- Idiomas limitados a ingles y chino; no hay evaluacion en castellano ni en otros idiomas.
- El formato de pesos VQ4/W2A8 con activaciones MXFP8 y BF16 en el resto de ramas es especifico y orientado a Ascend; no se documenta soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que puede bloquear su despliegue en infraestructura convencional.
- No se documenta la composicion del dataset de SFT ni si hubo alineacion adicional (RLHF/DPO), por lo que se desconoce el riesgo de sesgo introducido por el ajuste.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los materiales subyacentes pueden tener condiciones adicionales no detalladas; la model card remite a las licencias aplicables.
- La longitud de contexto no se especifica; la evaluacion usa un limite combinado de 16.384 tokens para razonamiento y respuesta, lo que sugiere que ventanas mucho mayores no estan validadas.

## Enlaces

- Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8-SFT
- Modelo base (PTQ): https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8
- Upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11: https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Version fijada de MMLU-Pro usada en la evaluacion: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
