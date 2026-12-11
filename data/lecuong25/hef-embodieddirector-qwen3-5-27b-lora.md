# lecuong25/HEF-EmbodiedDirector-Qwen3.5-27B-LoRA

## Resumen

HEF-EmbodiedDirector-Qwen3.5-27B-LoRA es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-27B, desarrollado por lecuong25 dentro del proyecto de investigación abierta Holistic-Embodied-Flow (HEF). No es un modelo conversacional al uso: está especializado en actuar como "director encarnado" (embodied director), es decir, traducir instrucciones en lenguaje natural a flujos de animación 3D sobre esqueletos VRM de 55 huesos, incluyendo control facial FACS de 52 blendshapes. Forma parte de la etapa 1 del proyecto (HEF-Omni-Full55-v3), aceptada y bloqueada el 11 de diciembre de 2026.

Técnicamente es un adaptador PEFT de rango 24 con 400 capas LoRA y 163,18 millones de parámetros entrenables, montado sobre un transformer denso de 27B parámetros. El autor lo presenta como el "flagship de workstation" de su familia de siete niveles, que abarca desde 0,8B hasta un MoE de 122B-A10B, y reporta el récord histórico del proyecto en el conjunto OOD_Hard con RAW_E2E de 0,9656, MPJPE de 1,027 cm y 0% de autocolisión.

Su relevancia es de nicho pero clara: demuestra que un LLM grande con un adaptador ligero puede generar cinemática corporal y facial coherente y físicamente plausible en un único paso, sin un "grounder" externo, algo relevante para investigación en IA encarnada, avatares en tiempo real y pipelines de animación asistida. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el adaptador se distribuye como un único fichero `.pt` de 311,50 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-27B) + adaptador LoRA PEFT (r=24, 400 capas) |
| Parámetros totales | 27B en el modelo base; 163,18M en el adaptador LoRA |
| Parámetros activos | No es MoE (el modelo base es denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NF4 (4-bit) + BF16 en el adaptador; el autor menciona NF4+BF16 packed-SFT durante el entrenamiento |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, `Qwen__Qwen3.5-27B_omni_400k_lora.pt`, 311,50 MB); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-27B, un transformer denso de 27B parámetros. El LoRA tiene rango 24 y 400 capas, con 163,18M parámetros entrenables, y se distribuye como un state dict de PyTorch (`.pt`). El régimen de entrenamiento reportado por el autor es en tres fases: primero un packed-SFT bilingüe (vietnamita e inglés) de 400K muestras en NF4+BF16, después un ajuste "Differentiable Joint-3D" y finalmente un alineamiento "5-Mode Kinematic RPO-DPO". La salida objetivo no es texto libre, sino una representación de cinemática de 55 huesos corporales más 52 blendshapes faciales FACS, con restricciones físicas explícitas (autocolisión, orientación de palma, jerk de articulaciones).

La innovación destacable es el enfoque de "embodied director": el LLM genera directamente la secuencia cinemática en un solo paso autoregresivo, sin un modelo "grounder" separado que post-procese la salida (la demo del autor se etiqueta como "RAW LLM 100%, Grounder OFF"). El adaptador forma parte de una familia destilada de siete niveles donde un MoE maestro (Qwen3.5-122B-A10B) actúa como teacher y genera un banco de datos destilado que alimenta los seis niveles de despliegue. No se especifica la composición exacta del dataset de 400K muestras ni el número total de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de cinemática corporal completa sobre esqueletos VRM de 55 huesos a partir de instrucciones en lenguaje natural.
- Generación de animación facial FACS con 52 blendshapes (MAE reportado de 0,0035).
- Control de manos y dedos de alta precisión: 30 articulaciones con MAE de 1,349 grados en el conjunto de evaluación.
- Restricciones físicas integradas: 0% de autocolisión, orientación de palma (PalmNormal_Cos = 0,9900) y jerk de articulaciones controlado (F10 Jerk = 1.740,3).
- Soporte bilingüe vietnamita-inglés para las instrucciones de dirección.
- Evaluación en 12 escenarios en vivo con 12/12 en RawStrict y 12/12 en JawLock (JawLock 0,000).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- **Animación 3D asistida por texto**: un animador describe una pose o secuencia en inglés o vietnamita y el modelo genera directamente los keyframes sobre un rig VRM de 55 huesos, eliminando el paso manual de posado en el editor.
- **Avatares en tiempo real para aplicaciones de acompañamiento 3D**: el proyecto se enmarca explícitamente en "real-time 3D companions"; el adaptador puede alimentar el pipeline de un avatar que traduce instrucciones a movimiento corporal y facial con restricciones físicas ya garantizadas.
- **Generación de lenguaje facial para personajes virtuales**: con 52 blendshapes FACS y un MAE de 0,0035, es adecuado para producir expresiones faciales sincronizadas con diálogo en VTubers o NPCs.
- **Investigación en IA encarnada**: sirve como punto de comparación reproducible dentro de la familia HEF de siete niveles, ya que el autor publica `evaluation_report.json` y `raw_12scenarios_rollouts.json` junto al adaptador.
- **Prototipado de pipelines de captura a animación**: el modelo puede integrarse como etapa de "dirección" en un sistema que recibe instrucciones de alto nivel y produce clips de movimiento para previsualización rápida en estudios pequeños.
- **Docencia y demostraciones de control cinemático con LLM**: el adaptador permite ilustrar cómo un LLM denso de 27B con un LoRA ligero puede aprender una tarea estructurada de salida continua con restricciones físicas, sin necesidad de entrenar el modelo completo.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas internas del proyecto HEF, no benchmarks estándar de NLP (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin comparación con modelos de propósito general.

| Métrica | Valor |
|---|---|
| RawStrict (12 escenarios en vivo) | 12/12 (100,0%) |
| JawLock (12 escenarios en vivo) | 12/12 (100,0%), JawLock 0,000 |
| MPJPE InDomain | 1,07 cm |
| MPJPE OOD_Hard | 1,03 cm (récord del proyecto) |
| OOD_Hard RAW_E2E | 0,9656 |
| Autocolisión | 0,00% |
| PalmNormal_Cos | 0,9900 |
| Finger30 MAE | 1,349° |
| Face52 MAE | 0,0035 |
| F10 Jerk | 1.740,3 |
| Throughput (HF NF4 eager) | 3,9 tok/s |
| VRAM medida (NF4) | 17,3 GiB |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,3 GiB en NF4 según la medición del autor; el rango objetivo declarado es 24-32 GB de VRAM para workstation o A100.
- GPU recomendadas: A100 (40/80 GB) como referencia del proyecto; estaciones de trabajo con 24-32 GB (por ejemplo, RTX 4090 de 24 GB o A6000 de 48 GB) son el objetivo declarado.
- En GPU de consumo: una RTX 4090 de 24 GB queda por encima de los 17,3 GiB medidos en NF4, por lo que en principio cabe; no se confirma soporte en GPUs de 16 GB o menos.
- Opciones de despliegue: el adaptador se distribuye como `.pt` de PyTorch y se carga con `torch.load`; la model card no menciona integración con vLLM, llama.cpp, Ollama ni TGI. Al ser un LoRA sobre Qwen3.5-27B, sería necesario fusionarlo o cargarlo con PEFT sobre el modelo base.
- Latencia y throughput: 3,9 tok/s medidos en HF con NF4 en modo eager, un valor bajo que refleja el tamaño del modelo base y la carga del adaptador.

## Comparativa con modelos similares

El autor publica una comparativa interna de los siete niveles de la familia HEF. Se reproduce a continuación con los datos disponibles.

| Modelo | Formato | VRAM objetivo | Throughput | RawStrict/JawLock | MPJPE InDomain/OOD_Hard |
|---|---|---|---|---|---|
| Qwen3.5-27B (este) | NF4+BF16 LoRA, 400 capas | 24-32 GB | 3,9 tok/s | 100% / 100% | 1,07 / 1,03 cm |
| Qwen3.5-9B | BF16 LoRA, 200 capas | 12-16 GB | 10,0 tok/s | 100% / 100% | 2,60 / 4,25 cm |
| Qwen3.5-4B | GGUF Q3_K_M / Q4_K_M | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm |
| Qwen3.5-2B | GGUF Q4_K_M | 1,23 GiB | 86,4 tok/s | 100% / 100% | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | GGUF Q5_K_M | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B (teacher) | AWQ-4bit + LoRA | A100 40/80 GB | 284,0 tok/s | 100% / 100% | 3,13 / 6,74 cm |

No se dispone de comparación con modelos externos al proyecto en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para dirección de animación 3D sobre esqueletos VRM de 55 huesos; no es un modelo de propósito general y su uso conversacional no está validado.
- Solo se declaran los idiomas vietnamita e inglés; no hay evidencia de soporte para castellano u otros idiomas.
- El throughput medido es de 3,9 tok/s en NF4 eager, lo que limita su uso interactivo en tiempo real si la generación es larga.
- Los benchmarks publicados son métricas internas del proyecto HEF (MPJPE, RAW_E2E, jerk), no comparables con benchmarks estándar de NLP; no hay validación independiente.
- El repo tiene 0 descargas y 0 likes, y el adaptador se publicó el 11 de diciembre de 2026; no hay evidencia de uso en producción por terceros.
- El formato de pesos es un `.pt` de PyTorch, no safetensors, lo que implica cargar con `torch.load` y las precauciones de seguridad asociadas a pickle.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar también la licencia del modelo base Qwen/Qwen3.5-27B, que no se detalla en la información disponible.
- Riesgo de alucinación en la salida cinemática: el modelo podría generar poses plausibles pero no realistas para instrucciones ambiguas; las restricciones físicas reportadas se midieron en los conjuntos del autor y no garantizan comportamiento fuera de distribución.
- No se documentan sesgos demográficos ni de otro tipo, ni el proceso de filtrado del dataset de 400K muestras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-27B-LoRA
- Repositorio del proyecto (código, gráficas, benchmarks y estudio 4-View): https://github.com/lecuong2512/Holistic-Embodied-Flow
- Namespace del autor en Hugging Face: https://huggingface.co/lecuong25
- Demo de evaluación 4-View (MP4): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-27B-LoRA/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
