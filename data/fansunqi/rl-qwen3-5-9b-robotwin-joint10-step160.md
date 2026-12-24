# fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step160

## Resumen
RL-Qwen3.5-9B-RoboTwin-joint10-step160 es un checkpoint de reinforcement learning con GRPO online y multi-tarea entrenado directamente sobre Qwen/Qwen3.5-9B, sin una fase previa de ajuste supervisado (zero-SFT) en el dominio roboticos. Lo publica el usuario fansunqi en Hugging Face el 24 de diciembre de 2026, con licencia Apache 2.0, y corresponde al paso 160 de una ejecución de 200 pasos que tambien produjo los checkpoints step100 y step160 de la misma serie.

El modelo se ha entrenado de forma conjunta en 10 tareas de manipulacion de RoboTwin 2.0: siete tareas nucleo (place_a2b_left, place_container_plate, beat_block_hammer, turn_switch, place_mouse_pad, move_playingcard_away y place_phone_stand) y tres tareas ancla de arranque en frio (press_stapler, click_bell y shake_bottle). Es relevante porque demuestra que el aprendizaje por refuerzo directamente sobre un VLM generalista, sin SFT roboticos, puede superar a un checkpoint supervisado de la misma familia (Fast-RUA-9B-SFT, 25.8% de exito medio en las 50 tareas) y alcanzar un 31.8% de exito agregado en RoboTwin 2.0 frente al 11.9% del modelo base.

El checkpoint ocupa 19.8 GB en el repositorio, tiene 9.409.813.744 parametros y se distribuye en formato safetensors para transformers, con pipeline image-text-to-text. La evaluacion se realizo con el protocolo oficial demo_randomized de 100 semillas y en modo no-thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-9B, VLM tipo transformer; detalles internos no documentados en la ficha) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuye safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (los metadatos indican "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 19.8 GB) |

## Arquitectura y entrenamiento
El modelo parte del VLM Qwen/Qwen3.5-9B sin ninguna fase previa de SFT en robotica. Sobre esa base se aplica un entrenamiento por refuerzo online con GRPO (Group Relative Policy Optimization), ejecutado de forma conjunta sobre 10 tareas de RoboTwin 2.0. La ejecucion consta de 200 pasos; este checkpoint corresponde al paso 160, que el autor identifica como el pico global entre los 21 hitos evaluados (s0–s200).

La evaluacion se ha hecho con el protocolo oficial de 100 semillas demo_randomized de RoboTwin 2.0, con particion test100 filtrada por experto cuRobo, sin solapamiento con las semillas de entrenamiento o validacion, con 5.000 episodios por modelo y con el modo no-thinking (enable_thinking=false). El modelo conserva el comportamiento conversacional del VLM base, aunque su uso principal es como agente robotico ("robot-use-agent" y "fast-rua" en las etiquetas).

## Capacidades
- Generacion de texto e interaccion conversacional heredadas del VLM base Qwen3.5-9B.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) para percibir el entorno a partir de observaciones visuales.
- Planificacion y ejecucion de acciones de manipulacion robotica multi-tarea sobre tareas de RoboTwin 2.0.
- Transferencia zero-shot a 40 tareas no vistas (OOD) del benchmark, con 22.6% de exito medio frente al 8.7% del modelo base.
- Comportamiento de agente multi-paso (multi-step reasoning) implicito en las tareas de manipulacion encadenada.
- Capacidad de arranque en frio sin SFT robotico previo, lo que reduce la dependencia de datos expertos para tareas nuevas.
- Modo no-thinking durante la evaluacion oficial; no se documenta el rendimiento en modo thinking.

## Casos de uso
- **Politica de manipulacion en simulacion RoboTwin 2.0**: usar el checkpoint como controlador visual-motor sobre las 10 tareas entrenadas, donde alcanza un 68.7% de exito medio (57.6% en las tareas nucleo y 94.7% en las ancla).
- **Evaluacion de transferencia zero-shot en robotica**: servir como referencia para medir cuanto se transfiere el RL sin SFT a 40 tareas no vistas; el checkpoint gana en 30, empata en 7 y pierde en 3 frente a Qwen3.5-9B base.
- **Generacion de trayectorias de datos para RL**: aprovechar las trayectorias exitosas del checkpoint para inicializar o filtrar rollouts en entrenamientos GRPO posteriores de la misma serie de checkpoints (step100, step160, step200).
- **Investigacion sobre RL sin SFT en VLM**: punto de partida para estudiar si el RL basado en recompensa de exito suple o complementa el SFT robotico en tareas de manipulacion de mesa.
- **Integracion como agente conversacional con percepcion visual**: en pipelines que requieran razonamiento sobre imagenes y texto (image-text-to-text) ademas de acciones roboticas, heredando las capacidades del VLM base.
- **Benchmarking de agentes roboticos**: comparar el efecto del paso de entrenamiento (step100, step160, step200) sobre el rendimiento en tareas dentro y fuera de distribucion; step160 es el mejor de los tres checkpoints publicados.
- **Establecimiento de lineas base para la familia Fast-RUA**: el checkpoint supera al SFT Fast-RUA-9B-SFT en las 50 tareas (31.8% frente a 25.8%) y puede usarse como punto de comparacion en publicaciones sobre agentes roboticos.

## Benchmarks y rendimiento
Los resultados proceden de la evaluacion oficial del autor con el protocolo RapoTwin 2.0 demo_randomized de 100 semillas (5.000 episodios por modelo).

| Split | Tareas | Base (Qwen3.5-9B) | joint10-step100 | joint10-step160 | joint10-step200 | Ganancia vs Base |
|---|---:|---:|---:|---:|---:|---:|
| Orig-7 (nucleo entrenada) | 7 | 9.3% | 38.3% | 57.6% | 43.6% | +48.3% |
| Easy-3 (ancla entrenada) | 3 | 61.3% | 79.3% | 94.7% | 91.7% | +33.3% |
| Entrenadas (10 en distribucion) | 10 | 24.9% | 50.6% | 68.7% | 58.0% | +43.8% |
| No vistas OOD (zero-shot) | 40 | 8.7% | 15.7% | 22.6% | 19.5% | +13.9% |
| Todas las tareas RoboTwin 2.0 | 50 | 11.9% | 22.7% | 31.8% | 27.2% | +19.9% |

Resultados por tarea en las 10 tareas entrenadas (100 semillas):

| Tarea | Grupo | Base | step100 | step160 | step200 | Ganancia vs Base |
|---|---|---:|---:|---:|---:|---:|
| place_a2b_left | Orig-7 | 24% | 68% | 86% | 74% | +62% |
| place_container_plate | Orig-7 | 9% | 24% | 44% | 36% | +35% |
| beat_block_hammer | Orig-7 | 1% | 11% | 24% | 12% | +23% |
| turn_switch | Orig-7 | 12% | 41% | 58% | 27% | +46% |
| place_mouse_pad | Orig-7 | 9% | 39% | 37% | 36% | +28% |
| move_playingcard_away | Orig-7 | 9% | 51% | 84% | 67% | +75% |
| place_phone_stand | Orig-7 | 1% | 34% | 70% | 53% | +69% |
| press_stapler | Easy-3 | 84% | 89% | 95% | 92% | +11% |
| click_bell | Easy-3 | 60% | 69% | 94% | 95% | +34% |
| shake_bottle | Easy-3 | 40% | 80% | 95% | 88% | +55% |
| **Media Orig-7** | — | 9.3% | 38.3% | 57.6% | 43.6% | +48.3% |
| **Media Easy-3** | — | 61.3% | 79.3% | 94.7% | 91.7% | +33.3% |
| **Media todas las 10** | — | 24.9% | 50.6% | 68.7% | 58.0% | +43.8% |

Ganancias notables en tareas OOD no vistas (zero-shot, media 22.6% frente a 8.7% del base):

| Tarea | Base | step100 | step160 | Delta vs Base |
|---|---:|---:|---:|---:|
| place_empty_cup | 26% | 56% | 89% | +63% |
| place_a2b_right | 21% | 64% | 82% | +61% |
| shake_bottle_horizontally | 46% | 77% | 96% | +50% |
| adjust_bottle | 1% | 27% | 42% | +41% |
| grab_roller | 2% | 30% | 42% | +40% |
| place_object_stand | 28% | 49% | 60% | +32% |
| click_alarmclock | 44% | 56% | 74% | +30% |
| place_object_basket | 2% | 14% | 28% | +26% |
| place_object_scale | 26% | 48% | 51% | +25% |
| move_can_pot | 10% | 27% | 35% | +25% |
| place_bread_skillet | 5% | 18% | 28% | +23% |
| stamp_seal | 9% | 15% | 30% | +21% |
| move_stapler_pad | 5% | 27% | 24% | +19% |
| place_bread_basket | 19% | 28% | 37% | +18% |
| place_can_basket | 10% | 5% | 28% | +18% |

En las 40 tareas OOD, el checkpoint gana 30, empata 7 y pierde en 3 frente al modelo base; frente a step100 gana 30, empata 8 y pierde en 2; y frente a step200 gana 21, empata 7 y pierde en 12.

## Requisitos de hardware
- **VRAM estimada**: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un checkpoint de ~9.4 mil millones de parametros en safetensors ocupa 19.8 GB en el repositorio; en fp16 los pesos ocuparian aproximadamente 18.8 GB, de modo que se requiere al menos una GPU con 24 GB para una inferencia en fp16 sin cuantizacion adicional.
- **GPU recomendadas**: no se documentan equipos concretos (A100, H100, RTX 4090, etc.) en la ficha.
- **Consumer GPU**: no confirmado. Por tamano de pesos, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) estaria en el limite para fp16 sin cuantizar; el resultado real puede verse afectado por el coste de los componentes visuales y del estado de decodificacion. No se han publicado mediciones.
- **Opciones de despliegue**: transformers (libreria declarada) y endpoints compatibles (etiqueta endpoints_compatible). No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI, ni checkpoints GGUF.
- **Latencia y throughput**: no disponibles. La evaluacion oficial uso 5.000 episodios por modelo en simulacion, pero no se publican tiempos por episodio ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RoboTwin 2.0 (50 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen/Qwen3.5-9B (base) | ~9.4B | No disponible | 11.9% | Apache 2.0 | Hugging Face |
| fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step100 | ~9.4B | No disponible | 22.7% | Apache 2.0 | Hugging Face |
| fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step160 (esta ficha) | 9.409.813.744 | No disponible | 31.8% | Apache 2.0 | Hugging Face |
| fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step200 | ~9.4B | No disponible | 27.2% | Apache 2.0 | Hugging Face |
| Fast-RUA-9B-SFT (checkpoint SFT) | No disponible | No disponible | 25.8% | No disponible | No disponible |

Frente al modelo base, step160 multiplica por 2.67 el exito agregado (31.8% frente a 11.9%). Frente al SFT Fast-RUA-9B-SFT, le supera en 6.0 puntos en las 50 tareas y practicamente iguala en las 40 tareas OOD (22.6% frente a 22.7%). No se dispone de otros modelos comparables con datos publicados en la informacion suministrada.

## Limitaciones y advertencias
- El modelo solo se ha entrenado en 10 tareas de RoboTwin 2.0; el rendimiento fuera de esas tareas es limitado (22.6% medio en OOD) y algunas tareas OOD tienen tasas de exito muy bajas (por ejemplo, dump_bin_bigbin 0%, blocks_ranking_rgb 2%, blocks_ranking_size 5%).
- El autor no documenta la composicion del dataset, el tamano de contexto, los idiomas soportados ni el proceso de cuantizacion; todo lo no listado debe tratarse como no disponible.
- Riesgo de alucinacion: el checkpoint partia de un VLM conversacional y retiene esas capacidades; no se han publicado evaluaciones de factualidad ni de robustez conversacional.
- El gap de rendimiento entre tareas es grande (por ejemplo, 24% en beat_block_hammer frente a 95% en press_stapler o shake_bottle); no debe asumirse un rendimiento uniforme.
- La evaluacion se ha hecho exclusivamente en simulacion (RoboTwin 2.0 demo_randomized 100 semillas); no hay validacion en robot fisico en la informacion disponible.
- La ventana de contexto, el modo thinking y el comportamiento con prompts fuera del dominio de robotica no estan evaluados.
- El uso comercial esta cubierto por la licencia Apache 2.0 del repositorio, pero el modelo base Qwen/Qwen3.5-9B impone sus propios terminos, que deben verificarse antes de desplegar en produccion.
- Es un checkpoint intermedio (step 160 de 200) identificado como pico por el autor; ejecuciones con otras semillas pueden mostrar picos en pasos distintos y empeorar en step200 (27.2% frente a 31.8%).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso productivo.

## Enlaces
- Hugging Face: https://huggingface.co/fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step160
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint previo: https://huggingface.co/fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step100
- Checkpoint posterior: https://huggingface.co/fansunqi/RL-Qwen3.5-9B-RoboTwin-joint10-step200
- Referencia arXiv citada en los tags: arxiv:2612.06021 (no se incluye URL directa en la informacion proporcionada)
