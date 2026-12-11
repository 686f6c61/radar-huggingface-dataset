# lecuong25/HEF-EmbodiedDirector-Qwen3.5-2B-GGUF

## Resumen

HEF-EmbodiedDirector-Qwen3.5-2B-GGUF es un modelo de lenguaje de 2B parámetros afinado y cuantizado para actuar como "director encarnado" (embodied director) en animación 3D en tiempo real. Lo desarrolla Le Cuong dentro del proyecto de investigación abierta Holistic-Embodied-Flow (HEF), y se construye sobre el modelo base Qwen/Qwen3.5-2B mediante un régimen de entrenamiento en dos fases: 400K muestras bilingües y una destilación Full55-v3 desde un profesor de 122B parámetros.

El problema que resuelve es la generación de coreografía secuencial sobre esqueletos VRM de 55 huesos (cuerpo y cara) con baja latencia. El modelo produce salidas estructuradas que respetan restricciones físicas (pies plantados, ausencia de brazos bloqueados, suavidad de movimiento) y se distribuye como GGUF Q4_K_M de 1,26 GB, pensado para ejecutarse en GPUs de consumo con 2-3 GB de VRAM.

Es relevante ahora porque demuestra que un modelo de 2B cuantizado puede alcanzar 86,4 tok/s en una RTX 3050 de 4 GB manteniendo un 100% de cumplimiento en las pruebas RawStrict y JawLock, lo que abre la puerta a agentes encarnados en hardware de gama baja. Los idiomas declarados son vietnamita e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); no se detalla en la informacion disponible |
| Parametros totales | 1.942.653.248 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor menciona adicionalmente Q3_K_M, Q5_K_M y Q4_K_M para otras tallas de la familia, no para este artefacto |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen35_2b_omni_v2_q4_k_m.gguf, 1,26 GB) y LoRA en PyTorch (Qwen__Qwen3.5-2B_omni_400k_lora.pt, 59,72 MB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-2B, un transformer de 1,94 mil millones de parámetros. El autor no detalla en la model card la composición interna (número de capas, atención, etc.), por lo que esos datos no están disponibles. El régimen de entrenamiento declarado combina 400K muestras bilingües (vietnamita e inglés) con una destilación Full55-v3 desde un profesor Qwen3.5-122B-A10B en AWQ-4bit más LoRA. El pipeline de publicación indica una conversión directa de BF16 a GGUF Q4_K_M en un solo paso.

La innovación técnica principal es el acoplamiento de una "rectified flow matching" para 55 huesos de cuerpo y cara, junto con una destilación multi-escala del director encarnado. El modelo se evalúa con puertas físicas explícitas (F8 pies plantados, F9 suavidad de jerk, F10 brazos no bloqueados, F12 rangos articulares) y con pruebas RawStrict y JawLock que verifican el cumplimiento estricto de formato y la liberación del estado previo entre turnos. El autor reporta F9 RMS Jerk = 5.264,1, un 2,85x más suave que la línea base de 400K.

## Capacidades

- Generación de texto conversacional y estructurado orientado a dirección de animación 3D.
- Producción de coreografías secuenciales de 3 golpes (3-beat) sobre esqueletos VRM de 55 huesos.
- Control de cinemática corporal y facial con restricciones físicas verificables (pies plantados, rangos articulares, ausencia de brazos bloqueados).
- Cumplimiento estricto de formato de salida (RawStrict 12/12) y liberación de estado entre turnos (JawLock 12/12, valor 0,000).
- Soporte bilingüe vietnamita-inglés.
- Integración con llama.cpp mediante llama-server y endpoints compatibles (tag endpoints_compatible).
- Capacidad de operar como director encarnado en tiempo real con latencia baja en hardware de consumo.
- No se declara soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Animación 3D en tiempo real en GPUs de consumo: el modelo cabe en 1,23 GiB de VRAM en una RTX 3050 de 4 GB con -ngl 99, lo que permite generar coreografías de avatar directamente en el dispositivo del usuario sin servidor dedicado.
- Creación de contenido para VTubers y compañeros virtuales: la salida de 55 huesos con control facial y corporal permite dirigir avatares VRM en directo, con 86,4 tok/s suficientes para respuesta interactiva.
- Prototipado rápido de cinemáticas en pipelines de animación: la suavidad de jerk (F9 = 5.264,1) y la ausencia de brazos bloqueados (F10 = 0%) reducen el trabajo de limpieza posterior en herramientas de animación.
- Investigación en agentes encarnados: la familia HEF publica métricas comparables entre tallas (0,8B a 122B) con las mismas puertas físicas, lo que facilita estudios de escalado y ablaciones controladas.
- Despliegue en edge computing y dispositivos embebidos: con 1,26 GB de GGUF y 86,4 tok/s, es viable en equipos con poca VRAM o en modo CPU/GPU híbrido mediante llama.cpp.
- Evaluación de destilación de profesores grandes: el artefacto incluye el LoRA de 59,72 MB y el informe de evaluación, útil para reproducir la destilación desde el profesor de 122B.
- Generación de datos sintéticos de movimiento para entrenamiento de otros modelos: la salida estructurada y validada con puertas físicas sirve como corpus de coreografías con control de calidad automático.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput (RTX 3050 4GB, -ngl 99) | 86,4 tok/s |
| VRAM en inferencia | 1,23 GiB |
| RawStrict (12 escenarios) | 12/12 (100,0%) |
| JawLock (12 escenarios) | 12/12 (100,0%), valor 0,000 |
| MPJPE InDomain | 1,23 cm |
| MPJPE OOD_Hard | 3,62 cm |
| OOD_Hard Val_CE | 0,0280 |
| F8 pies plantados | 0,00° (frente a 2,54° antes) |
| F9 RMS Jerk | 5.264,1 (2,85x más suave que la línea base de 400K) |
| F10 brazos bloqueados | 0% (3,37x más suave) |
| F12 rangos articulares | 34°/62°/18 cm |

Comparativa dentro de la familia HEF publicada por el autor:

| Modelo | Formato | VRAM | Throughput | RawStrict / JawLock | MPJPE InDomain / OOD_Hard |
|---|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA | 24-32 GB | 3,9 tok/s | 100% / 100% | 1,07 / 1,03 cm |
| Qwen3.5-9B | BF16 LoRA | 12-16 GB | 10,0 tok/s | 100% / 100% | 2,60 / 4,25 cm |
| Qwen3.5-4B | Q3_K_M / Q4_K_M | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm |
| Gemma-4-E2B | Q4_K_M + F16-PLE | 2,57 GiB | 63,4 tok/s | 91,7% / 100% | 1,17 / 2,99 cm |
| Qwen3.5-2B (este) | Q4_K_M | 1,23 GiB | 86,4 tok/s | 100% / 100% | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | Q5_K_M | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA | A100 40/80 GB | 284,0 tok/s | 100% / 100% | 3,13 / 6,74 cm |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,23 GiB con Q4_K_M y -ngl 99.
- GPU recomendada por el autor: RTX 3050 de 4 GB; cabe en cualquier GPU de consumo con 2-3 GB de VRAM o más.
- Cabe en GPUs de consumo: sí, incluidas RTX 3050, RTX 3060, RTX 4060 y superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Throughput medido: 86,4 tok/s en RTX 3050 4GB. No se dispone de latencia por petición ni de throughput en otras GPUs.
- El repositorio ocupa 1,4 GB e incluye el GGUF, el LoRA en PyTorch, el informe de evaluación y dos vídeos de demostración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Qwen3.5-2B | 1,94B | no disponible | 86,4 tok/s, MPJPE InDomain 1,23 cm, OOD 3,62 cm | Apache 2.0 | GGUF en HF, código en GitHub |
| HEF Qwen3.5-4B | ~4B | no disponible | 40,0-40,4 tok/s, MPJPE 1,02 / 2,93 cm | Apache 2.0 (según familia) | GGUF en HF |
| HEF Qwen3.5-0.8B | ~0,8B | no disponible | 133,8 tok/s, MPJPE 1,20 / 3,63 cm | Apache 2.0 (según familia) | GGUF en HF |
| Gemma-4-E2B (HEF) | ~2B | no disponible | 63,4 tok/s, MPJPE 1,17 / 2,99 cm, RawStrict 91,7% | no disponible | GGUF en HF |

La comparación con modelos de propósito general (Qwen3.5-2B base, Llama 3.2 1B/3B) no está disponible en la información proporcionada, ya que este modelo está especializado en dirección encarnada y no publica benchmarks de lenguaje estándar.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento está validado en dirección de animación 3D con esqueleto VRM de 55 huesos; no se han publicado evaluaciones en tareas generales de lenguaje, código o matemáticas.
- Idiomas limitados a vietnamita e inglés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación en la generación de texto libre no verificado; las métricas publicadas se centran en el cumplimiento de formato y en la cinemática, no en la veracidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-2B y de un corpus bilingüe vietnamita-inglés, es previsible que herede sesgos del modelo base y del dataset de destilación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y del profesor de 122B utilizados en la destilación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (creado el 11 de diciembre de 2026) sin validación independiente.
- Las métricas de cinemática y de puertas físicas las reporta el propio autor; no se han replicado de forma externa.
- El contexto máximo no está documentado, lo que impide planificar conversaciones multi-turno largas con garantías.
- La cuantización Q4_K_M puede degradar la precisión respecto a BF16; el autor no publica una comparativa Q4_K_M frente a BF16 para este artefacto concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-2B-GGUF
- Repositorio de investigación Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Espacio de autor en Hugging Face: https://huggingface.co/lecuong25
- Demostración 4-View (MP4): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-2B-GGUF/resolve/main/demo_4view.mp4
- Ablación previa a Full55-v3 (MP4): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-2B-GGUF/resolve/main/ablation_before_full55_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
