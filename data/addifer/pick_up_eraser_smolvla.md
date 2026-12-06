# addifer/pick_up_eraser_smolvla

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Este repositorio concreto, `addifer/pick_up_eraser_smolvla`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 50 episodios y 34.496 fotogramas para la tarea "Pick and place eraser" (coger y colocar un borrador).

El modelo resuelve el problema de la imitacion visual-motora de bajo coste: convierte imagenes de camaras y el estado del robot en comandos de accion de 6 dimensiones, permitiendo desplegar politicas de aprendizaje por imitacion en hardware de consumo. Con 450 millones de parametros y un tamano de repositorio de 0,9 GB, esta pensado para entrenamiento e inferencia en GPUs asequibles, algo relevante para laboratorios y aficionados que no disponen de clústeres de gran escala.

La relevancia actual radica en que SmolVLA demuestra que un VLA pequeno puede lograr un rendimiento competitivo frente a modelos mucho mayores, y este checkpoint ilustra el flujo completo de LeRobot: grabar datos con un robot `so_follower`, ajustar el modelo base y desplegar la politica resultante con `lerobot-rollout`. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, segun el paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica como contexto de texto; procesa observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot soporta ejecucion en FP32/BF16 segun dispositivo) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un VLA compacto que combina un codificador visual y un modelo de lenguaje pequeno con un cabezal de acciones, disenado para reducir el coste computacional manteniendo un rendimiento competitivo en tareas de manipulacion. Consume tres imagenes de camara de 256x256 y un vector de estado de 6 dimensiones, y produce un vector de accion de 6 dimensiones.

Este checkpoint concreto se ha ajustado por imitacion supervisada desde `lerobot/smolvla_base` sobre el dataset `addifer/record-test_20261203_164417` (50 episodios, 34.496 fotogramas a 30 FPS, tarea "Pick and place eraser"). La configuracion de entrenamiento fue de 20.000 pasos, batch size 8, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000, con LeRobot 0.7.1. No se documentan tecnicas adicionales de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Control de robot manipulador tipo `so_follower` mediante imitacion visual-motora.
- Fusion de tres flujos visuales (`observation.images.camera1`, `camera2`, `camera3`) con el estado de las articulaciones (`observation.state`, 6 dimensiones).
- Generacion de comandos de accion de 6 dimensiones para la tarea especifica de coger y colocar un borrador.
- Ejecucion de politicas de aprendizaje por imitacion en hardware de consumo gracias a su tamano reducido.
- Integracion con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`) y con el Hub de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue; es un modelo de robotica, no de proposito general.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: la politica ejecuta la tarea "Pick and place eraser" sobre un robot `so_follower`, adecuada para prototipos de manipulacion con objetos pequenos.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible para comparar tecnicas de VLA con 50 episodios de datos y una configuracion de entrenamiento documentada.
- Educacion y formacion: permite a estudiantes montar un pipeline completo de LeRobot (grabacion, entrenamiento, despliegue) con hardware asequible y un modelo de 450 M de parametros.
- Pruebas de concepto en robotica de bajo coste: al caber en GPUs de consumo, se puede validar una politica en un banco de pruebas antes de escalar a modelos mayores.
- Base para ajuste fino en tareas similares: el checkpoint y su dataset sirven de plantilla para entrenar nuevas tareas de manipulacion partiendo de `lerobot/smolvla_base`.
- Evaluacion de robustez visual: con tres camaras y 256x256 de resolucion, es util para estudiar sensibilidad a cambios de iluminacion, posicion de objetos y distractores en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parametros, los pesos en safetensors ocupan aproximadamente 0,9 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 o incluso GPUs de gama media son suficientes para inferencia.
- Cabe en GPU de consumo: si, segun el tamano del modelo y el diseno de SmolVLA orientado a hardware de consumo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| addifer/pick_up_eraser_smolvla | 450.046.176 | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | segun paper SmolVLA | Apache 2.0 | Hugging Face (LeRobot) |
| Otros VLA comparables (p. ej. OpenVLA, pi0) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea ("Pick and place eraser"); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluacion publicados: no hay tasa de exito medida, por lo que su fiabilidad real en produccion es desconocida.
- Entrenado con solo 50 episodios y 34.496 fotogramas, lo que limita la diversidad de escenarios y puede provocar sobreajuste a las condiciones de grabacion.
- Depende de la configuracion exacta de camaras (`top`, `side`) y del robot `so_follower`; cambios de hardware o de montaje pueden degradar el rendimiento.
- Riesgo de fallo ante cambios de iluminacion, posicion de objetos o presencia de distractores no vistos en el dataset.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni conversacion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar el cumplimiento de las licencias de los datos y del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/addifer/pick_up_eraser_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/addifer/record-test_20261203_164417
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=addifer/record-test_20261203_164417
