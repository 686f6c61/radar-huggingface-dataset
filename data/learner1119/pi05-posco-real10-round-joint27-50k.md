# learner1119/pi05-posco-real10-round-joint27-50k

## Resumen

El modelo `pi05-posco-real10-round-joint27-50k` es una política robótica de una sola tarea (one-task policy) publicada por el usuario `learner1119` en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Pi0.5 de Physical Intelligence, cargado a través de la implementación `pi05` de LeRobot 0.4.4 (`lerobot/pi05_base`). La tarea concreta que aprende es manipular un objeto denominado "round saggar" (un recipiente redondo) con el brazo y la mano izquierdos, depositándolo sobre la bandeja izquierda, a partir de datos de teleoperación reales grabados en una célula de trabajo POSCO (FFW SH5).

El modelo está entrenado sobre las episodios "round" del dataset `learner1119/261209-POSCO-merge-10fps-sim-text` a 10 fps, excluyendo 8 episodios reservados (uno de cada diez) para seleccionar el checkpoint según el error de acción. La representación de estado y acción es conjunta de 27 dimensiones (`joint27`): 7 articulaciones del brazo operativo más 20 de la mano operativa, con objetivos articulares absolutos.

El repositorio pesa 7,5 GB en formato safetensors y contiene checkpoints cada 10 000 pasos hasta los 50 000, empaquetados como carpetas `pretrained_model` de LeRobot. Es un artefacto de investigación orientado a reproducir una política de manipulación concreta, no un modelo de propósito general: no hay información publicada sobre licencia, idiomas ni benchmarks estándar de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pi0.5 (vision-language-action, implementación `pi05` de LeRobot 0.4.4) sobre `lerobot/pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `pretrained_model` de LeRobot con pre/post-procesadores) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la política Pi0.5 de Physical Intelligence implementada en LeRobot 0.4.4. Pi0.5 es una arquitectura vision-language-action que combina un backbone de visión-lenguaje con un cabezal de acciones; en este caso se ha ajustado para producir chunks de 30 acciones articulares absolutas. La entrada de estado y acción es un vector `joint27` (7 articulaciones del brazo izquierdo más 20 de la mano izquierda), y el modelo consume imágenes de dos cámaras: la cámara de cabeza y la cámara de muñeca del brazo operativo.

El entrenamiento se realizó sobre los episodios "round" del dataset `learner1119/261209-POSCO-merge-10fps-sim-text` a 10 fps, restando 8 episodios reservados (uno de cada diez) para seleccionar el checkpoint por error de acción. Los hiperparámetros documentados son: normalización por cuantiles, batch de 32, tasa de aprendizaje 2,5e-5 con decaimiento coseno durante 50 000 pasos, precisión bf16, estado/acción rellenados a 32 dimensiones, tokenizer de 200 y semilla 42. Se guardó un checkpoint cada 10 000 pasos y el entrenamiento se ejecutó en una única NVIDIA B200. No se documenta el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Manipulación robótica de una sola tarea: coger el "round saggar" con el brazo y la mano izquierdos y colocarlo sobre la bandeja izquierda.
- Control de 27 articulaciones (7 del brazo más 20 de la mano) mediante objetivos articulares absolutos.
- Generación de chunks de acción de 30 pasos para control a 10 fps.
- Percepción multimodal a partir de dos cámaras (cabeza y muñeca).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modo thinking.

## Casos de uso

- Automatización de una celda de manipulación POSCO: el modelo reproduce la secuencia de recogida y depósito del round saggar en la bandeja izquierda, adecuado porque está entrenado exactamente sobre esa tarea y esa configuración de cámaras.
- Investigación en imitación de políticas VLA: sirve como referencia de ajuste fino de Pi0.5 sobre datos de teleoperación reales, con hiperparámetros y checkpoints documentados para reproducir experimentos.
- Evaluación de selección de checkpoint por error de acción: los checkpoints cada 10 000 pasos y los 8 episodios reservados permiten estudiar la curva de error de acción frente al número de pasos.
- Benchmark interno de manipulación con mano diestra de 20 articulaciones: el vector `joint27` permite medir el rendimiento de políticas que controlan manos articuladas complejas.
- Prototipado de pipelines LeRobot: al estar empaquetado como `pretrained_model` de LeRobot 0.4.4, se puede cargar con sus pre/post-procesadores en flujos de evaluación y despliegue de LeRobot.
- Estudio de robustez ante variaciones de iluminación o posición de la bandeja: al ser una política de una sola tarea, es útil para analizar la generalización limitada de políticas especializadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que los 8 episodios reservados se usaron para elegir el checkpoint por error de acción, sin reportar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 7,5 GB en safetensors, por lo que una GPU con al menos 16 GB de VRAM debería poder cargar los pesos en bf16, aunque el backbone Pi0.5 completo puede requerir más.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se recomienda una GPU de datacenter (A100, H100, B200) por el tamaño del backbone VLA.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) si se carga en bf16 y se ejecuta solo la política; no confirmado por el autor.
- Opciones de despliegue: LeRobot 0.4.4 (carga como `pretrained_model` con sus pre/post-procesadores); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política VLA.
- Latencia y throughput: no disponibles; el control opera a 10 fps con chunks de 30 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-posco-real10-round-joint27-50k | no disponible | no disponible | Una tarea de manipulación POSCO | no disponible | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | Política VLA base Pi0.5 | no disponible | Hugging Face (modelo base) |
| Otras políticas Pi0.5 ajustadas | no disponible | no disponible | Tareas específicas | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de cámara distintas de las del entrenamiento.
- Sesgos conocidos: no documentados; al entrenarse sobre un único operador y una única célula POSCO, puede heredar sesgos de esa configuración.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede generar acciones incorrectas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; el modelo no es de lenguaje general.
- Restricciones de licencia: la licencia no está indicada, lo que impide confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- Caveat de producción: requiere LeRobot 0.4.4 y los pre/post-procesadores originales; usar los pesos sin ellos puede producir acciones inválidas.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/pi05-posco-real10-round-joint27-50k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot: https://github.com/huggingface/lerobot
- Physical Intelligence (Pi0.5): https://www.physicalintelligence.company/
