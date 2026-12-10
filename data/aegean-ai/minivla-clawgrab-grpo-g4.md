# aegean-ai/minivla-clawgrab-grpo-g4

## Resumen

MiniVLA-clawgrab-grpo-g4 es un modelo de visión-lenguaje-acción (VLA) de escala muy reducida publicado por aegean-ai. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) con G = 4 sobre una política previamente entrenada por clonación de comportamiento (behavioral cloning), optimizada contra una recompensa dispersa de entrega (sparse delivery reward) durante 400.000 pasos de entorno. El modelo parte de la familia MiniVLA, orientada a control robótico en entornos simulados con observaciones visuales y comandos en lenguaje natural.

El dato más llamativo es su tamaño: 915.853 parámetros totales según los tensores safetensors del repositorio, lo que lo sitúa tres órdenes de magnitud por debajo de los VLA habituales (que rondan los cientos de millones a miles de millones de parámetros). Esto lo convierte en un candidato para experimentación rápida, ablaciones de algoritmos de RL y despliegue en hardware muy limitado, aunque también acota drásticamente su capacidad de generalización.

La relevancia actual del modelo es fundamentalmente metodológica: documenta un pipeline de refinamiento por RL sobre una política de imitación en una tarea concreta de manipulación ("clawgrab"), y sirve como referencia reproducible para estudiar cómo GRPO se comporta en dominios de control continuo con recompensas dispersas. No obstante, la información pública disponible es mínima: la model card solo aporta una tabla con una métrica denominada "history" descrita como "list of 9 values", sin detallar su significado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (VLA; detalles de la red no publicados) |
| Parámetros totales | 915.853 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de identificarlo como un modelo MiniVLA, es decir, un modelo que mapea observaciones visuales y posiblemente instrucciones de lenguaje a acciones de control. Por el nombre y el contexto ("clawgrab", "delivery reward", "environment steps") se infiere un escenario de manipulación robótica con agarre y entrega de objetos, pero no se especifican el codificador visual, el tronco del transformer ni la cabeza de acciones.

El entrenamiento consta de dos fases según la documentación: una primera política de clonación de comportamiento (behavioral cloning) y un posterior ajuste fino con GRPO (Group Relative Policy Optimization) con tamaño de grupo G = 4, optimizando una recompensa dispersa de entrega durante 400.000 pasos de entorno. No se detallan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni innovaciones técnicas como decodificación especulativa o atención lineal. La única métrica reportada es una entrada "history" con 9 valores cuyo significado no se explicita.

## Capacidades

- Control visomotor en entornos simulados: el modelo genera acciones a partir de observaciones, orientado a la tarea de agarre y entrega ("clawgrab").
- Aprendizaje por refuerzo sobre política de imitación: incorpora el efecto del ajuste con GRPO frente a la política base de behavioral cloning.
- Razonamiento multi-paso implícito en la ejecución de la tarea (secuencia de agarre, transporte y entrega), aunque no se documenta explícitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes conversacionales: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión general, audio): no documentadas; la visión se limita presumiblemente a la observación del entorno de la tarea.

## Casos de uso

- Investigación en RL para control robótico: reproducir el pipeline de GRPO con G = 4 sobre una política de imitación y analizar la curva de recompensa en la tarea de entrega, usando el modelo como línea base de bajo coste computacional.
- Ablaciones de recompensas dispersas: comparar el efecto de distintas formulaciones de recompensa de entrega sobre una política MiniVLA, gracias a que el modelo es entrenable en una sola GPU de consumo.
- Prototipado rápido en simulación: validar pipelines de evaluación (rollouts, métricas de éxito de agarre y entrega) antes de escalar a modelos VLA mayores.
- Docencia y divulgación: ilustrar de forma tangible el ciclo imitación → RL en un modelo de menos de un millón de parámetros, apto para demostraciones en aula o notebooks.
- Pruebas de integración con entornos de simulación robótica: conectar el modelo a un simulador para verificar interfaces de observación-acción y medir latencia de inferencia.
- Estudio de limitaciones de escala: analizar hasta qué punto un VLA de 915.853 parámetros puede resolver tareas de manipulación, como referencia negativa frente a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla con la métrica "history" descrita como "list of 9 values", sin nombre de métrica, escala ni comparación con otros modelos; por tanto, no es posible presentar cifras verificables de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (≈3,7 MB de pesos) y del orden de megabytes en fp16; el cuello de botella será el codificador visual y el entorno de simulación, no el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una GTX 1650 o una iGPU moderna; también es viable en CPU para inferencia aislada.
- Cabe en GPU de consumo: sí, con enorme margen; incluso en Raspberry Pi o dispositivos embebidos con suficiente memoria para el stack de inferencia.
- Opciones de despliegue: PyTorch nativo con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (orientados a LLM, no a VLA). Para robótica, lo habitual sería integrarlo en un bucle de simulación propio.
- Latencia y throughput estimados: no disponibles; dependerán del simulador y del codificador visual, no del tamaño del modelo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos VLA (como OpenVLA, RT-2 o MiniVLA base), y las diferencias de escala y tarea impiden una comparación rigurosa sin datos publicados.

## Limitaciones y advertencias

- Model card extremadamente escasa: no se documentan arquitectura, datos de entrenamiento, métricas de éxito ni protocolo de evaluación, lo que impide validar su rendimiento.
- Escala muy reducida (915.853 parámetros): capacidad de generalización limitada y alta probabilidad de sobreajuste a la tarea y al entorno concretos de entrenamiento.
- Recompensa dispersa: el aprendizaje con recompensas de entrega puede producir políticas frágiles ante variaciones del entorno no vistas durante el entrenamiento.
- Riesgo de alucinación o acciones erráticas fuera de la distribución de entrenamiento; en robótica esto se traduce en fallos de agarre o colisiones.
- Idiomas y cobertura lingüística no documentados; no se puede asumir soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un uso en producción.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva propia en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g4
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
