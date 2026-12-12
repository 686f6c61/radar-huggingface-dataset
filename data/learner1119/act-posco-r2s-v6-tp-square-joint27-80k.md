# learner1119/act-posco-r2s-v6-tp-square-joint27-80k

## Resumen

`act-posco-r2s-v6-tp-square-joint27-80k` es un checkpoint de política robótica entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4, publicado por el usuario learner1119 en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional de propósito general, sino de una política de imitación de una sola tarea ("one-task policy") para un brazo robótico con mano articulada: concretamente, la tarea de coger una bandeja cuadrada ("square saggar") con el brazo y la mano derechos y colocarla sobre la bandeja derecha.

El modelo se ha entrenado sobre el conjunto TP_MuJoCo v6, que combina episodios de teleoperación real del 12-09 replicados en un modelo MuJoCo de real2sim, junto con los episodios cuadrados de los layouts de entrenamiento compartidos. La representación de estado y acción es de 27 articulaciones (7 del brazo de trabajo más 20 de la mano), con objetivos articulares absolutos, y las observaciones incluyen dos cámaras (cabeza y muñeca de trabajo) renderizadas en MuJoCo a 192 x 336 píxeles.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline de entrenamiento ACT para manipulación diestra con manos de 20 articulaciones, con hiperparámetros, semilla y hardware documentados (una NVIDIA B200, 80.000 pasos). No es un modelo para uso general, sino un artefacto de investigación en robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (política robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint PyTorch con pesos y estadísticas de normalización) |

Otros datos técnicos: estado y acción de 27 articulaciones (7 del brazo + 20 de la mano), objetivos articulares absolutos; normalización mean/std; resolución de imagen 192 x 336; checkpoint cada 10.000 pasos; tamaño del repositorio 1,2 GB.

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que predice secuencias de acciones ("chunks") de longitud fija a partir de observaciones visuales y del estado de las articulaciones. En este caso el chunk es de 30 pasos y la entrada combina las imágenes de dos cámaras (cabeza y muñeca de trabajo) con el vector de estado de 27 articulaciones; la salida son 30 conjuntos de objetivos articulares absolutos. La normalización de entradas y salidas se hace con media y desviación típica calculadas sobre el dataset, y se almacena junto a los pesos en `model.pt`.

El entrenamiento se realizó con el script `posco_act_task_train.py` de LeRobot 0.4.4, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80.000 pasos totales con checkpoints cada 10.000, sobre una única GPU NVIDIA B200. Los datos provienen del conjunto TP_MuJoCo v6: episodios de teleoperación real del 12-09 reproducidos en el modelo MuJoCo de real2sim `posco_square_round_tray_tp_real2sim_mujoco_v6`, con layouts v6 (`layout_real_v6.json`, sha256 961b7a1b...) y los episodios cuadrados de los layouts compartidos (`meta/episodes.jsonl`, marcados como `real_episode`). Se reservaron 10 layouts reales por tarea como conjunto de evaluación. No se documenta en la información disponible el número de tokens ni el volumen exacto de episodios, ni si hubo etapas de RLHF o DPO (no aplicables en este paradigma de imitación).

## Capacidades

- Ejecución de una única tarea de manipulación: coger la bandeja cuadrada con el brazo y la mano derechos y depositarla sobre la bandeja derecha.
- Control de un brazo de 7 articulaciones y una mano de 20 articulaciones mediante objetivos articulares absolutos.
- Predicción de chunks de acción de 30 pasos, lo que reduce la frecuencia de replanificación y suaviza la ejecución.
- Fusión de percepción visual estéreo (cámara de cabeza y cámara de muñeca) con el estado propioceptivo de las articulaciones.
- Generalización limitada a variaciones de layout contempladas en el entrenamiento (layouts v6 y layouts compartidos).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en imitación visual-motora: sirve como punto de partida reproducible (semilla, hiperparámetros y hardware documentados) para estudiar el efecto del número de pasos y del chunk en políticas ACT.
- Manipulación diestra con manos articuladas: demuestra el control coordinado de 20 articulaciones de mano junto con 7 del brazo en una tarea de pick-and-place, útil para validar pipelines de retargeting y control.
- Evaluación de real2sim: al entrenarse sobre episodios reales replicados en MuJoCo, permite medir la brecha sim-a-real en una tarea concreta con 10 layouts reales reservados.
- Benchmark interno de políticas de una tarea: útil como línea base frente a otras variantes (TP vs MP vs GRP mencionadas en la model card) en experimentos comparativos.
- Automatización de una celda de pick-and-place específica: en un entorno controlado y con la misma disposición de cámaras y bandejas, puede desplegarse para la tarea de colocación descrita.
- Docencia y formación en robótica de imitación: ejemplo completo de entrenamiento ACT con LeRobot, desde el dataset hasta el checkpoint, adecuado para cursos prácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona 10 layouts reales reservados por tarea, pero no incluye tasas de éxito ni métricas numéricas.

## Requisitos de hardware

- Entrenamiento: una NVIDIA B200 para 80.000 pasos con batch 32 e imágenes de 192 x 336 (dato documentado por el autor).
- VRAM para inferencia: no disponible; el tamaño del repositorio es de 1,2 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo, pero no se confirma en la información proporcionada.
- GPUs recomendadas: no disponible. Por el tamaño del checkpoint, es plausible su ejecución en RTX 3090/4090, pero es una estimación no verificada.
- Despliegue: el checkpoint está en formato `model.pt` de LeRobot 0.4.4, por lo que el despliegue natural es mediante la propia librería LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Paradigma | Tarea | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-tp-square-joint27-80k | ACT (LeRobot 0.4.4) | Pick-and-place de bandeja cuadrada, 27 articulaciones | Chunk 30 | no disponible | Hugging Face, 0 descargas |
| Otras variantes POSCO v6 (TP vs MP vs GRP) | ACT | Misma familia de tareas | no disponible | no disponible | no disponible en la información |
| Políticas ACT genéricas de LeRobot | ACT | Manipulación variada | Configurable | Apache 2.0 (LeRobot) | Repositorio LeRobot |

No se dispone de datos numéricos comparativos ni de especificaciones detalladas de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos o disposiciones de cámara distintas de las del entrenamiento.
- Sesgos de dataset: el comportamiento está limitado a los layouts y episodios de teleoperación recogidos; cualquier cambio en iluminación, posición de bandejas o calibración puede degradar el rendimiento.
- Riesgo de fallo silencioso: al ser una política de imitación, puede ejecutar acciones plausibles pero incorrectas sin señal de error explícita.
- Brecha sim-a-real: el entrenamiento se apoya en episodios reales replicados en MuJoCo; la fidelidad del modelo real2sim condiciona la transferencia.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin métricas publicadas: no hay tasas de éxito ni comparativas numéricas que permitan evaluar su calidad frente a alternativas.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Sin soporte de texto, tool calling ni agentes: no debe confundirse con un modelo de lenguaje pese a compartir el término "transformer".

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-tp-square-joint27-80k
- LeRobot (librería utilizada, versión 0.4.4): no se proporciona enlace en la información disponible
- Paper de ACT (Action Chunking with Transformers): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: no se proporciona enlace en la información disponible
- Modelo MuJoCo `posco_square_round_tray_tp_real2sim_mujoco_v6`: no se proporciona enlace en la información disponible
