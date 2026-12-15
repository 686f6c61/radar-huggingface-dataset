# ethanCSL/robotwin_adjust_bottle_lerobot_source_10_p04_smolvla

## Resumen

`ethanCSL/robotwin_adjust_bottle_lerobot_source_10_p04_smolvla` es un modelo de vision-lenguaje-accion (VLA) compacto, un fine-tuning de `lerobot/smolvla_base` (SmolVLA) publicado por el usuario ethanCSL en el Hub de Hugging Face. Su proposito no es la generacion de texto, sino la ejecucion de politicas de manipulacion robotica: recibe observaciones de estado articular y tres camaras, y produce un vector de 14 acciones para un robot tipo ALOHA. El entrenamiento se ha realizado con LeRobot 0.6.2 sobre un dataset propio de 10 episodios y 1433 frames a 30 FPS centrado en tareas de agarre y elevacion de botellas.

La relevancia de este modelo radica en su tamano reducido (aproximadamente 450 millones de parametros en los metadatos del Hub, repo de 0,9 GB) y su licencia Apache 2.0, lo que permite desplegar politicas VLA en hardware de consumo sin necesidad de GPUs de datacenter. SmolVLA, presentado en el paper arXiv:2506.01844, propone un diseno eficiente de VLA que compite en rendimiento con modelos mucho mayores a un coste computacional muy inferior.

Se trata, sin embargo, de un modelo altamente especializado: el dataset de entrenamiento es pequeno (10 episodios) y las tareas estan restringidas a un conjunto concreto de manipulaciones de botellas en un entorno simulado o de laboratorio (RobotWin). No es un modelo de proposito general ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA |
| Parametros totales | 450.046.176 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/smolvla_base`, un VLA compacto presentado en el paper SmolVLA (arXiv:2506.01844). La arquitectura combina un codificador de vision-lenguaje con un modulo de accion que mapea observaciones multimodales a comandos motores. En este caso concreto, las entradas son `observation.state` (vector de 6 dimensiones) y tres imagenes de 3x256x256 (`observation.images.camera1`, `camera2`, `camera3`), y la salida es un vector `action` de 14 dimensiones, coherente con un robot ALOHA de dos brazos.

El entrenamiento se realizo con LeRobot 0.6.2 sobre el dataset `ethanCSL/robotwin_adjust_bottle_lerobot_source_10_p04`, que contiene 10 episodios y 1433 frames a 30 FPS. La configuracion documentada es: 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000. Las tareas del dataset consisten en instrucciones en lenguaje natural para levantar botellas de distintos tipos (Coca-Cola, botellas con cuello estrecho, botellas con tapon rojo, etc.) usando el brazo izquierdo o derecho. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento, ni detalles sobre la composicion completa del dataset de preentrenamiento de SmolVLA.

## Capacidades

- Generacion de acciones roboticas: produce vectores de 14 dimensiones para control de un robot ALOHA de dos brazos a partir de observaciones visuales y de estado.
- Condicionamiento por lenguaje: acepta instrucciones textuales de tarea (por ejemplo, "Lift the Coca-Cola bottle from the table with the right arm") que guian la politica.
- Percepcion multimodal: procesa tres flujos de camara simultaneos (camara alta y camaras de muneca izquierda y derecha) a 256x256.
- Ejecucion de politicas de imitacion: entrenado con aprendizaje por imitacion sobre demostraciones, no mediante refuerzo.
- Integracion con el ecosistema LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No dispone de capacidades de conversacion, generacion de texto libre, codigo, matematicas ni tool calling en el sentido de un LLM; su proposito es exclusivamente la accion robotica.

## Casos de uso

- Manipulacion robotica en laboratorio: ejecutar tareas de agarre y elevacion de botellas con un robot ALOHA real, usando `lerobot-rollout` con la politica y las instrucciones de tarea del dataset.
- Investigacion en aprendizaje por imitacion: servir como punto de partida para comparar estrategias de fine-tuning de VLA compactos sobre datasets pequenos (10 episodios) y medir su capacidad de generalizacion.
- Prototipado rapido de politicas en hardware de consumo: al ser un modelo de ~450M de parametros y 0,9 GB, puede ejecutarse en GPUs consumer para iterar sobre tareas de pick-and-place sin infraestructura de datacenter.
- Benchmarking de VLA compactos: usar este checkpoint como referencia para evaluar el impacto de distintos datasets de manipulacion (RobotWin) en el rendimiento de SmolVLA.
- Educacion y formacion en robotica: demostrar el flujo completo de LeRobot (grabacion de datos, entrenamiento, rollout) con un caso concreto y reproducible de manipulacion de objetos.
- Base para fine-tuning en tareas industriales especificas: reentrenar sobre nuevos datasets de agarre de objetos con la misma interfaz de observacion (estado de 6 dimensiones y tres camaras) y salida de 14 acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia (sin tabla de resultados en el contenido proporcionado) y no se reportan metricas de exito en tareas reales ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~450M de parametros en safetensors (0,9 GB), la inferencia en precision completa rondaria los 2-3 GB de VRAM, y en cuantizacion de 8 bits o 4 bits seria inferior.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es compatible con GPUs consumer (RTX 3060, RTX 4090) y tambien con A100/H100 si se requiere mayor throughput.
- Cabe en GPU consumer: si, por el tamano del checkpoint (0,9 GB) y los ~450M de parametros.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), tal como se documenta en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLM y no a politicas VLA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ethanCSL/robotwin_adjust_bottle_lerobot_source_10_p04_smolvla` | ~450M | no disponible | apache-2.0 | Hugging Face Hub | Fine-tuning de SmolVLA sobre 10 episodios de manipulacion de botellas |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible en la informacion | Hugging Face Hub | Modelo base preentrenado del que deriva este checkpoint |
| Otros VLA (OpenVLA, pi0, etc.) | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos en la informacion disponible |

La comparativa se limita al modelo base documentado; no hay datos de rendimiento ni de parametros de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno: 10 episodios y 1433 frames, lo que limita severamente la generalizacion a nuevas tareas, objetos o entornos.
- Especializacion extrema: las tareas se restringen a manipulacion de botellas con un robot ALOHA; no es un modelo de proposito general.
- Sin evaluacion publicada: no hay metricas de exito en robot real ni en simulacion en la informacion disponible, por lo que el rendimiento real es desconocido.
- Riesgo de sobreajuste: con 20.000 pasos y batch size 8 sobre un dataset tan pequeno, es probable que la politica memorice las demostraciones y falle ante variaciones de posicion, iluminacion o tipo de botella.
- Dependencia de la interfaz de observacion: requiere exactamente tres camaras de 256x256 y un vector de estado de 6 dimensiones; cualquier desviacion en la configuracion del robot o las camaras invalida la politica.
- Sin soporte de texto libre ni conversacion: no debe usarse como LLM ni para tareas de generacion de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset de origen pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Idiomas: no disponible; las instrucciones de tarea estan en ingles en el dataset, lo que puede afectar al condicionamiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_adjust_bottle_lerobot_source_10_p04_smolvla
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_adjust_bottle_lerobot_source_10_p04
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_adjust_bottle_lerobot_source_10_p04
