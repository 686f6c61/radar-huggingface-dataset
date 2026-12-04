# ac976/curious-vla-smolvla

## Resumen

curious-vla-smolvla es un conjunto de checkpoints de ajuste fino (fine-tuning) del modelo SmolVLA de LeRobot, un modelo de visión-lenguaje-acción (VLA) de 450 millones de parámetros orientado al control robótico. Lo publica el autor ac976 como parte del proyecto académico «Does the Source of Exploration Data Matter for Fine-Tuning a Small VLA?» del curso CMPE 249 de la Universidad Estatal de San José (SJSU, otoño de 2026). El objetivo del trabajo es medir empíricamente cómo afecta al rendimiento final la procedencia de los datos de exploración añadidos al conjunto de demostraciones.

El modelo parte de `lerobot/smolvla_base` y se ajusta durante 20.000 pasos (batch de 32) sobre 40 demostraciones por tarea del dataset `HuggingFaceVLA/libero`, concretamente las tareas 0 y 1 de LIBERO-Object. Se generan cuatro variantes según la mezcla de datos: solo demostraciones, demostraciones más 5.000 pasos de exploración aleatoria, más exploración basada en ICM (Intrinsic Curiosity Module) y más exploración ICM con calentamiento de 150.000 pasos.

La relevancia del artefacto es doble: por un lado ofrece checkpoints reproducibles sobre un benchmark de manipulación robótica estándar; por otro, documenta una comparación controlada (una semilla por checkpoint, medias sobre diez semillas en el artículo asociado) que sugiere que añadir datos de exploración no mejora necesariamente el rendimiento frente a entrenar solo con demostraciones, al menos en este régimen de pocas demostraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA; VLM congelado durante el fine-tuning |
| Parametros totales | 450 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot `pretrained_model`) |
| Tarea | Manipulacion robotica, LIBERO-Object tareas 0 y 1 |
| Modelo base | lerobot/smolvla_base |
| Tamano del repositorio | 3,6 GB |
| Pasos de entrenamiento | 20.000 (batch 32, semilla 0) |
| Datos de entrenamiento | 40 demostraciones por tarea de HuggingFaceVLA/libero |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA de LeRobot, un VLA compacto de 450 millones de parámetros que combina un modelo de visión-lenguaje con un cabezal de acciones. En este ajuste fino el VLM permanece congelado y solo se adapta la parte correspondiente a la política de acciones, lo que reduce el coste computacional del entrenamiento y el riesgo de olvido catastrófico en las capacidades visuales y lingüísticas.

El entrenamiento se realiza sobre el dataset `HuggingFaceVLA/libero`, usando las tareas 0 y 1 de LIBERO-Object con 40 demostraciones por tarea. Se generan cuatro checkpoints según la composición del conjunto de datos: solo demostraciones; demostraciones más 5.000 pasos de exploración aleatoria (50 % de los fotogramas); demostraciones más 5.000 pasos de exploración ICM; y demostraciones más 5.000 pasos de exploración ICM con un calentamiento de 150.000 pasos. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de acciones motoras para manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Ejecución de tareas de LIBERO-Object (manipulación de objetos sobre mesa) en entornos simulados.
- Control con replanificación periódica: la evaluación oficial replanifica cada 10 acciones.
- Ajuste fino eficiente sobre un VLM congelado, lo que permite adaptar la política con pocas demostraciones (40 por tarea).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Soporte de evaluación reproducible mediante `lerobot-eval` y ficheros `eval_info_nas10.json`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en aprendizaje por imitación: comparar el efecto de distintas fuentes de datos de exploración sobre el rendimiento de un VLA pequeño, usando los cuatro checkpoints como línea base reproducible.
- Reproducción de experimentos académicos: el repositorio incluye instrucciones exactas de evaluación (`lerobot-eval`) y ficheros de resultados, lo que facilita replicar las cifras publicadas.
- Prototipado de políticas robóticas de bajo coste: al tener 450 millones de parámetros y el VLM congelado, el ajuste fino es asequible en hardware modesto para equipos que trabajan con LIBERO.
- Evaluación comparativa de algoritmos de exploración: los checkpoints con exploración aleatoria, ICM e ICM con calentamiento permiten aislar el impacto de cada estrategia.
- Docencia y formación: el proyecto procede de un curso universitario y sirve como ejemplo completo de flujo de trabajo con LeRobot, desde el dataset hasta la evaluación.
- Desarrollo de pipelines de evaluación robótica: los ficheros `eval_info_nas10.json` y los comandos de evaluación sirven como plantilla para automatizar pruebas de políticas en simulación.
- Base para experimentos de ablación: al variar únicamente la mezcla de datos y mantener semilla, pasos y batch, el conjunto es adecuado para estudiar sensibilidad a hiperparámetros de datos.

## Benchmarks y rendimiento

Resultados de éxito publicados en la model card (100 rollouts, replanificación cada 10 acciones, semilla 0):

| Checkpoint | Datos de entrenamiento | Éxito (1 semilla) | Media (10 semillas) |
|---|---|---:|---:|
| `demos_libero_object_tasks0-1_n40_s0` | solo demostraciones | 93 % | 90,1 % |
| `mix-random-5000_libero_object_tasks0-1_n40_s0` | demos + 5k pasos aleatorios | 88 % | 83,6 % |
| `mix-icm-5000_libero_object_tasks0-1_n40_s0` | demos + 5k pasos ICM | 81 % | 87,6 % |
| `mix-icmw-5000_libero_object_tasks0-1_n40_s0` | demos + 5k pasos ICM con calentamiento de 150k | 78 % | 78,8 % |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (precisión de entrenamiento no indicada) el modelo es ligero, del orden de unos pocos GB en FP16/BF16.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU consumer de gama media-alta debería ser suficiente para inferencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 450 millones de parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-eval`) para evaluación en simulación LIBERO; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican directamente a un VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curious-vla-smolvla | 450 M | no disponible | VLA, LIBERO-Object | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | 450 M | no disponible | VLA base | no disponible en la informacion | Hugging Face (LeRobot) |
| Otros VLA de la familia LIBERO | no disponible | no disponible | Manipulacion robotica | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El alcance es muy acotado: solo se han ajustado las tareas 0 y 1 de LIBERO-Object; no hay evidencia de generalización a otras tareas, entornos o robots.
- Los resultados por checkpoint corresponden a una única semilla; las medias sobre diez semillas del artículo difieren de forma apreciable (por ejemplo, 93 % frente a 90,1 % en el caso de solo demostraciones), por lo que las cifras individuales no deben tomarse como concluyentes.
- El modelo se entrena y evalúa en simulación (LIBERO); el rendimiento en un robot físico no está documentado.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe; al ser un VLA, el riesgo principal es la ejecución de acciones incorrectas en el entorno.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/smolvla_base` debe verificarse por separado antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación externa de la comunidad.
- No se especifican requisitos de hardware, cuantizaciones ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ac976/curious-vla-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceVLA/libero
- Código del proyecto: https://github.com/AaronChandler976/curious-vla
- Vídeo del proyecto: https://youtu.be/jtddSRc75LY
