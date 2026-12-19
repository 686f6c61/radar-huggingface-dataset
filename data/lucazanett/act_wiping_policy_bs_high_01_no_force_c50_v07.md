# lucazanett/act_wiping_policy_bs_high_01_no_force_c50_v07

## Resumen

`act_wiping_policy_bs_high_01_no_force_c50_v07` es una política de imitación basada en Action Chunking with Transformers (ACT), desarrollada por el usuario lucazanett y publicada en Hugging Face Hub mediante la librería LeRobot. El modelo aprende a partir de datos de teleoperación para controlar un robot `hrii_panda` equipado con dos cámaras RGB (`behind_rgb` y `wrist_rgb`), y resuelve la tarea concreta de limpiar una pizarra blanca ("Wipe the white board clean.").

La arquitectura ACT, presentada en el artículo arXiv 2304.13705, predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El checkpoint tiene 51.627.658 parámetros y ocupa 0,2 GB en el repositorio, con pesos en formato safetensors.

Su relevancia radica en que ejemplifica el flujo actual de robótica de código abierto con LeRobot: un modelo pequeño, entrenado con 100 episodios y 119.041 fotogramas a 50 FPS, que puede desplegarse directamente sobre hardware real mediante el comando `lerobot-rollout`. No obstante, se trata de una política especializada en una única tarea y robot, sin resultados de evaluación publicados ni licencia especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parametros totales | 51.627.658 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (12,), `observation.images.behind_rgb` (3, 480, 640), `observation.images.wrist_rgb` (3, 480, 640) |
| Salidas | `action` (10,) |
| Tipo de robot | `hrii_panda` |
| Camaras | `behind_rgb`, `wrist_rgb` |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice bloques de acciones de forma conjunta en lugar de una acción por paso. La política consume el estado articular del robot (vector de 12 dimensiones) y dos imágenes RGB de 480x640 píxeles (cámara trasera y cámara de muñeca), y produce un vector de acción de 10 dimensiones. Esta formulación con action chunking mitiga el problema de la acumulación de errores en horizontes largos, habitual en políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `lucazanett/wiping_policy_bs_high_01_no_force`, compuesto por 100 episodios, 119.041 fotogramas a 50 FPS y la tarea "Wipe the white board clean.". La configuración reportada es de 400.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; es aprendizaje supervisado por imitación a partir de demostraciones teleoperadas. Tampoco se detalla la composición del dataset más allá del número de episodios y fotogramas.

## Capacidades

- Control robótico por imitación para la tarea de limpiar una pizarra blanca sobre un robot `hrii_panda`.
- Predicción de action chunks (secuencias cortas de acciones) a partir de observaciones multimodales (estado articular + dos vistas RGB).
- Fusión de información visual de dos cámaras (`behind_rgb` y `wrist_rgb`) para estimar la posición y el movimiento de la herramienta.
- Ejecución en bucle cerrado sobre hardware real mediante `lerobot-rollout`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.
- No se documentan modos especiales como thinking mode, visión general, audio ni decodificación especulativa.

## Casos de uso

- Limpieza automatizada de pizarras blancas en entornos de laboratorio o aula: la política ejecuta la tarea "Wipe the white board clean." sobre un `hrii_panda` con las dos cámaras configuradas, reproduciendo el comportamiento teleoperado del dataset.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para estudiar action chunking con ACT, comparando configuraciones de chunk size (el sufijo `c50` sugiere chunk de 50 pasos) y condiciones de fuerza (`no_force`).
- Punto de partida para fine-tuning en tareas de limpieza o frotado: al estar integrado en LeRobot, puede reentrenarse con `lerobot-train` sobre nuevos datasets de teleoperación del mismo robot.
- Validación de pipelines de datos robóticos: el dataset asociado (100 episodios, 119.041 fotogramas a 50 FPS) permite probar herramientas de visualización y curación de datos antes de entrenar políticas.
- Demostración de despliegue end-to-end en robótica open source: el flujo `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política en tiempo real durante una duración fija (por ejemplo, 60 segundos) para evaluar comportamiento.
- Estudio de robustez ante variaciones de iluminación y posición de la pizarra: al no haber evaluación publicada, el modelo es útil como caso de prueba para medir la degradación de la política fuera de las condiciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 millones de parámetros y pesos en safetensors de 0,2 GB, la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 1 GB en fp32, sin contar los buffers de las dos imágenes de 480x640).
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó con `--policy.device=cuda`. Para inferencia en tiempo real a 50 FPS, se recomienda una GPU NVIDIA con CUDA, aunque no se documenta un modelo concreto.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifica qué modelos han sido probados.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El dataset se grabó a 50 FPS y el ejemplo de rollout usa cámaras a 30 FPS, pero no se reportan cifras de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia metodológica, ACT (arXiv 2304.13705) se compara habitualmente con políticas de imitación como Diffusion Policy, pero no se incluyen datos de rendimiento de este checkpoint concreto ni de alternativas en el repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_wiping_policy_bs_high_01_no_force_c50_v07 | 51.627.658 | no aplica | sin evaluacion publicada | no disponible | Hugging Face Hub (LeRobot) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("Wipe the white board clean.") y un único tipo de robot (`hrii_panda`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación: no hay tasas de éxito publicadas en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia de las cámaras: las claves de observación (`behind_rgb`, `wrist_rgb`) y sus resoluciones (480x640) deben coincidir exactamente con las usadas en entrenamiento; cualquier cambio de montaje o calibración puede degradar el rendimiento.
- Dataset pequeño: 100 episodios y 119.041 fotogramas limitan la cobertura de condiciones (posiciones, iluminación, distracciones); se desconoce la variabilidad incluida.
- Licencia no especificada: la model card marca la licencia como "More Information Needed", por lo que no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser una política de control, el riesgo principal es la ejecución de acciones inseguras ante entradas anómalas.
- El sufijo `no_force` sugiere que el entrenamiento no incluyó señal de fuerza; la política no dispone de realimentación táctil.
- No es un modelo de lenguaje: no soporta texto, idiomas, tool calling ni razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_wiping_policy_bs_high_01_no_force_c50_v07
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/wiping_policy_bs_high_01_no_force
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_bs_high_01_no_force
- Artículo ACT: https://huggingface.co/papers/2304.13705 (arXiv 2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
