# ethanCSL/robotwin_adjust_bottle_lerobot_source_and_sim_aug_100_p04_smolvla

## Resumen

`ethanCSL/robotwin_adjust_bottle_lerobot_source_and_sim_aug_100_p04_smolvla` es un policy de vision-language-action (VLA) obtenido por fine-tuning de `lerobot/smolvla_base`, el modelo compacto de manipulacion robotica publicado por Hugging Face dentro del ecosistema LeRobot. El modelo toma observaciones multimodales (estado articular de 6 dimensiones y tres camaras RGB de 256x256) y produce un vector de accion continuo de 14 dimensiones para un robot bimanual de tipo ALOHA.

La tarea concreta para la que se ha ajustado es la manipulacion de botellas: levantar, agarrar y sostener botellas de distintas formas y orientaciones sobre una mesa, con instrucciones en lenguaje natural. El dataset de entrenamiento combina datos de origen (source) y simulacion aumentada (sim aug) del entorno RoboTwin, con 110 episodios y 16.075 fotogramas a 30 FPS.

Su relevancia radica en que demuestra el flujo completo de LeRobot: partir de un VLA base de ~450 millones de parametros, ajustarlo con datos propios de bajo volumen y desplegarlo en hardware de consumo, sin necesidad de infraestructura de entrenamiento a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), basada en transformer con encoder visual y modulo de accion |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-language-action compacto que combina un encoder visual, un modelo de lenguaje pequeno y un modulo de prediccion de acciones, disenado para ejecutar politicas de imitacion en hardware de consumo. El modelo parte de `lerobot/smolvla_base` y se ha ajustado mediante aprendizaje por imitacion supervisado sobre el dataset `ethanCSL/robotwin_adjust_bottle_lerobot_source_and_sim_aug_100_p04`.

La configuracion de entrenamiento documentada es: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.2. El dataset contiene 110 episodios y 16.075 fotogramas a 30 FPS, con diez variantes de instruccion en ingles para tareas de agarre y elevacion de botellas. No se documenta el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un policy de imitacion, el paradigma es supervision directa sobre demostraciones.

## Capacidades

- Generacion de acciones continuas de 14 dimensiones para un robot bimanual ALOHA a partir de observaciones.
- Percepcion visual multimodal: procesa tres camaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) a 256x256.
- Condicionamiento por instruccion en lenguaje natural en ingles (diez tareas de manipulacion de botellas).
- Ejecucion de politicas de imitacion en bucle cerrado a 30 FPS.
- Integracion nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes multi-paso ni razonamiento simbolico: es un policy de control motor, no un asistente conversacional.

## Casos de uso

- **Manipulacion robotica de laboratorio**: ejecutar tareas de pick-and-place de botellas con un ALOHA bimanual, usando el modelo como policy entrenado para las diez instrucciones documentadas.
- **Investigacion en imitation learning**: servir como punto de partida reproducible para comparar tecnicas de aumento de datos (source + sim aug) frente a entrenamiento solo con datos reales.
- **Prototipado en hardware de consumo**: desplegar un VLA de ~450 M de parametros en una estacion con GPU consumer para validar pipelines de robotica antes de escalar.
- **Evaluacion de sim-to-real**: el dataset mezcla datos de origen y simulacion aumentada, lo que permite estudiar la transferencia de politicas entrenadas en simulacion a un robot fisico.
- **Generacion de datos sinteticos para robotica**: usar el policy como generador de trayectorias en RoboTwin para ampliar datasets de manipulacion de botellas.
- **Benchmarking de LeRobot**: validar la version 0.6.2 del framework y el flujo `lerobot-train` / `lerobot-rollout` con un caso de uso concreto y acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia (comentario HTML sin completar), por lo que no hay tasas de exito en robot real ni en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors (0,9 GB en disco), la inferencia en fp32 requiere aproximadamente 2 GB de VRAM, y en fp16/bf16 alrededor de 1 GB, mas el overhead del encoder visual y los buffers de camaras.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente por tamano; la model card indica que SmolVLA esta disenado para hardware de consumo.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 y RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de PyTorch/CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles; el control opera a 30 FPS segun la tasa del dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA fine-tuned) | ~450 M | no disponible | Manipulacion ALOHA de botellas | apache-2.0 | Hugging Face |
| `lerobot/smolvla_base` | ~450 M | no disponible | VLA base para manipulacion | apache-2.0 | Hugging Face |
| Otros policies LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Imitacion robotica | variable | Hugging Face / LeRobot |

La comparativa se limita al modelo base y a la familia LeRobot; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en tareas de manipulacion de botellas con un robot ALOHA; fuera de ese dominio su comportamiento no esta garantizado.
- Las instrucciones de tarea estan en ingles; no se documenta soporte multilingue.
- No hay evaluacion publicada de tasa de exito, ni en simulacion ni en robot real.
- El dataset de entrenamiento es pequeno (110 episodios, 16.075 fotogramas), lo que limita la generalizacion a nuevas configuraciones de escena.
- Riesgo de sobreajuste a las condiciones de camara, iluminacion y disposicion de objetos del dataset.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- No es un modelo de proposito general: no debe usarse para generacion de texto, codigo o razonamiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_adjust_bottle_lerobot_source_and_sim_aug_100_p04_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_adjust_bottle_lerobot_source_and_sim_aug_100_p04
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_adjust_bottle_lerobot_source_and_sim_aug_100_p04
