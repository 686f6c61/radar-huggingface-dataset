# arvinesmaeilydev/act_PickUpTheCube_Blue_Red_Dual_2x100_Focus

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion. Este repositorio concreto, publicado por el usuario arvinesmaeilydev, contiene una politica ACT entrenada con LeRobot sobre un robot `so_follower` (SO-100/SO-101 de bajo coste) equipado con dos camaras (vista superior y vista de muneca) para la tarea de recoger un cubo azul o rojo.

El modelo resuelve una tarea muy acotada: dado el estado articular de 6 dimensiones y dos imagenes RGB de 480x640, genera una accion de 6 dimensiones por paso. Es relevante como ejemplo reproducible de entrenamiento de politicas de imitacion en hardware asequible y como punto de partida para quien quiera replicar el flujo de LeRobot con datasets propios.

Con 51,6 millones de parametros y un repositorio de 2,5 GB (que incluye pesos y artefactos de entrenamiento), se trata de un modelo pequeno orientado a inferencia en tiempo real en el propio robot o en una GPU de consumo. La licencia Apache 2.0 facilita su reutilizacion y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (politica de control; ventana de observacion definida por el chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (encoder de imagenes) con un transformer que procesa la secuencia de observaciones y genera un chunk de acciones. La politica consume `observation.state` de forma `(6,)` y dos imagenes `(3, 480, 640)` correspondientes a las camaras `top` y `wrist`, y produce una accion `(6,)`. El entrenamiento se realizo con LeRobot version 0.6.2, 20.000 pasos, batch de 32, optimizador AdamW, learning rate 1e-5 y semilla 1000.

El dataset de entrenamiento es `arvinesmaeilydev/PickUpTheCube_Blue_Red_Dual_2x100_Focus`, con 200 episodios, 85.682 frames a 30 FPS y dos tareas: "pick up the blue cube" y "pick up the red cube". No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de aprendizaje por imitacion supervisado a partir de datos de teleoperacion.

## Capacidades

- Control robotico de manipulacion: genera acciones de 6 dimensiones para un robot `so_follower` a partir de estado y vision.
- Percepcion visual dual: procesa simultaneamente las camaras `top` y `wrist` a 480x640.
- Ejecucion de dos tareas discretas: "pick up the blue cube" y "pick up the red cube".
- Aprendizaje por imitacion: reproduce comportamientos aprendidos de teleoperacion humana.
- Inferencia en tiempo real: disenado para ejecutarse a 30 FPS en el bucle de control del robot.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Recogida de objetos en laboratorio: el modelo ejecuta la tarea de coger un cubo azul o rojo sobre un `so_follower`, util para validar pipelines de imitacion antes de escalar a tareas mas complejas.
- Base para fine-tuning con datos propios: sirve como punto de partida para entrenar politicas ACT sobre nuevos objetos o posiciones usando el flujo `lerobot-train` documentado.
- Benchmark de hardware de bajo coste: permite medir el rendimiento de brazos SO-100/SO-101 con vision estereo en tareas de pick-and-place.
- Docencia y divulgacion: ejemplo completo y reproducible de entrenamiento de politicas con LeRobot, con dataset, configuracion y comandos de rollout.
- Investigacion en aprendizaje por imitacion: referencia para comparar variantes de ACT, chunking de acciones y configuraciones de camaras.
- Prototipado de automatizacion en linea de montaje: la politica puede integrarse en una celda robotica para tareas repetitivas de clasificacion por color.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano de 51,6 M de parametros; en la practica el cuello de botella es el procesamiento de las dos imagenes de 480x640.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060 o superiores son suficientes. A100/H100 no son necesarias para este modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con backend PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo esta pensado para operar a 30 FPS en el bucle de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este modelo) | 51,6 M | no aplica | Pick-and-place con SO-100/SO-101 | apache-2.0 | Hugging Face |
| Diffusion Policy | no disponible | no aplica | Politicas de imitacion visual | no disponible | Hugging Face / repos de investigacion |
| VQ-BeT | no disponible | no aplica | Politicas de imitacion con cuantizacion vectorial | no disponible | Hugging Face / repos de investigacion |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente para dos tareas concretas ("pick up the blue cube" y "pick up the red cube"); no generaliza a otros objetos, posiciones o robots sin reentrenamiento.
- No hay resultados de evaluacion publicados en robot real, por lo que se desconoce la tasa de exito real.
- Sensible a cambios en iluminacion, posicion de camaras y configuracion del robot respecto al dataset original.
- Requiere que los nombres de las camaras (`top`, `wrist`) coincidan con las claves de observacion usadas en el entrenamiento.
- No es un modelo de lenguaje: no soporta conversacion, codigo, matematicas ni capacidades multilingues.
- Riesgo de sobreajuste al dataset de 200 episodios; el rendimiento fuera de la distribucion de entrenamiento puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de seguridad ni de comportamiento en entornos no controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvinesmaeilydev/act_PickUpTheCube_Blue_Red_Dual_2x100_Focus
- Dataset de entrenamiento: https://huggingface.co/datasets/arvinesmaeilydev/PickUpTheCube_Blue_Red_Dual_2x100_Focus
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=arvinesmaeilydev/PickUpTheCube_Blue_Red_Dual_2x100_Focus
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
