# castanetnicolas/diffusion_state_BS_64_H_16_TASK_three_piece_assembly_ID_q5_175093

## Resumen

Este repositorio contiene una política de imitación para robótica entrenada con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. Se trata de una Diffusion Policy (basada en el paper arXiv:2303.04137), un enfoque que modela el control visuomotor como un proceso generativo de difusión: en lugar de predecir una única acción, genera trayectorias de acción multimodales y suaves, lo que la hace especialmente adecuada para tareas de manipulación con contacto rico. El autor es castanetnicolas y la política está pensada para un robot tipo `panda` (Franka Emika Panda).

El modelo resuelve una tarea concreta de ensamblaje: insertar una primera pieza en una base y después una segunda pieza encima de la primera. Se ha entrenado sobre el dataset MimicGen `mimicgen_three_piece_assembly_d1_state_objects`, con 200 episodios y 67.101 fotogramas a 20 FPS. La política consume únicamente estado (no imágenes): un vector de estado del robot de 9 dimensiones y un vector de estado del entorno de 42 dimensiones, y produce acciones de 7 dimensiones.

Con 250.669.703 parámetros y un tamaño de repositorio de 1,0 GB, es una política de tamaño medio, no un modelo de lenguaje. Su relevancia es acotada: sirve como artefacto reproducible de un experimento de imitation learning en robótica, no como modelo de propósito general. No hay resultados de evaluación publicados ni métricas de éxito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 250.669.703 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de estado) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica; la instrucción de tarea es una cadena fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura es una Diffusion Policy, tal como se describe en el paper arXiv:2303.04137. El modelo trata la generación de acciones como un proceso de difusión: aprende a denoizar trayectorias de acción a partir de ruido, condicionado por el estado de observación. Esto permite representar distribuciones multimodales de acciones y producir secuencias suaves y coherentes temporalmente, algo crítico en manipulación con contacto. La entrada es puramente de estado (sin visión): `observation.state` de forma (9,) y `observation.environment_state` de forma (42,); la salida es `action` de forma (7,).

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `mimicgen_three_piece_assembly_d1_state_objects` (200 episodios, 67.101 fotogramas, 20 FPS). La configuración reportada es: 200.000 pasos de entrenamiento, batch size 64, optimizador Adam, learning rate 0,0001 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en una política de imitación. Tampoco se detalla la composición exacta del dataset más allá del número de episodios y fotogramas, ni si hubo aumento de datos o variaciones de dominio.

## Capacidades

- Generación de trayectorias de acción de 7 dimensiones para un robot `panda` en una tarea de ensamblaje de tres piezas.
- Control visuomotor basado en estado (sin entrada de imagen en esta configuración concreta), condicionado por estado del robot y del entorno.
- Producción de acciones multimodales y suaves gracias al proceso de difusión, adecuado para tareas con contacto.
- Ejecución de una instrucción de tarea fija: "Insert the first piece into the base, then insert the second piece on top of it."
- Integración con el ecosistema LeRobot para rollout y entrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de imitation learning: sirve como checkpoint de referencia para comparar configuraciones de Diffusion Policy en la tarea de ensamblaje de tres piezas, usando `lerobot-rollout` con un robot panda real o simulado.
- Investigación en manipulación con contacto: la naturaleza generativa de la difusión permite estudiar cómo se comportan las trayectorias en tareas de inserción, donde los métodos deterministas suelen fallar.
- Base para fine-tuning con datos propios: el pipeline `lerobot-train` permite reentrenar la política sobre un dataset propio del mismo formato y comparar tasas de éxito.
- Evaluación de pipelines de datos MimicGen: el dataset asociado (200 episodios, 67.101 fotogramas) y esta política permiten validar la cadena completa de generación de datos, entrenamiento y despliegue.
- Docencia y formación en robótica de imitación: ejemplo reproducible de extremo a extremo con LeRobot 0.6.1 y configuración de entrenamiento documentada.
- Pruebas de integración hardware-software: validar la calibración de un panda, cámaras y puertos con una política entrenada antes de abordar tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación con la nota explícita de que no se han proporcionado resultados de éxito ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de éxito, comparativas ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 250,7 M de parámetros, los pesos en precisión de entrenamiento ocupan aproximadamente 1,0 GB (tamaño del repositorio); en fp16 rondarían 0,5 GB y en cuantización de 8 bits unos 0,25 GB, aunque estas cifras son estimaciones a partir del recuento de parámetros y no datos publicados.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia; para entrenamiento con batch 64 y 200.000 pasos se recomienda una GPU con al menos 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo; no confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (diffusion_state_BS_64_H_16) | 250,7 M | Estado (9 + 42) | Ensamblaje de tres piezas (panda) | apache-2.0 | Hugging Face, LeRobot |
| Otras políticas LeRobot `diffusion` | no disponible | Variable | Variable | apache-2.0 (habitual) | Hugging Face, LeRobot |
| Políticas ACT (Action Chunking Transformer) en LeRobot | no disponible | Visión + estado | Manipulación diversa | apache-2.0 (habitual) | Hugging Face, LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a categoría, modalidad de entrada y licencia.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay tasas de éxito publicadas, por lo que no se puede afirmar que la política funcione de forma fiable en un robot real.
- Tarea única y fija: entrenada exclusivamente para el ensamblaje de tres piezas con la instrucción literal indicada; no generaliza a otras tareas sin reentrenamiento.
- Entrada solo de estado: no usa visión, lo que limita la robustez ante cambios de posición de objetos, iluminación o distractores no representados en el estado del entorno.
- Dependencia del entorno de entrenamiento: el dataset proviene de MimicGen, por lo que el rendimiento en el mundo real puede degradarse respecto al simulado.
- Sesgos: no se documentan sesgos específicos, pero al ser una política de imitación hereda los sesgos y limitaciones de las demostraciones de entrenamiento (200 episodios).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generar trayectorias plausibles pero incorrectas en estados fuera de distribución.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Caveat de producción: la model card no documenta calibración, variaciones de hardware ni protocolos de seguridad; su uso en producción requeriría validación propia y medidas de seguridad física en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_state_BS_64_H_16_TASK_three_piece_assembly_ID_q5_175093
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
