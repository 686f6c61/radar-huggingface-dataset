# castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs64_tf_false

## Resumen

Diffusion Policy para el robot UR3, publicado por el usuario castanetnicolas y entrenado con LeRobot 0.6.1. Se trata de una politica de imitacion que formula el control visuomotor como un proceso generativo de difusion: en lugar de predecir una unica accion, el modelo genera trayectorias de accion multimodales y suaves, lo que mejora el rendimiento en tareas de manipulacion con contacto rico. El modelo consume el estado articular de 7 dimensiones y dos flujos de imagen (camara frontal y de muneca, 3x240x320) y produce un vector de accion de 7 dimensiones.

El repositorio contiene 277.900.231 parametros en formato safetensors (1,1 GB) y se distribuye bajo licencia Apache 2.0. Esta entrenado sobre el dataset castanetnicolas/ur3_50_test_0_joint, con 100 episodios y 47.701 fotogramas a 30 FPS, durante 300.000 pasos con batch de 64 y optimizador Adam a una tasa de aprendizaje de 1e-4.

Es relevante como ejemplo reproducible de entrenamiento de Diffusion Policy en un brazo UR3 real mediante el ecosistema LeRobot, aunque la model card no aporta resultados de evaluacion ni demos, y la tarea entrenada lleva el nombre generico "test".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para control visuomotor), implementada en LeRobot |
| Parametros totales | 277.900.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica robotica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robotica; la tarea entrenada se etiqueta como "test") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el planteamiento de Diffusion Policy (paper arXiv 2303.04137): el control visuomotor se modela como un proceso de difusion generativo que produce trayectorias de accion de multiples pasos. Las observaciones combinan el estado articular (`observation.state`, shape `(7,)`) con dos imagenes RGB de 3x240x320 procedentes de las camaras `front` y `wrist`; la salida es un vector de accion de 7 dimensiones (`action`, shape `(7,)`). La implementacion corresponde a la politica `diffusion` de LeRobot.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset castanetnicolas/ur3_50_test_0_joint (100 episodios, 47.701 fotogramas, 30 FPS, tarea "test"), durante 300.000 pasos, batch de 64, optimizador Adam, learning rate 1e-4 y semilla 1000. No se documentan en la model card detalles sobre composicion del dataset, aumentos de datos ni tecnicas de regularizacion adicionales. El nombre del repositorio sugiere hiperparametros concretos (horizonte 80, 40 acciones, dimension de difusion 2048, batch 64, `tf_false`), pero no se describen explicitamente en la informacion disponible.

## Capacidades

- Generacion de trayectorias de accion de 7 dimensiones para el robot UR3 a partir de estado articular e imagenes.
- Control visuomotor multimodal: fusiona estado propioceptivo y dos vistas de camara (frontal y de muneca).
- Generacion de acciones suaves y multimodales propias de la formulacion por difusion, adecuada para tareas de contacto.
- Inferencia en tiempo real mediante `lerobot-rollout` con estrategia base.
- Entrenamiento y reentrenamiento mediante `lerobot-train` con `--policy.type=diffusion`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es una politica robotica, no un modelo de lenguaje.

## Casos de uso

- Manipulacion robotica con UR3 en laboratorio: ejecutar la politica sobre un UR3 real con camaras frontal y de muneca para reproducir la tarea entrenada, usando `lerobot-rollout` con `--policy.path` apuntando a este repositorio.
- Base para experimentos de imitation learning: sirve como punto de partida para comparar Diffusion Policy frente a otras politicas de LeRobot (ACT, VQ-BeT) sobre el mismo dataset.
- Reentrenamiento con datos propios: el flujo `lerobot-train` con `--policy.type=diffusion` permite adaptar la politica a nuevas tareas o datasets manteniendo la configuracion de referencia.
- Tareas de contacto rico: la formulacion por difusion genera trayectorias suaves, util en operaciones de ensamblaje o inserción donde la multimodalidad de acciones importa.
- Docencia y prototipado: ejemplo reproducible de pipeline completo (grabacion, entrenamiento, despliegue) en el ecosistema LeRobot.
- Investigacion en visuomotor learning: permite estudiar el efecto de la configuracion de difusion (horizonte, batch, pasos) sobre el rendimiento en un UR3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 277,9 M de parametros en safetensors (1,1 GB), la inferencia cabe holgadamente en GPUs de consumo, aunque no se documenta el consumo exacto.
- GPU recomendadas: no especificadas; el nombre del repositorio menciona A40 y H80, lo que sugiere entrenamiento en GPU de datacenter, pero no se confirma.
- Cabe en GPU de consumo: probablemente si, dado el tamano del modelo, aunque no se aporta confirmacion.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento); no se documentan otras opciones como vLLM, llama.cpp u Ollama (no aplicables a una politica robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_ur3_joint_H80_A40_dd2048_bs64_tf_false | 277,9 M | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face |
| Diffusion Policy (paper original, 2303.04137) | no disponible | no aplica | resultados en simulacion y robot real en el paper | no disponible | paper |
| Otras politicas LeRobot (ACT, VQ-BeT) | no disponible | no aplica | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos comparativos cuantitativos entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de evaluacion: no hay evidencia cuantitativa de exito en la tarea entrenada.
- La tarea entrenada se etiqueta como "test", lo que sugiere un proposito de prueba y no una aplicacion de produccion.
- Dataset pequeno (100 episodios, 47.701 fotogramas) y de un unico robot y configuracion de camaras; la generalizacion a otras posiciones, iluminacion u objetos es incierta.
- Dependencia de la configuracion exacta de camaras (`front`, `wrist`) y del tipo de robot (`ur3`); cambiar nombres o indices de camara rompe la inferencia.
- Sin informacion sobre sesgos, alucinacion o comportamiento fuera de distribucion; en robotica esto se traduce en riesgo de acciones inseguras fuera del dominio entrenado.
- Licencia Apache 2.0 permite uso comercial, pero no se aportan garantias ni soporte.
- No dispone de demo ni video de funcionamiento en el repositorio.
- Sin informacion sobre cuantizacion ni despliegue en hardware embebido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs64_tf_false
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
