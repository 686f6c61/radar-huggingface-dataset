# LRA1/smolvla_cube_picknplace

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta, `LRA1/smolvla_cube_picknplace`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de 74 episodios y 59.491 fotogramas grabados a 30 FPS, orientado a la tarea especifica "Pick up the red cube" sobre un robot de tipo `so100`.

El modelo resuelve el problema de la politica de imitacion visomotora: dado un estado de articulaciones de 6 dimensiones y tres camaras de 256x256, predice una accion de 6 dimensiones. Su relevancia radica en que SmolVLA esta disenado para ejecutarse en hardware de consumo, lo que rebaja la barrera de entrada para experimentar con politicas VLA sin necesidad de infraestructura de datacenter.

Con 450 millones de parametros y pesos en formato safetensors, este checkpoint es un ejemplo de ajuste fino de proposito especifico: no es un modelo generalista, sino una politica entrenada para una unica tarea de picking sobre un robot concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, segun el paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se define en ingles: "Pick up the red cube") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so100 |
| Camaras | camera1, camera2, camera3 (3x256x256) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Tamano del repositorio | 0.9 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina percepcion visual, comprension del lenguaje y generacion de acciones motoras en un unico modelo. La politica consume tres imagenes de camara de 256x256 píxeles y un vector de estado de 6 dimensiones, y produce un vector de accion de 6 dimensiones. El modelo base fue preentrenado por Hugging Face y este checkpoint se obtiene por ajuste fino supervisado (imitacion) sobre datos propios.

El entrenamiento se realizo con LeRobot 0.6.2 durante 45.000 pasos, con tamano de lote 4, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 1000. El conjunto de datos contiene 74 episodios y 59.491 fotogramas a 30 FPS de la tarea "Pick up the red cube". No se especifica en la informacion disponible si hubo RLHF, DPO ni detalles sobre la composicion del corpus de preentrenamiento del modelo base.

## Capacidades

- Control visomotor de un robot manipulador so100 mediante prediccion de acciones de 6 dimensiones.
- Percepcion multimodal: procesa tres flujos de camara simultaneos de 256x256 junto con el estado de articulaciones.
- Ejecucion de una tarea de picking de un cubo rojo guiada por instruccion de lenguaje natural.
- Inferencia en hardware de consumo, segun las caracteristicas de la familia SmolVLA.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni thinking mode en la informacion disponible.

## Casos de uso

- Pick-and-place de un cubo rojo en un robot so100: es el uso directo para el que fue entrenado; se lanza con `lerobot-rollout` pasando `--policy.path=LRA1/smolvla_cube_picknplace` y la tarea "Pick up the red cube".
- Prototipado rapido de politicas de imitacion: sirve como referencia de como ajustar `lerobot/smolvla_base` sobre un dataset propio con `lerobot-train`, util para equipos que quieran replicar el flujo con sus propios objetos.
- Validacion de pipelines de grabacion de datos: el dataset asociado (74 episodios, 59.491 fotogramas a 30 FPS) permite comprobar el proceso completo de captura, entrenamiento y despliegue.
- Docencia y laboratorio de robotica: al ejecutarse en hardware de consumo, es adecuado para practicas de aprendizaje por imitacion sin GPU de datacenter.
- Benchmark interno de referencia: como politica de una sola tarea, sirve de linea base para comparar nuevas politicas sobre el mismo robot y entorno.
- Demostraciones de VLA en ferias o presentaciones: la tarea acotada y el modelo ligero facilitan montajes reproducibles de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros y pesos safetensors, la huella en memoria es reducida y compatible con GPU de consumo, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible; la familia SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion de la familia SmolVLA, aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LRA1/smolvla_cube_picknplace | 450 M | no disponible | Pick de cubo rojo en so100 | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | Politica VLA base, ajustable | no disponible en esta ficha | Hugging Face |
| Alternativas VLA de mayor tamano (p. ej. familias tipo OpenVLA) | no disponible | no disponible | Control robotico general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Politica de proposito muy especifico: entrenada unicamente para "Pick up the red cube" sobre un robot so100; no generaliza a otras tareas, objetos ni morfologias sin reentrenamiento.
- Sin resultados de evaluacion publicados: no hay tasa de exito medida, por lo que el rendimiento real en robot es desconocido.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento (camera1, camera2, camera3).
- Dataset pequeno: 74 episodios y 59.491 fotogramas limitan la diversidad de posiciones, iluminacion y distractores vistos durante el entrenamiento.
- Riesgo de sobreajuste al entorno de grabacion: cambios de iluminacion, fondo u objeto pueden degradar la politica.
- Idiomas: no se documenta soporte multilingue; la instruccion de tarea esta en ingles.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin datos sobre sesgos, alucinacion en el sentido de texto generativo ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LRA1/smolvla_cube_picknplace
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/LRA1/smolvla_cube_picknplace_20261213_155249
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=LRA1/smolvla_cube_picknplace_20261213_155249
