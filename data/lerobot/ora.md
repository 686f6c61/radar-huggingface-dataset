# lerobot/ora

## Resumen

Ora es un modelo vision-lenguaje-accion (VLA) desarrollado por Amazon FAR y distribuido en el Hub de Hugging Face como checkpoint de LeRobot (`lerobot/ora`). Se construye sobre un backbone Qwen3.5-9B y resuelve el problema de controlar un robot bimanual de forma unificada: en lugar de predecir directamente acciones continuas, trata cada episodio como una conversacion multiturno en la que el modelo elige en cada paso entre razonar en texto y actuar emitiendo tokens de accion que despues decodifica un codec aprendido.

El checkpoint publicado convierte los pesos BF16 del release original `Amazon-FAR/Ora-BF16` al formato de LeRobot, anadiendo la configuracion de politica, los procesadores (estadisticas de estado del release), el tokenizador y el codec de acciones. Esta pensado para pilotar la estacion bimanual YAM del release y para ser reentrenado en otros robots definiendo un nuevo codec de acciones.

Su relevancia actual radica en que es un ejemplo abierto (licencia Apache 2.0) de VLA de ~9,47 mil millones de parametros con razonamiento explicito en texto intercalado con la accion, lo que permite inspeccionar el plan del modelo y adaptarlo a nuevas morfologias mediante fine-tuning con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) sobre backbone Qwen3.5-9B, con codec de acciones aprendido y decodificacion de acciones por tokens |
| Parametros totales | 9.466.650.960 (~9,47 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el release publicado es BF16; el repo ocupa 19,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot) |

## Arquitectura y entrenamiento

Ora es un modelo VLA: combina un backbone de lenguaje multimodal Qwen3.5 de ~9,47 B de parametros con una cabeza de accion basada en un codec aprendido. La innovacion principal descrita en la model card es la formulacion del episodio como una conversacion multiturno: el modelo decide en cada paso si razona en texto o si emite tokens de accion, que el codec traduce a vectores de accion continuos. Este esquema permite un modo de "razonamiento" explicito (etiquetas think) intercalado con la ejecucion.

Las entradas de la politica son tres camaras RGB (`observation.images.base_0_rgb` de 3x540x960, `left_wrist_0_rgb` y `right_wrist_0_rgb` de 3x360x640) mas un vector de estado de 20 dimensiones (`observation.state`); la salida es un vector de accion de 20 dimensiones (`action`). No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El checkpoint es una conversion directa de los pesos BF16 de `Amazon-FAR/Ora-BF16` a LeRobot, sin cambios en los pesos.

## Capacidades

- Generacion de acciones de control para robot bimanual (vector de accion de 20 dimensiones) a partir de observaciones visuales y de estado.
- Razonamiento en texto intercalado con la accion: el modelo puede emitir cadenas de razonamiento (etiquetas think) antes de actuar.
- Percepcion visual multi-camara: procesa simultaneamente vista base y vistas de muneca izquierda y derecha.
- Ejecucion de episodios multiturno: mantiene el estado de la tarea a lo largo de la conversacion que representa el episodio.
- Soporte de tareas guiadas por descripcion textual (`--task="<your_task_description>"` en el rollout de LeRobot).
- Adaptabilidad a otras morfologias mediante fine-tuning y nuevo codec de acciones.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision general fuera del bucle de control: no disponible.

## Casos de uso

- Manipulacion bimanual en estacion YAM: ejecutar tareas de pick-and-place, ensamblaje o manipulacion de objetos usando las tres camaras y el estado de 20 dimensiones como entrada, con el rollout de LeRobot (`lerobot-rollout --policy.path=lerobot/ora`).
- Investigacion en VLA con razonamiento explicito: analizar las trazas de texto (etiquetas think) que el modelo genera antes de cada accion para estudiar como planifica a nivel de tarea.
- Fine-tuning en un robot propio: reentrenar la politica con `lerobot-train --policy.type=ora` sobre un dataset de demostraciones y un codec de acciones nuevo, adaptando el modelo a otra morfologia.
- Benchmarking de politicas de imitacion: usar el checkpoint como linea base BF16 de ~9,47 B en comparaciones de exito por tarea frente a otros VLA.
- Prototipado de tareas guiadas por lenguaje: lanzar el episodio con una descripcion textual de la tarea y evaluar la capacidad del modelo de seguir instrucciones abiertas.
- Educacion y formacion en robotica: servir como ejemplo reproducible de pipeline completo (grabacion de datos, entrenamiento, rollout) con el ecosistema LeRobot y hardware de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~9,47 B de parametros en BF16 el peso ronda los 19 GB, por lo que se necesita al menos una GPU de 24 GB para cargar el checkpoint completo en BF16.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encajan GPU de datacenter (A100 40/80 GB, H100) y, en el limite, RTX 4090 (24 GB) en BF16.
- Cabe en consumer GPU: previsiblemente en RTX 4090 de 24 GB en BF16; no hay datos de cuantizaciones (GGUF, int8, int4) para reducir requisitos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot y `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos VLA comparables (parametros, contexto, rendimiento o licencia) para construir una comparativa fiable. Los unicos modelos citados son el propio release base `Amazon-FAR/Ora-BF16`, del que este checkpoint es una conversion sin cambios de pesos, y el resto de politicas del ecosistema LeRobot, para las que no hay especificaciones en la busqueda.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lerobot/ora | 9,47 B | no disponible | Apache 2.0 | Checkpoint LeRobot del release BF16 |
| Amazon-FAR/Ora-BF16 | 9,47 B | no disponible | no disponible | Release original del que deriva |
| Otros VLA de LeRobot | no disponible | no disponible | no disponible | Sin datos en la informacion |

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: el exito real de la politica en tareas de robot no esta cuantificado.
- El checkpoint esta calibrado para la estacion bimanual YAM del release y para las claves de observacion exactas (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`, `observation.state` de 20 dimensiones); usarlo con otro robot exige fine-tuning y un nuevo codec de acciones.
- El vector de estado y de accion tiene 20 dimensiones fijas: morfologias con otra dimensionalidad no son compatibles sin adaptacion.
- No se han publicado datos sobre sesgos, idiomas soportados ni robustez ante cambios de iluminacion, posicion de objetos o distractores.
- Riesgo de alucinacion en las trazas de razonamiento en texto: el modelo puede generar justificaciones que no correspondan a la accion emitida; conviene validar en bucle cerrado.
- La licencia Apache 2.0 permite uso comercial, pero no hay informacion sobre los terminos del release base `Amazon-FAR/Ora-BF16` ni sobre los datos de entrenamiento.
- El repo ocupa 19,0 GB y el checkpoint es BF16; no se ofrecen versiones cuantizadas para despliegue en hardware limitado.
- No se especifica la longitud de contexto del backbone Qwen3.5-9B en esta ficha, lo que impide estimar cuantos pasos de un episodio caben en una sola ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lerobot/ora
- Release base BF16: https://huggingface.co/Amazon-FAR/Ora-BF16
- Pagina del proyecto Ora: https://ora-omni.github.io
- Guia de LeRobot para Ora: https://huggingface.co/docs/lerobot/main/en/ora
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware de LeRobot: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI de LeRobot: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
