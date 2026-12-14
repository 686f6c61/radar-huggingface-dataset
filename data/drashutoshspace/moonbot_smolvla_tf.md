# drashutoshspace/moonbot_smolvla_tf

## Resumen

`moonbot_smolvla_tf` es un modelo de política robótica basado en SmolVLA, desarrollado por el usuario `drashutoshspace` mediante un ajuste fino completo de `lerobot/smolvla_base` (con backbone SmolVLM2-500M). Resuelve una tarea concreta de manipulación robótica: apilar tres bloques con un brazo MoonBot de 7 grados de libertad, incorporando por primera vez en este benchmark interno información de fuerza y par (force/torque) en el estado de observación.

El modelo forma parte de una comparativa controlada de seis políticas (pi0, SmolVLA y ACT, con y sin fuerza/par) entrenadas con idénticos hiperparámetros (batch size 16, 20.000 pasos, semilla 1000). Su relevancia radica en evaluar si la señal de fuerza/par mejora el rendimiento en tareas de ensamblaje que requieren contacto físico preciso, un problema clave en robótica de manipulación.

Con 450 millones de parámetros (393M entrenables) y una ventana de acción de 50 pasos, el modelo es lo bastante ligero para investigación en robótica de escritorio, aunque su licencia Apache 2.0 y su pipeline de robótica lo sitúan en un nicho muy específico: investigadores y desarrolladores que trabajan con LeRobot y el brazo MoonBot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (backbone SmolVLM2-500M, vision-language-action) |
| Parametros totales | 450M (393M entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (el modelo acepta instrucciones en lenguaje natural; el idioma de entrenamiento no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una política vision-language-action (VLA) con backbone SmolVLM2-500M. Se realizó un ajuste fino completo en el que tanto el codificador visual como el modelo de lenguaje son entrenables, siguiendo la configuración de los experimentos con pi0. Las cámaras se renombraron (`front` a `camera1`, `eef` a `camera2`, `right` a `camera3`).

La entrada consta de un estado de 21 dimensiones: `joint_read` (8: 7 articulaciones más pinza), `tip_pos` (7: pose del efector final) y `F_ee` (6: fuerza/par). Se alimenta con tres cámaras RGB y una instrucción en lenguaje natural (9 instrucciones distintas en el dataset). La salida es una acción de 8 dimensiones (7 posiciones de articulación más pinza), ejecutándose los 50 pasos del chunk de acción completos.

El entrenamiento se realizó sobre el dataset `gdiazsrl/three_blocks_stack_sep22` (296 episodios, 519.684 fotogramas a 30 Hz) durante 20.000 pasos con batch size 16 (aproximadamente 0,62 épocas), optimizador AdamW con lr 1e-4, programación coseno con 1.000 pasos de calentamiento, semilla 1000 y una GPU NVIDIA RTX PRO 6000 Blackwell (96 GB) en 2,8 horas. La pérdida final de entrenamiento fue 0,030. El framework empleado fue LeRobot 0.6.1.

## Capacidades

- Generación de acciones robóticas de 8 dimensiones (7 articulaciones más pinza) condicionadas a observaciones visuales, estado del robot e instrucción en lenguaje natural.
- Comprensión de instrucciones en lenguaje natural (9 instrucciones de entrenamiento para la tarea de apilar bloques).
- Procesamiento multimodal: tres cámaras RGB más estado proprioceptivo de 21 dimensiones, incluyendo fuerza/par del efector final.
- Ejecución de chunks de acción de 50 pasos consecutivos.
- Integración con el ecosistema LeRobot (versión 0.6.1) y su contrato de despliegue (`rosetta_contract.yaml`).
- No soporta tool calling, agentes multi-paso ni capacidades de visión/audio de propósito general fuera de la política robótica.

## Casos de uso

- Apilado de bloques con brazo MoonBot de 7 DOF: el modelo ejecuta la política entrenada para apilar tres bloques usando las tres cámaras y la señal de fuerza/par, siendo adecuado porque fue entrenado específicamente sobre ese dataset y esa tarea.
- Investigación sobre el efecto de la señal de fuerza/par en políticas VLA: al existir el gemelo `moonbot_smolvla_no_tf` con idénticos hiperparámetros, permite comparar directamente con y sin fuerza/par en condiciones controladas.
- Benchmarking de políticas robóticas en LeRobot: sirve como punto de referencia frente a pi0 y ACT dentro de la comparativa de seis políticas del autor.
- Desarrollo de pipelines de manipulación con contacto físico: la inclusión de `F_ee` (6 dimensiones) permite estudiar tareas de ensamblaje donde la retroalimentación de fuerza es crítica.
- Prototipado en robótica de escritorio: con 450M de parámetros y pesos safetensors, es viable para experimentación en laboratorio con una sola GPU.
- Reproducción de experimentos de ajuste fino VLA: los checkpoints intermedios (5000, 10000, 15000, 20000) y las curvas de W&B permiten analizar la evolución del entrenamiento y reproducir el ajuste.
- Evaluación de despliegue con contrato `rosetta_contract.yaml`: útil para equipos que integran políticas LeRobot en robots reales siguiendo el flujo de `DEPLOY.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida final de entrenamiento (0,030), que el propio autor advierte que no es comparable entre algoritmos. Las curvas de entrenamiento están disponibles en W&B (run `rn1je6y9`), pero no se proporcionan métricas de éxito en la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 450M de parámetros en safetensors (repo de 5,2 GB, incluyendo checkpoints), la inferencia en precisión completa requeriría aproximadamente 2-3 GB de VRAM, aunque no se confirma en la documentación.
- GPU de entrenamiento utilizada: 1x NVIDIA RTX PRO 6000 Blackwell (96 GB), 2,8 horas para 20.000 pasos.
- GPU recomendadas para inferencia: no disponibles; por tamaño, cabría en GPUs de consumo como RTX 4090 o superiores, aunque no se documenta.
- Opciones de despliegue: LeRobot 0.6.1 siguiendo `DEPLOY.md` y `rosetta_contract.yaml` del checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de despliegue: en la primera carga el modelo descarga `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` (config y tokenizer) del Hub, por lo que requiere internet una vez o una caché de HF precargada.

## Comparativa con modelos similares

| Modelo | Parámetros | Fuerza/par | Licencia | Repositorio |
|---|---|---|---|---|
| moonbot_smolvla_tf | 450M (393M entrenables) | Sí | Apache 2.0 | drashutoshspace/moonbot_smolvla_tf |
| moonbot_smolvla_no_tf | 450M (393M entrenables) | No | Apache 2.0 | drashutoshspace/moonbot_smolvla_no_tf |
| moonbot_pi0_three_blocks_stack | no disponible | Sí | no disponible | drashutoshspace/moonbot_pi0_three_blocks_stack |
| moonbot_act_tf | no disponible | Sí | no disponible | drashutoshspace/moonbot_act_tf |

Todos los modelos de la comparativa se entrenaron con batch size 16, 20.000 pasos, semilla 1000 y sin conjunto de validación. La diferencia entre las variantes con y sin fuerza/par es únicamente la eliminación de las 6 dimensiones `F_ee` del estado. No se dispone de métricas de rendimiento comparativas publicadas.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea (apilar tres bloques) y un único robot (MoonBot de 7 DOF); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- La model card advierte que `config.json` lista `observation.state` con forma `[6]` (heredado de `smolvla_base`); es solo metadato, y el modelo fue entrenado y normaliza el estado completo de 21 dimensiones (con padding a 32).
- No está listo para uso offline: la primera carga requiere acceso al Hub de Hugging Face para obtener la configuración y el tokenizer de SmolVLM2-500M.
- La pérdida de entrenamiento (0,030) no es comparable entre algoritmos, según el propio autor.
- No se han publicado métricas de éxito en la tarea ni benchmarks, por lo que el rendimiento real en el robot no está cuantificado en la información disponible.
- El idioma de las instrucciones de entrenamiento no se especifica; solo se indica que hay 9 instrucciones en el dataset.
- El repositorio ocupa 5,2 GB debido a los múltiples checkpoints, lo que puede ser un inconveniente para despliegue en entornos con almacenamiento limitado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de `lerobot/smolvla_base` y `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`, cuyas licencias deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drashutoshspace/moonbot_smolvla_tf
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/gdiazsrl/three_blocks_stack_sep22
- Contraparte sin fuerza/par: https://huggingface.co/drashutoshspace/moonbot_smolvla_no_tf
- Run de W&B (SmolVLA con F/T): https://wandb.ai/drmishra-space/lerobot/runs/rn1je6y9
- Run de W&B (SmolVLA sin F/T): https://wandb.ai/drmishra-space/lerobot/runs/9i3olvax
- Modelo pi0 con F/T: https://huggingface.co/drashutoshspace/moonbot_pi0_three_blocks_stack
- Modelo pi0 sin F/T: https://huggingface.co/drashutoshspace/moonbot_pi0_no_tf
- Modelo ACT con F/T: https://huggingface.co/drashutoshspace/moonbot_act_tf
- Modelo ACT sin F/T: https://huggingface.co/drashutoshspace/moonbot_act_no_tf
- Run de W&B (pi0 con F/T): https://wandb.ai/drmishra-space/lerobot/runs/bkbszs91
- Run de W&B (pi0 sin F/T): https://wandb.ai/drmishra-space/lerobot/runs/ahb0i6l9
- Run de W&B (ACT con F/T): https://wandb.ai/drmishra-space/lerobot/runs/uw4alfzk
- Run de W&B (ACT sin F/T): https://wandb.ai/drmishra-space/lerobot/runs/a7hpuoto
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
