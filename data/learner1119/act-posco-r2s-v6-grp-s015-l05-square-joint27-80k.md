# learner1119/act-posco-r2s-v6-grp-s015-l05-square-joint27-80k

## Resumen

El modelo `act-posco-r2s-v6-grp-s015-l05-square-joint27-80k` es una política de imitación de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y su cometido es controlar un brazo robótico y una mano diestra para realizar una tarea concreta: coger con el brazo y la mano derechos el saggar cuadrado (una bandeja cerámica refractaria) y depositarlo sobre la bandeja derecha. No es un modelo de lenguaje ni un modelo de propósito general: es un checkpoint de robótica manipulativa, con pesos y estadísticas de normalización empaquetados en un único `model.pt`.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, un tamaño de 0,6 GB y una model card muy breve centrada en la receta de datos y el entrenamiento. No hay información sobre licencia, idiomas, pipeline ni benchmarks. La ficha describe, por tanto, lo que la model card declara explícitamente y marca como "no disponible" todo lo que no consta, sin inferir datos.

La arquitectura subyacente es ACT con *chunking* de acciones (30 pasos por chunk), normalización media/desviación típica, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32 e imágenes de 192 x 336 píxeles procedentes de dos cámaras (cabeza y muñeca en render de MuJoCo). El entrenamiento se hizo con semilla 42 durante 80.000 pasos, guardando un checkpoint cada 10.000, en una NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; chunk de acciones de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política robótica, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint `checkpoint-<step>/model.pt` con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (imágenes de las cámaras de cabeza y muñeca, más el estado articular) a secuencias de acciones futuras, prediciendo un *chunk* de 30 pasos de forma conjunta en lugar de una acción por paso; esto reduce el error de acumulación y suaviza la política. La acción y el estado se representan como `joint27`: 7 articulaciones del brazo de trabajo más 20 articulaciones de la mano de trabajo, con objetivos articulares absolutos. La normalización de entradas y salidas es media/desviación típica y las imágenes se redimensionan a 192 x 336.

Los datos provienen de `MP_MuJoCo_GRP v6`: los episodios de la política MP v6 ejecutados con una banda de trayectoria aleatoria gaussiana alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 0,5 s, con banda lejana y banda cercana al agarre). La etiqueta de cada paso es el comando efectivamente ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el saggar recogido en el marco del brazo, y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl real_episode`). Se reservan 10 layouts reales por tarea para evaluación. El entrenamiento usó AdamW con tasa 5e-5, batch 32, semilla 42, 80.000 pasos y una NVIDIA B200.

## Capacidades

- Manipulación robótica de una sola tarea: agarrar el saggar cuadrado con brazo y mano derechos y colocarlo en la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (7 del brazo más 20 de la mano).
- Predicción de chunks de 30 acciones consecutivas a partir de observaciones visuales y de estado.
- Uso de dos vistas de cámara: cabeza y muñeca de trabajo (render de MuJoCo).
- Robustez ante variación de trayectoria: entrenado con una banda gaussiana alrededor de la ruta planificada (sigma 0,15 rad).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: es una política visuomotora, no un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de manipulación en entorno simulado MuJoCo: el checkpoint se carga en LeRobot 0.4.4 y se ejecuta en bucle cerrado sobre las observaciones de las cámaras de cabeza y muñeca para recoger y colocar el saggar cuadrado.
- Evaluación de políticas de imitación en investigación: sirve como referencia de una política ACT entrenada con aumento de datos por banda gaussiana, útil para comparar contra variantes sin aumento o con otros valores de sigma.
- Prueba de generalización a layouts no vistos: los 10 layouts reales reservados por tarea permiten medir la tasa de éxito fuera de distribución.
- Generación de datos sintéticos de manipulación: al ejecutarse en MuJoCo, las trayectorias producidas pueden servir para aumentar el conjunto de entrenamiento de otras políticas.
- Estudio de representación articular `joint27`: útil para analizar cómo una política ACT distribuye el control entre brazo y mano de 20 articulaciones en una tarea de agarre y colocación.
- Docencia y reproducción de experimentos: el script `posco_act_task_train.py` y los checkpoints cada 10.000 pasos permiten reproducir curvas de aprendizaje y analizar la evolución de la política.
- Integración como componente de un pipeline mayor de robótica: puede combinarse con un planificador de alto nivel que seleccione la tarea y con un controlador de bajo nivel que ejecute las acciones articulares absolutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo, pero no se ha publicado una medición.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifica hardware.
- ¿Cabe en GPU de consumo? Muy probablemente sí por el tamaño del checkpoint, pero no está confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-grp-s015-l05-square-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT de LeRobot | ACT | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas de imitación alternativas (Diffusion Policy, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas ni objetos fuera del saggar cuadrado y la bandeja derecha.
- Entrenado principalmente sobre datos simulados en MuJoCo; el salto a un robot real (sim-to-real) no está validado en la información disponible.
- La model card no declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- Sin información sobre sesgos, pero al ser una política entrenada con layouts concretos puede heredar sesgos de esos layouts y de la distribución de la banda gaussiana (sigma 0,15 rad).
- Riesgo de fallo fuera de la distribución de trayectorias cubierta por la banda de entrenamiento.
- El checkpoint depende de la versión LeRobot 0.4.4 y del formato `model.pt` con estadísticas de normalización; cambios de versión pueden romper la carga.
- No hay métricas publicadas de tasa de éxito, por lo que no puede evaluarse su rendimiento en producción.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso o validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-s015-l05-square-joint27-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- Configuración de layouts citada: `layout_real_v6.json` (sha256 `961b7a1b...`, no se proporciona URL)
- Paper de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
