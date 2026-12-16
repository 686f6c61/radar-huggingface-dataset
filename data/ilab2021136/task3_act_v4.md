# ilab2021136/task3_act_v4

## Resumen

`ilab2021136/task3_act_v4` es una politica de imitacion para robotica basada en ACT (Action Chunking with Transformers), entrenada y publicada con la libreria LeRobot de Hugging Face. El modelo aprende a partir de datos de teleoperacion y predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y facilita tareas de manipulacion de precision. Lo desarrolla el usuario `ilab2021136` y esta orientado al robot `so_follower` con dos camaras (`top` y `wrist`).

El modelo resuelve una tarea concreta de manipulacion: "Move all cubes from the basket to the paper". Consume el estado del robot (vector de 6 dimensiones) y dos imagenes RGB de 480x640, y produce un vector de accion de 6 dimensiones. Con 77,9 millones de parametros y un repositorio de 0,3 GB, es un modelo ligero disenado para inferencia en tiempo real a 30 FPS sobre hardware de consumo, no para despliegue en servidores de gran escala.

Su relevancia radica en que ejemplifica el flujo actual de robotica open source con LeRobot: un pipeline reproducible de grabacion de datos, entrenamiento de politicas de imitacion y despliegue en robots reales, todo con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 77.897.734 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de robotica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que combina un codificador visual (resnet/transformer sobre las imagenes de las camaras) con un transformer encoder-decoder que predice un chunk de acciones futuras en lugar de una sola accion por paso. Esta prediccion por fragmentos mitiga el problema de compounding error tipico de las politicas de imitacion y permite movimientos mas suaves y precisos. El modelo recibe `observation.state` de forma `(6,)` y dos imagenes `(3, 480, 640)` correspondientes a las camaras `top` y `wrist`, y devuelve `action` de forma `(6,)`.

El entrenamiento se realizo con LeRobot 0.6.0 sobre el dataset `ilab2021136/pick-cube_20261210_095414_20261211_152017`, compuesto por 50 episodios y 41.543 frames a 30 FPS. La configuracion fue de 150.000 pasos, batch size 16, optimizador AdamW, learning rate 3e-5 y semilla 1000. No se reporta el numero de tokens ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje; el paradigma es aprendizaje supervisado por imitacion a partir de demostraciones teleoperadas.

## Capacidades

- Control de robot manipulador `so_follower` mediante prediccion de acciones de 6 grados de libertad.
- Percepcion visual con dos camaras RGB de 480x640 (`top` y `wrist`).
- Generacion de chunks de accion para movimientos suaves y reduccion de error acumulado.
- Ejecucion de la tarea especifica "Move all cubes from the basket to the paper".
- Inferencia en tiempo real a 30 FPS.
- Integracion con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de mover cubos de una cesta a un papel usando las dos camaras para localizar objetos y el estado del robot para planificar la trayectoria, con inferencia a 30 FPS que permite control reactivo.
- Prototipado rapido de politicas de imitacion: sirve como referencia reproducible para validar el pipeline de LeRobot (grabacion, entrenamiento, rollout) antes de escalar a tareas mas complejas.
- Investigacion en aprendizaje por imitacion: al ser un modelo ACT entrenado con 50 episodios, es util para estudiar el efecto del numero de demostraciones y del chunking en la tasa de exito.
- Benchmark interno de hardware de robotica: con 77,9 M de parametros y 0,3 GB de pesos, permite medir latencia y throughput de inferencia en GPUs de consumo o en computo embebido junto al robot.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con nuevos datasets de manipulacion de objetos pequenos para adaptar la politica a otras configuraciones de camara o de robot del mismo tipo.
- Educacion y demos de robotica open source: la licencia Apache 2.0 y la integracion con LeRobot facilitan su uso en cursos y talleres de robotica con robots tipo SO-100/SO-101.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 77,9 M de parametros en safetensors (0,3 GB de repo), la huella en memoria es del orden de cientos de MB en FP32 y menor en FP16/BF16.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia a 30 FPS.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM; no se especifica un minimo oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con `--policy.path=ilab2021136/task3_act_v4`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles; el entrenamiento se realizo con `--policy.device=cuda` y el dataset se grabo a 30 FPS, lo que sugiere que el modelo esta pensado para operar a esa frecuencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos ACT o politicas de robotica comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea ("Move all cubes from the basket to the paper") y un unico tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- No se han publicado resultados de evaluacion, por lo que se desconoce la tasa de exito real en el robot.
- Depende de la configuracion exacta de camaras (`top` y `wrist`, 480x640, 30 FPS); cambios de iluminacion, posicion de objetos o camaras pueden degradar el rendimiento.
- Riesgo de fallo ante objetos o escenas fuera de la distribucion del dataset de entrenamiento (50 episodios, 41.543 frames).
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbolico ni multilingues.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_v4
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261210_095414_20261211_152017
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261210_095414_20261211_152017
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
