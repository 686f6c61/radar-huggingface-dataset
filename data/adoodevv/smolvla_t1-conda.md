# adoodevv/smolvla_t1-condA

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots reales con costes computacionales reducidos. La variante `adoodevv/smolvla_t1-condA` es un fine-tuning del modelo base `lerobot/smolvla_base` realizado por el usuario adoodevv sobre un dataset propio de imitacion, orientado a la tarea concreta de recoger un objeto y depositarlo en un cuenco ("Pick up the object and place it in the bowl").

El modelo combina percepcion visual (tres camaras a 256x256), estado proprioceptivo del robot (vector de 6 dimensiones) y generacion de acciones motoras (vector de 6 dimensiones) en un unico transformer. Con 450 millones de parametros, esta pensado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios y aficionados que no disponen de GPUs de datacenter.

Este checkpoint concreto es relevante como ejemplo de flujo de trabajo completo de imitation learning en LeRobot: grabacion de 60 episodios a 30 FPS, entrenamiento de 20 000 pasos y publicacion del policy en el Hub. No obstante, se trata de un modelo de nicho, sin evaluacion publicada y con muy pocas descargas, por lo que su utilidad practica esta limitada a la replicacion de la tarea y al estudio del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer, derivada de SmolVLA |
| Parametros totales | 450 046 176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robotico, no a texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Camaras | overhead, wrist (3 entradas visuales de 3x256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Tamano del repositorio | 5.3 GB |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que fusiona un codificador visual, un codificador de lenguaje y un decodificador de acciones en una arquitectura transformer compacta. El modelo consume tres imagenes de 256x256 pixeles procedentes de las camaras `overhead` y `wrist` (el modelo base acepta hasta tres vistas), junto con un vector de estado del robot de 6 dimensiones, y produce un vector de accion de 6 dimensiones que se ejecuta en el robot `so_follower`. La innovacion principal de SmolVLA, descrita en el paper arXiv:2506.01844, es conseguir un rendimiento competitivo en tareas de manipulacion con un coste computacional muy inferior al de los VLA de gran escala, permitiendo su despliegue en hardware de consumo.

El fine-tuning se realizo sobre el dataset `adoodevv/t1-condA`, compuesto por 60 episodios y 42 476 frames grabados a 30 FPS, todos ellos de la tarea "Pick up the object and place it in the bowl". El entrenamiento empleo 20 000 pasos con batch size 64, optimizador AdamW, learning rate 0.0001 y semilla 1000, usando LeRobot 0.7.1. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; se trata de imitation learning supervisado puro sobre demostraciones teleoperadas. Tampoco se especifican los datos de preentrenamiento del modelo base ni el numero de tokens utilizados.

## Capacidades

- Control robotico de manipulacion: genera acciones de 6 dimensiones para el robot `so_follower` a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa tres vistas simultaneas (overhead y wrist) a 256x256.
- Ejecucion de una tarea especifica de pick-and-place: "Pick up the object and place it in the bowl".
- Integracion con el ecosistema LeRobot: entrenamiento, evaluacion y despliegue mediante las herramientas `lerobot-train` y `lerobot-rollout`.
- Condicionamiento por instruccion en lenguaje natural: el modelo base SmolVLA acepta una descripcion textual de la tarea, aunque este fine-tuning esta especializado en una unica instruccion.
- Despliegue en hardware de consumo: el tamano de 450 M de parametros permite inferencia en GPUs de gama media.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision general, audio ni modo thinking.

## Casos de uso

- Replicacion de la tarea pick-and-place en un robot SO-100/SO-101: el policy puede ejecutarse directamente con `lerobot-rollout` sobre un `so_follower` equipado con camara overhead y de muneca, reproduciendo la tarea para la que fue entrenado.
- Docencia y formacion en imitation learning: sirve como ejemplo completo y reproducible de un pipeline de grabacion, entrenamiento y despliegue en LeRobot, con hiperparametros y dataset publicados.
- Punto de partida para fine-tuning propio: al estar basado en `lerobot/smolvla_base` y tener licencia Apache 2.0, puede reentrenarse con `lerobot-train` sobre nuevos datasets para otras tareas de manipulacion.
- Investigacion en VLA de bajo coste: permite estudiar el comportamiento de un VLA compacto en entornos reales sin necesidad de GPUs de datacenter.
- Benchmarking de pipelines de robotica: util como referencia para comparar tasas de exito de distintos fine-tunings sobre el mismo modelo base.
- Demostraciones y prototipos de robotica de escritorio: su reducido tamano facilita montar un setup de demostracion en laboratorios o ferias con hardware asequible.
- Validacion de infraestructura de datos: el dataset asociado (60 episodios, 30 FPS) sirve para probar herramientas de visualizacion y curacion de datasets roboticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para este policy ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parametros en fp32 el peso ronda 1.8 GB, y en fp16 aproximadamente 0.9 GB, a lo que hay que sumar el coste de las activaciones y del codificador visual (el repositorio ocupa 5.3 GB, probablemente por checkpoints de entrenamiento).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente; se recomienda una RTX 3060/4060 o superior para margen de seguridad.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas de gama media; no se dispone de confirmacion oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de dispositivo CUDA mediante `--policy.device=cuda`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La frecuencia de control depende del robot y del hardware; el dataset fue grabado a 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adoodevv/smolvla_t1-condA | 450 M | no disponible | Pick-and-place en so_follower | Apache 2.0 | Hugging Face (17 descargas) |
| lerobot/smolvla_base | no disponible | no disponible | VLA general para manipulacion | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otros VLA de gran escala (p. ej. familias tipo RT-2/OpenVLA) | no disponible en la informacion | no disponible | Manipulacion general | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es la especializacion en una unica tarea y robot, a costa de perder generalidad.

## Limitaciones y advertencias

- Modelo de nicho: entrenado para una unica tarea ("Pick up the object and place it in the bowl") y un unico tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito ni resultados de benchmarks, por lo que se desconoce su fiabilidad real.
- Dependencia del setup: las camaras deben coincidir con los nombres y la configuracion usados en el entrenamiento (`overhead`, `wrist`), y el robot debe ser del mismo tipo; cambios de iluminacion, posiciones de objetos o robot pueden degradar el rendimiento.
- Dataset pequeno: 60 episodios y 42 476 frames son una base limitada, lo que incrementa el riesgo de sobreajuste a las condiciones de grabacion.
- Sesgos conocidos: no documentados; en robotica de imitacion es habitual el sesgo hacia las posiciones, objetos y condiciones presentes en las demostraciones.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de acciones incorrectas o inseguras ante situaciones fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base y del dataset asociado.
- Uso en produccion: no recomendado sin una evaluacion exhaustiva en el entorno real, dada la ausencia de metricas y el bajo numero de descargas.
- Idiomas: no disponible; el condicionamiento linguistico esta limitado a la instruccion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adoodevv/smolvla_t1-condA
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/adoodevv/t1-condA
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=adoodevv/t1-condA
