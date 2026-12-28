# advanced-control/act_piper_hang_cup_1227_n20

## Resumen

`act_piper_hang_cup_1227_n20` es una politica de imitacion para robotica desarrollada por el usuario `advanced-control` y publicada en Hugging Face Hub dentro del ecosistema LeRobot. Implementa el metodo Action Chunking with Transformers (ACT), presentado en el paper arXiv:2304.13705, que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion.

El modelo se ha entrenado sobre el dataset `advanced-control/piper_pickup_mug_to_tray`, con 100 episodios y 56.845 frames a 15 FPS, para la tarea generica etiquetada como "task" (segun el nombre del repositorio, recoger una taza y colocarla en una bandeja con un robot Piper). Consume el estado articular de 7 dimensiones y tres camaras RGB de 360x640 (mano, pecho y vista superior), y produce un vector de accion de 7 dimensiones.

Es relevante porque muestra un flujo completo de entrenamiento y despliegue de politicas de imitacion en robotica real con licencia Apache 2.0, aunque su alcance es muy especifico: una unica tarea, un unico tipo de robot y sin resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observacion configurable en LeRobot, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (modelo de robotica, no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot, version 0.6.1) |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que combina un backbone transformer con un mecanismo de chunking temporal: en lugar de predecir la accion siguiente, el modelo predice una secuencia corta de acciones futuras a partir de la observacion actual. La entrada incluye el estado del robot (`observation.state`, vector de 7 dimensiones) y tres imagenes RGB de 360x640 procedentes de las camaras `camera_hand`, `camera_chest` y `camera_top`. La salida es un vector `action` de 7 dimensiones.

El entrenamiento se realizo con LeRobot 0.6.1 sobre 100 episodios (56.845 frames a 15 FPS) del dataset `advanced-control/piper_pickup_mug_to_tray`, con 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; el paradigma es puramente supervisado por imitacion a partir de datos de teleoperacion.

## Capacidades

- Generacion de acciones de control robotico a partir de observaciones multimodales (estado articular e imagenes).
- Prediccion de chunks de acciones para tareas de manipulacion (pick-and-place, agarre, colocacion).
- Fusion de tres vistas de camara (mano, pecho, cenital) para localizar objetos y planificar movimientos.
- Ejecucion de politicas en bucle cerrado sobre robot real mediante `lerobot-rollout`.
- Entrenamiento y reentrenamiento con `lerobot-train` sobre nuevos datasets de teleoperacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de robotica, no de lenguaje.

## Casos de uso

- Recogida y colocacion de tazas: el modelo esta entrenado especificamente para mover una taza a una bandeja; se usaria tal cual con `lerobot-rollout` sobre un robot Piper equipado con las tres camaras.
- Automatizacion de tareas pick-and-place en laboratorio: util como base para prototipos de manipulacion en entornos controlados con iluminacion y posiciones de objeto similares al dataset.
- Reentrenamiento para nuevas variantes de la tarea: el flujo de LeRobot permite grabar episodios adicionales y ajustar la politica con `lerobot-train` sobre el mismo esquema de observaciones.
- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible de ACT con hiperparametros y dataset publicos para comparar con otros metodos.
- Evaluacion de pipelines de robotica open source: permite validar la integracion entre LeRobot, camaras OpenCV y un brazo Piper de bajo coste.
- Generacion de datos sinteticos o ampliacion de datasets: la politica puede ejecutar trayectorias que se registren para iterar sobre el dataset `piper_pickup_mug_to_tray`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 51,67 millones de parametros y tres imagenes de 360x640, el modelo es pequeno y cabe holgadamente en GPUs de consumo, aunque no hay cifras oficiales.
- GPU recomendadas: no documentadas; el entrenamiento se realizo con `--policy.device=cuda`, lo que implica una GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo (0,2 GB de repositorio), pero no se especifica que modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- Alcance muy reducido: entrenado para una unica tarea ("task") y un unico conjunto de camaras y robot (Piper con camaras `camera_hand`, `camera_chest` y `camera_top`).
- Sin evaluacion publicada: no hay tasa de exito ni pruebas en robot real documentadas, por lo que el rendimiento real es desconocido.
- Sensibilidad al dominio: cambios en iluminacion, posicion de objetos, tipo de robot o calibracion de camaras pueden degradar el comportamiento.
- Posible acumulacion de errores en ejecuciones largas pese al chunking de acciones; requiere supervision y limites de duracion (`--duration`).
- Dependencia estricta de LeRobot 0.6.1 y de que los nombres de camaras coincidan con las claves de observacion del entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de lenguaje, pero si existe riesgo de acciones incorrectas o inseguras sobre el robot; deben aplicarse limites de seguridad hardware.
- Licencia Apache 2.0: permite uso comercial con atribucion; no se documentan restricciones adicionales.
- No procesa lenguaje natural ni admite instrucciones verbales; la tarea esta fijada en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n20
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pickup_mug_to_tray
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pickup_mug_to_tray
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
