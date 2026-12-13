# fabono/act_red_gravitary

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion para control robotico que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la tasa de exito en tareas de manipulacion. Este repositorio concreto, `fabono/act_red_gravitary`, es una politica entrenada con LeRobot sobre un robot de tipo `so_follower` para la tarea "put the cube on red gravity", es decir, colocar un cubo sobre una zona marcada como gravedad roja.

El modelo tiene 51.668.614 parametros (aproximadamente 51,7 millones) y consume dos flujos de imagen de 480x640 junto con el estado del robot de 6 dimensiones, produciendo acciones de 6 dimensiones. Se entrenó sobre un dataset propio de 30 episodios y 24.185 frames a 30 FPS, con 40.000 pasos de entrenamiento y batch size 16. Es relevante como ejemplo de politica de imitacion ligera y desplegable en hardware de consumo, aunque su alcance es muy especifico: una unica tarea sobre un unico tipo de robot.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion, y los pesos estan en formato safetensors dentro de un repo de 0,2 GB. No se han publicado resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion definida por la configuracion de la politica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Tipo de robot | `so_follower` |
| Camaras de entrada | `wrist` y `top` |
| Entrada de estado | `observation.state` de forma `(6,)` |
| Entradas visuales | `observation.images.wrist` y `observation.images.top`, forma `(3, 480, 640)` |
| Salida de accion | `action` de forma `(6,)` |
| Dataset de entrenamiento | `fabono/red_gravity_20261209_144922` |
| Episodios | 30 |
| Frames | 24.185 |
| Frame rate | 30 FPS |
| Tarea | "put the cube on red gravity." |
| Pasos de entrenamiento | 40.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT se basa en un transformer que combina un codificador visual (para procesar las dos camaras, `wrist` y `top`, a resolucion 480x640) con un decodificador que genera un chunk de acciones de forma `(6,)` por paso. La innovacion central del metodo es predecir un horizonte corto de acciones en lugar de una sola accion, lo que mitiga el error compuesto de las politicas de imitacion paso a paso y permite un control mas suave y estable. El modelo consume tambien el estado del robot (`observation.state`, 6 dimensiones) y produce acciones de 6 dimensiones.

El entrenamiento se realizo con LeRobot 0.6.1 sobre 30 episodios de teleoperacion (24.185 frames a 30 FPS), con 40.000 pasos, batch size 16, AdamW y learning rate 1e-05. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste; al tratarse de aprendizaje por imitacion supervisado, lo habitual es que no las haya. No se detalla la composicion del dataset mas alla de la tarea y el numero de episodios, ni se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Control robotico de manipulacion: ejecuta la tarea "put the cube on red gravity" sobre un robot `so_follower` con dos camaras.
- Aprendizaje por imitacion: reproduce comportamientos derivados de teleoperacion, no de refuerzo.
- Prediccion de chunks de acciones: genera secuencias cortas de acciones de 6 dimensiones, lo que aporta suavidad y reduce la acumulacion de error.
- Fusion multimodal: integra estado proprioceptivo (`observation.state`) y dos flujos visuales (`wrist`, `top`).
- Despliegue en tiempo real: disenado para ejecutarse a 30 FPS en el bucle de control del robot.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues; es un modelo puramente motor y visual.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Automatizacion de picking y placing en laboratorio: el modelo coloca un cubo sobre una zona marcada, util como banco de pruebas para validar pipelines de imitacion antes de escalar a tareas industriales.
- Prototipado rapido de politicas con LeRobot: sirve como referencia de configuracion (robot `so_follower`, dos camaras, 40.000 pasos) para entrenar variantes sobre nuevos datasets.
- Investigacion en aprendizaje por imitacion: permite reproducir el metodo ACT con un caso concreto y comparar tasas de exito frente a otras arquitecturas.
- Educacion y docencia en robotica: ejemplo completo y ligero (0,2 GB, 51,7 M de parametros) para ensenar el flujo teleoperacion-dataset-entrenamiento-despliegue.
- Pruebas de robustez visual: al depender de dos camaras, se puede evaluar como afectan cambios de iluminacion, oclusiones o posiciones del cubo a la politica.
- Integracion en lineas de montaje sencillas: tareas de colocacion repetitiva sobre una zona fija, donde la especificidad del modelo es una ventaja por su bajo coste computacional.
- Base para fine-tuning: al estar en Apache 2.0 y safetensors, se puede reentrenar sobre un dataset propio con `lerobot-train` y `--policy.type=act`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet"). No se dispone de tasas de exito en robot real, ni de comparaciones con otras politicas sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parametros en safetensors, el peso de los pesos ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior es mas que adecuada. Para entrenamiento, se recomienda una GPU con 8 GB o mas (RTX 3070/4070, A10, A100) segun el batch size.
- Cabe en GPU consumer: si, practicamente en cualquier modelo moderno; el cuello de botella es el procesamiento de dos imagenes de 480x640 a 30 FPS, no el tamano del modelo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para CUDA; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; el modelo esta pensado para operar a 30 FPS en el bucle de control, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fabono/act_red_gravitary` | 51,7 M | ACT (imitacion) | Estado (6,) + 2 imagenes 480x640 | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | ACT (imitacion) | Configurable | no disponible | Paper y codigo de referencia |
| Diffusion Policy | no disponible | Politica por difusion | Configurable | no disponible | Repositorios de investigacion |
| VQ-BeT | no disponible | Politica de imitacion | Configurable | no disponible | Repositorios de investigacion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; no se han publicado metricas de exito ni de rendimiento para esta politica concreta.

## Limitaciones y advertencias

- Modelo altamente especifico: entrenado para una unica tarea ("put the cube on red gravity") y un unico tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su robustez ante variaciones de posicion, iluminacion o distractores.
- Dataset pequeno: 30 episodios y 24.185 frames; la diversidad es limitada y puede provocar sobreajuste a las condiciones de recogida.
- Dependencia de calibracion: requiere que el puerto del robot y los nombres e indices de camara coincidan con los usados en el entrenamiento; un desajuste invalida la politica.
- Sin capacidades linguisticas ni de razonamiento: no debe usarse para generacion de texto, codigo o tareas cognitivas.
- Riesgo de alucinacion en sentido motor: puede ejecutar acciones plausibles pero incorrectas ante estados fuera de distribucion, sin mecanismo de verificacion interno.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la cita del metodo ACT y de LeRobot.
- Sin datos de sesgos: no se documentan sesgos, pero al depender de datos de teleoperacion humanos puede heredar sesgos de las demostraciones.
- No se publican variantes cuantizadas ni formatos alternativos de pesos; el despliegue esta ligado al ecosistema LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabono/act_red_gravitary
- Dataset de entrenamiento: https://huggingface.co/datasets/fabono/red_gravity_20261209_144922
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=fabono/red_gravity_20261209_144922
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
