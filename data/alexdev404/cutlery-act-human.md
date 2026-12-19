# alexdev404/cutlery-act-human

## Resumen

`alexdev404/cutlery-act-human` es una política robótica de imitación entrenada con el método Action Chunking with Transformers (ACT), publicada en el Hub de Hugging Face por el usuario alexdev404 y empaquetada en el formato de la librería LeRobot. El modelo no es un modelo de lenguaje: es un controlador de acciones que, a partir de observaciones visuales y propioceptivas del robot, predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error compuesto y estabiliza la ejecución en tareas de manipulación.

El entrenamiento se realizó sobre el dataset `alexdev404/cutlery-human-clean`, que por su nombre corresponde a demostraciones teleoperadas de manipulación de cubiertos en un entorno humano. El repositorio ocupa 0,2 GB y los metadatos del Hub reportan 51.673.736 parámetros en los pesos, coherente con un transformer de tamaño medio con codificador visual y decodificador de acciones. La licencia es Apache 2.0 y la pipeline declarada es `robotics`.

Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de imitación con LeRobot (entrenamiento con `lerobot-train` y evaluación con `lerobot-record` sobre un robot SO-100 follower), y permite a desarrolladores de robótica partir de un checkpoint ya entrenado en lugar de reproducir el entrenamiento desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y decodificador transformer de acciones |
| Parametros totales | 51.673.736 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observaciones por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un codificador visual (procesa las imágenes de la cámara del robot), una entrada de estado propioceptivo (posición de articulaciones) y un transformer que actúa como decodificador de acciones. En lugar de predecir una única acción por paso, el modelo predice un chunk de k acciones futuras, lo que mitiga el problema de la acumulación de errores en políticas de imitación y suaviza la trayectoria. El paper describe además una regularización por reconstrucción de estilo CVAE para manejar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot sobre el dataset `alexdev404/cutlery-human-clean`, compuesto por demostraciones teleoperadas. No se dispone de información sobre el número de episodios, la composición exacta del dataset, la resolución de las cámaras ni si se aplicó algún tipo de aumento de datos. Tampoco hay datos sobre hiperparámetros de entrenamiento (tamaño de chunk, número de épocas, tasa de aprendizaje) en la información proporcionada.

## Capacidades

- Generación de acciones robóticas en forma de chunks a partir de observaciones visuales y de estado.
- Control de manipulación para tareas de agarre y movimiento de objetos (en este caso, cubiertos).
- Ejecución de políticas de imitación entrenadas con datos teleoperados.
- Integración nativa con el ecosistema LeRobot: carga de checkpoints desde el Hub, entrenamiento y evaluación mediante CLI.
- Evaluación sobre robots de la familia SO-100 (`so100_follower`) según el ejemplo de la model card.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Automatización de tareas de recogida y colocación de cubiertos en entornos de cocina o laboratorio: la política predice chunks de acciones que permiten al brazo ejecutar agarres y traslados de forma estable, aprovechando la reducción de error compuesto que ofrece ACT frente a políticas paso a paso.
- Punto de partida para fine-tuning en robótica de manipulación: un equipo que quiera entrenar su propia política ACT puede partir de este checkpoint y adaptarlo con `lerobot-train` a un dataset propio, ahorrando tiempo de convergencia.
- Evaluación reproducible de pipelines LeRobot: el modelo sirve como referencia para validar la instalación de LeRobot, el flujo `lerobot-record` y la conexión con un robot SO-100 follower antes de abordar proyectos mayores.
- Investigación en aprendizaje por imitación: permite reproducir experimentos de ACT sobre datos teleoperados y comparar variantes (tamaño de chunk, regularización CVAE) sin tener que entrenar desde cero.
- Benchmark interno de hardware robótico: al ser un checkpoint ligero (0,2 GB, ~51,7 M de parámetros), se puede ejecutar en GPUs de gama media o incluso en dispositivos embebidos con aceleración, lo que facilita medir latencias de inferencia en el robot real.
- Docencia y formación en robótica: el repositorio y su dataset asociado constituyen un ejemplo completo y abierto (Apache 2.0) para enseñar el ciclo teleoperación-dataset-entrenamiento-despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en fp32 el peso ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM, sumando el coste del codificador visual y los buffers de observación.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; el ejemplo de la model card usa `--policy.device=cuda`. Una RTX 3060 o superior es más que suficiente para inferencia y para entrenamiento ligero.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20/30/40, incluso integradas con CUDA).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), carga directa de safetensors mediante la librería `lerobot`. No se documentan exportaciones a ONNX, TensorRT ni GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexdev404/cutlery-act-human | 51,7 M | no aplica | no disponible | Apache 2.0 | Hub de Hugging Face |
| Políticas ACT de LeRobot (checkpoints de ejemplo) | del orden de decenas de millones | no aplica | no disponible | Apache 2.0 | Hub de Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | Apache 2.0 | Hub de Hugging Face |
| SmolVLA (LeRobot) | no disponible | no aplica | no disponible | Apache 2.0 | Hub de Hugging Face |

La comparación cuantitativa no es posible con la información disponible; los modelos citados son alternativas del mismo ecosistema (LeRobot) para políticas de imitación robótica, pero no se han encontrado métricas comparables publicadas para este checkpoint concreto.

## Limitaciones y advertencias

- El modelo está especializado en la tarea y el entorno del dataset `cutlery-human-clean`; su generalización a otros objetos, cámaras o configuraciones de robot no está documentada y previsiblemente será limitada.
- No se han publicado métricas de tasa de éxito ni de robustez, por lo que no hay evidencia cuantitativa de su rendimiento en producción.
- Depende de la calibración y de la configuración exacta del robot (el ejemplo usa `so100_follower`); cambios en la cinemática o en la posición de las cámaras pueden invalidar la política.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede producir trayectorias plausibles pero erróneas fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre la diversidad de condiciones de iluminación, materiales o posiciones de los cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/alexdev404/cutlery-act-human
- Dataset asociado: https://huggingface.co/datasets/alexdev404/cutlery-human-clean
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
