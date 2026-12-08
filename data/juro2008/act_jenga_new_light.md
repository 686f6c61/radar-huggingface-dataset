# Juro2008/act_jenga_new_light

## Resumen

`act_jenga_new_light` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un algoritmo de aprendizaje por imitación presentado en el paper arXiv 2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario Juro2008 en Hugging Face y se ha entrenado y subido con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. Está asociado al dataset `Juro2008/so101_jenga_new_light`, lo que sugiere un entrenamiento sobre una tarea concreta de manipulación con el brazo SO-101 (apilar o manipular piezas de Jenga).

Con 51.668.614 parámetros y un repositorio de solo 0,2 GB en formato safetensors, es un modelo compacto pensado para control de robots de bajo coste, no para inferencia de lenguaje general. No es un modelo de lenguaje: no procesa texto ni responde prompts, sino que mapea observaciones visuales y de estado del robot a comandos de acción. Su relevancia es la de un artefacto reproducible de investigación en robótica: cualquiera con el hardware adecuado puede cargarlo y ejecutar la política entrenada.

La licencia Apache 2.0 permite uso comercial y modificación, aunque el alcance práctico está limitado a la tarea y el robot concretos con los que se entrenó. Es un ejemplo típico de política ACT de un solo dataset, útil como referencia para quien quiera replicar el pipeline de LeRobot o adaptar el método a su propio robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un codificador visual (típicamente ResNet preentrenado) que procesa las imágenes de las cámaras del robot con un transformer que actúa como decodificador de acciones. La innovación central del método es predecir *chunks* de acciones de longitud fija (varias decenas de pasos) en lugar de una sola acción por inferencia, lo que reduce el error de acumulación y suaviza el control. El transformer usa atención sobre las observaciones y aprende una representación latente de la tarea mediante un cuello de botella estilo VAE, lo que ayuda a modelar la multimodalidad de las demostraciones humanas.

El entrenamiento es de imitación supervisada sobre teleoperación: el dataset `Juro2008/so101_jenga_new_light` contiene episodios de demostración grabados con el brazo SO-101, con observaciones visuales y de estado articular y las acciones correspondientes. No se documentan en la información disponible el número de episodios, la composición exacta del dataset ni si hubo aumentos de datos. Tampoco se indica si se aplicó RLHF o ajuste posterior; en ACT el pipeline habitual es solo imitación supervisada.

## Capacidades

- Control de robot manipulador: genera secuencias de acciones articulares a partir de observaciones visuales y de estado.
- Aprendizaje por imitación: reproduce la tarea demostrada en el dataset de entrenamiento (manipulación de piezas de Jenga con el SO-101).
- Predicción de chunks de acción: emite varios pasos de control por inferencia, lo que mejora la estabilidad frente a políticas paso a paso.
- Procesamiento visual: integra cámaras del robot como entrada (número y resolución según configuración de entrenamiento, no documentados).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Replicación de investigación en robótica: cargar la política con LeRobot y evaluar la tarea de Jenga sobre un SO-101 para reproducir resultados de ACT en hardware de bajo coste.
- Base para fine-tuning en tareas similares: servir como punto de partida para reentrenar con un dataset propio de manipulación de objetos pequeños y ligeros.
- Docencia y formación: ejemplo didáctico completo de un pipeline de aprendizaje por imitación (dataset, entrenamiento, evaluación) con LeRobot.
- Benchmark interno de manipulación: comparar la política ACT contra otros métodos (Diffusion Policy, VQ-BeT) en la misma tarea y robot.
- Pruebas de integración de LeRobot: validar el flujo `lerobot-train` / `lerobot-record` en un entorno controlado antes de escalar a tareas propias.
- Demostraciones de robótica de escritorio: ejecutar la política en un SO-101 de sobremesa para mostrar manipulación precisa de piezas pequeñas en ferias o laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100); para entrenamiento se recomienda al menos 8-12 GB de VRAM según tamaño de lote y resolución de imagen.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la GPU, del número de cámaras y de la longitud del chunk de acción configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_jenga_new_light (este) | 51,7 M | no aplica | Manipulación Jenga con SO-101 | apache-2.0 | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | ~50 M típicamente | no aplica | Manipulación diversa según dataset | apache-2.0 | Hugging Face / LeRobot |
| Diffusion Policy | no disponible | no aplica | Manipulación por difusión de acciones | según implementación | Repos de investigación |
| VQ-BeT | no disponible | no aplica | Manipulación por cuantización de comportamiento | según implementación | Repos de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Política específica de tarea: entrenada para una tarea concreta (Jenga con SO-101); no generaliza a otros objetos, robots o entornos sin reentrenamiento.
- Sin capacidades de lenguaje: no responde a instrucciones textuales ni mantiene conversaciones; no debe evaluarse como un LLM.
- Datos de entrenamiento no documentados: se desconoce el número de episodios, la variabilidad de condiciones y la cobertura de escenarios, lo que impide estimar su robustez.
- Riesgo de sobreajuste al entorno de grabación: cambios de iluminación, fondo o posición de cámara pueden degradar el rendimiento.
- Sin benchmarks publicados: no hay métricas de éxito verificables en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- No hay información sobre sesgos, alucinación (no aplica en el sentido textual) ni limitaciones idiomáticas porque el modelo no opera con lenguaje.
- Para producción robótica real se requiere validación de seguridad del controlador y del robot, no incluida en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juro2008/act_jenga_new_light
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: https://huggingface.co/datasets/Juro2008/so101_jenga_new_light
