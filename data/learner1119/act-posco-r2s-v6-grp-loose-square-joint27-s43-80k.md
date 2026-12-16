# learner1119/act-posco-r2s-v6-grp-loose-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v6-grp-loose-square-joint27-s43-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) dentro del ecosistema LeRobot 0.4.4. El autor, `learner1119`, lo publica como artefacto experimental de un pipeline de entrenamiento propio (`posco_act_task_train.py`) orientado a una tarea concreta de manipulación: trasladar una "square saggar" (bandeja cuadrada) con el brazo y la mano derechos hasta la bandeja derecha, en un entorno simulado con MuJoCo.

El modelo no es un modelo de lenguaje ni un modelo multimodal de propósito general: es una política de imitación (behavior cloning) que mapea observaciones (dos cámaras, estado articular de 27 articulaciones) a acciones (objetivos articulares absolutos de 27 articulaciones), con un horizonte de predicción de 30 pasos (chunk 30). Se entrenó durante 80.000 pasos con semilla 43 sobre una NVIDIA B200, con checkpoints cada 10.000 pasos, y el repositorio ocupa 1,0 GB.

Su relevancia es acotada pero clara para quien trabaja en robótica de manipulación: documenta un experimento controlado sobre generalización con perturbaciones (banda gaussiana de trayectoria con sigma 0,15 rad y escala temporal de 1 s) y comparación entre modos de ejecución (TP, MP y GRP), con poses de agarre variables por episodio y layouts reales reservados para evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos |
| Tipos de cuantizacion | no disponible; pesos en `model.pt` (PyTorch) |
| Idiomas soportados | no aplica (modelo de política robótica) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de observaciones visuales y propioceptivas. En este caso, la entrada son dos cámaras (cabeza y muñeca activa, renderizadas en MuJoCo) con resolución 192 x 336, más el estado articular de 27 articulaciones (7 del brazo activo y 20 de la mano activa). La salida son objetivos articulares absolutos de esas mismas 27 articulaciones, con normalización media/desviación estándar.

El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos, con un checkpoint cada 10.000. Los datos provienen del conjunto "MP_MuJoCo_GRP loose v6": episodios MP v6 ejecutados con una banda gaussiana de perturbación de trayectoria (sigma 0,15 rad, longitud de escala 1 s) aplicada a todo el episodio salvo durante el cierre y la apertura de la mano. La pose de agarre varía por episodio (apertura de palma medida en el agarre de aproximadamente 1 a 2 cm, conservada solo si el episodio termina limpio). La etiqueta es el comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_mujoco_v6`). Se emplean los layouts v6 (`layout_real_v6.json`, sha256 961b7a1b...) y los episodios cuadrados de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, `real_episode`), con 10 layouts reales por tarea reservados como conjunto de evaluación.

## Capacidades

- Política de imitación de una sola tarea: transporte de una bandeja cuadrada (square saggar) con brazo y mano derechos hacia la bandeja derecha.
- Control articular continuo de 27 articulaciones (7 de brazo + 20 de mano) mediante objetivos absolutos.
- Predicción de chunks de 30 acciones, lo que reduce el error de acumulación típico de políticas paso a paso.
- Percepción visual desde dos cámaras (cabeza y muñeca activa) con entradas de 192 x 336 píxeles.
- Robustez parcial a perturbaciones de trayectoria introducidas durante el entrenamiento (banda gaussiana, sigma 0,15 rad).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de generalización en manipulación: el checkpoint sirve para medir cómo rinde una política ACT entrenada con perturbaciones de trayectoria frente a 10 layouts reales reservados por tarea, comparando TP, MP y GRP.
- Reproducción de experimentos de sim-to-real: al estar entrenado sobre episodios `real2sim_mujoco_v6`, es un punto de partida para validar transferencia de políticas entrenadas en MuJoCo a configuraciones reales.
- Estudio de robustez al ruido de trayectoria: la banda gaussiana con sigma 0,15 rad y escala de 1 s permite analizar la sensibilidad de ACT a desviaciones sistemáticas durante el transporte.
- Benchmark interno de checkpoints: los 8 checkpoints intermedios (cada 10.000 pasos hasta 80.000) permiten trazar curvas de éxito frente a pasos de entrenamiento y elegir el punto de corte óptimo.
- Base para fine-tuning en tareas de pick-and-place con mano articulada: la representación de 27 articulaciones (7 + 20) es reutilizable en tareas que compartan morfología de brazo y mano.
- Docencia y prototipado en robótica de imitación: el pipeline completo (`posco_act_task_train.py`, LeRobot 0.4.4, MuJoCo) es reproducible y sirve como ejemplo de entrenamiento de ACT con datos sintéticos aumentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones numéricas entre los modos TP, MP y GRP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,0 GB, lo que da una cota superior del tamaño de pesos por checkpoint, pero no se detalla la arquitectura interna ni el consumo real.
- GPU de entrenamiento: una NVIDIA B200 (según la model card).
- GPU recomendadas para inferencia: no disponible. Por el tamaño del artefacto (1,0 GB) y las entradas de 192 x 336, es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas de normalización). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-grp-loose-square-joint27-s43-80k | no disponible | chunk de 30 pasos | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| ACT original (Zhao et al., 2023) | no disponible en esta ficha | chunk configurable | resultados publicados en el paper original | código abierto (repositorio oficial) | paper y repositorio públicos |
| Políticas Diffusion Policy | no disponible en esta ficha | horizonte configurable | resultados publicados en el paper original | código abierto | paper y repositorio públicos |
| Otros checkpoints de `learner1119` (misma familia POSCO v6) | no disponible | chunk de 30 pasos | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparación numérica rigurosa; las filas de modelos alternativos reflejan únicamente su existencia y categoría.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras tareas de manipulación ni a objetos distintos de la square saggar.
- Entrenado íntegramente en simulación (MuJoCo); el rendimiento en hardware real no está cuantificado en la información disponible.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito, curvas de aprendizaje ni comparación TP/MP/GRP en la model card.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de validación por la comunidad.
- La variabilidad de la pose de agarre se filtró conservando solo episodios exitosos, lo que puede introducir sesgo hacia configuraciones de agarre favorables.
- Dependencia estricta de la morfología: 27 articulaciones (7 de brazo + 20 de mano) y dos cámaras con resolución 192 x 336; cualquier cambio de robot, sensores o resolución invalida el checkpoint.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo 10 layouts reales por tarea quedan fuera del conjunto de entrenamiento, una muestra pequeña para estimar generalización.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-loose-square-joint27-s43-80k
- LeRobot 0.4.4 (framework de entrenamiento e inferencia): no disponible en la información proporcionada
- Script de entrenamiento citado (`posco_act_task_train.py`): no disponible como enlace
- Layout de referencia (`layout_real_v6.json`, sha256 961b7a1b...): no disponible como enlace
- Paper original de ACT (A Learning Framework for Robotic Manipulation): no disponible en la información proporcionada
