# ilab2021136/task3_act_augphoto

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control roboticos que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. Este repositorio concreto, `ilab2021136/task3_act_augphoto`, es una politica entrenada con LeRobot sobre un robot SO-100/SO-101 (tipo `so_follower`) para la tarea "Move all cubes from the basket to the paper", con dos camaras (superior y de muneca) a 480x640 y 30 FPS.

La politica tiene 51.668.614 parametros y se distribuye en formato safetensors dentro de un repo de 0,2 GB, con licencia Apache 2.0. Es un modelo pequeno, disenado para inferencia en tiempo real sobre hardware de consumo, no un LLM: no procesa lenguaje natural general, sino observaciones visuales y de estado articular para emitir comandos de 6 dimensiones al robot.

Su relevancia es practica: demuestra el flujo completo de LeRobot (grabacion de datos teleoperados, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) para una tarea de manipulacion concreta, y sirve como referencia reproducible para quien quiera entrenar sus propias politicas de imitacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; horizonte de chunk segun configuracion ACT, no disponible) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imagenes) con un transformer que fusiona las observaciones visuales y el estado articular, y un decodificador que emite un chunk de acciones futuras en lugar de una sola accion. Esta prediccion por chunks reduce el error de compounding y suaviza el control, y es la razon por la que ACT alcanza tasas de exito altas en tareas de manipulacion con datos teleoperados.

El entrenamiento se realizo con LeRobot 0.6.0 sobre el dataset `ilab2021136/pick-cube_20261209_154111`: 50 episodios, 54.682 frames a 30 FPS, tarea "Move all cubes from the basket to the paper". Configuracion: 150.000 pasos, batch size 16, optimizador AdamW, learning rate 2e-5 y semilla 1000. Las entradas son `observation.state` (6,), `observation.images.top` (3, 480, 640) y `observation.images.wrist` (3, 480, 640); la salida es `action` (6,). No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de politica.

## Capacidades

- Control roboticos por imitacion: genera chunks de acciones de 6 dimensiones a partir de estado articular y dos vistas de camara.
- Percepcion visual multi-camara: procesa simultaneamente vista superior y de muneca a 480x640.
- Manipulacion de objetos: entrenado especificamente para mover cubos de una cesta a un papel.
- Inferencia en tiempo real: pensado para ejecutarse a 30 FPS sobre el robot `so_follower`.
- Integracion con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del control roboticos.

## Casos de uso

- Manipulacion pick-and-place en laboratorio: el modelo ejecuta la tarea de trasladar cubos de la cesta al papel sobre un robot SO-100/SO-101, adecuado para validar pipelines de imitacion antes de escalar a tareas mas complejas.
- Base para reentrenamiento con nuevos datos: partiendo de esta politica y del flujo `lerobot-train`, un equipo puede adaptar la tarea cambiando el dataset y manteniendo la configuracion ACT.
- Docencia y prototipado en robotica: al ser un modelo de 51,6 M de parametros y 0,2 GB, cabe en equipos modestos y permite demostrar el ciclo completo teleoperacion-entrenamiento-despliegue en clase.
- Investigacion en aprendizaje por imitacion: sirve como baseline reproducible de ACT con hiperparametros y dataset publicos para comparar variantes (por ejemplo, cambios en aumentos de imagen, como sugiere el nombre `augphoto`).
- Automatizacion de tareas de clasificacion fisica: en entornos controlados con iluminacion y posiciones de objeto estables, puede integrarse en una celda robotica para separar objetos por destino.
- Evaluacion de hardware de bajo coste: permite medir latencia y estabilidad de un robot de tipo SO con dos camaras, informando decisiones de compra o diseno mecanico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 M de parametros y dos imagenes de 480x640, la huella es reducida y cabe con holgura en GPUs de consumo (orientativo, no confirmado por el autor).
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para LeRobot; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, por el tamano del modelo; se recomienda una GPU con al menos 8 GB para margen con las dos camaras y el pipeline de inferencia.
- Opciones de despliegue: `lerobot-rollout` (comando oficial de la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a politicas roboticas.
- Latencia y throughput: no disponibles; el sistema opera a 30 FPS segun el dataset, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilab2021136/task3_act_augphoto (ACT) | 51.668.614 | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face |
| Otras politicas ACT en LeRobot Hub | variable | no aplica | variable, segun model card | habitualmente apache-2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | variable | no aplica | no disponible para comparacion directa | variable | Hugging Face / repos |

No se dispone de datos de rendimiento comparables entre estas politicas en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin resultados de evaluacion: no hay tasa de exito medida, por lo que no se puede afirmar su fiabilidad en produccion.
- Especificidad de tarea y hardware: entrenado para `so_follower` con camaras `top` y `wrist`; cambiar robot, camaras o montaje invalida el modelo.
- Sensibilidad al entorno: al ser aprendizaje por imitacion, cambios de iluminacion, posiciones de objetos o distractores pueden degradar el comportamiento; el nombre `augphoto` sugiere aumentos de imagen, pero no se detalla su efecto.
- Dataset limitado: 50 episodios y 54.682 frames; la cobertura de variaciones es acotada.
- Sin capacidades de lenguaje: no debe emplearse para tareas de texto, razonamiento o dialogo.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de acciones erroneas o inseguras ante estados no vistos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar la seguridad fisica del robot en su entorno.
- Sin garantias del autor sobre seguridad: no se documentan paradas de emergencia, limites articulares ni protocolos de recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_augphoto
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261209_154111
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261209_154111
