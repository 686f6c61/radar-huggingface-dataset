# chloephyll/act_pooh_pickup_part2

## Resumen

`chloephyll/act_pooh_pickup_part2` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario de Hugging Face `chloephyll` utilizando LeRobot, la librería de robótica del ecosistema Hugging Face, y está pensado para controlar un robot `so101_follower` equipado con dos cámaras (`handeye` y `front`).

La política resuelve una tarea concreta: colocar un osito de peluche (Pooh) sobre un plato. Se ha entrenado a partir del dataset `chloephyll/pooh-pickup-part2`, compuesto por 50 episodios y 21 937 fotogramas a 30 FPS de demostraciones teleoperadas. Por su tamaño (unos 51,7 millones de parámetros y un repositorio de 0,2 GB) y por su naturaleza especializada, es un modelo de interés para quienes exploran el flujo completo de LeRobot (grabación de datos, entrenamiento e inferencia) y para reproducir experimentos de manipulación con ACT.

No obstante, conviene señalar que se trata de un modelo experimental de autor individual, sin resultados de evaluación publicados, sin licencia declarada y con 0 descargas en el momento de redactar esta ficha. Su relevancia es, por tanto, la de un artefacto de estudio y reproducción más que la de un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51 668 614 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control reactivo por fotograma; no modela texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica; idiomas no disponibles) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.7.2 |
| Pipeline | robotics |
| Tipo de robot | `so101_follower` |
| Entradas | `observation.state` (6,), `observation.images.handeye` (3, 480, 640), `observation.images.front` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | `chloephyll/pooh-pickup-part2` (50 episodios, 21 937 fotogramas, 30 FPS) |
| Tarea | "place pooh bear into the plate" |
| Pasos de entrenamiento | 10 000 (batch 8, AdamW, lr 1e-05, seed 1000) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación propuesto en el paper "Action Chunking with Transformers" (arXiv:2304.13705). La idea central es predecir un fragmento de acciones futuras (un *chunk*) en vez de una única acción, lo que reduce el problema de error compuesto y permite obtener políticas más estables en manipulación. En la implementación de LeRobot, el modelo combina un codificador de imágenes con un transformer que fusiona la observación visual y el estado propioceptivo del robot para emitir una secuencia de acciones de 6 dimensiones. El número de parámetros (≈51,7 M) es coherente con este tipo de política visual.

El entrenamiento se ha realizado con el dataset `chloephyll/pooh-pickup-part2`, que contiene 50 episodios teleoperados con 21 937 fotogramas a 30 FPS para la tarea "place pooh bear into the plate". La configuración publicada indica 10 000 pasos, batch de 8, optimizador AdamW con tasa de aprendizaje 1e-05 y semilla 1000, utilizando LeRobot 0.7.2. No se menciona uso de RLHF, DPO ni refuerzo; se trata de aprendizaje supervisado por imitación puro.

## Capacidades

- Control robótico de manipulación: predice acciones de 6 dimensiones para un robot `so101_follower`.
- Aprendizaje por imitación a partir de demostraciones teleoperadas, con predicción de *action chunks*.
- Percepción visual multimodal: procesa dos vistas simultáneas (`handeye` y `front`) a 480×640, junto con el estado del robot.
- Ejecución de una tarea específica de pick-and-place: colocar un osito Pooh en un plato.
- Integración con el flujo de LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta generación de texto, razonamiento simbólico, código, tool calling, capacidades de agente ni multilingualidad: es una política de robótica, no un LLM.

## Casos de uso

- Reproducción de experimentos de ACT: el modelo sirve para validar la implementación de LeRobot 0.7.2 y el pipeline de entrenamiento con un caso concreto (pick-and-place de un peluche) sin necesidad de grabar datos propios.
- Aprendizaje del flujo completo de LeRobot: útil como ejemplo didáctico para quienes quieren pasar de la grabación de teleoperación al despliegue en robot real.
- Investigación en manipulación con aprendizaje por imitación: base para estudiar el efecto de los *action chunks* en estabilidad y tasa de éxito, comparando con políticas de una sola acción.
- Prototipado de tareas pick-and-place en el robot `so101_follower`: punto de partida para adaptar la política a objetos o posiciones similares mediante reentrenamiento.
- Benchmark interno de hardware robótico: sirve para medir latencia de inferencia y comportamiento del modelo en el robot objetivo.
- Docencia y talleres de robótica: ejemplo reproducible de política visual con dos cámaras y entradas/salidas bien definidas.
- Reentrenamiento con datos propios: como plantilla de configuración (`--policy.type=act`) para nuevas tareas en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no existen resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 51,7 M de parámetros en safetensors y dos imágenes de 480×640 por paso, cabe holgadamente en GPU consumer de 8-12 GB.
- GPU recomendadas: cualquier GPU NVIDIA moderna con soporte CUDA (RTX 3090, RTX 4090, A100, H100); el cuello de botella real será la latencia del robot y las cámaras, no el modelo.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060 12 GB o superiores, aunque no hay datos publicados de consumo.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) con el robot `so101_follower` y dos cámaras OpenCV a 640×480, 30 FPS. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La ejecución se realiza a la frecuencia de las cámaras (30 FPS según el dataset), pero no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chloephyll/act_pooh_pickup_part2` | ACT (LeRobot) | 51,7 M | No aplica (control por fotograma) | No disponible | Hugging Face Hub, 0 descargas |
| Otras políticas ACT de LeRobot (p. ej. `lerobot/*-act`) | ACT | Variable según configuración | No aplica | Normalmente Apache-2.0 en los repos oficiales de LeRobot (verificar) | Hugging Face Hub |
| Políticas de imitación tipo Diffusion Policy | Diffusion Policy | No disponible en la información | No aplica | Variable | Repositorios de investigación |
| Políticas de imitación tipo VQ-BeT | VQ-BeT | No disponible en la información | No aplica | Variable | Repositorios de investigación |

No se dispone de comparativas cuantitativas publicadas para este modelo concreto, por lo que no es posible contrastar tasas de éxito frente a alternativas.

## Limitaciones y advertencias

- Tarea única y muy acotada: el modelo solo está entrenado para "place pooh bear into the plate"; fuera de ese dominio se espera un comportamiento degradado.
- Sin resultados de evaluación publicados: no hay tasa de éxito conocida en robot real ni condiciones de dificultad documentadas (posición de objetos, iluminación, distractores).
- Licencia no declarada: no es posible determinar las condiciones de uso comercial o de redistribución.
- Sesgos y generalización: al entrenarse con 50 episodios y 10 000 pasos, la robustez ante cambios de iluminación, fondo, posición de cámara o variantes del robot es baja previsiblemente; no hay datos para confirmarlo.
- Cámaras y robot específicos: los nombres de cámara (`handeye`, `front`) y el tipo de robot (`so101_follower`) deben coincidir exactamente con los definidos en el entrenamiento; de lo contrario, la inferencia fallará o producirá acciones erróneas.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo de lenguaje), pero sí existe riesgo de acciones erróneas o inestables por sobreajuste a las demostraciones.
- Metadatos incompletos: no hay información sobre cuantización, idiomas ni formato alternativo de pesos; el repositorio asume carga con la librería `lerobot` en su versión 0.7.2.
- Recomendación de seguridad: al tratarse de una política que controla un actuador físico, conviene ejecutarla con supervisión y con límites de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloephyll/act_pooh_pickup_part2
- Dataset: https://huggingface.co/datasets/chloephyll/pooh-pickup-part2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chloephyll/pooh-pickup-part2
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
