# ilab2021136/task3_act_fast_v2

## Resumen

`ilab2021136/task3_act_fast_v2` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado y publicado el usuario `ilab2021136` utilizando LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real. La política está especializada en una única tarea: mover todos los cubos de una cesta a un papel.

El modelo consume el estado articular del robot (6 dimensiones) y dos cámaras (vista superior y vista de muñeca, a 480x640) y produce comandos de acción de 6 dimensiones para un robot `so_follower`. Se entrenó sobre un conjunto de datos de 50 episodios y 41.543 fotogramas a 30 FPS, con 150.000 pasos de entrenamiento. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero y desplegable en hardware modesto.

Es relevante ahora porque representa el flujo estándar de políticas de imitación en LeRobot: entrenamiento sencillo, despliegue directo con `lerobot-rollout` y licencia Apache 2.0 permisiva. No es un modelo de lenguaje ni multimodal general, sino un controlador robótico específico de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observaciones por paso de control) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales:

| Parametro | Valor |
|---|---|
| Tipo de robot | `so_follower` |
| Camaras | `top`, `wrist` |
| Entrada de estado | `observation.state` (6,) |
| Entrada visual | `observation.images.top` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salida | `action` (6,) |
| Tarea | "Move all cubes from the basket to the paper" |
| Dataset de entrenamiento | `ilab2021136/pick-cube_20261210_095414_20261211_152017` |
| Episodios | 50 |
| Fotogramas | 41.543 |
| Frecuencia | 30 FPS |
| Pasos de entrenamiento | 150.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 2e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.0 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación publicado en el paper arXiv 2304.13705. En lugar de predecir una acción por paso, el modelo predice un fragmento (chunk) de acciones futuras a partir de las observaciones actuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura es un transformer con codificadores para las observaciones (estado y dos imágenes) y un decodificador que emite las acciones. En este caso, la entrada combina un vector de estado de 6 dimensiones con dos imágenes RGB de 480x640 (cámaras `top` y `wrist`), y la salida es un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre 50 episodios teleoperados (41.543 fotogramas a 30 FPS) de la tarea "Move all cubes from the basket to the paper", con 150.000 pasos, batch size 16, optimizador AdamW y learning rate 2e-05. No se dispone de información sobre composición del dataset, aumento de datos ni si hubo etapas de refinamiento adicionales. El nombre `fast_v2` sugiere una variante optimizada o una segunda iteración, pero no se documenta en la model card.

## Capacidades

- Control robótico por imitación para una tarea de manipulación concreta: trasladar cubos de una cesta a un papel.
- Predicción de fragmentos de acción (action chunking) para reducir la acumulación de errores.
- Fusión de estado articular (6 dimensiones) y dos vistas de cámara (superior y de muñeca) a 480x640.
- Ejecución en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- Compatible con el robot `so_follower` y con el ecosistema LeRobot.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general ni audio.

## Casos de uso

- Automatización de una celda de pick-and-place: la política ejecuta la tarea de mover cubos de la cesta al papel en un robot `so_follower` con dos cámaras, integrándose en una línea de laboratorio o demostración.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, ajustes de hiperparámetros o estrategias de aumento de datos sobre el mismo dataset.
- Evaluación de flujos de LeRobot: útil para validar la instalación, el cableado de cámaras y el pipeline `lerobot-rollout` antes de entrenar políticas propias.
- Docencia y formación en robótica: ejemplo completo de extremo a extremo (grabación de datos, entrenamiento y despliegue) con un modelo pequeño (51,7 M de parámetros) y licencia permisiva.
- Prototipado rápido de tareas de manipulación: al ser ligero (0,2 GB), permite iterar en hardware de gama media sin infraestructura pesada.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con `lerobot-train` sobre nuevos datasets de la misma morfología de robot.
- Demostraciones en ferias o vídeos: la ejecución continua con `--duration` permite grabar secuencias de la política en funcionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y dos imágenes de 480x640, el modelo cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 2 GB en precisión de entrenamiento, sin datos oficiales).
- GPU recomendadas: no disponibles en la documentación; el comando de entrenamiento de referencia usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA.
- Cabe en GPU de consumo: sí, por tamaño de modelo y repositorio (0,2 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot) y `lerobot-train` (reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la política está pensada para ejecutarse a 30 FPS según la frecuencia del dataset.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT es el método base frente a alternativas de imitación como Diffusion Policy o VQ-BeT, pero no se aportan datos comparativos de parámetros, contexto ni rendimiento para este checkpoint concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilab2021136/task3_act_fast_v2` | 51,67 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 50 episodios de una única tarea, la política puede sobreajustarse a las posiciones, iluminación y objetos vistos en el dataset.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: la model card no reporta tasa de éxito ni evaluación en robot real; el despliegue requiere calibrar el robot `so_follower`, configurar los índices de cámara y respetar los nombres de observación (`top`, `wrist`). El nombre `fast_v2` no está documentado y no se garantiza su reproducibilidad exacta.
- Dependencia de la versión de LeRobot: el entrenamiento se realizó con LeRobot 0.6.0; versiones distintas pueden requerir ajustes en los comandos o en el formato de observaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_fast_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261210_095414_20261211_152017
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261210_095414_20261211_152017
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
