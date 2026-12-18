# Mikkiaa/policy_diffusion_rdm_remaches

## Resumen

`Mikkiaa/policy_diffusion_rdm_remaches` es una politica de imitacion para robotica basada en Diffusion Policy, publicada en Hugging Face Hub mediante la libreria LeRobot. La desarrolla el usuario Mikkiaa y resuelve una tarea concreta de manipulacion contact-rich: recoger una pieza y colocarla en alguno de los agujeros vacios de una pieza con remaches. El modelo consume el estado articular del robot (6 dimensiones) y dos vistas de camara (top y wrist, 480x640 RGB) y produce una accion de 6 dimensiones.

Tecnicamente es un modelo de difusion para control visuomotor: en lugar de predecir una accion unica, genera trayectorias de accion multi-paso de forma iterativa, lo que favorece movimientos suaves y precisos en tareas de insercion. Cuenta con 277.840.246 parametros en pesos completos y un tamano de repositorio de 1,1 GB en formato safetensors. Esta entrenado sobre un dataset propio de 50 episodios y 35.498 frames a 30 FPS, con 100.000 pasos de entrenamiento.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de imitation learning con LeRobot sobre un robot SO-100/SO-101 follower (`so_follower`), con dos camaras y una tarea de ensamblaje. No es un modelo de proposito general ni un LLM: es un checkpoint de politica robotica para una tarea y un hardware especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusion para control visuomotor, segun paper arXiv:2303.04137) |
| Parametros totales | 277.840.246 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observacion por paso de control) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | No aplica / no disponibles (modelo de robotica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | `so_follower` |
| Camaras | `top`, `wrist` |
| Entrada | `observation.state` (6,), `observation.images.top` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salida | `action` (6,) |
| Dataset de entrenamiento | `Mikkiaa/dataset_remache_w_top_view_20261217_114027` (50 episodios, 35.498 frames, 30 FPS) |
| Pasos de entrenamiento | 100.000 |
| Batch size | 8 |
| Optimizador | Adam |
| Learning rate | 0,0001 |
| Seed | 1000 |
| Version de LeRobot | 0.7.0 |

## Arquitectura y entrenamiento

La arquitectura sigue el metodo Diffusion Policy (Chi et al., 2023, arXiv:2303.04137), que formula el control visuomotor como un proceso generativo de difusion. El modelo condiciona la generacion de una secuencia de acciones sobre las observaciones (estado articular y dos imagenes RGB) y produce trayectorias de accion multi-paso mediante denoising iterativo. Esta formulacion es especialmente adecuada para tareas de manipulacion con contacto, como insertar una pieza en un agujero, porque modela la multimodalidad de las trayectorias humanas de demostracion y evita promediar acciones incompatibles.

El entrenamiento se realizo con LeRobot 0.7.0 sobre el dataset `Mikkiaa/dataset_remache_w_top_view_20261217_114027`, compuesto por 50 episodios y 35.498 frames grabados a 30 FPS, con la tarea "recoger pieza y colocarlo en alguno de los agujeros que se encuentra vacío". Se ejecutaron 100.000 pasos con batch size 8, optimizador Adam y learning rate 0,0001, con semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de imitation learning puro a partir de demostraciones.

## Capacidades

- Generacion de trayectorias de accion multi-paso (6 dimensiones) para control de un robot `so_follower`.
- Control visuomotor a partir de dos vistas simultaneas: camara `top` y camara `wrist`, ambas a 480x640 RGB.
- Fusion de estado articular (`observation.state`, 6 dimensiones) con observaciones visuales.
- Ejecucion de una tarea de manipulacion contact-rich: recoger una pieza y colocarla en un agujero vacio.
- Inferencia en tiempo real a 30 FPS mediante `lerobot-rollout`.
- Reentrenamiento con `lerobot-train` sobre nuevos datasets en el mismo formato.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbolico ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Insercion de piezas en ensamblaje: el modelo esta entrenado especificamente para recoger una pieza y colocarla en un agujero vacio, por lo que es directamente aplicable a tareas de pick-and-place con tolerancia estrecha en una celula de montaje con robot SO-100/SO-101.
- Banco de pruebas de imitation learning: sirve como referencia reproducible para validar un pipeline completo de LeRobot (grabacion, entrenamiento, rollout) antes de escalar a tareas propias.
- Investigacion en Diffusion Policy: el checkpoint permite reproducir y comparar el comportamiento de Diffusion Policy frente a otras politicas (ACT, pi0, SmolVLA) sobre una tarea de contacto concreta.
- Prototipado rapido de robots de bajo coste: al usar `so_follower` y camaras OpenCV estandar, se puede montar un setup de demostracion con hardware asequible y ejecutar la politica con `lerobot-rollout`.
- Generacion de datos sinteticos de evaluacion: ejecutando la politica en bucle con `--strategy.type=base` se pueden grabar rollouts para analizar modos de fallo y distribucion de trayectorias.
- Docencia en robotica: ejemplo real de un checkpoint de politica con entradas, salidas y configuracion de entrenamiento completamente documentadas, util para explicar difusion aplicada a control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay tasas de exito en robot real, ni comparativas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 277,8 M de parametros en safetensors de precision completa, el peso ronda 1,1 GB; en FP32 serian aproximadamente 1,1 GB solo de pesos, mas activaciones de las dos imagenes 480x640 y del proceso de denoising.
- GPU recomendadas: no especificadas por el autor. El comando de entrenamiento de la model card usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA con CUDA.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 277,8 M de parametros y el repositorio de 1,1 GB, aunque no hay confirmacion oficial ni VRAM medida.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot) y `lerobot-train` (reentrenamiento), ambos de la libreria LeRobot 0.7.0. No se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que el dataset se grabo a 30 FPS y que el rollout se ejecuta con `--duration=60`, sin metricas de latencia.

## Comparativa con modelos similares

No hay datos de benchmarks ni comparativas publicadas por el autor. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (politicas de imitation learning en LeRobot), marcando los datos no disponibles.

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Mikkiaa/policy_diffusion_rdm_remaches` | 277,8 M | Estado 6D + 2 camaras 480x640 | No disponible | No disponible | Hugging Face Hub (0 descargas, 0 likes) |
| Diffusion Policy (metodo base, arXiv:2303.04137) | No disponible | Configurable | Resultados en paper, no en este checkpoint | No disponible | Paper y codigo de referencia |
| ACT (Action Chunking Transformer, LeRobot) | No disponible | Estado + camaras | No disponible para esta tarea | No disponible | Implementado en LeRobot |
| Otras politicas LeRobot en el Hub | Variable | Variable | No disponible | Variable | Hugging Face Hub |

La comparativa cuantitativa no es posible con la informacion disponible: este checkpoint no publica evaluacion y no se han encontrado resultados de modelos comparables sobre la misma tarea y el mismo dataset.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado con 50 episodios de un unico operador y un unico setup, la politica hereda los sesgos de esas demostraciones (posiciones, iluminacion, velocidad y estilo de manipulacion).
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de generalizacion pobre fuera de la distribucion de entrenamiento: nuevas posiciones de la pieza, cambios de iluminacion, distracciones o un robot distinto del mismo tipo pueden degradar el comportamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni instrucciones en lenguaje natural. La tarea esta fijada en el entrenamiento ("recoger pieza y colocarlo en alguno de los agujeros que se encuentra vacío").
- Restricciones de licencia: la licencia figura como "no disponible" tanto en los metadatos del Hub como en la model card ("More Information Needed"). No se puede asumir uso comercial permitido sin consultar al autor.
- Caveats para produccion: no hay evaluacion en robot real ni tasa de exito; el checkpoint tiene 0 descargas y 0 likes, sin validacion de la comunidad; depende de LeRobot 0.7.0 y de nombres de camaras concretos (`top`, `wrist`) que deben coincidir con las claves de observacion; el hardware objetivo es `so_follower`, por lo que no es transferible sin reentrenamiento a otras plataformas.
- El repositorio ocupa 1,1 GB y los pesos son de precision completa; no se ofrecen versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikkiaa/policy_diffusion_rdm_remaches
- Dataset de entrenamiento: https://huggingface.co/datasets/Mikkiaa/dataset_remache_w_top_view_20261217_114027
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Mikkiaa/dataset_remache_w_top_view_20261217_114027
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
