# autorobo/dit_vials_all_v1_t1_h64_sep

## Resumen

`autorobo/dit_vials_all_v1_t1_h64_sep` es una política de robotica basada en Multi-Task Diffusion Transformer (DiT), publicada por el usuario autorobo dentro del ecosistema LeRobot de Hugging Face. El modelo implementa el método descrito en el paper arXiv:2507.05331, que extiende Diffusion Policy con un Diffusion Transformer de gran tamano y condicionamiento conjunto de texto y vision para aprendizaje multi-tarea en robots. Con 334.654.726 parámetros reales (el autor cita ~450M en la model card), resuelve la generacion de trayectorias de accion continuas a partir de observaciones visuales y de estado del robot.

La política está entrenada especificamente para una tarea de manipulacion: "Pick up the vial and place it in the rack" (coger un vial y colocarlo en una gradilla). El dataset de entrenamiento, `autorobo/vials_all_v1`, contiene 621 episodios y 387.069 frames grabados a 30 FPS, con dos camaras (ego y external_D455) y un estado de 6 dimensiones. El modelo produce acciones de 6 dimensiones, lo que corresponde a un robot de tipo `so101_follower`.

Es relevante porque demuestra el uso de Diffusion Transformers en robotica de imitacion con condicionamiento de lenguaje, una arquitectura que permite reutilizar un mismo modelo para multiples tareas descritas en texto, sin necesidad de cabezales especificos por tarea. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) con condicionamiento texto + vision |
| Parametros totales | 334.654.726 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de robotica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (condicionamiento por texto en la tarea de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so101_follower` |
| Camaras | `ego`, `external_D455` (3x480x640 cada una) |
| Dimension de estado | 6 |
| Dimension de accion | 6 |
| Objetivo de entrenamiento | difusion y flow-matching (soportados por la arquitectura) |
| Libreria | lerobot 0.6.1 |
| Tamano del repo | 17.6 GB |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) aplicado a Diffusion Policy: en lugar de una U-Net convolucional, utiliza un transformer como red de denoising para generar secuencias de acciones. La entrada combina el estado del robot (`observation.state`, 6 dimensiones) con dos flujos visuales (`observation.images.ego` y `observation.images.external_D455`, ambos 3x480x640) y condicionamiento textual de la tarea. La salida es una accion de 6 dimensiones. La arquitectura soporta tanto objetivos de difusion como de flow-matching, segun indica la model card.

El entrenamiento se realizo con LeRobot 0.6.1 durante 30.000 pasos, con batch size 64, optimizador Adam, learning rate 2e-05 y semilla 1000. El dataset `autorobo/vials_all_v1` contiene 621 episodios y 387.069 frames a 30 FPS de una unica tarea de manipulacion (coger un vial y colocarlo en una gradilla). No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF/DPO, algo esperable en una politica de imitacion supervisada.

## Capacidades

- Generacion de trayectorias de accion continuas de 6 dimensiones para un robot `so101_follower`.
- Percepcion visual multimodal: procesa simultaneamente dos camaras RGB de 480x640.
- Condicionamiento por lenguaje: la tarea se especifica con texto ("Pick up the vial and place it in the rack"), lo que permite en principio reutilizar la arquitectura para multiples tareas.
- Aprendizaje por imitacion multi-tarea (segun el metodo DiT referenciado).
- Soporte de objetivos de difusion y flow-matching.
- No dispone de tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM; es una politica de control motor.
- Capacidades multilingues: no disponibles; el condicionamiento textual se limita a la tarea de entrenamiento.

## Casos de uso

- Manipulacion de viales en laboratorio: el modelo ejecuta la tarea "Pick up the vial and place it in the rack" sobre un `so101_follower`, adecuado para automatizar el traslado de muestras en entornos de laboratorio con posiciones repetibles.
- Investigacion en imitation learning: sirve como referencia reproducible (dataset publico, hiperparametros documentados, semilla fija) para comparar variantes de Diffusion Policy frente a DiT.
- Base para fine-tuning en tareas de pick-and-place: al estar entrenado con condicionamiento textual, puede adaptarse a nuevas tareas de recogida y colocacion con un dataset adicional y el comando `lerobot-train`.
- Prototipado rapido en robotica de bajo coste: el robot `so101_follower` y las camaras D455 son hardware asequible, lo que permite desplegar la politica en laboratorios con presupuesto limitado.
- Evaluacion de robustez visual: al usar dos camaras (ego y externa), permite estudiar la contribucion de cada vista a la politica en condiciones de oclusion o iluminacion variable.
- Docencia y formacion: el flujo `lerobot-rollout` con `--strategy.type=base` permite demostrar el ciclo completo de entrenamiento e inferencia en un curso de robotica.
- Benchmark interno de infraestructura: con 334M parametros y entradas de 480x640, es util para medir latencia de inferencia en GPUs consumer frente a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota "No evaluation results have been provided for this policy yet". No se dispone de tasas de exito en robot real, ni comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 334,6M parametros en fp32 los pesos ocupan ~1,34 GB; en fp16 ~0,67 GB. A ello hay que sumar activaciones de dos imagenes 3x480x640 y el proceso de denoising iterativo del DiT, que incrementa el uso de memoria.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer con 8-12 GB (RTX 3060/4070) deberia ser suficiente para inferencia en fp16, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo, pero no verificado en la informacion disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a una politica de robotica.
- Latencia y throughput: no disponibles. Dependen del numero de pasos de denoising, del hardware y de la frecuencia de control del robot (el dataset se grabo a 30 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `autorobo/dit_vials_all_v1_t1_h64_sep` | 334,6M | 2 imagenes 480x640 + estado 6D | Pick-and-place de viales | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (original, Chi et al.) | no disponible | imagenes + estado | Politicas de imitacion | no disponible | codigo publico |
| ACT (Action Chunking Transformer, LeRobot) | no disponible | imagenes + estado | Imitacion | Apache 2.0 (LeRobot) | Hugging Face (LeRobot) |
| Pi-0 / pi-zero (Physical Intelligence) | no disponible | vision + lenguaje | Control generalista | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible porque no se han publicado tasas de exito ni benchmarks de este modelo. La principal diferencia frente a ACT es el uso de un transformer de difusion con condicionamiento textual, en lugar de un transformer autorregresivo de chunking de acciones.

## Limitaciones y advertencias

- Entrenado para una unica tarea ("Pick up the vial and place it in the rack"); no se garantiza generalizacion a otras tareas sin fine-tuning.
- Sin resultados de evaluacion publicados: se desconoce la tasa de exito real en robot fisico.
- Dependencia del hardware exacto: el modelo asume un robot `so101_follower` con camaras `ego` y `external_D455` en posiciones concretas; cambios de calibracion o montaje pueden degradar el rendimiento.
- Riesgo de sobreajuste al dataset de 621 episodios y 387.069 frames, con posible sensibilidad a cambios de iluminacion, posicion de objetos o distracciones.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; el condicionamiento textual se limita a la descripcion de la tarea.
- Idiomas soportados no documentados; el texto de condicionamiento esta en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- El repositorio ocupa 17,6 GB, lo que puede dificultar su descarga y almacenamiento en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_all_v1_t1_h64_sep
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper del metodo (Multi-Task DiT): https://huggingface.co/papers/2507.05331
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de multi_task_dit en LeRobot: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
