# hums1207/smolvla_policy

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores mediante imitacion a partir de observaciones visuales y del estado de las articulaciones. Este repositorio concreto, `hums1207/smolvla_policy`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 36 episodios grabados con un robot dual SO-102, orientado a la tarea de pasar un rodillo quitapelusas sobre una camisa y doblar las mangas.

El modelo resuelve el problema de la politica de control extremo a extremo en robotica de manipulacion: en lugar de programar trayectorias a mano, la politica consume tres flujos de camara a 256x256 y un vector de estado de 6 dimensiones, y emite directamente un vector de accion de 14 dimensiones a 30 FPS. Su relevancia radica en que demuestra que un VLA de apenas 450 millones de parametros puede entrenarse y desplegarse en hardware de consumo, abaratando el ciclo de prototipado en robotica de imitacion.

El modelo pertenece a la familia SmolVLA descrita en el articulo arXiv 2506.01844, con licencia Apache 2.0 y pesos en formato safetensors compatibles con la libreria LeRobot. Es un ajuste fino muy especializado: la tarea concreta esta definida en el dataset de entrenamiento y el modelo no es un asistente general, sino una politica de control para un robot y una tarea determinados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta de la familia SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | dual_so102_client (dos brazos SO-102) |
| Camaras de entrada | cam_top, cam_wrist_left, cam_wrist_right |
| Entrada de estado | observation.state, forma (6,) |
| Entrada visual | 3 imagenes de (3, 256, 256) |
| Salida de accion | action, forma (14,) |
| Dataset de entrenamiento | hums1207/organize_cloth (36 episodios, 72.357 frames, 30 FPS) |
| Tarea entrenada | "Roll the lint roller over the shirt and fold the sleeves." |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.0 |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a SmolVLA, un modelo de vision-lenguaje-accion compacto que combina un codificador visual, un codificador de instrucciones en lenguaje natural y un cabezal de politica que produce acciones continuas. El modelo procesa tres vistas de camara y el estado de las articulaciones, y genera un vector de accion de 14 dimensiones que corresponde a las dos extremidades del robot dual SO-102. El articulo de referencia (arXiv 2506.01844) describe el diseno orientado a reducir coste computacional manteniendo rendimiento competitivo, con despliegue viable en hardware de consumo.

El ajuste fino se realizo con LeRobot 0.6.0 sobre el dataset `hums1207/organize_cloth`: 36 episodios de demostracion, 72.357 frames a 30 FPS, con la instruccion de tarea "Roll the lint roller over the shirt and fold the sleeves". Se entrenaron 20.000 pasos con batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refuerzo; el paradigma es imitacion supervisada sobre demostraciones. Tampoco se detalla la composicion exacta del dataset de preentrenamiento del modelo base.

## Capacidades

- Control robotico de manipulacion bimanual: genera acciones continuas de 14 dimensiones para un robot dual SO-102 a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: integra tres flujos de imagen de 256x256 (vista superior y dos munecas) para condicionar la accion.
- Seguimiento de instrucciones en lenguaje natural: la tarea se especifica mediante un prompt de texto ("Roll the lint roller over the shirt and fold the sleeves.").
- Ejecucion de tareas de manipulacion de tejidos: pasar un rodillo quitapelusas y doblar mangas de una camisa.
- Inferencia en tiempo real a 30 FPS, coherente con la frecuencia de grabacion del dataset.
- Despliegue mediante la CLI `lerobot-rollout` con estrategia base para ejecucion sin grabacion de episodios.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento conversacional: es una politica de control, no un asistente.
- Capacidades multilingues: no disponibles; la instruccion de tarea esta en ingles y no se documenta soporte de otros idiomas.

## Casos de uso

- Automatizacion de tareas de cuidado textil en laboratorio: el modelo ejecuta la secuencia de pasar el rodillo y doblar mangas sobre una camisa, adecuado para prototipos de robotica domestica donde se quiere validar una politica de imitacion antes de escalar a produccion.
- Investigacion en robotica de imitacion: sirve como punto de partida reproducible (20.000 pasos, hiperparametros documentados) para estudiar el efecto de la cantidad de datos y la configuracion de entrenamiento en tareas de manipulacion de tejidos.
- Base para ajuste fino en tareas similares: al derivar de `lerobot/smolvla_base`, se puede reentrenar con el comando `lerobot-train` sobre nuevos datasets de manipulacion bimanual con el mismo esquema de camaras y estado.
- Despliegue en hardware de consumo: con 450 millones de parametros y 0,9 GB de pesos, es viable ejecutar la politica en una estacion de trabajo con GPU de gama media para pruebas de laboratorio.
- Evaluacion de pipelines LeRobot: el repositorio incluye los comandos exactos de rollout y entrenamiento, lo que lo convierte en un caso de prueba para validar la version 0.6.0 de la libreria y el flujo de datos de tres camaras.
- Docencia y demostraciones: permite mostrar de extremo a extremo el ciclo de grabacion de datos, entrenamiento de politica y ejecucion en robot real con un coste computacional bajo.
- Benchmarking interno de politicas VLA: util como referencia cuantitativa (parametros, frames, pasos) al comparar variantes de SmolVLA en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet.").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros y pesos safetensors de 0,9 GB, la inferencia en precision nativa requiere del orden de 1-2 GB de VRAM, mas el coste de los tres flujos de camara a 256x256.
- GPU recomendadas: no documentadas en la informacion disponible; el articulo de SmolVLA indica despliegue en hardware de consumo, por lo que una RTX 3060 o superior seria suficiente en principio.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base ("can be deployed on consumer-grade hardware").
- Opciones de despliegue: LeRobot 0.6.0 mediante `lerobot-rollout` (estrategia base) y `lerobot-train` para reentrenamiento; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponibles; la frecuencia de operacion del dataset es de 30 FPS, lo que marca el objetivo de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hums1207/smolvla_policy | 450.046.176 | no disponible | Politica VLA para dual SO-102, tarea de doblar camisa | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | Modelo base VLA de SmolVLA, ajustable a multiples tareas | no disponible | Hugging Face |
| Otros VLA de robotica (p. ej. familias OpenVLA o pi0) | no disponible | no disponible | Politicas VLA generales | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de alternativas de la misma categoria. No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Especializacion extrema: la politica esta entrenada unicamente para la tarea "Roll the lint roller over the shirt and fold the sleeves" sobre un robot dual SO-102; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Dataset muy reducido: 36 episodios y 72.357 frames, lo que limita la robustez frente a variaciones de posicion de objetos, iluminacion o distracciones.
- Sin evaluacion publicada: no hay tasas de exito ni resultados de benchmarks, por lo que el rendimiento real en produccion es desconocido.
- Dependencia de hardware concreto: requiere el robot dual_so102_client y las tres camaras con los nombres exactos de observacion (cam_top, cam_wrist_left, cam_wrist_right); cualquier cambio en la configuracion invalida la politica.
- Sin soporte conversacional ni de herramientas: no es un modelo de lenguaje; no admite tool calling, agentes ni razonamiento multi-paso.
- Idiomas: no se documenta soporte multilingue; la instruccion de tarea esta en ingles.
- Riesgo de sobreajuste y alucinacion de acciones: al ser imitacion supervisada con pocos episodios, puede generar trayectorias incorrectas ante estados no vistos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye tal cual.
- Sin cuantizaciones documentadas: no se dispone de versiones GGUF ni de otros formatos optimizados para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hums1207/smolvla_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/hums1207/organize_cloth
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hums1207/organize_cloth
