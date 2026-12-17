# eetudigi/so101_sim_lift_fbc_r2

## Resumen

`eetudigi/so101_sim_lift_fbc_r2` es una politica de imitacion para robotica basada en ACT (Action Chunking with Transformers), el metodo presentado en el paper arXiv:2304.13705. La desarrolla el usuario `eetudigi` y se ha entrenado y publicado con LeRobot, la libreria de aprendizaje automatico para robotica del mundo real de Hugging Face. El modelo resuelve una tarea concreta de manipulacion: recoger un cubo ("Pick up the cube") con un robot SO-101 equipado con dos camaras (muñeca y frontal).

La politica consume el estado del robot (vector de 6 dimensiones) y dos imagenes RGB de 240x320, y produce un vector de accion de 6 dimensiones. En lugar de predecir acciones paso a paso, ACT predice fragmentos (chunks) de acciones, lo que reduce el error de compuesto y mejora la estabilidad en tareas de imitacion. El checkpoint tiene 51.668.614 parametros y ocupa 0,2 GB en el repositorio.

Es relevante como ejemplo reproducible de un flujo completo de imitation learning en simulacion/robot real con LeRobot 0.7.1: dataset de 177 episodios y 30.815 frames a 30 FPS, entrenamiento de 5.000 pasos con AdamW y learning rate 1e-5. No obstante, no incluye resultados de evaluacion ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de robotica; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), `observation.images.wrist` (3, 240, 320), `observation.images.front` (3, 240, 320) |
| Salidas | `action` (6,) |
| Tipo de robot | `so101` |
| Camaras | `wrist`, `front` |
| Libreria | lerobot (version 0.7.1) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un metodo de imitation learning basado en un transformer encoder-decoder con un backbone de vision (tipicamente ResNet) que procesa las imagenes de las camaras. La innovacion principal es la prediccion de chunks de acciones: en cada paso de inferencia el modelo emite una secuencia corta de acciones futuras en lugar de una sola, lo que mitiga el problema de compounding error en tareas de manipulacion de horizonte largo. El modelo se entrena de forma supervisada sobre datos de teleoperacion (behavior cloning), sin refuerzo ni RLHF.

El entrenamiento se realizo con LeRobot 0.7.1 sobre el dataset `eetudigi/so101_sim_lift_fbc_r2`: 177 episodios, 30.815 frames a 30 FPS, tarea "Pick up the cube". Configuracion: 5.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documentan detalles adicionales sobre aumento de datos, normalizacion de observaciones ni composicion del dataset mas alla de los metadatos indicados.

## Capacidades

- Prediccion de acciones de manipulacion robotica en chunks a partir de observaciones multimodales (estado + dos camaras).
- Control de un robot SO-101 para la tarea especifica "Pick up the cube".
- Fusion de estado proprioceptivo (6 dimensiones) con dos vistas visuales RGB de 240x320.
- Ejecucion en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- No soporta tool calling, agentes, razonamiento textual, generacion de codigo ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Recogida automatizada de cubos en entorno simulado o real con SO-101: la politica ejecuta la tarea "Pick up the cube" a partir de las dos camaras y el estado articular, usando `lerobot-rollout --strategy.type=base`.
- Base para fine-tuning de tareas de picking: el checkpoint sirve como inicializacion para reentrenar con nuevos datasets de teleoperacion en LeRobot, reduciendo el numero de pasos necesarios.
- Banco de pruebas de imitation learning: util para comparar hiperparametros (chunk size, learning rate, numero de episodios) en un pipeline reproducible con LeRobot 0.7.1.
- Validacion de configuracion de hardware SO-101: permite verificar calibracion de camaras `wrist` y `front` y del puerto del robot antes de escalar a tareas mas complejas.
- Generacion de datos sinteticos de politica: al ejecutarse en simulacion, puede usarse para estudiar el comportamiento de ACT ante variaciones de posicion del cubo o iluminacion.
- Docencia y demostraciones de robotica con aprendizaje por imitacion: ejemplo minimo (0,2 GB, 51,7 M de parametros) para ilustrar el flujo completo dataset-entrenamiento-despliegue en LeRobot.
- Integracion en pipelines de evaluacion offline: el checkpoint puede cargarse para medir error de prediccion de acciones frente a trayectorias teleoperadas del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en safetensors (0,2 GB), la huella en FP32 ronda los 0,2 GB de pesos mas activaciones de las dos imagenes 240x320, por lo que es viable en GPU consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; no se especifican modelos concretos en la documentacion.
- Cabe en GPU consumer: si, previsiblemente en GTX/RTX de gama media y baja; no hay datos oficiales de latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles. El dataset se grabo a 30 FPS, lo que sugiere que el bucle de control debe sostener esa frecuencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eetudigi/so101_sim_lift_fbc_r2 (ACT) | 51,7 M | no aplica | Pick up the cube (SO-101) | no disponible | Hugging Face Hub |
| ACT original (paper arXiv:2304.13705) | no disponible | no aplica | Manipulacion robotica general | no disponible | Paper + codigo de referencia |
| Otros checkpoints LeRobot ACT | no disponible | no aplica | Distintas tareas | variable | Hugging Face Hub |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: se desconoce la tasa de exito real de la politica.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Tarea muy especifica ("Pick up the cube") y entrenada sobre un unico dataset de 177 episodios; la generalizacion a otras posiciones, objetos o condiciones de iluminacion no esta verificada.
- Depende de la configuracion exacta de camaras (`wrist`, `front`) y del tipo de robot `so101`; cambiar la disposicion o resolucion puede degradar el rendimiento.
- El nombre del repositorio sugiere simulacion (`sim`) y un experimento concreto (`fbc_r2`), pero no se documenta la plataforma de simulacion ni la brecha sim-a-real.
- Al ser behavior cloning, puede acumular errores fuera de la distribucion de entrenamiento y no dispone de mecanismos de recuperacion explicita.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento simbolico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eetudigi/so101_sim_lift_fbc_r2
- Dataset de entrenamiento: https://huggingface.co/datasets/eetudigi/so101_sim_lift_fbc_r2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=eetudigi/so101_sim_lift_fbc_r2
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
