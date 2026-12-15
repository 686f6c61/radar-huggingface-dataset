# lecuong25/HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF

## Resumen

HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF es un modelo de generacion de texto derivado de Qwen/Qwen3.5-0.8B, publicado por el autor lecuong25 como parte del proyecto de investigacion Holistic-Embodied-Flow (HEF). Su proposito no es la generacion generica de texto, sino actuar como "director encarnado" (embodied director) para animacion 3D en tiempo real: traduce instrucciones en lenguaje natural a secuencias de control sobre un esqueleto de 55 huesos y 52 unidades de accion facial (FACS), orientadas a personajes VRM.

El modelo se distribuye en formato GGUF con cuantizacion Q5_K_M (567,84 MB) y esta disenado para hardware de borde: el autor reporta 133,8 tok/s y un uso de 0,55 GiB de VRAM en una RTX 3050 de 4 GB con todos los pesos descargados en GPU. Incluye tambien un adaptador LoRA en PyTorch (39,09 MB) y un informe de evaluacion con metricas de cinematica 3D.

Su relevancia actual radica en que demuestra que un modelo sub-1B puede mantener restricciones fisicas estrictas (pies plantados, liberacion de pose entre turnos, bloqueo de mandibula) con un sintaxis de salida estricta, algo habitualmente reservado a modelos de mayor tamano. El modelo base Qwen3.5-0.8B aporta la arquitectura transformer y el soporte bilingue vietnamita-ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 772.845.888 (~0,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); el autor menciona tambien LoRA en PyTorch (BF16) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (567,84 MB), LoRA `.pt` (39,09 MB) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 0,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de ~0,77B de parametros. Sobre esa base, el autor aplica un paradigma de destilacion multi-profesor ("55-Bone Multi-Teacher Distillation") con datos bilingues vietnamita-ingles, segun la model card. El proceso descrito es una destilacion directa en un solo paso desde BF16 a GGUF Q5_K_M, sin etapas intermedias de cuantizacion.

La innovacion tecnica principal no esta en la arquitectura, sino en el formato de salida: el modelo genera una sintaxis estricta ("RawStrict") que codifica poses de 55 huesos y expresiones faciales de 52 unidades FACS, con restricciones fisicas verificadas por el autor (pies plantados con 0,00 grados de torsion de cadera, liberacion de pose entre turnos, bloqueo de mandibula en etiquetas `[listen]`). El autor menciona un "gold distillation bank" generado por un profesor MoE Qwen3.5-122B-A10B, que alimenta a las seis variantes estudiante y de estacion de trabajo del proyecto HEF. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional bilingue vietnamita-ingles.
- Direccion encarnada: generacion de poses de esqueleto de 55 huesos y expresiones faciales de 52 unidades FACS en sintaxis estricta.
- Control de cinematica 3D con restricciones fisicas (pies plantados, sin arrastre de pose entre turnos, limites de rotacion de ojo <= 4,21 grados).
- Salida compatible con personajes VRM para animacion 3D en tiempo real.
- Modo de escucha con bloqueo de mandibula (`[listen]` JawLock) y liberacion de pose en el turno siguiente (`[PREV_TURN]`).
- Ejecucion en hardware de borde (edge AI) con latencia baja.
- Soporte de etiquetas think segun la model card (mencionadas como parte del formato de salida).
- No se documentan capacidades de vision, audio ni tool calling.

## Casos de uso

- Companero 3D en tiempo real en hardware de consumo: el modelo genera poses y expresiones faciales a 133,8 tok/s con 0,55 GiB de VRAM, lo que permite animar un personaje VRM en una RTX 3050 de 4 GB sin servidor dedicado.
- Animacion de personajes para prototipado rapido: un desarrollador puede describir en lenguaje natural una secuencia de gestos y el modelo emite la pose de 55 huesos correspondiente, acelerando la iteracion sobre keyframes.
- Evaluacion academica de destilacion multi-profesor: el repositorio incluye `evaluation_report.json` con metricas de cinematica (MPJPE en dominio y fuera de dominio), util para reproducir el pipeline de destilacion.
- Control de expresiones faciales FACS en avatares: las 52 unidades de accion permiten generar expresiones consistentes con el dialogo, con restricciones de bloqueo de mandibula durante la escucha.
- Demostraciones de investigacion en edge AI: sirve como referencia de un modelo sub-1B que mantiene restricciones fisicas estrictas, util para comparar tecnicas de cuantizacion y destilacion.
- Integracion en pipelines de animacion offline: el modelo puede generar borradores de pose que luego se refinan en un DCC (Blender, Unity), reduciendo el trabajo manual de keyframing.
- Evaluacion comparativa de familias de modelos: la model card publica una tabla con seis variantes (Qwen3.5-27B, 9B, 4B, 2B, 0.8B, 122B-A10B y Gemma-4-E2B) que permite seleccionar el tier adecuado segun VRAM y throughput.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Throughput | 133,8 tok/s (~4,0 s por turno) |
| VRAM en RTX 3050 4GB (`-ngl 99`) | 0,55 GiB |
| RawStrict (12 escenarios en vivo) | 12/12 (100,0%) |
| JawLock (12 escenarios) | 12/12 (100,0%, valor 0,000) |
| MPJPE en dominio | 1,20 cm |
| MPJPE OOD_Hard | 3,63 cm |
| OOD_Hard Val_CE | 0,0308 |
| Finger10 | 100,0% |
| Pies plantados (F8) | 0,00 grados / 0,00 grados (pecho +57,2 grados) |
| Arrastre de pose entre turnos (F10) | 0% |
| Rodilla alta (F12) | 34 grados / 62 grados / 18 cm |
| Error de ojo | <= 4,21 grados |

Comparativa publicada por el autor con otras variantes del proyecto HEF:

| Modelo | Formato | VRAM objetivo | Throughput | RawStrict / JawLock | MPJPE InDomain / OOD_Hard |
|---|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA | 24-32 GB | 3,9 tok/s | 100% / 100% | 1,07 / 1,03 cm |
| Qwen3.5-9B | BF16 LoRA | 12-16 GB | 10,0 tok/s | 100% / 100% | 2,60 / 4,25 cm |
| Qwen3.5-4B | Q3_K_M / Q4_K_M GGUF | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm |
| Gemma-4-E2B | Q4_K_M + F16-PLE GGUF | 2,57 GiB | 63,4 tok/s | 91,7% / 100% | 1,17 / 2,99 cm |
| Qwen3.5-2B | Q4_K_M GGUF | 1,23 GiB | 86,4 tok/s | 100% / 100% | 1,23 / 3,62 cm |
| Qwen3.5-0.8B (este) | Q5_K_M GGUF | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA (MoE) | A100 40/80GB | 284,0 tok/s | 100% / 100% | 3,13 / 6,74 cm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,55 GiB con Q5_K_M y todos los pesos en GPU (`-ngl 99`).
- GPU recomendadas: RTX 3050 4GB como referencia minima; cualquier GPU con >= 1 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna; tambien es viable en CPU por el tamano reducido.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio). El autor proporciona el comando exacto: `llama-server -hf lecuong25/HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF:hef_director_qwen35_0.8b_q5_k_m.gguf -ngl 99 --port 8080`.
- Latencia y throughput: 133,8 tok/s (~4,0 s por turno) en RTX 3050 4GB, segun el autor.
- Tamano en disco: 567,84 MB (GGUF) + 39,09 MB (LoRA `.pt`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Qwen3.5-0.8B | 0,77B | no disponible | Apache 2.0 | Hugging Face (GGUF) | Especializado en direccion encarnada 3D |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista de texto |
| Qwen3.5-2B (variante HEF) | ~2B | no disponible | Apache 2.0 | Hugging Face (GGUF) | 86,4 tok/s, 1,23 GiB VRAM, MPJPE 1,23/3,62 cm |
| Qwen3.5-4B (variante HEF) | ~4B | no disponible | Apache 2.0 | Hugging Face (GGUF) | 40 tok/s, 2,04-2,62 GiB VRAM, MPJPE 1,02/2,93 cm |
| Gemma-4-E2B (variante HEF) | ~2B | no disponible | no disponible | Hugging Face (GGUF) | 63,4 tok/s, 2,57 GiB VRAM, RawStrict 91,7% |

La comparativa con modelos generalistas de ~1B (Llama 3.2 1B, Gemma 3 1B, Phi-3 mini) no esta disponible en la informacion proporcionada; el modelo esta especializado en una tarea muy concreta (direccion de animacion 3D) y no es directamente comparable en benchmarks de texto generico.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para emitir sintaxis de direccion encarnada (poses de 55 huesos, FACS 52), no para generacion de texto generalista ni razonamiento abierto.
- Idiomas limitados: solo vietnamita e ingles; no hay soporte documentado de castellano.
- Longitud de contexto no disponible: se desconoce la ventana maxima, lo que impide garantizar conversaciones multi-turno largas.
- Riesgo de alucinacion en poses: aunque el autor reporta 100% de RawStrict en 12 escenarios, no hay evaluacion independiente y el numero de escenarios es reducido.
- Dependencia de hardware y runtime: las metricas de throughput y VRAM provienen de una unica configuracion (RTX 3050 4GB, llama.cpp con `-ngl 99`); no se reportan resultados en otras GPU o backends.
- Restricciones de licencia: Apache 2.0 permite uso comercial del modelo, pero los personajes 3D mostrados en las demos (Mornye, de Wuthering Waves, © Kuro Games) no se redistribuyen y su uso esta restringido a evaluacion academica no comercial.
- Caveat de produccion: la sintaxis de salida estricta requiere un parser especifico (RawStrict); integrarlo en un pipeline de produccion exige validacion adicional y manejo de errores de formato.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K, por lo que no se puede comparar en tareas de texto general.
- El modelo LoRA incluido (`.pt`) no esta documentado en cuanto a su formato de carga ni compatibilidad con frameworks distintos de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF
- Repositorio de investigacion (codigo, studio, figuras): https://github.com/lecuong2512/Holistic-Embodied-Flow
- Perfil del autor en Hugging Face: https://huggingface.co/lecuong25
- Demo 4-view (MP4): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
