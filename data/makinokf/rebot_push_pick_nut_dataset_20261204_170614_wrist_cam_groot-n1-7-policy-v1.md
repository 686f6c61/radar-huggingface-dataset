# MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_groot-n1.7-policy-v1

## Resumen

Esta ficha describe una política robótica concreta entrenada con LeRobot sobre el backbone GR00T N1.7 de NVIDIA, publicada por el usuario MakinoKF bajo el identificador `MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_groot-n1.7-policy-v1`. No es un modelo de lenguaje general, sino un checkpoint de imitación especializado en una única tarea: empujar y recoger una tuerca ("push and pick the nut") con un robot `rebot_b601_follower` equipado con una cámara denominada `right`.

El modelo hereda la arquitectura de GR00T N1.7: un backbone de razonamiento visual-lingüístico Cosmos-Reason2/Qwen3-VL combinado con un transformer de acciones basado en flow matching, que predice acciones condicionadas por visión, lenguaje y propiocepción. La política consume un vector de estado de 7 dimensiones y una imagen RGB de 480x640, y produce un vector de acción de 7 dimensiones.

Su relevancia es práctica y acotada: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en LeRobot (grabación de datos, entrenamiento de política y despliegue con `lerobot-rollout`), y como punto de partida para quien quiera adaptar GR00T N1.7 a un robot de bajo coste con una sola cámara. El repositorio ocupa 12,6 GB y los metadatos del Hub declaran 3.144.016.000 parámetros totales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone Cosmos-Reason2/Qwen3-VL más transformer de acciones con flow matching |
| Parámetros totales | 3.144.016.000 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (política de control robótico, no modelo de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea son en inglés: "push and pick the nut.") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Tipo de robot | `rebot_b601_follower` |
| Cámaras | `right` (una cámara) |
| Entrada de estado | `observation.state`, forma `(7,)` |
| Entrada visual | `observation.images.right`, forma `(3, 480, 640)` |
| Salida de acción | `action`, forma `(7,)` |
| Tamaño del repositorio | 12,6 GB |
| Versión de LeRobot | 0.6.0 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política se construye sobre GR00T N1.7, el modelo fundacional abierto de NVIDIA para razonamiento y habilidades robóticas generalizadas y transferibles entre morfologías. El componente de percepción y razonamiento es un backbone Cosmos-Reason2/Qwen3-VL, y la generación de acciones corre a cargo de un transformer de acciones con flow matching que produce trayectorias condicionadas por la observación visual, la instrucción en lenguaje natural y el estado propioceptivo del robot. En esta instancia concreta, la entrada propioceptiva es un vector de 7 componentes y la entrada visual es una única imagen de 480x640 píxeles procedente de la cámara `right`.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_push_pick_nut_dataset_20261204_170614`, compuesto por 100 episodios y 72.467 fotogramas a 30 FPS, todos ellos de la tarea "push and pick the nut.". La configuración declarada es de 50.000 pasos de entrenamiento, batch size 1, optimizador AdamW, learning rate 0,0001 y semilla 42. No se documenta en la model card el uso de RLHF, DPO ni ningún esquema de refuerzo; se trata de aprendizaje por imitación supervisado sobre demostraciones. Tampoco se detalla la composición del dataset más allá del número de episodios, fotogramas y tarea.

## Capacidades

- Control robótico de imitación para una tarea concreta: empujar y recoger una tuerca con el robot `rebot_b601_follower`.
- Política visuomotora: consume una imagen RGB de 480x640 y un vector de estado de 7 dimensiones, y emite un vector de acción de 7 dimensiones a 30 FPS.
- Condicionamiento por instrucción en lenguaje natural mediante el campo `--task` (en este caso, "push and pick the nut.").
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- Herencia del backbone Cosmos-Reason2/Qwen3-VL de GR00T N1.7 para representaciones visuales y de lenguaje, aunque la model card no documenta capacidades de texto, código, matemáticas ni visión general fuera del bucle de control.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento ni capacidades multilingües.

## Casos de uso

- Automatización de una celda de picking de bajo coste: la política ejecuta la secuencia de empujar y recoger la tuerca sobre un `rebot_b601_follower` con una sola cámara, suficiente para objetos de geometría sencilla y posiciones acotadas.
- Reproducción de un pipeline completo de aprendizaje por imitación: sirve como referencia para validar la instalación de LeRobot 0.6.0, la grabación de episodios a 30 FPS y el entrenamiento con `lerobot-train` antes de escalar a tareas propias.
- Prototipado de manipuladores de bajo coste en laboratorio o docencia: el checkpoint permite poner en marcha un robot real con `lerobot-rollout --strategy.type=base` y evaluar la calidad de las demostraciones sin entrenar desde cero.
- Generación de datos sintéticos y aumento de dataset: al ejecutar la política sobre el robot se pueden registrar episodios adicionales que sirvan para iterar el entrenamiento o comparar configuraciones.
- Benchmark interno de políticas GR00T: permite medir tiempos de inferencia, throughput a 30 FPS y estabilidad del control en hardware concreto antes de invertir en modelos mayores.
- Base para fine-tuning en tareas análogas: al estar bajo Apache 2.0 y en formato LeRobot, se puede reentrenar con un dataset propio de otra tarea de pick-and-place manteniendo el mismo backbone GR00T N1.7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, el repositorio ocupa 12,6 GB y los metadatos declaran 3.144.016.000 parámetros; en precisión completa (fp32) los pesos rondarían los 12,6 GB, y en bf16/fp16 aproximadamente la mitad, aunque no se confirma el formato de almacenamiento.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; con 3.144 millones de parámetros es plausible en GPUs de 24 GB en precisión reducida, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot y `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible. La única referencia temporal es que el dataset se grabó a 30 FPS, lo que marca la cadencia esperada del bucle de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta política (GR00T N1.7, tarea "push and pick the nut") | 3.144.016.000 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face, vía LeRobot |
| GR00T N1.7 base (NVIDIA) | no disponible en la información | no disponible | no disponible | no disponible en la información | Isaac-GR00T en GitHub |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face, vía LeRobot |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("push and pick the nut.") sobre un robot y una cámara concretos; no se espera generalización a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin evaluación publicada: la model card declara que no hay resultados de éxito en robot real, por lo que no se conoce su tasa de acierto ni su robustez ante cambios de iluminación, posición de objetos o distractores.
- Dependencia de la configuración de hardware: los nombres de cámara y las claves de observación (`observation.images.right`, `observation.state`) deben coincidir exactamente con los del entrenamiento; cualquier cambio de resolución, FPS o montaje invalida la política.
- Dataset pequeño y de un solo operador: 100 episodios y 72.467 fotogramas de una única tarea implican un sesgo hacia las condiciones de recogida registradas.
- Riesgo de alucinación en el sentido robótico: al ser una política de imitación, puede generar acciones plausibles pero incorrectas ante observaciones fuera de distribución, sin mecanismo de detección de fallo documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar también las condiciones de la licencia del backbone GR00T N1.7 y de las dependencias de LeRobot.
- Sin datos de cuantización ni de requisitos de VRAM: no se puede garantizar el despliegue en hardware concreto sin medirlo.
- El campo de idiomas no está disponible; la instrucción de tarea se proporciona en inglés y no hay evidencia de soporte multilingüe.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_groot-n1.7-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Visualizador del dataset en LeRobot Spaces: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Repositorio Isaac-GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de GR00T en LeRobot: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
