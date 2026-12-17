# little-tiger/smolvla_fmbsim_part02_multi_ft_size16

## Resumen

`little-tiger/smolvla_fmbsim_part02_multi_ft_size16` es un modelo de vision-lenguaje-accion (VLA) compacto basado en SmolVLA, afinado por el usuario little-tiger a partir del checkpoint base `lerobot/smolvla_base`. Su proposito es controlar un robot manipulador tipo `so101_follower` en una tarea concreta de ensamblaje: "Grasp Part02 and insert it into Board01". Pertenece al ecosistema LeRobot de Hugging Face, que estandariza el entrenamiento y despliegue de politicas de imitacion en robotica.

El modelo recibe como entrada el estado articular del robot (vector de 6 componentes) y tres imagenes de camaras a 256x256 píxeles, y produce una accion de 6 componentes. Con 450 millones de parametros totales, esta disenado para ejecutarse en hardware de consumo, lo que reduce la barrera de entrada para laboratorios y desarrolladores que trabajan en robotica de manipulacion.

Su relevancia radica en que demuestra el flujo completo de LeRobot: grabacion de datos, entrenamiento de una politica de imitacion con 30.000 pasos y despliegue en un robot fisico. El checkpoint se entreno sobre un dataset propio de 73 episodios y 59.585 frames a 30 FPS, lo que lo convierte en un ejemplo reproducible de fine-tuning de un VLA para una tarea industrial de insercion de piezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA); detalles internos no disponibles |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot (version 0.6.1) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so101_follower |
| Entradas | observation.state (6,), 3 imagenes (3, 256, 256) |
| Salidas | action (6,) |
| Tamano del repo | 39.6 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion descrito en el paper arXiv:2506.01844. La model card indica que es un modelo compacto y eficiente que logra rendimiento competitivo con costes computacionales reducidos y puede desplegarse en hardware de consumo. No se detallan en la informacion proporcionada los componentes internos (encoder visual, backbone de lenguaje, cabeza de accion), el numero de tokens de entrenamiento del modelo base ni si se emplearon tecnicas de RLHF o DPO.

El fine-tuning se realizo con LeRobot 0.6.1 sobre el dataset `little-tiger/fmbsim_part02_multi_v1`, compuesto por 73 episodios, 59.585 frames a 30 FPS y la tarea "Grasp Part02 and insert it into Board01". La configuracion de entrenamiento fue: 30.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. El modelo consume tres camaras (etiquetadas como `front`, `wrist`, `zed_left`, `zed_right` en la model card, aunque las claves de observacion son `camera1`, `camera2` y `camera3`) y el estado articular de 6 dimensiones, produciendo una accion de 6 dimensiones.

## Capacidades

- Control de robot manipulador `so101_follower` mediante politica de imitacion.
- Procesamiento multimodal: fusiona estado articular (6D) con tres vistas de camara a 256x256.
- Generacion de acciones continuas de 6 componentes a partir de observaciones.
- Ejecucion de la tarea especifica de agarre e insercion de una pieza ("Part02") en una placa ("Board01").
- Integracion nativa con LeRobot para rollout, entrenamiento y evaluacion.
- Soporte de despliegue en hardware de consumo segun la documentacion de SmolVLA.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es una politica robotica, no un LLM de proposito general.

## Casos de uso

- **Ensamblaje automatizado de piezas en simulacion o laboratorio**: el modelo ejecuta la secuencia de agarre e insercion de Part02 en Board01 usando las tres camaras y el estado articular; es adecuado porque fue entrenado especificamente para esa tarea con 73 episodios demostrados.
- **Prototipado rapido de politicas de imitacion**: un equipo puede partir de `lerobot/smolvla_base` y reproducir el pipeline de fine-tuning con `lerobot-train` para validar su flujo de datos antes de escalar a tareas mas complejas.
- **Investigacion en robotica de manipulacion con hardware de consumo**: al tener 450 M de parametros y estar disenado para hardware asequible, sirve para experimentos academicos sin acceso a clusters de GPU.
- **Benchmark interno de flujos LeRobot**: el checkpoint permite verificar la instalacion de LeRobot 0.6.1, la calibracion del robot so101_follower y la configuracion de camaras antes de entrenar modelos propios.
- **Generacion de datos sinteticos o aumento de dataset**: ejecutando el rollout con `--strategy.type=base` se pueden recolectar trayectorias adicionales para ampliar el dataset de entrenamiento.
- **Evaluacion comparativa de politicas VLA**: sirve como referencia afinada para comparar contra otros checkpoints de SmolVLA en la misma tarea y medir tasas de exito en robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 M de parametros en safetensors, una estimacion razonable en fp32 seria de ~1,8 GB de pesos, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible. La model card de SmolVLA menciona despliegue en hardware de consumo, sin listar modelos concretos.
- Compatibilidad con GPU de consumo: segun la descripcion de SmolVLA, si cabe en hardware de consumo, pero no se especifican modelos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles. El entrenamiento se realizo a 30 FPS sobre el dataset, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| little-tiger/smolvla_fmbsim_part02_multi_ft_size16 | 450 M | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible | no disponible | modelo base de SmolVLA | apache-2.0 | Hugging Face |
| Otros checkpoints SmolVLA afinados | no disponible | no disponible | no disponible | apache-2.0 (tipicamente) | Hugging Face |

La comparativa se limita al modelo base y a otros fine-tunings de la misma familia, ya que no se dispone de datos de modelos alternativos de robotica VLA en la informacion proporcionada. No se pueden comparar metricas de rendimiento porque este checkpoint carece de evaluacion publicada.

## Limitaciones y advertencias

- No se han publicado resultados de evaluacion en robot real; se desconoce la tasa de exito de la tarea.
- El modelo esta afinado para una unica tarea ("Grasp Part02 and insert it into Board01") y un unico tipo de robot (`so101_follower`); no se espera generalizacion a otras tareas sin reentrenamiento.
- Requiere que las camaras y sus nombres coincidan con las claves de observacion usadas en entrenamiento (`camera1`, `camera2`, `camera3`); un desajuste en la configuracion invalida la politica.
- El dataset de entrenamiento es pequeno (73 episodios), lo que puede limitar la robustez frente a variaciones de posicion, iluminacion o distractores.
- Riesgo de sobreajuste a las condiciones de grabacion; no hay datos sobre sesgos ni sobre comportamiento fuera de distribucion.
- El repo ocupa 39,6 GB, lo que puede ser un inconveniente para descargas en entornos con ancho de banda limitado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y las dependencias de LeRobot deben verificarse por separado.
- No se documentan idiomas soportados ni capacidades de lenguaje natural; no debe usarse como modelo conversacional.
- La ausencia de cuantizaciones publicadas limita las opciones de despliegue en hardware muy restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/little-tiger/smolvla_fmbsim_part02_multi_ft_size16
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/little-tiger/fmbsim_part02_multi_v1
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de imitacion: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=little-tiger/fmbsim_part02_multi_v1
