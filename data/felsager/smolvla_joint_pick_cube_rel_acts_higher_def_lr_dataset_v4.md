# felsager/smolvla_joint_pick_cube_rel_acts_higher_def_lr_dataset_v4

## Resumen

SmolVLA es un modelo de visión-lenguaje-acción (VLA) compacto y eficiente desarrollado originalmente por Hugging Face y publicado en el paper arXiv:2506.01844. El checkpoint analizado aquí, `felsager/smolvla_joint_pick_cube_rel_acts_higher_def_lr_dataset_v4`, es un fine-tuning de `lerobot/smolvla_base` orientado a tareas robóticas concretas de recogida de cubos de colores. Con 450.046.176 parámetros en los pesos completos, el modelo traduce observaciones multimodales (imágenes de cámaras e información de estado propioceptivo) en comandos de acción de baja dimensión para un robot manipulador.

La relevancia de SmolVLA reside en que demuestra que un modelo VLA de tamaño pequeño puede entrenarse y desplegarse en hardware de consumo, algo que tradicionalmente había estado reservado a modelos mucho más grandes. Este checkpoint concreto ha sido entrenado sobre el dataset `felsager/vla_cubes_v4` (1000 episodios, 239.640 frames a 30 FPS) con 80.000 pasos de entrenamiento y un batch size de 256, usando LeRobot 0.6.2. La licencia Apache 2.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA) basada en LeRobot; no se detalla la topología interna en la información disponible |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot (versión 0.6.2 durante el entrenamiento) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | ur5e_hand_e |
| Cámaras | top, wrist, empty_camera_0 |
| Entrada `observation.state` | STATE, forma (10,) |
| Entrada `observation.images.top` | VISUAL, forma (3, 480, 640) |
| Entrada `observation.images.wrist` | VISUAL, forma (3, 480, 640) |
| Entrada `observation.images.empty_camera_0` | VISUAL, forma (3, 480, 640) |
| Salida `action` | ACTION, forma (10,) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA, un modelo VLA compacto y eficiente que consume observaciones visuales y de estado para emitir acciones motoras. La información proporcionada no detalla la arquitectura interna (tipo de transformer, mecanismo de atención, encoders de visión o integración de la parte lingüística); únicamente se confirma que se entrena y ejecuta mediante la librería LeRobot y que se parte de `lerobot/smolvla_base`. El checkpoint produce una acción de 10 dimensiones a partir de un estado de 10 dimensiones y tres imágenes RGB de 480x640 píxeles (cámaras top, wrist y empty_camera_0).

El fine-tuning se realizó con los siguientes hiperparámetros: 80.000 pasos, batch size 256, optimizador AdamW, learning rate 0.001, semilla 0. El dataset de origen, `felsager/vla_cubes_v4`, contiene 1000 episodios y 239.640 frames a 30 FPS con cuatro tareas descritas textualmente: "pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube." y "pick up the red cube.". No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales, lo cual es coherente con un entrenamiento por imitación (imitation learning) propio de LeRobot.

## Capacidades

- Generación de acciones motoras continuas de 10 dimensiones para control robótico del tipo `ur5e_hand_e`.
- Percepción visual multimodal a partir de tres cámaras (top, wrist y empty_camera_0).
- Comprensión condicional de instrucciones textuales simples de la forma "pick up the [color] cube.".
- Ejecución de políticas de imitación entrenadas sobre demostraciones reales.
- Integración nativa con LeRobot para entrenamiento, evaluación y rollout.
- Soporte de ejecución en bucle continuo mediante `lerobot-rollout` con `--duration` configurable.
- Compatibilidad con datasets de LeRobot y visualización de datasets en el Hub.

## Casos de uso

- Recogida de cubos de colores en un UR5e con mano `ur5e_hand_e`: el modelo ejecuta la tarea indicada por texto ("pick up the blue cube.", etc.) recibiendo las tres cámaras calibradas y el estado del robot. Es adecuado porque el checkpoint está específicamente entrenado sobre ese robot y esas cámaras.
- Pipeline de investigación en aprendizaje por imitación: el modelo sirve como base para experimentar con hiperparámetros (learning rate más alto, mayor número de pasos, datos adicionales) y comparar con el base `lerobot/smolvla_base`.
- Benchmarking de políticas VLA en hardware de consumo: al ser un modelo compacto de 450 millones de parámetros, permite medir throughput y tasa de éxito sin necesidad de clústeres GPU.
- Integración en laboratorios docentes de robótica: el flujo `lerobot-train` y `lerobot-rollout` documentado permite reproducir el entrenamiento y el despliegue con fines formativos.
- Automatización de tareas de recogida en entornos controlados de laboratorio: útil para validar protocolos de percepción con cámaras top/wrist antes de escalar a tareas más complejas.
- Prototipado de agentes robóticos condicionados por lenguaje: demuestra la conexión entre una instrucción en texto y la acción motora en un escenario sencillo, sirviendo de plantilla para tareas más ricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,8 GB para los pesos de 450 millones de parámetros, más el estado de ejecución y los buffers de visión.
- En bf16/fp16: aproximadamente 0,9 GB de pesos; la memoria total dependerá del resto de componentes activos.
- GPU recomendadas: no especificadas por el autor; por tamaño, debería caber en GPUs consumer como RTX 3060/4060 en bf16 siempre que el resto del pipeline (encoders de visión y componentes auxiliares) no incremente sustancialmente el consumo.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño de los pesos; no se proporcionan requisitos oficiales.
- Opciones de despliegue: LeRobot, mediante `lerobot-rollout` con `--strategy.type=base`. El README no menciona vLLM, llama.cpp, Ollama ni TGI, que en principio no son el camino previsto para un modelo de política robótica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Categoría | Disponibilidad |
|---|---|---|---|---|---|
| felsager/smolvla_joint_pick_cube_rel_acts_higher_def_lr_dataset_v4 | 450.046.176 | no disponible | Apache 2.0 | VLA robótico (fine-tuning) | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | no disponible en la información | VLA robótico base | Hugging Face |
| Otros modelos VLA (p. ej. RT-2, OpenVLA) | no disponible en la información | no disponible | no disponible | VLA robótico | no disponible en la información |

No se proporcionan datos suficientes para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación en acciones: al ser una política de imitación entrenada sobre 1000 episodios de una tarea muy acotada, es probable que generalice mal fuera de la distribución de colores, posiciones y condiciones de iluminación vistas en `vla_cubes_v4`.
- El modelo está atado a las observaciones de su entrenamiento: `observation.state` (10,), tres cámaras concretas (`top`, `wrist`, `empty_camera_0`) y robot `ur5e_hand_e`; usar otras cámaras, resolución 480x640 o nombres de feature distintos puede impedir el uso correcto.
- No se han reportado tasas de éxito en robot real; no hay evidencia cuantitativa de rendimiento en la model card.
- El vocabulario de tareas es limitado: solo cuatro instrucciones ("pick up the [color] cube.").
- Licencia Apache 2.0: permite uso comercial y modificación, con requisitos habituales de atribución y distribución del aviso de licencia.
- Tamaño del repositorio: 10,6 GB, probablemente por checkpoints intermedios u otros artefactos, lo que afecta al almacenamiento y al tiempo de descarga.
- No hay resultados de evaluación ni informes de fallos conocidos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_higher_def_lr_dataset_v4
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
