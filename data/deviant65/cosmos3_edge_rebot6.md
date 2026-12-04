# Deviant65/cosmos3_edge_rebot6

## Resumen

Cosmos3-Edge Rebot6 es un ajuste fino (fine-tune) del modelo base lerobot/Cosmos3-Edge, un world action model para control de robots construido sobre los modelos mundiales omnimodales Cosmos 3 de NVIDIA. Lo desarrolla el usuario Deviant65 y se publica en Hugging Face a traves de la libreria LeRobot. El modelo resuelve el problema de traducir observaciones visuales y una instruccion en lenguaje natural en comandos de accion motora para un brazo robotico concreto, en este caso el rebot_b601_follower.

Arquitectonicamente se trata de un Mixture-of-Transformers (MoT) que predice conjuntamente los fotogramas de video futuros y el siguiente bloque de acciones del robot, aplicando flow matching sobre los latentes del VAE de Wan2.2 y sobre las acciones. El modelo tiene 4.563.688.396 parametros totales y un repositorio de 18,3 GB en formato safetensors.

Su relevancia es acotada: no es un modelo de proposito general ni un LLM, sino una politica de imitacion entrenada para una tarea y un robot especificos ("Pick up the blue box, then return the arm to the home position"), con 55 episodios y 54.291 fotogramas de entrenamiento. Resulta util como ejemplo de flujo de trabajo de LeRobot y como politica reproducible para el hardware declarado, no como modelo reutilizable fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) sobre Cosmos 3; world action model con flow matching sobre latentes VAE de Wan2.2 y acciones |
| Parametros totales | 4.563.688.396 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo consume instrucciones en lenguaje natural, pero no se documenta cobertura idiomatica) |
| Licencia | other |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/Cosmos3-Edge |
| Tipo de robot | rebot_b601_follower |
| Camaras | d415, d405 |
| Entrada observation.state | tensor (7,) |
| Entrada observation.images.d415 | tensor (3, 480, 640) |
| Entrada observation.images.d405 | tensor (3, 480, 640) |
| Salida action | tensor (7,) |
| Tamano del repositorio | 18,3 GB |
| Descargas | 28 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone Mixture-of-Transformers de Cosmos 3, que combina de forma conjunta la prediccion de video futuro y la prediccion del siguiente bloque de acciones del robot. La generacion se realiza mediante flow matching aplicado tanto a los latentes del VAE de Wan2.2 (para el video) como a las acciones (para el control). La politica consume dos flujos de imagen de 480x640 procedentes de las camaras d415 y d405, junto con un vector de estado de 7 dimensiones, y produce un vector de accion de 7 dimensiones.

El ajuste fino se realizo con LeRobot 0.7.1 sobre el dataset Deviant65/rebot_6_20261112_150133, compuesto por 55 episodios y 54.291 fotogramas a 30 FPS, para una unica tarea de picking. La configuracion de entrenamiento declara 20.000 pasos, batch size 8, optimizador AdamW, learning rate 5e-05 y semilla 1000. No se documentan en la informacion disponible el numero total de tokens de entrenamiento del modelo base, la composicion del dataset original de Cosmos 3, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control de robot por imitacion: genera comandos de accion de 7 dimensiones a partir de observaciones visuales y del estado del robot.
- Prediccion de video futuro: el backbone MoT predice fotogramas futuros como parte del proceso de world modeling.
- Condicionamiento por instruccion en lenguaje natural: la tarea se especifica mediante un prompt de texto ("Pick up the blue box, then return the arm to the home position.").
- Entrada multimodal: dos camaras RGB (d415 y d405) a 480x640 mas vector de estado de 7 dimensiones.
- Ejecucion en tiempo real sobre hardware rebot_b601_follower mediante `lerobot-rollout`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Recogida automatizada de objetos en linea de montaje: la politica ejecuta la tarea de coger una caja azul y volver a la posicion home, adecuada para ciclos repetitivos sobre el robot rebot_b601_follower con las camaras d415 y d405.
- Base para ajuste fino en nuevas tareas de picking: al estar entrenada sobre Cosmos3-Edge y publicada con LeRobot, sirve como punto de partida para reentrenar con otros datasets y objetos mediante `lerobot-train`.
- Validacion de pipelines de imitacion end-to-end: util para probar el flujo completo de LeRobot (grabacion, entrenamiento, rollout) en un caso concreto y reproducible.
- Prototipado de world models en robotica: permite experimentar con la prediccion conjunta de video y acciones sobre hardware asequible, observando como el modelo anticipa el resultado visual de sus acciones.
- Docencia y demostraciones de aprendizaje por imitacion: la tarea acotada y el dataset pequeno (55 episodios) facilitan explicar el ciclo completo de entrenamiento y evaluacion.
- Benchmark interno de robustez visual: al depender de dos camaras concretas, sirve para medir sensibilidad a cambios de iluminacion, posicion de objeto o distractores en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.563.688.396 parametros, una estimacion en precision completa (fp32) rondaria los 18 GB, en bf16 unos 9 GB y en int8 unos 4,5 GB, pero son calculos teoricos no confirmados por el autor.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada. Por tamano en bf16 (aproximadamente 9 GB de pesos) cabria teoricamente en GPUs de 12 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo opera con camaras a 30 FPS, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deviant65/cosmos3_edge_rebot6 | 4.563.688.396 | no disponible | Politica de robot para tarea de picking sobre rebot_b601_follower | other | Hugging Face, 28 descargas |
| lerobot/Cosmos3-Edge | no disponible | no disponible | Modelo base world action model para robotica | no disponible | Hugging Face |
| Otros fine-tunes de LeRobot sobre tareas de picking | no disponible | no disponible | Politicas de imitacion especificas por robot y tarea | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La politica esta entrenada para una unica tarea y un unico robot (rebot_b601_follower); no generaliza a otros brazos, camaras ni objetos sin reentrenamiento.
- El dataset de entrenamiento es muy reducido (55 episodios, 54.291 fotogramas), lo que limita la robustez ante variaciones de posicion, iluminacion o distractores.
- No hay resultados de evaluacion publicados; se desconoce la tasa de exito real en el robot.
- La licencia es "other" y no se detallan sus terminos, por lo que el uso comercial requiere revisar las condiciones del modelo base lerobot/Cosmos3-Edge y de Cosmos 3 de NVIDIA.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica; al ser un modelo de control motor, los riesgos se centran en fallos fisicos del robot (colisiones, agarres erroneos) mas que en generacion de texto.
- El repositorio tiene 28 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- La dependencia de dos camaras concretas (d415, d405) y de claves de observacion especificas obliga a que el hardware de despliegue coincida exactamente con el de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deviant65/cosmos3_edge_rebot6
- Modelo base: https://huggingface.co/lerobot/Cosmos3-Edge
- Dataset de entrenamiento: https://huggingface.co/datasets/Deviant65/rebot_6_20261112_150133
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Deviant65/rebot_6_20261112_150133
- Cosmos 3 (NVIDIA Research): https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guia de Cosmos3-Edge en LeRobot: https://huggingface.co/docs/lerobot/main/en/cosmos3
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
