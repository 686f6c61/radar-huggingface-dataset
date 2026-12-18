# Damirchik/pi05-aloha-mix-v1

## Resumen

pi05-aloha-mix-v1 es un modelo de politica robotica (vision-language-action) obtenido mediante fine-tuning de lerobot/pi05_base con LeRobot 0.7.0 sobre un robot bimanual estilo ALOHA de 14 articulaciones, 3 camaras y frecuencia de control de 30 Hz. Lo publica el usuario Damirchik en Hugging Face bajo la licencia Gemma y el pipeline de robotics.

El modelo resuelve el problema de generar trayectorias de accion continuas a partir de observaciones visuales y de estado articular: recibe tres imagenes RGB de 480x640, el estado actual de las 14 articulaciones y un prompt textual, y devuelve un chunk de 50 pasos de objetivos articulares absolutos. Su relevancia radica en que es un ejemplo reproducible de fine-tuning de un VLA (vision-language-action) de base abierta con LeRobot, con checkpoints intermedios cada 10 000 pasos hasta 50 000, lo que permite analizar la evolucion del entrenamiento.

El repositorio ocupa 82,9 GB en total (incluyendo los cinco checkpoints), y los pesos en fp32 del checkpoint final pesan 16,6 GB. No se dispone de informacion sobre el numero de parametros del modelo base ni sobre datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5; pesos en fp32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 imagenes 480x640 + vector de estado de 14 dimensiones + prompt) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (prompts de tarea en ingles en la model card) |
| Licencia | gemma |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo se basa en lerobot/pi05_base, un modelo de politica pi0.5 del ecosistema LeRobot, que combina entrada visual (tres camaras) y estado articular con un prompt textual para producir acciones motoras. El fine-tuning se realizo con LeRobot 0.7.0 sobre un robot ALOHA bimanual de 14 articulaciones (7 por brazo: waist, shoulder, elbow, forearm_roll, wrist_angle, wrist_rotate y gripper) con 3 camaras (cam_high, cam_left_wrist, cam_right_wrist) y control a 30 Hz.

Se publican checkpoints de los pasos 10k, 20k, 30k, 40k y 50k en las carpetas step_010000 a step_050000. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo incluye pre y post-procesadores que realizan las conversiones de observaciones crudas a objetivos absolutos, y el tokenizador esta incluido en el repositorio.

## Capacidades

- Generacion de chunks de accion: produce [1, 50, 14] objetivos articulares absolutos para los siguientes 50 pasos a 30 Hz.
- Control bimanual: maneja simultaneamente los dos brazos de un robot ALOHA de 14 articulaciones.
- Percepcion multimodal: procesa tres vistas RGB (camara superior y dos camaras de muneca) de 480x640 en float32 normalizado en [0, 1].
- Condicionamiento por lenguaje: acepta prompts de tarea en ingles, como "Pick up the green beans can and place it in the green bowl." o "Fold the cloth.".
- Integracion con LeRobot: la API PI05Policy permite cargar el checkpoint, crear pre/post-procesadores y ejecutar predict_action_chunk.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general fuera del dominio robotico ni soporte multilingue.

## Casos de uso

- Manipulacion bimanual en laboratorio: el modelo puede ejecutar tareas de pick-and-place y plegado de tela sobre un robot ALOHA real, usando las tres camaras y el estado articular como entrada y emitiendo chunks de 50 pasos a 30 Hz.
- Investigacion en aprendizaje por imitacion: los checkpoints intermedios (10k a 50k) permiten estudiar la curva de aprendizaje y comparar el rendimiento entre etapas de entrenamiento.
- Evaluacion de politicas VLA: sirve como referencia para comparar el fine-tuning de pi05_base con LeRobot 0.7.0 frente a otras configuraciones o datasets.
- Prototipado de pipelines de robotica: la API de LeRobot con pre/post-procesadores integrados facilita conectar el modelo a un bucle de control sin escribir conversiones manuales de observaciones y acciones.
- Simulacion y gemelo digital: al aceptar observaciones sinteticas con el mismo formato ([1, 3, 480, 640] y estado de 14 dimensiones), puede probarse en entornos simulados antes de desplegar en hardware.
- Benchmark de tareas de plegado y recogida de objetos: los dos prompts documentados permiten reproducir experimentos concretos de manipulacion y medir tasas de exito.
- Base para nuevos fine-tunings: al estar bajo licencia Gemma y con el formato LeRobot, puede reentrenarse para otras tareas o configuraciones de robot con 14 articulaciones y 3 camaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 16,6 GB, por lo que se necesita al menos ~18-20 GB de VRAM para cargar el checkpoint final junto con las activaciones de las tres imagenes de 480x640.
- GPU recomendadas: A100, H100 o GPUs de 24 GB o mas (RTX 3090, RTX 4090) para inferencia en fp32.
- Cabe en GPU de consumo: si, en RTX 3090 o RTX 4090 de 24 GB en fp32; en GPUs de 16 GB requeriria cuantizacion, que no esta documentada en la informacion disponible.
- Opciones de despliegue: la model card documenta el uso mediante la libreria LeRobot (pip install "lerobot[pi]==0.7.0") con PI05Policy y make_pre_post_processors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo genera chunks de 50 pasos a 30 Hz, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Damirchik/pi05-aloha-mix-v1 | no disponible | no disponible | no disponible | gemma | Hugging Face, 0 descargas, 0 likes |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo esta especializado en un robot ALOHA bimanual de 14 articulaciones y 3 camaras; no es un modelo de proposito general y no funcionara fuera de esa configuracion sin reentrenamiento.
- Solo se documentan dos prompts de tarea en ingles; el comportamiento ante otras instrucciones no esta verificado.
- No se han publicado benchmarks ni tasas de exito, por lo que el rendimiento real en hardware es desconocido.
- Los pesos estan en fp32 (16,6 GB), lo que limita el despliegue en GPUs de menos de 20 GB; no hay cuantizaciones oficiales.
- La licencia es Gemma, con las restricciones de uso comercial y redistribucion que establece dicha licencia; es necesario revisar sus terminos antes de uso en produccion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validacion por la comunidad.
- No se documentan sesgos, riesgos de alucinacion en el sentido textual (el modelo emite acciones, no texto libre) ni limitaciones de contexto mas alla de las entradas especificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Damirchik/pi05-aloha-mix-v1
- Modelo base: https://huggingface.co/lerobot/pi05_base
- LeRobot (libreria): https://github.com/huggingface/lerobot
