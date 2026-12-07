# asma-4a/xvla_so101_sharpener_cube

## Resumen

X-VLA (xvla_so101_sharpener_cube) es un policy de robotica basado en el framework X-VLA, un sistema Vision-Language-Action (VLA) con flow matching y soft prompts que trata cada configuracion de robot como una "tarea" codificada mediante un pequeno conjunto de embeddings aprendibles. El modelo ha sido desarrollado por el usuario asma-4a y fine-tuneado desde el checkpoint base lerobot/xvla-base usando la libreria LeRobot de Hugging Face.

En concreto, este checkpoint esta especializado en tareas de manipulacion con un robot SO-101 (so_follower) equipado con camaras de muneca. El modelo consume observaciones visuales de varias camaras y el estado del robot (8 dimensiones) para producir acciones de 6 dimensiones, aprendidas por imitacion a partir de 125 episodios y 82.054 frames a 30 FPS del dataset so101_sharpener_cube_lang.

Su relevancia radica en que demuestra el flujo completo de LeRobot para entrenar policies VLA sobre hardware de bajo coste (SO-101), y en que el enfoque de soft prompts de X-VLA permite, en teoria, reconciliar morfologias y espacios de accion diversos con un unico modelo. El checkpoint tiene 879,7 millones de parametros y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con flow matching y soft prompts (X-VLA) |
| Parametros totales | 879.687.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

X-VLA es un framework VLA con soft-prompting y flow matching. Cada configuracion de robot o hardware se trata como una "tarea" codificada mediante un conjunto reducido de embeddings de Soft Prompt aprendibles, lo que permite que un unico modelo aborde morfologias, sensores y espacios de accion distintos. En este checkpoint, la entrada combina cuatro flujos visuales (dos a 256x256 y dos a 224x224, ademas de dos camaras vacias) con un vector de estado de 8 dimensiones, y la salida es un vector de accion de 6 dimensiones.

El entrenamiento se realizo por imitacion (behavior cloning) sobre el dataset shilpitha-03/so101_sharpener_cube_lang: 125 episodios, 82.054 frames a 30 FPS, con tres tareas de picking and placing (cubo rojo a taza marron, cubo amarillo a taza marron, sacapuntas a taza roja). La configuracion fue de 40.000 pasos, batch size 8, optimizador xvla-adamw, learning rate 0,0001 y semilla 1000, usando LeRobot 0.7.1. No se especifican en la informacion disponible detalles sobre el numero total de tokens de entrenamiento del modelo base ni sobre fases de RLHF/DPO.

## Capacidades

- Control robotico por imitacion: genera acciones de 6 dimensiones para un robot SO-101 (so_follower) a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa simultaneamente varias vistas (camara de muneca y camaras adicionales, incluidas entradas vacias).
- Ejecucion de instrucciones de tarea en lenguaje natural: las tres tareas entrenadas son "Pick up the red cube and place it in the brown cup.", "Pick up the yellow cube and place it in the brown cup." y "Pick up the pencil sharpener and place it in the red cup.".
- Manipulacion pick-and-place: agarre y colocacion de objetos en recipientes.
- Integracion con el ecosistema LeRobot: ejecutable via `lerobot-rollout` y reentrenable via `lerobot-train`.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje de proposito general).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): vision si; thinking mode y audio no disponibles.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el policy puede recoger cubos de colores y depositarlos en tazas designadas, adecuado para prototipos de manipulacion con el brazo SO-101 en entornos controlados.
- Clasificacion y separacion de objetos por color: las tareas entrenadas distinguen cubo rojo, cubo amarillo y sacapuntas, lo que permite usarlo como base para tareas de sorting simple.
- Investigacion en imitation learning: sirve como punto de partida reproducible (dataset, hiperparametros y semilla documentados) para estudiar behavior cloning con arquitecturas VLA.
- Benchmark de hardware de bajo coste: util para validar el pipeline completo de LeRobot (grabacion, entrenamiento y rollout) sobre el SO-101 antes de escalar a robots mas caros.
- Fine-tuning sobre nuevas tareas: al derivar de lerobot/xvla-base, puede reentrenarse con `lerobot-train` sobre datasets propios manteniendo el mismo formato de observaciones.
- Demostraciones y docencia: permite grabar videos de politicas funcionando en robot real para material formativo sobre VLA y LeRobot.
- Pruebas de robustez visual: con multiples camaras configuradas, sirve para evaluar como afectan cambios de iluminacion o posicion de objetos al exito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 879,7 millones de parametros, en fp32 rondaria los 3,5 GB y en fp16/bf16 unos 1,8 GB solo para pesos, mas el coste de los procesadores visuales.
- GPU recomendadas: no disponible; para entrenamiento se uso `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: probable en tarjetas con al menos 8-12 GB de VRAM, pero no confirmado en la informacion disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un policy de robotica.
- Latencia y throughput: no disponible; el dataset se grabo a 30 FPS, lo que sugiere un ritmo de control de hasta 30 Hz, pero no se confirma el rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asma-4a/xvla_so101_sharpener_cube | 879,7 M | no disponible | VLA para SO-101 (pick-and-place) | apache-2.0 | Hugging Face (0 descargas) |
| lerobot/xvla-base | no disponible | no disponible | VLA base multi-robot | no disponible en la informacion | Hugging Face |
| Otros policies LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Imitation learning para robots | no disponible | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: solo se entreno para tres tareas concretas con objetos y recipientes especificos; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dependencia de hardware: requiere un robot SO-101 (so_follower) y camaras configuradas con los mismos nombres de observacion que en el entrenamiento.
- Dataset pequeno: 125 episodios y 82.054 frames son una base limitada; riesgo de sobreajuste a posiciones, iluminacion y objetos del dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el policy puede producir acciones incorrectas o inseguras ante situaciones fuera de distribucion.
- Sesgos conocidos: no documentados; probable sensibilidad a condiciones visuales del entorno de grabacion.
- Idiomas: las instrucciones de tarea estan en ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base y del dataset.
- Entorno de seguridad: al ser un policy robotico, debe operarse con limites de seguridad fisica y supervision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asma-4a/xvla_so101_sharpener_cube
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Dataset de entrenamiento: https://huggingface.co/datasets/shilpitha-03/so101_sharpener_cube_lang
- Paper X-VLA: https://huggingface.co/papers/2510.10274
- Guia LeRobot xvla: https://huggingface.co/docs/lerobot/main/en/xvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=shilpitha-03/so101_sharpener_cube_lang
