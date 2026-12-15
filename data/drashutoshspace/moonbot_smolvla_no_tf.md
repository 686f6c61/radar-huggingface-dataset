# drashutoshspace/moonbot_smolvla_no_tf

## Resumen

moonbot SmolVLA (sin fuerza/par) es un modelo de política robótica de tipo Vision-Language-Action (VLA) obtenido mediante ajuste fino completo de `lerobot/smolvla_base` sobre el conjunto de datos `gdiazsrl/lerobot_sep23_no_tf`. Lo publica el usuario `drashutoshspace` y está orientado a la tarea de apilar tres bloques con un brazo robótico MoonBot de 7 grados de libertad. El modelo combina un backbone SmolVLM2-500M con una cabeza de acciones que predice chunks de 50 acciones (posiciones articulares y pinza) a partir de tres cámaras RGB, el estado articular y una instrucción en lenguaje natural.

Su relevancia radica en que forma parte de un estudio comparativo controlado de seis políticas (pi0, SmolVLA y ACT, con y sin señal de fuerza/par) entrenadas con idénticos hiperparámetros (batch 16, 20.000 pasos, semilla 1000), lo que permite aislar el efecto de eliminar las seis dimensiones de fuerza/par del estado de observación. Con 450M de parámetros totales (393M entrenables), es un modelo ligero pensado para despliegue en robot real y no para inferencia en la nube, y su licencia Apache 2.0 facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLM2-500M (backbone VLM + encoder de visión + cabeza de acciones) |
| Parametros totales | 450M (393M entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (instrucciones en inglés en el dataset de entrenamiento, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue el esquema SmolVLA: un backbone de visión-lenguaje SmolVLM2-500M que procesa tres cámaras RGB (renombradas `front`→`camera1`, `eef`→`camera2`, `right`→`camera3`) junto con una instrucción en lenguaje natural y un vector de estado de 15 dimensiones (`joint_read` de 8 dimensiones: 7 articulaciones más pinza; `tip_pos` de 7 dimensiones: pose del efector final), sin las 6 dimensiones de fuerza/par `F_ee`. La salida es un chunk de 50 acciones de 8 dimensiones (7 posiciones articulares más pinza), de las cuales se ejecutan las 50. El ajuste fino es completo: tanto el encoder de visión como el VLM son entrenables, siguiendo el mismo criterio que las ejecuciones de pi0.

El entrenamiento se realizó sobre `gdiazsrl/lerobot_sep23_no_tf` (296 episodios, 519.684 fotogramas a 30 Hz, 9 instrucciones en lenguaje), con AdamW (lr 1e-4, betas 0.9/0.95, weight decay 1e-10, grad clip 10), scheduler coseno con 1.000 pasos de warm-up decayendo hacia 2.5e-6 a lo largo de 30.000 pasos (detenido en 20.000), batch 16 y semilla 1000, lo que supone aproximadamente 0,62 épocas. Se entrenó en una NVIDIA RTX PRO 6000 Blackwell (96 GB) durante 1,4 horas con LeRobot 0.6.1, alcanzando una pérdida final de 0.032 (objetivo propio de la política, no comparable entre algoritmos). No se usó split de validación.

## Capacidades

- Generación de acciones robóticas en espacio articular: predice chunks de 50 acciones (7 articulaciones más pinza) condicionados por observaciones visuales y estado.
- Comprensión de instrucciones en lenguaje natural: 9 instrucciones distintas en el dataset de entrenamiento.
- Fusión multimodal de tres vistas RGB simultáneas (frontal, efector final y lateral derecha).
- Control de brazo robótico de 7 grados de libertad con pinza (MoonBot).
- Ejecución de tareas de apilado de tres bloques (three blocks stack).
- No dispone de tool calling, function calling, modo de razonamiento explícito ni capacidades de audio.
- No se documentan capacidades multilingües ni de propósito general fuera de la política robótica.

## Casos de uso

- Apilado de bloques en laboratorio: el modelo ejecuta la tarea de apilar tres bloques sobre el brazo MoonBot 7-DOF usando las tres cámaras y la instrucción en lenguaje, siendo adecuado por su entrenamiento específico en esa tarea y su tamaño reducido (450M) que permite inferencia en el propio robot.
- Estudio comparativo de políticas VLA: sirve como condición "sin fuerza/par" en el diseño experimental de seis políticas (pi0/SmolVLA/ACT × con/sin F/T), permitiendo aislar el efecto de la señal de fuerza/par en el rendimiento de apilado.
- Punto de partida para ajuste fino en nuevas tareas de manipulación: al estar construido sobre `lerobot/smolvla_base` con licencia Apache 2.0, puede reentrenarse con LeRobot sobre otros datasets de manipulación con estado articular y cámaras RGB.
- Despliegue en robot con cómputo limitado: con 450M de parámetros y pesos safetensors de 5,2 GB en el repositorio, es viable en GPUs de consumo o en el propio equipo del robot, a diferencia de modelos VLA de mayor tamaño.
- Investigación en chunking de acciones: el uso de chunks de 50 acciones ejecutadas íntegramente permite estudiar el efecto de la frecuencia de replanificación en tareas de precisión como el apilado.
- Validación de contratos de despliegue LeRobot: el repositorio incluye `rosetta_contract.yaml` y `DEPLOY.md` por checkpoint, útiles para probar pipelines de despliegue reproducibles en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida final de entrenamiento (0.032) y enlaza a las ejecuciones de W&B del estudio comparativo, sin cifras de éxito de la tarea en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M de parámetros en safetensors (repo de 5,2 GB, que incluye varios checkpoints), la inferencia en precisión completa requiere del orden de 2-3 GB de VRAM, aunque el dato no está confirmado en la documentación.
- GPU de entrenamiento utilizada: 1x NVIDIA RTX PRO 6000 Blackwell (96 GB), 1,4 horas para 20.000 pasos con batch 16.
- GPU recomendadas para inferencia: no disponible; por tamaño, cabría en GPUs de consumo (RTX 4090, RTX 3090, etc.), aunque no se documenta.
- Opciones de despliegue: LeRobot 0.6.1, siguiendo `DEPLOY.md` y `rosetta_contract.yaml` incluidos en cada checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de despliegue: en la primera carga, SmolVLA descarga la configuración y el tokenizador de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` desde Hugging Face Hub, por lo que el robot necesita internet una vez o una caché de HF precargada.

## Comparativa con modelos similares

| Modelo | Parámetros | F/T en estado | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonbot_smolvla_no_tf (este) | 450M (393M entrenables) | No | no disponible | Apache 2.0 | Hugging Face (drashutoshspace) |
| moonbot_smolvla_tf | 450M (393M entrenables, según la misma receta) | Sí | no disponible | Apache 2.0 | Hugging Face (drashutoshspace) |
| moonbot_pi0_no_tf | no disponible | No | no disponible | no disponible | Hugging Face (drashutoshspace) |
| moonbot_act_no_tf | no disponible | No | no disponible | no disponible | Hugging Face (drashutoshspace) |

Los cuatro modelos forman parte del mismo estudio comparativo con idénticos hiperparámetros (batch 16, 20.000 pasos, semilla 1000, sin split de validación), diferenciándose únicamente en la arquitectura de la política y en la presencia o ausencia de las 6 dimensiones de fuerza/par. No se dispone de cifras de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de apilar tres bloques con el brazo MoonBot 7-DOF; no es un modelo generalista.
- No se usó split de validación durante el entrenamiento, por lo que no hay garantía de generalización a condiciones no vistas.
- El entrenamiento cubre aproximadamente 0,62 épocas del dataset, lo que puede implicar infraajuste.
- `config.json` declara `observation.state` con forma `[6]` (heredado de `smolvla_base`), pero es solo metadato: el modelo fue entrenado y normaliza el estado completo de 15 dimensiones (padded a 32). Cualquier integración debe respetar el contrato de `rosetta_contract.yaml`.
- El despliegue no es completamente offline en la primera carga: requiere acceso a Hugging Face Hub o una caché precargada del config y tokenizador de `SmolVLM2-500M-Video-Instruct`.
- Los idiomas soportados no están documentados; las instrucciones del dataset están en inglés.
- No se documentan sesgos ni tasas de alucinación, pero al ser una política robótica el riesgo se manifiesta como fallos de ejecución física, no como texto incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de `lerobot/smolvla_base` y de `SmolVLM2-500M-Video-Instruct`, cuyas condiciones deben verificarse por separado.
- Los checkpoints completos con estado del optimizador están en un OneDrive del equipo, no en el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drashutoshspace/moonbot_smolvla_no_tf
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/gdiazsrl/lerobot_sep23_no_tf
- Contraparte con fuerza/par: https://huggingface.co/drashutoshspace/moonbot_smolvla_tf
- Ejecución W&B de este modelo: https://wandb.ai/drmishra-space/lerobot/runs/9i3olvax
- Ejecución W&B de SmolVLA con F/T: https://wandb.ai/drmishra-space/lerobot/runs/rn1je6y9
- Ejecución W&B de pi0 con F/T: https://wandb.ai/drmishra-space/lerobot/runs/bkbszs91
- Ejecución W&B de pi0 sin F/T: https://wandb.ai/drmishra-space/lerobot/runs/ahb0i6l9
- Ejecución W&B de ACT con F/T: https://wandb.ai/drmishra-space/lerobot/runs/uw4alfzk
- Ejecución W&B de ACT sin F/T: https://wandb.ai/drmishra-space/lerobot/runs/a7hpuoto
- Modelo pi0 con F/T: https://huggingface.co/drashutoshspace/moonbot_pi0_three_blocks_stack
- Modelo pi0 sin F/T: https://huggingface.co/drashutoshspace/moonbot_pi0_no_tf
- Modelo ACT con F/T: https://huggingface.co/drashutoshspace/moonbot_act_tf
- Modelo ACT sin F/T: https://huggingface.co/drashutoshspace/moonbot_act_no_tf
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
