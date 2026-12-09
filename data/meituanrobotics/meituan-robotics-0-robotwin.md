# MeituanRobotics/Meituan-Robotics-0-RoboTwin

## Resumen

Meituan-Robotics-0-RoboTwin (MR0-RoboTwin) es una política de vision-language-action (VLA) publicada por Meituan Robotics, adaptada específicamente al benchmark de manipulación robótica RoboTwin. El modelo parte del backbone de lenguaje e imagen Qwen3.5-4B y le añade una cabeza de acción basada en MMDiT (multimodal diffusion transformer) para producir trayectorias de control de 14 dimensiones con un horizonte de 100 pasos. Se distribuye bajo licencia Apache 2.0 y está pensado para investigación y despliegue en robótica de manipulación.

La relevancia del modelo radica en su rendimiento reportado sobre RoboTwin: un 93,22 % de éxito medio en el ajuste limpio y un 93,88 % en el ajuste aleatorizado a lo largo de 50 tareas, según la model card. El repositorio pesa 20,5 GB e incluye el checkpoint completo (`checkpoints/model.pt`), la configuración VLA (`config.full.yaml`), las estadísticas de normalización (`dataset_statistics.json`) y un manifiesto de sumas SHA-256 para verificar la integridad de todos los ficheros.

El modelo se enmarca en el framework interno MR0 (QwenMMDiT) y depende del código del repositorio GitHub de Meituan-Robotics-0 (commit `88c66793` o posterior) para cargarse. No es un modelo de propósito general: su salida son acciones motoras, no texto libre, y está atado a la convención de embodiment `new_embodiment` del benchmark RoboTwin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con backbone Qwen3.5-4B y cabeza de acción MMDiT (QwenMMDiT) |
| Parametros totales | no disponible (backbone base de 4B; total del VLA no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `model.pt`, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (modelo orientado a acciones; el backbone Qwen3.5-4B es multilingüe, pero la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoints/model.pt`), más tokenizer/procesador y configuración en `base_vlm/Qwen3.5-4B-Action/` |

## Arquitectura y entrenamiento

La arquitectura combina un backbone vision-language Qwen3.5-4B con una cabeza de acción MMDiT que genera secuencias de acciones continuas. La salida tiene 14 dimensiones de acción y un horizonte de 100 pasos, lo que permite planificar trayectorias relativamente largas en lugar de acciones aisladas. El checkpoint `model.pt` contiene tanto el backbone Qwen3.5 como la cabeza MMDiT, de modo que no se requiere un fichero de pesos Qwen separado; el directorio `base_vlm/Qwen3.5-4B-Action/` solo aporta tokenizer, procesador y configuración de arquitectura.

El modelo se ha adaptado al benchmark RoboTwin, que evalúa manipulación bimanual en simulación con 50 tareas y dos regímenes (limpio y aleatorizado). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco describe innovaciones de decodificación especulativa o atención lineal. La información disponible se limita a la configuración de despliegue y a los resultados de éxito reportados. Se recomienda fijar el código al commit indicado y usar las estadísticas de normalización incluidas con la clave `new_embodiment` para reproducir el comportamiento.

## Capacidades

- Control robótico de manipulación: genera acciones de 14 dimensiones con horizonte de 100 pasos a partir de observaciones visuales e instrucciones.
- Comprensión vision-language: hereda del backbone Qwen3.5-4B la capacidad de interpretar imágenes y texto como entrada.
- Ejecución de tareas de RoboTwin: entrenado y evaluado en las 50 tareas del benchmark, en ajustes limpio y aleatorizado.
- Política de imitación condicionada por lenguaje: traduce instrucciones en lenguaje natural a trayectorias de acción.
- Integración con el framework MR0: cargable mediante `baseframework.from_pretrained` y compatible con el pipeline de entrenamiento posterior del repositorio.
- Tool calling / function calling: no disponible (no es un modelo conversacional).
- Modo de razonamiento explícito (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación en manipulación bimanual: usar el modelo como política de referencia en RoboTwin para comparar nuevos métodos de VLA con una línea base que reporta 93,22 % y 93,88 % de éxito en los ajustes limpio y aleatorizado.
- Reentrenamiento sobre nuevos embodiments: partir del checkpoint completo y ajustar `framework.qwenvl.checkpoint_path` y `trainer.pretrained_checkpoint` para adaptar la política a un robot distinto, aprovechando que el repositorio incluye configuración y estadísticas de normalización.
- Evaluación de robustez: ejecutar las 50 tareas en el ajuste aleatorizado para medir la degradación frente a variaciones de posición, textura e iluminación, dado que la model card reporta resultados específicos para ese régimen.
- Prototipado de pipelines VLA: integrar el modelo en el framework MR0 para validar la cadena completa de percepción, planificación y control antes de trasladarla a hardware real.
- Benchmarking de cabezas de acción: comparar la cabeza MMDiT con alternativas de difusión o regresión sobre el mismo backbone Qwen3.5-4B, manteniendo constante la parte vision-language.
- Docencia y demostraciones: desplegar el modelo en simulación para ilustrar el funcionamiento de una política VLA entrenada por imitación, con verificación de integridad mediante `SHA256SUMS`.
- Reproducibilidad de resultados: cargar el checkpoint exacto y el código en el commit `88c66793` para replicar las cifras publicadas en el informe técnico.

## Benchmarks y rendimiento

| Benchmark | Ajuste | Métrica | Resultado |
|---|---|---|---|
| RoboTwin (50 tareas) | Limpio | Tasa de éxito media | 93,22 % |
| RoboTwin (50 tareas) | Aleatorizado | Tasa de éxito media | 93,88 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, lo cual es esperable al tratarse de una política de acción y no de un modelo conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 20,5 GB y el backbone es de 4B parámetros, por lo que se requiere al menos una GPU con memoria suficiente para cargar el checkpoint completo en precisión nativa (orientativamente 16-24 GB en FP16/BF16, estimación no confirmada por el autor).
- GPU recomendadas: no especificadas en la model card; por tamaño del backbone, una GPU de datacenter (A100, H100) o una consumer de gama alta (RTX 4090) son candidatas razonables.
- ¿Cabe en GPU consumer?: probablemente sí en GPUs con 24 GB o más, aunque no está verificado por el autor.
- Opciones de despliegue: el cargador oficial es el framework MR0 (`baseframework.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a una política de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento RoboTwin | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meituan-Robotics-0-RoboTwin | Backbone 4B + cabeza MMDiT | no disponible | 93,22 % limpio / 93,88 % aleatorizado | Apache 2.0 | Hugging Face |
| Otras políticas VLA (p. ej. variantes de OpenVLA, π0) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de modelos comparables sobre RoboTwin, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre RoboTwin, el modelo puede heredar sesgos del simulador y de las distribuciones de las 50 tareas.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero la política puede generar trayectorias inválidas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara; el modelo está atado al embodiment `new_embodiment` y a las estadísticas de normalización incluidas, por lo que su uso fuera de RoboTwin requiere reentrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el backbone Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad.
- Dependencia de código externo: la carga requiere el repositorio GitHub en el commit `88c66793` o posterior; versiones anteriores pueden no ser compatibles.
- Integridad de ficheros: es imprescindible ejecutar `sha256sum -c SHA256SUMS` tras la descarga para descartar corrupción del checkpoint de 20,5 GB.
- Validación en simulación: los resultados reportados son sobre RoboTwin; no hay evidencia publicada de transferencia a hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/MeituanRobotics/Meituan-Robotics-0-RoboTwin
- Informe técnico (arXiv): https://arxiv.org/abs/2611.08577
- Código: https://github.com/meituan/Meituan-Robotics-0
- Guía de inicio: https://github.com/meituan/Meituan-Robotics-0/blob/main/GETTING_STARTED.md
- Commit de referencia: https://github.com/meituan/Meituan-Robotics-0/commit/88c667933dfc941a71c9b142eb84b716ac4f0707
- Qwen: https://github.com/QwenLM
- StarVLA: https://github.com/starVLA/starVLA
- RoboTwin: https://github.com/RoboTwin-Platform/RoboTwin
