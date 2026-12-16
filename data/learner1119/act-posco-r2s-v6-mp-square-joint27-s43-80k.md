# learner1119/act-posco-r2s-v6-mp-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v6-mp-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4. El objetivo concreto es manipular un "square saggar" (una bandeja cuadrada de tipo saggar) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha. El autor es `learner1119` y el repositorio ocupa 0,4 GB.

El modelo se ha entrenado sobre episodios generados mediante planificación de movimiento en un modelo MuJoCo de real2sim (`posco_square_round_tray_mp_real2sim_mujoco_v6`), partiendo de los mismos layouts reales y estados iniciales reales que el sistema físico, con cada mano planificada por su propio brazo. La política consume estado y acción en espacio articular (`joint27`: 7 articulaciones del brazo activo más 20 de la mano activa, con objetivos articulares absolutos) y observaciones de cámara de cabeza y muñeca (renderizadas en MuJoCo) a resolución 192 x 336.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento de políticas tipo ACT con datos sintéticos real2sim para una tarea industrial de pick-and-place, con semilla, hiperparámetros y checkpoints documentados. No es un modelo de lenguaje ni un modelo multimodal general: es un checkpoint de robótica de tarea única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking Transformer), un transformer de imitación que predice bloques de 30 acciones futuras a partir de observaciones visuales y del estado articular. La entrada de estado y acción es `joint27` (7 articulaciones del brazo activo y 20 de la mano activa), con objetivos articulares absolutos. Las observaciones visuales provienen de dos cámaras renderizadas en MuJoCo: cabeza y muñeca activa, a 192 x 336 píxeles.

El entrenamiento usa normalización media/desviación típica, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos, con un checkpoint cada 10.000 pasos, ejecutado en una única NVIDIA B200. Los datos son episodios de planificación de movimiento en el modelo MuJoCo real2sim `posco_square_round_tray_mp_real2sim_mujoco_v6`, generados a partir de los layouts reales v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) y de los estados iniciales reales; se usan los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, campo `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Política de imitación de tarea única: pick-and-place del square saggar con brazo y mano derechos sobre la bandeja derecha.
- Predicción de chunks de acción de 30 pasos en espacio articular (`joint27`), con objetivos articulares absolutos.
- Consumo de observaciones visuales de dos cámaras (cabeza y muñeca activa) a 192 x 336.
- Normalización de entradas y salidas mediante estadísticas almacenadas en el checkpoint.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.

## Casos de uso

- Automatización de pick-and-place industrial: el modelo ejecuta la colocación del square saggar en la bandeja derecha con control articular directo, adecuado para celdas donde la tarea es fija y repetitiva.
- Generación de datos sintéticos real2sim: sirve como referencia para validar que políticas entrenadas en MuJoCo transfieren a layouts reales, gracias al conjunto de evaluación de 10 layouts reales reservados.
- Evaluación de pipelines de imitación en LeRobot: el checkpoint documenta semilla, hiperparámetros y cadencia de checkpoints, lo que permite reproducir y comparar variantes de ACT sobre la misma tarea.
- Control de manos articuladas de 20 articulaciones: el espacio `joint27` cubre brazo y mano, por lo que es aplicable a tareas que requieren destreza manual además de posicionamiento.
- Benchmark interno de planificación de movimiento: al comparar TP, MP y GRP en la misma tarea, el modelo sirve para medir el efecto del método de planificación en la calidad de la política resultante.
- Base para fine-tuning en tareas adyacentes: los pesos y estadísticas de normalización pueden reutilizarse como inicialización para variantes de la misma celda con nuevos layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB, lo que sugiere un checkpoint pequeño, pero no se detalla el consumo en inferencia.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos.
- Cabe en GPU de consumo: no disponible; por el tamaño del repositorio (0,4 GB) es plausible, pero no está confirmado.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo de tarea única: solo cubre la colocación del square saggar en la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado íntegramente en simulación (MuJoCo real2sim): el rendimiento en el sistema físico no está documentado en la información disponible.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de parámetros, cuantizaciones ni requisitos de hardware, lo que dificulta planificar el despliegue.
- Dependencia de la versión de LeRobot 0.4.4 y del formato `model.pt` con estadísticas de normalización; cambios de versión pueden romper la carga.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo se reservan 10 layouts reales por tarea para evaluación.
- Sin capacidades de lenguaje, visión general ni interacción multimodal; no debe confundirse con un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-mp-square-joint27-s43-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
