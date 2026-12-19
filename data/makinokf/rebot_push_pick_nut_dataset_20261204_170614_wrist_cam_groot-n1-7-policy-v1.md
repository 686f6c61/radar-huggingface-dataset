# MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_groot-n1.7-policy-v1

## Resumen

Policy de robotica basada en GR00T N1.7, el modelo fundacional abierto de NVIDIA para razonamiento y habilidades generalizadas en robots humanoides, entrenada y publicada por el usuario MakinoKF mediante LeRobot. El modelo resuelve la tarea concreta de "push and pick the nut" (empujar y recoger una tuerca) sobre un robot `rebot_b601_follower` equipado con una unica camara `right` de 640x480 a 30 FPS.

La arquitectura combina un backbone de vision-lenguaje Cosmos-Reason2/Qwen3-VL con un transformer de acciones basado en flow matching que predice acciones condicionadas por vision, lenguaje y propiocepcion. El checkpoint ocupa 50,3 GB en el repositorio y declara 3.144.016.000 parametros totales en los metadatos del Hub, lo que refleja el tamano del backbone multimodal junto con la cabeza de accion.

Es relevante porque demuestra el flujo completo de imitation learning en LeRobot con un modelo fundacional de robotica: un dataset de 100 episodios y 72.467 frames a 30 FPS da lugar a una policy ejecutable directamente con `lerobot-rollout`. La licencia Apache 2.0 facilita su reutilizacion y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Cosmos-Reason2/Qwen3-VL (vision-lenguaje) + transformer de acciones con flow matching |
| Parametros totales | 3.144.016.000 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `rebot_b601_follower` |
| Camaras | `right` (3, 480, 640) |
| Entrada de estado | `observation.state` (7,) |
| Salida de accion | `action` (7,) |
| Libreria | lerobot 0.6.0 |
| Tamano del repositorio | 50,3 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo sigue el diseno de GR00T N1.7 de NVIDIA: un backbone de vision-lenguaje Cosmos-Reason2/Qwen3-VL procesa las observaciones visuales y las instrucciones en lenguaje natural, y un transformer de acciones con flow matching genera las acciones del robot condicionadas por vision, lenguaje y propiocepcion. La entrada de estado es un vector de 7 dimensiones y la salida de accion tambien es de 7 dimensiones, coherente con un brazo manipulador de 6 grados de libertad mas pinza. La observacion visual es una unica imagen RGB de 3x480x640 procedente de la camara denominada `right` (en el nombre del repositorio aparece como `wrist_cam`).

El entrenamiento se realizo con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_push_pick_nut_dataset_20261204_170614`, compuesto por 100 episodios, 72.467 frames a 30 FPS y la tarea "push and pick the nut.". La configuracion registrada es de 150.000 pasos de entrenamiento, batch size 1, optimizador AdamW, learning rate 0,0001 y semilla 42. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias; se trata de imitation learning supervisado sobre demostraciones.

## Capacidades

- Generacion de acciones de manipulacion robotica condicionadas por imagen y estado propioceptivo.
- Control de un brazo `rebot_b601_follower` con acciones de 7 dimensiones (posicion y pinza).
- Ejecucion de la tarea especifica "push and pick the nut." a partir de una instruccion en lenguaje natural pasada por `--task`.
- Inferencia en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- Integracion con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, vision generalista ni otros idiomas; el modelo esta especializado en la tarea entrenada.

## Casos de uso

- Automatizacion de pick-and-place en linea de montaje: la policy ejecuta la secuencia de empujar y recoger una pieza (tuerca) sobre el robot `rebot_b601_follower`, reutilizable en celdas donde la geometria de la pieza y la camara coincidan con las del entrenamiento.
- Base para fine-tuning en tareas de manipulacion similares: al estar entrenada con LeRobot y licencia Apache 2.0, sirve como punto de partida para reentrenar con `lerobot-train --policy.type=groot` sobre datasets propios de 100 episodios o mas.
- Prototipado rapido de politicas de imitation learning: el flujo `lerobot-train` + `lerobot-rollout` permite grabar demostraciones, entrenar y desplegar en el mismo dia sin infraestructura adicional.
- Investigacion en modelos fundacionales de robotica: permite evaluar el comportamiento de GR00T N1.7 en un entorno controlado de una sola camara y un brazo de 7 DoF.
- Benchmark interno de reproducibilidad: con semilla 42, 150.000 pasos y batch 1 documentados, el entrenamiento es reproducible para comparar variantes del backbone o del dataset.
- Educacion y demos de robotica: el comando de rollout con `--duration=60` permite grabar demostraciones de la tarea para documentacion o presentaciones.
- Validacion de pipelines de datos: el dataset asociado (100 episodios, 72.467 frames) sirve para probar herramientas de visualizacion y curado de datos en LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 50,3 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp32) y un requisito de VRAM del orden de decenas de GB para cargar el checkpoint completo.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (3.144 millones de parametros y 50,3 GB en disco), se requiere una GPU de datacenter (A100 80 GB, H100 80 GB) para cargar los pesos en precision completa; no se confirma compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no disponible; el tamano del repositorio hace improbable la carga en GPUs de consumo sin cuantizacion, y no se documentan formatos cuantizados.
- Opciones de despliegue: `lerobot-rollout` (inferencia) y `lerobot-train` (entrenamiento) con `--policy.device=cuda`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje sino una policy de robotica.
- Latencia y throughput estimados: no disponible. La tasa de control del dataset es de 30 FPS, pero no se reporta latencia de inferencia en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MakinoKF/rebot_push_pick_nut..._groot-n1.7-policy-v1 | 3.144.016.000 | no disponible | Manipulacion (push and pick the nut) | Apache 2.0 | Hugging Face, LeRobot |
| GR00T N1.7 (NVIDIA, modelo base) | no disponible | no disponible | Modelo fundacional humanoide generalista | no disponible en la informacion | GitHub NVIDIA/Isaac-GR00T |
| Otras policies LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulacion especifica por tarea | no disponible | Hugging Face, LeRobot |

La comparativa con modelos concretos de la misma categoria no esta disponible en la informacion proporcionada; la unica referencia clara es el modelo base GR00T N1.7 de NVIDIA, del que esta policy es un fine-tuning.

## Limitaciones y advertencias

- La policy esta especializada en una unica tarea ("push and pick the nut.") y un unico robot (`rebot_b601_follower`); no se espera generalizacion a otras tareas, objetos o morfologias sin reentrenamiento.
- Depende de una unica camara `right` a 640x480 y 30 FPS; cambios de camara, iluminacion, posicion del objeto o fondo pueden degradar el rendimiento.
- No se han publicado resultados de evaluacion en robot real, por lo que la tasa de exito es desconocida.
- El entrenamiento con batch size 1 y 150.000 pasos sobre 100 episodios puede limitar la robustez frente a variaciones del entorno.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue, ya que no es un modelo de lenguaje generalista.
- La licencia Apache 2.0 permite uso comercial, pero la policy hereda las obligaciones de atribucion del modelo base GR00T N1.7 y de LeRobot; conviene revisar las condiciones del modelo fundacional de NVIDIA antes de desplegar en produccion.
- El checkpoint ocupa 50,3 GB, lo que implica requisitos de almacenamiento y VRAM elevados y complica el despliegue en hardware de consumo.
- No se documentan formatos cuantizados ni soporte para aceleradores distintos de CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614_wrist_cam_groot-n1.7-policy-v1
- Dataset asociado: https://huggingface.co/datasets/MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_push_pick_nut_dataset_20261204_170614
- GR00T N1.7 (NVIDIA Isaac-GR00T): https://github.com/NVIDIA/Isaac-GR00T
- LeRobot: https://github.com/huggingface/lerobot
- Guia de LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
