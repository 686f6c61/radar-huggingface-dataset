# jimmytyt28/rc-smolvla-v1-plain-10k

## Resumen

rc-smolvla-v1-plain-10k es un checkpoint de política robótica (vision-language-action, VLA) obtenido mediante fine-tuning de `lerobot/smolvla_base` con la librería LeRobot 0.7.0. Lo publica el usuario jimmytyt28 en el contexto del hackathon Reality Check, sobre un entorno físico concreto: un brazo UR12e equipado con pinza Robotiq 2F-140. El checkpoint corresponde al paso 10.000 de entrenamiento y se distribuye como un repositorio autocontenido de 2,9 GB que incluye tanto la política ajustada como el modelo VLM base.

El modelo resuelve el problema de mapear observaciones multimodales (tres cámaras y el estado de las articulaciones) más una instrucción en lenguaje natural a una secuencia de comandos de actuación sobre el robot. Su relevancia es acotada: no es un modelo de propósito general, sino una política especializada para una tarea y un hardware concretos, útil como referencia reproducible de un pipeline SmolVLA entrenado de extremo a extremo con LeRobot.

Arquitectura y tamaño: el componente lingüístico-visual es SmolVLM2-500M-Video-Instruct (unos 500 millones de parámetros) fijado en un commit concreto, sobre el que SmolVLA añade la cabeza de acción. La ventana de contexto, los idiomas y los detalles del dataset de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLA basado en SmolVLM2-500M-Video-Instruct + cabeza de acción) |
| Parametros totales | no disponible (VLM base de ~500 M; total de la política no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio LeRobot, 2,9 GB) |

## Arquitectura y entrenamiento

SmolVLA combina un backbone vision-language SmolVLM2-500M-Video-Instruct con una cabeza que genera acciones motoras. La entrada son tres flujos de imagen de 360x640 píxeles en coma flotante normalizada a [0,1] (cámaras izquierda, derecha y de muñeca), un vector de estado de 7 dimensiones (6 articulaciones del UR en radianes más la apertura de la pinza) y una cadena de instrucción de tarea. La salida es un bloque de 50 acciones (`chunk_size` 50), cada una de 7 valores que representan objetivos absolutos de articulación en radianes más el comando de pinza (el valor de "abrir" ronda 0,8).

El entrenamiento es un fine-tuning supervisado de `lerobot/smolvla_base` con LeRobot 0.7.0 durante 10.000 pasos. La model card no documenta el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; tampoco enlaza un registro de W&B (aparece como "n/a"). El VLM se fija en el commit `4cde9d208e19519c36917aa170fffc7e381aa0ad` y se distribuye junto a la política para permitir una carga totalmente offline.

## Capacidades

- Control robótico de manipulación: genera trayectorias de articulaciones y comandos de pinza para el UR12e con Robotiq 2F-140.
- Fusión multimodal de tres vistas de cámara más el estado propioceptivo del robot.
- Seguimiento de instrucciones de tarea en lenguaje natural (cadena `task`).
- Predicción de acciones en bloques de 50 pasos (action chunking).
- Inferencia offline: el repositorio incluye política y VLM, sin dependencia de descargas externas.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general, audio ni modo de pensamiento; es una política de acción, no un asistente.

## Casos de uso

- Reproducción de experimentos SmolVLA: cargar `/weights/policy` con `SmolVLAPolicy.from_pretrained` para replicar el checkpoint de 10.000 pasos en un UR12e con Robotiq 2F-140, útil como línea base en investigación de VLA.
- Evaluación comparativa de checkpoints: servir como referencia "plain-10k" frente a otras variantes del mismo autor en el hackathon Reality Check.
- Desarrollo de pipelines de manipulación con LeRobot: integrar la política como nodo de control dentro de un bucle de inferencia que alimente las tres cámaras y el estado articular.
- Prototipado de tareas de pick-and-place: usar la instrucción de tarea para dirigir la pinza hacia objetos y validar el comportamiento de agarre con el comando de apertura.
- Docencia y formación en robótica: estudiar de extremo a extremo un caso real de fine-tuning de un VLA pequeño (500 M de parámetros) con datos propios.
- Despliegue en entornos aislados: al ser totalmente offline y pesar 2,9 GB, puede ejecutarse en estaciones de trabajo sin conexión a internet.
- Base para nuevo fine-tuning: partir de este checkpoint como inicialización para adaptarlo a otra tarea o a otro robot con LeRobot 0.7.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo pesa 2,9 GB y el VLM base tiene ~500 M de parámetros, por lo que la inferencia en precisión completa debería caber en GPUs de consumo con 8-12 GB, aunque el autor no lo confirma.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3090/4090 o una A100/H100 serían holgadas; una GPU de 8 GB podría ser suficiente en fp16.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del VLM, pero sin confirmación oficial.
- Opciones de despliegue: LeRobot 0.7.0 con `SmolVLAPolicy.from_pretrained("/weights/policy")`; requiere el VLM local en `/weights/vlm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de acción).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-smolvla-v1-plain-10k | VLM ~500 M + cabeza | no disponible | Manipulación UR12e | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | VLM ~500 M + cabeza | no disponible | VLA base general | Apache-2.0 | Hugging Face |
| Otros VLA de manipulación (p. ej. OpenVLA, π0) | no disponible en esta ficha | no disponible | Manipulación general | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base del que deriva.

## Limitaciones y advertencias

- Especialización extrema: entrenado para un robot concreto (UR12e + Robotiq 2F-140); no es transferible sin nuevo fine-tuning.
- Sin datos de evaluación: no hay benchmarks, métricas de éxito ni registro de W&B, por lo que se desconoce su fiabilidad real.
- Dataset no documentado: se desconoce el número de episodios, la diversidad de escenas y las condiciones de captura, lo que impide estimar sesgos.
- Riesgo de sobreajuste al entorno de entrenamiento y de comportamiento errático fuera de la distribución de las cámaras o del estado articular.
- Entradas rígidas: exige tres imágenes de 360x640 y un vector de estado de 7 dimensiones; cualquier desviación de formato puede romper la inferencia.
- Idiomas no declarados: no se garantiza el comportamiento ante instrucciones en castellano u otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad de validar la seguridad física del robot recae en el integrador.
- Checkpoint de hackathon: sin mantenimiento ni versionado posteriores garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimmytyt28/rc-smolvla-v1-plain-10k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- VLM base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
