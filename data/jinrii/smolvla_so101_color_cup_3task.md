# Jinrii/smolvla_so101_color_cup_3task

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante imitación y desplegable en hardware de consumo. Esta ficha concreta, publicada por el usuario Jinrii, es un fine-tuning del checkpoint base `lerobot/smolvla_base` sobre un conjunto de datos propio de manipulación con un brazo SO-101 y tres tareas de clasificación de objetos por color.

El modelo resuelve el problema de convertir observaciones multimodales (estado articular de 6 dimensiones más tres cámaras de 256x256) en comandos de acción de 6 dimensiones a 30 FPS, sin necesidad de planificación simbólica ni de un LLM externo. Con 450 millones de parámetros y licencia Apache 2.0, es relevante para quienes quieren reproducir políticas de imitación en robots de bajo coste sin infraestructura de datacenter.

La ficha documenta un fine-tuning muy acotado (96 episodios, 28.266 frames, tres tareas de recogida y colocación) y sin resultados de evaluación publicados, por lo que debe interpretarse como un artefacto experimental de referencia más que como una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, segun paper SmolVLA (arXiv:2506.01844); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en safetensors sin variantes GGUF publicadas |
| Idiomas soportados | no disponible (las tareas se especifican en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844, un VLA compacto que combina un codificador visual, un componente de lenguaje y un cabezal de acciones, pensado para inferencia de bajo coste en hardware de consumo. La politica consume `observation.state` de forma (6,), tres imagenes de (3, 256, 256) correspondientes a las camaras `top` y `wrist` (la model card declara tres entradas visuales `camera1`, `camera2` y `camera3`) y emite un vector `action` de (6,). El robot objetivo es `so_follower` (SO-101).

El entrenamiento es un fine-tuning desde `lerobot/smolvla_base` sobre el dataset `zsoo0o/so101_color_cup_3task`: 96 episodios, 28.266 frames a 30 FPS, con tres tareas de recogida y colocacion por color (objeto azul en taza izquierda, rojo en taza derecha, verde en taza central). La configuracion registrada es 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.1. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Control robotico de imitacion: genera acciones de 6 dimensiones a partir de estado articular y hasta tres vistas de camara.
- Manipulacion visual guiada por instruccion en lenguaje natural: distingue objetos por color y selecciona el contenedor destino segun la tarea indicada.
- Percepcion multimodal fusionada: integra estado propioceptivo y observaciones visuales de 256x256 en una unica politica.
- Ejecucion reactiva a 30 FPS, alineada con la frecuencia de captura del dataset de entrenamiento.
- Soporte de tool calling / function calling: no aplica; es una politica robotica, no un modelo de lenguaje conversacional.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta planificacion simbolica ni descomposicion de tareas.
- Capacidades multilingues: no disponible; las instrucciones del dataset estan en ingles.
- Capacidades especiales: no se documenta modo thinking, vision adicional, audio ni decodificacion especulativa.

## Casos de uso

- Clasificacion de objetos por color en linea de montaje: la politica recoge piezas azules, rojas o verdes y las deposita en el contenedor correspondiente, usando las tres camaras para localizar el objeto y la taza destino.
- Banco de pruebas de imitacion en robot de bajo coste: sirve como referencia reproducible para validar el pipeline LeRobot (`lerobot-rollout`, `lerobot-train`) con un SO-101 antes de escalar a tareas propias.
- Fine-tuning con datos propios: al partir de `lerobot/smolvla_base` y estar bajo Apache 2.0, se puede reentrenar con `lerobot-train` sobre un dataset nuevo sustituyendo solo el `repo_id` y la ruta de politica.
- Recogida y colocacion pick-and-place en laboratorio educativo: las tres tareas cubren el ciclo completo de aproximacion, agarre y deposito, util para docencia de robotica de manipulacion.
- Generacion de datos sinteticos de demostracion: ejecutar la politica en bucle con `--duration` permite grabar trayectorias adicionales para aumentar el dataset original de 96 episodios.
- Evaluacion comparativa de politicas VLA: al ser un checkpoint pequeno (450 M parametros) y con licencia permisiva, se puede usar como linea base frente a politicas mas grandes en estudios de coste y latencia.
- Prototipado de automatizacion de almacen: la separacion por color es un proxy directo de tareas de sorting en almacenes pequenos, con la ventaja de que el modelo cabe en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion con la nota explicita de que no se han proporcionado resultados para esta politica; la tabla de tareas, ensayos y tasa de exito aparece vacia en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M parametros en safetensors, el peso ronda 1,8 GB en FP32 y aproximadamente 0,9 GB en FP16, a lo que se suma el coste de los tres flujos de camara de 256x256.
- GPU recomendadas: no se especifican en la informacion proporcionada; el paper del modelo base indica despliegue en hardware de consumo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint y la orientacion del modelo base a hardware consumer, aunque no se aportan cifras oficiales de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=Jinrii/smolvla_so101_color_cup_3task`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robotica de este tipo.
- Latencia y throughput estimados: no disponibles; la frecuencia de control de referencia es 30 FPS, coincidente con el frame rate del dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jinrii/smolvla_so101_color_cup_3task | 450 M | estado (6,) + 3 camaras 256x256 | 3 tareas de sorting por color con SO-101 | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la informacion | VLA generalista | base para fine-tuning | Apache 2.0 | Hugging Face |
| Otras politicas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa de benchmarks queda como no disponible.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay tasas de exito publicadas, ni en robot real ni en simulacion, para ninguna de las tres tareas.
- Dataset muy reducido: 96 episodios y 28.266 frames limitan la generalizacion a posiciones, iluminacion y distractores no vistos durante el entrenamiento.
- Especializacion estrecha: la politica solo cubre tres instrucciones concretas de recogida y colocacion por color; fuera de ese dominio no hay garantia de comportamiento.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento (`camera1`, `camera2`, `camera3`), y la model card menciona `top` y `wrist`, lo que exige verificar el mapeo antes de desplegar.
- Riesgo de sobreajuste al robot concreto: el entrenamiento se realizo con un SO-101 (`so_follower`) especifico; cambios de calibracion, herramienta o robot pueden degradar el rendimiento.
- Sin datos sobre sesgos, alucinacion o cobertura idiomatica: al no ser un modelo generativo de texto, estos riesgos se trasladan a fallos de percepcion y a acciones erroneas sobre objetos reales.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias del autor ni soporte; el repo registra 0 descargas y 0 likes, por lo que no hay validacion comunitaria.
- Fecha de creacion y actualizacion registradas en 2026-12-12, lo que conviene contrastar con el estado real del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jinrii/smolvla_so101_color_cup_3task
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/zsoo0o/so101_color_cup_3task
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=zsoo0o/so101_color_cup_3task
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
