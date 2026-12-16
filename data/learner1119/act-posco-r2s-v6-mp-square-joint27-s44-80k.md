# learner1119/act-posco-r2s-v6-mp-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v6-mp-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y no es un modelo de lenguaje: es un modelo de control motor que genera trayectorias de articulaciones para un brazo robótico y su mano, en el contexto de una tarea industrial de la línea POSCO v6 (manipulación de una "square saggar" hacia una bandeja).

El modelo se entrenó con datos de *motion planning* generados en un simulador MuJoCo real2sim, a partir de los mismos layouts y estados iniciales reales, con 80.000 pasos de entrenamiento (seed 44) sobre una NVIDIA B200. La salida es un vector de 27 articulaciones (7 del brazo + 20 de la mano) en targets absolutos, con *chunking* de 30 pasos.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de un pipeline real2sim de manipulación bimanual/planificada, y como ejemplo de integración de ACT con LeRobot para tareas de pick-and-place con manos articuladas de 20 grados de libertad. El repositorio ocupa 0,4 GB y no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción = 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en punto flotante) |
| Idiomas soportados | no disponible (modelo de control, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con *action chunking*: el encoder procesa observaciones visuales (cámaras head y wrist, renderizadas en MuJoCo a 192 x 336 píxeles) y el estado articular, y el decoder predice un bloque de 30 acciones futuras en una sola pasada. En esta configuración el espacio de estado y acción es `joint27`: 7 articulaciones del brazo activo más 20 de la mano activa, con targets articulares absolutos. La normalización es mean/std y el optimizador AdamW con learning rate 5e-5 y batch 32.

Los datos provienen de `posco_square_round_tray_mp_real2sim_mujoco_v6`: episodios generados por *motion planning* en el gemelo MuJoCo real2sim, usando los layouts reales v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) y los estados iniciales reales. Cada mano se planificó con su propio brazo. Se usaron los episodios "square" de los layouts compartidos (`meta/episodes.jsonl`, campo `real_episode`) y se reservaron 10 layouts reales por tarea como conjunto de evaluación. El entrenamiento duró 80.000 pasos con un checkpoint cada 10.000, semilla 44, en una NVIDIA B200. No se documenta número de tokens (no aplica), composición exacta del dataset ni uso de RLHF/DPO (no procede en este tipo de política).

## Capacidades

- Generación de trayectorias articulares de 27 grados de libertad (7 brazo + 20 mano) en targets absolutos.
- Predicción en bloque de 30 acciones consecutivas (action chunking), lo que reduce el error de acumulación frente a políticas paso a paso.
- Condicionamiento multimodal: imagen de cámara head + imagen de cámara wrist + estado articular.
- Ejecución de una única tarea: colocar la square saggar en la bandeja derecha con el brazo y la mano derechos.
- No soporta tool calling, ni razonamiento multi-paso simbólico, ni capacidades multilingües, ni visión semántica general (solo percepción para control).
- No dispone de modo de pensamiento ni de salidas textuales.

## Casos de uso

- Pick-and-place industrial repetitivo: el modelo ejecuta la colocación de la pieza square saggar en la bandeja derecha; es adecuado porque fue entrenado específicamente sobre los layouts reales v6 de esa tarea y con los mismos estados iniciales reales.
- Validación de pipelines real2sim: sirve para comprobar que las trayectorias planificadas en MuJoCo transfieren a la política ACT antes de desplegar en hardware real, gracias a que el dataset se generó con motion planning sobre el modelo real2sim.
- Benchmark interno de manipulación con manos articuladas: con 20 grados de libertad en la mano, el checkpoint permite medir el coste de control de manos complejas frente a pinzas simples en tareas de colocación.
- Base para *fine-tuning* de tareas análogas: al estar en formato LeRobot 0.4.4 con pesos y estadísticas en `model.pt`, se puede reentrenar con `posco_act_task_train.py` sobre nuevos layouts manteniendo el esquema joint27.
- Evaluación de generalización a layouts no vistos: los 10 layouts reales reservados por tarea permiten medir la tasa de éxito fuera de distribución sin contaminar el entrenamiento.
- Integración en cadenas de control robótico: la salida en targets articulares absolutos y el chunk de 30 encajan con controladores de posición de brazo y mano en lazos de baja frecuencia (10-30 Hz).
- Estudio de reproducibilidad: semilla 44, checkpoints cada 10.000 pasos y configuración explícita (AdamW 5e-5, batch 32) permiten reproducir el entrenamiento en una B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito ni métricas de evaluación sobre los 10 layouts reales reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,4 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer con más de 2 GB de VRAM, pero el consumo real depende del número de parámetros del ACT, que no se declara.
- GPU recomendadas: entrenado en NVIDIA B200; para inferencia basta una GPU consumer (RTX 3060 o superior) por el tamaño del checkpoint.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repositorio (0,4 GB).
- Opciones de despliegue: LeRobot 0.4.4 (carga directa de `checkpoint-<step>/model.pt`); no se documentan exportaciones a ONNX, TensorRT ni GGUF.
- Latencia y throughput estimados: no disponible. El chunk de 30 acciones define la frecuencia efectiva de recálculo, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada (no hay otros checkpoints ACT de la misma tarea ni métricas para contrastar). Se indica "no disponible".

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras piezas, bandejas ni brazos; cualquier cambio de layout fuera de los v6 requiere reentrenamiento.
- Entrenado íntegramente con datos simulados (MuJoCo real2sim) y motion planning: existe brecha sim-to-real no cuantificada en la model card.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Sin métricas publicadas: no hay tasas de éxito ni comparación con baselines, por lo que no se puede evaluar su rendimiento real.
- Dependencia de la versión de LeRobot (0.4.4) y del script `posco_act_task_train.py` para cargar pesos y estadísticas de normalización.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí existe riesgo de trayectorias inválidas o colisiones si el estado inicial se aleja de la distribución de entrenamiento.
- Idiomas no aplicables; no hay soporte textual ni de instrucciones en lenguaje natural.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-mp-square-joint27-s44-80k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
