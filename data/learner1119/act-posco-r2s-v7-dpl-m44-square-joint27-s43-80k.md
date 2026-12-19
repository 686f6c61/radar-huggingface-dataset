# learner1119/act-posco-r2s-v7-dpl-m44-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-dpl-m44-square-joint27-s43-80k` es un modelo de política robótica de una sola tarea entrenado con ACT (Action Chunking with Transformers) mediante la librería LeRobot 0.4.4, publicado por el usuario `learner1119`. El objetivo es controlar un brazo robótico con mano diestra de 27 articulaciones (7 del brazo y 20 de la mano) para trasladar un saggar cuadrado de 400 g hasta una bandeja situada a la derecha, en un entorno simulado en MuJoCo que replica una célula real de POSCO (modelo real2sim).

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) y emite objetivos absolutos de articulación en chunks de 30 pasos. Se entrenó durante 80.000 pasos con semilla 43 sobre una NVIDIA B200, con un conjunto de datos de 44 layouts reales aumentados mediante perturbaciones gaussianas de la pose de agarre (1 cm por eje y 5 grados por eje) y filtrado por éxito. El repositorio ocupa 1,2 GB y contiene checkpoints cada 10.000 pasos en formato `model.pt`.

Su relevancia es limitada fuera de su nicho: se trata de un artefacto de investigación reproducible para una tarea concreta de manipulación bimanual/diestra, sin model card orientada a uso general ni licencia declarada, por lo que debe tratarse como un experimento de política robótica y no como un modelo de lenguaje o multimodal de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de chunk 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación por chunking de acciones: un transformer codifica las observaciones visuales (cámara de cabeza y de muñeca derecha, 192 x 336 píxeles) junto con el estado articular y decodifica una secuencia de 30 objetivos de articulación absolutos en una sola pasada. El espacio de acción es `joint27`, compuesto por 7 articulaciones del brazo derecho más 20 de la mano derecha. La normalización de entradas y salidas emplea media y desviación estándar calculadas sobre el dataset.

El entrenamiento se realizó con AdamW a tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos en una única NVIDIA B200. El dataset `posco_r2s_v7_dpl_m44_square_joint27` contiene 44 layouts reales (los 45 emparejados menos el layout 140) y aplica una estrategia DPL (data perturbation ladder) que desplaza la pose de agarre una vez por episodio con ruido gaussiano N(0, 1 cm) por eje y N(0, 5 grados) por eje, conservando únicamente los sorteos exitosos. El entorno MuJoCo es un modelo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g. No se reporta número de tokens ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Control robótico de una sola tarea: trasladar un saggar cuadrado de 400 g desde su posición inicial hasta una bandeja a la derecha.
- Generación de trayectorias de acción en chunks de 30 pasos con objetivos articulares absolutos (joint27).
- Fusión de observaciones visuales de dos cámaras (cabeza y muñeca derecha) con estado propioceptivo.
- Generalización limitada a variaciones de pose de agarre dentro de la distribución de perturbaciones del dataset (1 cm y 5 grados por eje).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni salidas de texto.

## Casos de uso

- Investigación en imitación robótica: servir como referencia reproducible de ACT con chunk 30 y normalización media/std para comparar configuraciones de entrenamiento (semilla, pasos, batch) en tareas de manipulación.
- Estudio de aumento de datos DPL: evaluar cómo perturbaciones gaussianas de la pose de agarre (1 cm, 5 grados) afectan la robustez de la política en un entorno real2sim con MuJoCo.
- Benchmark interno de real2sim: medir la brecha entre simulación y realidad usando el saggar de 400 g y la pantalla derecha como muro de colisión como caso controlado.
- Generación de datos sintéticos de trayectorias: usar los checkpoints para producir rollouts en MuJoCo que alimenten pipelines de aprendizaje por refuerzo o destilación.
- Prototipado de control de mano diestra de 20 articulaciones: aprovechar el espacio joint27 para estudiar coordinación brazo-mano en tareas de agarre y colocación.
- Validación de infraestructura de entrenamiento: el modelo y su script `posco_act_task_train.py` sirven para verificar pipelines de LeRobot 0.4.4 y consumo de GPU B200 en cargas de 80.000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 1,2 GB, lo que sugiere que la inferencia en FP32 cabe holgadamente en GPUs consumer, pero no se confirma el tamaño exacto de parámetros.
- GPU de entrenamiento reportada: una NVIDIA B200 durante 80.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles explícitamente; por el tamaño del checkpoint (1,2 GB) es razonable esperar que quepa en RTX 3090, RTX 4090 o superiores, aunque no está verificado.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, sin datos oficiales.
- Opciones de despliegue: LeRobot 0.4.4 con `model.pt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dpl-m44-square-joint27-s43-80k | no disponible | no aplica (chunk 30) | Manipulación robótica (saggar cuadrado) | no disponible | Hugging Face, repo de 1,2 GB |
| ACT estándar (LeRobot) | no disponible | no aplica | Imitación robótica genérica | Apache 2.0 (LeRobot) | Repositorio LeRobot |
| Políticas tipo Diffusion Policy | no disponible | no aplica | Imitación robótica | variable | Repositorios de investigación |

No se dispone de comparaciones cuantitativas publicadas entre este checkpoint y alternativas; la comparativa se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto (saggar cuadrado de 400 g): no generaliza a otras tareas ni objetos sin reentrenamiento.
- Entrenado sobre 44 layouts reales; la cobertura de configuraciones es reducida y puede no representar variaciones fuera de la distribución DPL.
- Evaluación exclusivamente en MuJoCo real2sim: el rendimiento en el robot físico no está reportado.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución; conviene contactar al autor antes de cualquier uso productivo.
- Sin model card orientada a uso general, sin idiomas ni pipeline declarados en Hugging Face.
- Riesgo de sobreajuste a la semilla 43 y a la configuración concreta de entrenamiento (80.000 pasos, batch 32, lr 5e-5).
- El checkpoint `model.pt` incluye estadísticas de normalización; usar pesos sin esas estadísticas produciría acciones mal escaladas.
- No apto para tareas de lenguaje, visión general, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dpl-m44-square-joint27-s43-80k
- LeRobot (librería base, versión 0.4.4): https://github.com/huggingface/lerobot
- MuJoCo (entorno de simulación citado): https://mujoco.org
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
