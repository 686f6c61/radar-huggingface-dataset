# lecuong25/HEF-EmbodiedDirector-Qwen3.5-9B-LoRA

## Resumen

HEF-EmbodiedDirector-Qwen3.5-9B-LoRA es un adaptador LoRA de 80,22 millones de parametros (200 capas) entrenado sobre el modelo base Qwen/Qwen3.5-9B por el autor lecuong25, como parte de la release de investigacion abierta Holistic-Embodied-Flow (HEF). Su proposito es actuar como "director encarnado": generar secuencias de texto que se traducen en animacion 3D de cuerpo completo (esqueleto de 55 huesos) y expresion facial (52 unidades FACS) para personajes VRM, con especial enfasis en coherencia cinematica entre turnos.

El adaptador se ha co-entrenado en BF16 puro con un pipeline de tres fases (Packed-SFT, Differentiable Joint-3D y Kinematic RPO-DPO) y es bilingue vietnamita-ingles. Su relevancia radica en que demuestra que un modelo de 9B con LoRA puede ejecutarse en GPUs de consumo de 12-16 GB y producir direccionamiento corporal-facial en tiempo casi real, sirviendo de nivel intermedio en una familia multi-escala que abarca desde 0,8B hasta un profesor MoE de 122B-A10B.

El repositorio incluye el checkpoint LoRA (`hef_director_qwen35_9b_lora.pt`, 153,12 MB), un informe de evaluacion, rollouts de 12 escenarios y un video de demostracion de 4 vistas. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B; 200 capas LoRA |
| Parametros totales | 80,22 M (solo adaptador); tamano del modelo base no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 puro para el adaptador; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, checkpoint LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se monta sobre el backbone Qwen/Qwen3.5-9B mediante PEFT y anade 200 capas LoRA con 80,22 M de parametros entrenables. El entrenamiento se realizo en BF16 puro con un paradigma de co-entrenamiento bilingue (VI+EN) y 55 huesos, estructurado en tres etapas encadenadas: Packed-SFT, Differentiable Joint-3D y Kinematic RPO-DPO (una variante de optimizacion por preferencias aplicada a cinematica). La model card reporta que esta combinacion produce el menor Joint-3D OOD cross-entropy (0,0162) de toda la familia Qwen3.5 evaluada en el proyecto.

El autor describe el sistema como un "Embodied Director" que traduce instrucciones en lenguaje natural a poses y expresiones faciales controlables, con puertas fisicas de validacion (F8 pies plantados, F10 continuidad entre turnos, F11 muneca, F12 jerk) y una metrica Finger30 MAE de 1,448 grados. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles del backbone (atencion, contexto, etc.).

## Capacidades

- Generacion de texto orientada a direccion encarnada: produce secuencias que describen poses de cuerpo (55 huesos) y expresiones faciales (52 unidades FACS).
- Coherencia cinematica multi-turno: la metrica F10 `[PREV_TURN]` con Jerk = 1.828 evalua la continuidad de movimiento entre turnos consecutivos.
- Control de pies plantados (F8 con 0,00 grados / 0,00 grados y pecho +64,5 grados) y de muneca (F11 +19 grados).
- Precision facial: Finger30 MAE de 1,448 grados.
- Bilingue vietnamita e ingles.
- Evaluacion en 12 escenarios en vivo con 12/12 en RawStrict y 12/12 en JawLock (0,000).
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Animacion 3D de personajes VRM en tiempo casi real: el adaptador traduce guiones o instrucciones a poses de 55 huesos y expresiones FACS, adecuado para prototipado de companeros virtuales en GPUs de consumo de 12-16 GB.
- Direccion de escenas multi-turno: la puerta F10 de continuidad entre turnos permite encadenar instrucciones sucesivas sin saltos de pose, util en herramientas de storyboard o previsualizacion.
- Investigacion en IA encarnada: sirve como nivel intermedio de la familia HEF para comparar fidelidad cinematica (MPJPE InDomain 2,60 cm / OOD_Hard 4,25 cm) frente a los niveles 0,8B, 4B y 27B.
- Evaluacion de tecnicas de preferencia cinematica: el pipeline Kinematic RPO-DPO y las metricas JawLock y RawStrict permiten reproducir experimentos de alineacion de movimiento.
- Asistencia bilingue vietnamita-ingles para creacion de contenido: genera descripciones de animacion en ambos idiomas, aprovechable en estudios con equipos mixtos.
- Generacion de keyframes y poses de referencia: el demo de 4 vistas sugiere su uso para producir poses base que luego se refinan en un motor 3D o en un pipeline de captura.
- Destilacion y evaluacion comparativa: al formar parte de una suite multi-escala con profesor MoE 122B-A10B, puede usarse como estudiante de referencia en experimentos de destilacion.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Throughput medido (HF BF16 eager) | 10,0 tok/s |
| Live 12-Scenario RawStrict | 12/12 (100,0%) |
| Live 12-Scenario JawLock | 12/12 (100,0%), JawLock 0,000 |
| 3D Kinematics InDomain MPJPE | 2,60 cm (1-ep) |
| 3D Kinematics OOD_Hard MPJPE | 4,25 cm (1-ep) |
| Joint-3D OOD cross-entropy | 0,0162 |
| Finger30 MAE | 1,448 grados |
| F8 pies plantados | 0,00 grados / 0,00 grados (pecho +64,5 grados) |
| F10 `[PREV_TURN]` Jerk | 1.828 |
| F11 muneca | +19 grados |
| OrganSpeed_r | 0,5397 |

Comparativa interna de la suite HEF (segun el autor):

| Modelo | Formato | VRAM | Throughput | RawStrict / JawLock | InDomain / OOD_Hard MPJPE |
|---|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA (400 capas) | 24-32 GB | 3,9 tok/s | 100% / 100% | 1,07 / 1,03 cm |
| Qwen3.5-9B (este) | Pure BF16 LoRA (200 capas) | 12-16 GB | 10,0 tok/s | 100% / 100% | 2,60 / 4,25 cm |
| Qwen3.5-4B | GGUF Q3_K_M / Q4_K_M | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm |
| Qwen3.5-2B | GGUF Q4_K_M | 1,23 GiB | 86,4 tok/s | 100% / 100% | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | GGUF Q5_K_M | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA (MoE) | A100 40/80 GB | 284,0 tok/s | 100% / 100% | 3,13 / 6,74 cm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12-16 GB en GPU de escritorio; 17,2 GiB en BF16 eager sobre A100 segun la model card.
- GPU recomendadas: A100 para el modo BF16 eager de referencia; GPUs de consumo con 12-16 GB de VRAM para el perfil "Desktop Prosumer".
- Cabe en GPU de consumo: si, en el rango de 12-16 GB (no se especifican modelos concretos como RTX 4090 o 3090 en la informacion disponible).
- Opciones de despliegue: la model card solo muestra carga via `huggingface_hub` y `torch.load`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Throughput estimado: 10,0 tok/s en HF BF16 eager (medicion del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MPJPE InDomain/OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Qwen3.5-9B-LoRA | 80,22 M LoRA sobre 9B | no disponible | 2,60 / 4,25 cm; CE OOD 0,0162 | Apache 2.0 | Hugging Face (lecuong25) |
| HEF-EmbodiedDirector-Qwen3.5-4B | no disponible | no disponible | 1,02 / 2,93 cm | no disponible | Hugging Face (lecuong25) |
| HEF-EmbodiedDirector-Qwen3.5-27B | LoRA de 400 capas | no disponible | 1,07 / 1,03 cm | no disponible | Hugging Face (lecuong25) |
| HEF-EmbodiedDirector-Gemma-4-E2B | no disponible | no disponible | 1,17 / 2,99 cm; RawStrict 91,7% | no disponible | Hugging Face (lecuong25) |

No se dispone de comparativas con modelos de direccion encarnada de otros proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador depende del modelo base Qwen/Qwen3.5-9B; su rendimiento y licencia efectiva estan condicionados por el.
- Solo se declaran idiomas vietnamita e ingles; no hay soporte multilingue documentado.
- El entrenamiento y las evaluaciones son del propio autor y no se han verificado de forma independiente.
- Las metricas reportadas (MPJPE, JawLock, RawStrict) son especificas del dominio de animacion 3D y no equivalen a benchmarks generales de lenguaje.
- Riesgo de alucinacion en la generacion de poses o expresiones fuera de distribucion; la propia model card reporta un OOD_Hard MPJPE de 4,25 cm, superior al InDomain.
- Las demostraciones visuales usan el personaje Mornye de Wuthering Waves (c) Kuro Games, con fines academicos no comerciales; los modelos `.vrm` propietarios no se redistribuyen.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial del modelo base y de assets de terceros requiere revision adicional.
- No se documentan requisitos de contexto, cuantizacion ni despliegue en produccion (vLLM, TGI, etc.).
- Repositorio con 0 descargas y 1 like en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-9B-LoRA
- Repositorio de investigacion Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Perfil del autor en Hugging Face: https://huggingface.co/lecuong25
- Demo de 4 vistas (MP4): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-9B-LoRA/resolve/main/demo_4view.mp4
- Checkpoint LoRA: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-9B-LoRA/resolve/main/hef_director_qwen35_9b_lora.pt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
