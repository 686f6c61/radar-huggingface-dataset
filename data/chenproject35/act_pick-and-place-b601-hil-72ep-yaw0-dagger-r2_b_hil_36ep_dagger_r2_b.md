# chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r2_b_hil_36ep_dagger_r2_b

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control roboticos que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, reduciendo el error de composicion acumulado en tareas de manipulacion. Este repositorio concreto es una politica entrenada por el usuario chenproject35 con LeRobot 0.6.2 sobre un robot `rebot_b601_follower` equipado con dos camaras (frontal y de muneca), para la tarea especifica "Pick up inreach2 and place it in the jig".

El modelo no es un LLM: es una politica visomotora de 51.670.663 parametros que consume el estado articular de 7 dimensiones y dos imagenes RGB de 480x640, y produce un vector de accion de 7 dimensiones. El entrenamiento se realizo sobre un dataset propio de 105 episodios y 81.741 frames a 30 FPS, combinando datos de teleoperacion humana (HIL) y de DAgger en dos rondas, con 27.656 pasos de entrenamiento y batch de 32.

Es relevante como ejemplo practico de flujo de trabajo completo en robotica open source: grabacion de datos, entrenamiento de politica con LeRobot, publicacion en el Hub y despliegue mediante `lerobot-rollout`. La licencia Apache 2.0 facilita su reutilizacion y adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; tarea en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (extraccion de caracteristicas de las dos camaras) con un transformer encoder-decoder que genera chunks de acciones. La innovacion principal del metodo es predecir multiples pasos de accion de forma conjunta, lo que mitiga el problema de acumulacion de errores en politicas de imitacion clasicas y permite un control mas suave. El modelo tambien incorpora una variable latente de estilo (CVAE) para modelar la variabilidad de las demostraciones humanas.

El entrenamiento se realizo con LeRobot 0.6.2, optimizador AdamW, learning rate 1e-05, batch size 32, semilla 1000 y 27.656 pasos. El dataset de entrenamiento (`pick-and-place-b601-hil-72ep-yaw0-dagger-r2_b`) contiene 105 episodios y 81.741 frames a 30 FPS, generados mediante teleoperacion humana (HIL) y agregacion de datos con DAgger en dos rondas (r2), lo que indica un proceso iterativo de mejora de la politica con correcciones humanas sobre los fallos del modelo.

Entradas: `observation.state` (7,), `observation.images.cam_front` (3, 480, 640), `observation.images.cam_wrist` (3, 480, 640). Salida: `action` (7,).

## Capacidades

- Control visomotor para manipulacion robotica de pick-and-place.
- Prediccion de chunks de acciones de 7 dimensiones (posicion y orientacion del efector, presumiblemente).
- Fusion de dos vistas (camara frontal y de muneca) para estimacion de posicion del objeto y del efector.
- Ejecucion autonoma en bucle cerrado sobre el robot `rebot_b601_follower`.
- Aprendizaje por imitacion a partir de demostraciones humanas y correcciones DAgger.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Automatizacion de pick-and-place en linea de montaje: la politica ejecuta la tarea "Pick up inreach2 and place it in the jig" de forma autonoma sobre el robot rebot_b601, adecuada para ciclos repetitivos de colocacion de piezas en utillaje.
- Prototipado rapido de politicas de imitacion: sirve como referencia para equipos que quieran replicar el flujo LeRobot (grabacion, entrenamiento, rollout) con su propio hardware.
- Base para fine-tuning con DAgger: al estar entrenada con dos rondas de DAgger, es un punto de partida para seguir recolectando correcciones humanas y mejorar la tasa de exito en la misma tarea.
- Benchmark interno de manipulacion: util para comparar variantes de ACT, cambios de camaras o de frecuencia de control en un entorno controlado.
- Investigacion en aprendizaje por imitacion: permite estudiar el efecto del chunking de acciones y de la fusion multimodal en tareas de contacto.
- Demostraciones y docencia: ejemplo reproducible de politica visomotora publicada en el Hub con instrucciones de ejecucion via `lerobot-rollout`.
- Integracion en celdas flexibles: al ser Apache 2.0, puede desplegarse en produccion interna sin restricciones de licencia, siempre que el entorno coincida con el de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 51,7 M de parametros en safetensors y dos imagenes de 480x640, la huella es moderada y cabe holgadamente en GPUs consumer, pero no se aporta cifra oficial.
- GPU recomendadas: no disponibles; LeRobot soporta ejecucion en CUDA (`--policy.device=cuda`) y presumiblemente CPU, aunque no se especifica.
- Cabe en GPU consumer: muy probablemente si (tamano de pesos en el orden de centenares de MB en fp32), aunque no confirmado por el autor.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot), con `--strategy.type=base` para ejecucion sin grabacion; integracion via libreria `lerobot` en Python.
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS segun la frecuencia del dataset, pero no se documenta el tiempo de inferencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repo) | 51,7 M | no aplica | Pick-and-place b601 | apache-2.0 | Hugging Face Hub |
| Diffusion Policy | no disponible | no aplica | Imitacion visomotora | no disponible | Repositorios de investigacion |
| VQ-BeT | no disponible | no aplica | Imitacion visomotora | no disponible | Repositorios de investigacion |
| Pi0 / pi0.5 | no disponible | no aplica | Politicas generalistas | no disponible | Repositorios de investigacion |

No se dispone de datos comparativos de rendimiento entre estas politicas en la informacion proporcionada; la comparacion se limita a categoria y licencia.

## Limitaciones y advertencias

- Entrenada para una unica tarea y un unico robot (`rebot_b601_follower`); no generaliza a otras tareas, objetos o morfologias sin reentrenamiento.
- Requiere que las camaras se llamen exactamente `cam_front` y `cam_wrist` y que la configuracion optica coincida (640x480, 30 FPS); discrepancias degradan el rendimiento.
- Sin resultados de evaluacion publicados: no hay tasa de exito medida, por lo que el rendimiento real es desconocido.
- Sensible a cambios de iluminacion, posicion de objetos y distracciones en la escena, como es habitual en politicas de imitacion.
- Riesgo de fallos silenciosos en produccion si el entorno se desvia de la distribucion de entrenamiento; se recomienda supervision y parada de seguridad.
- Dataset de solo 105 episodios: cobertura limitada de variaciones; puede sobreajustar a las posiciones vistas.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna por parte del autor.
- No apta para tareas linguisticas, de razonamiento o generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r2_b_hil_36ep_dagger_r2_b
- Dataset de entrenamiento: https://huggingface.co/datasets/chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r2_b
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r2_b
