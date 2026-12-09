# lenawngr/ACT_pick-place_L_nv_cs46_v2

## Resumen

ACT_pick-place_L_nv_cs46_v2 es una política de imitación para robótica basada en Action Chunking with Transformers (ACT), publicada por el usuario lenawngr en Hugging Face a través de la librería LeRobot. El modelo no es un LLM ni un modelo generativo de texto: es un controlador visuomotor entrenado para resolver una tarea concreta de pick-and-place sobre un robot SO-101 (un brazo manipulador de bajo coste de la familia SO-ARM). Predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suaviza la ejecución.

El modelo tiene 51.613.318 parámetros (dato real de los safetensors) y un tamaño de repositorio de 0,2 GB, lo que refleja un transformer compacto con encoder visual y decoder de acciones. Fue entrenado sobre el dataset lenawngr/pick-place_so101, presumiblemente teleoperado, siguiendo el flujo estándar de LeRobot. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de la atribución.

Su relevancia es práctica más que de investigación: sirve como ejemplo reproducible de un pipeline completo de imitation learning (dataset teleoperado, entrenamiento con `lerobot-train`, evaluación con `lerobot-record`) y como punto de partida para quien quiera replicar o adaptar políticas ACT a tareas de manipulación con hardware asequible. No es un modelo de propósito general: su utilidad está acotada a la tarea y al robot con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con encoder visual y decoder de acciones que predice chunks de acciones |
| Parametros totales | 51.613.318 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; la "ventana" es la observación visual y el estado del robot por paso) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | lenawngr/pick-place_so101 |
| Tamano del repo | 0,2 GB |
| Descargas / likes | 22 / 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers), descrito en el paper arXiv:2304.13705, es un método de imitation learning que combina un encoder visual (típicamente una CNN tipo ResNet sobre las imágenes de cámara) con un transformer que genera secuencias de acciones en lugar de una acción por paso. Esta predicción por chunks (típicamente decenas de pasos por chunk) mitiga el problema de acumulación de error de las políticas paso a paso y permite un control más suave. El modelo suele entrenarse con un objetivo de regresión sobre las acciones teleoperadas, con una componente de estilo CVAE (variable latente) en la formulación original para capturar la multimodalidad de las demostraciones.

En este caso concreto, el entrenamiento se ha realizado con LeRobot sobre el dataset lenawngr/pick-place_so101, que contiene episodios de teleoperación de una tarea de pick-and-place sobre un SO-101. No se documentan en la model card el número de episodios, la composición exacta del dataset, el número de pasos de entrenamiento ni si se aplicaron técnicas adicionales (aumento de datos, RLHF/DPO no aplican aquí). La model card remite a la guía de entrenamiento de LeRobot para reproducir el flujo con `lerobot-train --policy.type=act`.

## Capacidades

- Control visuomotor de manipulación: genera comandos de articulaciones para ejecutar una tarea de pick-and-place sobre el robot SO-101.
- Predicción por chunks de acciones: reduce el error acumulado y produce trayectorias más suaves que políticas paso a paso.
- Imitation learning a partir de datos teleoperados: aprende la política directamente del dataset, sin recompensas ni entorno simulado.
- Integración con el ecosistema LeRobot: entrenamiento (`lerobot-train`), evaluación e inferencia (`lerobot-record`) y publicación en el Hub.
- Ejecución en hardware asequible: el tamaño del modelo (51,6 M de parámetros, 0,2 GB) permite inferencia en GPU de consumo.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual, visión general, audio ni capacidades multilingües: es una política robótica específica de tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recogida y colocación sobre el SO-101 para la que fue entrenado, sirviendo como referencia de rendimiento de una política ACT en hardware de bajo coste.
- Reproducción de pipelines de imitation learning: se usa como checkpoint de partida para validar el flujo completo de LeRobot (dataset teleoperado, entrenamiento, evaluación con `lerobot-record` y `--episodes=10`).
- Base para fine-tuning en tareas similares: al estar en safetensors y con licencia Apache 2.0, puede reentrenarse sobre nuevos datasets de pick-and-place con el mismo robot y adaptarse a variaciones de objeto o posición.
- Docencia y formación en robótica: ejemplo didáctico de política visuomotora con 51,6 M de parámetros que cabe en una GPU de consumo y se entrena en horas, no días.
- Benchmark interno de manipulación: comparar la tasa de éxito de esta política ACT frente a alternativas (Diffusion Policy, VQ-BeT) sobre el mismo setup SO-101 y el mismo dataset.
- Prototipado de células de manipulación: integrar el checkpoint en una estación de trabajo con brazo SO-101 para validar la viabilidad de una tarea antes de invertir en datos y entrenamiento propios.
- Evaluación de robustez ante cambios de iluminación o posición de cámara: al ser un modelo pequeño, permite iterar rápidamente sobre condiciones de dominio y medir la degradación de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, número de episodios de evaluación ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,6 M de parámetros (0,2 GB de pesos); el consumo real depende del encoder visual y del tamaño de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento, se recomienda una RTX 3090/4090 o una A100 si se quiere acortar el tiempo de entrenamiento.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con suficiente memoria compartida para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que internamente usa PyTorch; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput: no disponibles. Al ser un modelo de 51,6 M de parámetros, la latencia por chunk debería ser de pocos milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT_pick-place_L_nv_cs46_v2 (este) | 51,6 M | ACT, imitation learning | Chunks de acciones; tarea pick-and-place SO-101 | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (Chi et al., 2023) | Variable (típicamente 10-100 M) | Política de difusión para acciones | Chunks de acciones; múltiples tareas | MIT (implementación de referencia) | Repos públicos y LeRobot |
| VQ-BeT (Lee et al., 2024) | Variable | Política con discretización vectorial | Chunks de acciones; tareas de manipulación | MIT | Repos públicos y LeRobot |
| RT-1 / RT-2 (Google DeepMind) | 35 M / miles de millones | Transformer visuomotor a gran escala | Multi-tarea, multi-robot | No comercial / propietaria | No públicos en su mayoría |

La comparación cuantitativa de rendimiento no está disponible: no hay tasas de éxito publicadas para este checkpoint ni una evaluación común con las alternativas.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (pick-and-place) y un único robot (SO-101); fuera de ese dominio su comportamiento no está garantizado.
- Dependencia del dataset: el rendimiento está acotado por la calidad y cobertura del dataset lenawngr/pick-place_so101, cuyos detalles (episodios, variabilidad, condiciones) no se documentan.
- Sin benchmarks publicados: no hay tasas de éxito ni métricas de robustez, por lo que no se puede evaluar su calidad sin reproducir la evaluación.
- Riesgo de sobreajuste al entorno: cambios de iluminación, posición de cámara, fondo u objetos pueden degradar la política sin que se documente su tolerancia.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de texto, visión general ni agente conversacional.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no hay restricciones adicionales documentadas, pero conviene revisar las licencias de las dependencias (LeRobot, PyTorch) y del dataset asociado.
- Sin garantías de seguridad física: al controlar un brazo real, es responsabilidad del usuario implementar límites de par, paradas de emergencia y validación en entorno simulado antes de operar cerca de personas.
- Modelo de nicho con pocas descargas (22) y ningún like: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lenawngr/ACT_pick-place_L_nv_cs46_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/lenawngr/pick-place_so101
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
