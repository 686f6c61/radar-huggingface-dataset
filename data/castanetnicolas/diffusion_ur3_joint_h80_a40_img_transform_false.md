# castanetnicolas/diffusion_ur3_joint_H80_A40_IMG_TRANSFORM_FALSE

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el método Diffusion Policy sobre el framework LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de imitación para robótica que transforma observaciones (estado articular de 7 dimensiones y dos imágenes RGB de 240x320) en comandos de acción de 7 dimensiones para un brazo robótico Universal Robots UR3. El autor es el usuario de Hugging Face castanetnicolas y el modelo se distribuye con licencia Apache 2.0.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de un único autor, con cero descargas y cero likes en el momento de la consulta, entrenado sobre un dataset de nombre "test" con una única tarea denominada "test". No hay resultados de evaluación publicados, ni benchmarks, ni demostraciones. Debe interpretarse como un ejemplo reproducible de entrenamiento de Diffusion Policy con LeRobot más que como un modelo listo para producción.

El modelo tiene 89.274.311 parámetros (dato real de los pesos en safetensors), ocupa 0,4 GB en el repositorio y fue entrenado durante 200.000 pasos con batch de 64, optimizador Adam y tasa de aprendizaje 1e-4. La arquitectura subyacente es la Diffusion Policy descrita en el paper arXiv 2303.04137, que modela el control visuomotor como un proceso generativo de difusión para producir trayectorias de acción suaves y multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementado en LeRobot 0.6.1 |
| Parametros totales | 89.274.311 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa horizonte de predicción de acciones, no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | UR3 (Universal Robots) |
| Entradas | observation.state (7,), observation.images.front (3, 240, 320), observation.images.wrist (3, 240, 320) |
| Salidas | action (7,) |
| Dataset de entrenamiento | castanetnicolas/ur3_50_test_0_joint (100 episodios, 47.701 frames, 30 FPS) |
| Pasos de entrenamiento | 200.000 |
| Batch size | 64 |
| Optimizador | Adam |
| Learning rate | 1e-4 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

La arquitectura sigue el método Diffusion Policy: en lugar de predecir directamente una acción, el modelo aprende a generar trayectorias de acción mediante un proceso de difusión condicionado por las observaciones (estado articular y dos vistas de cámara, frontal y de muñeca). Este enfoque produce acciones suaves y multimodales, lo que resulta especialmente útil en tareas de manipulación con contactos ricos, donde los métodos de regresión directa tienden a promediar modos de acción incompatibles.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset castanetnicolas/ur3_50_test_0_joint, compuesto por 100 episodios y 47.701 frames a 30 FPS, con una única tarea etiquetada como "test". Se ejecutaron 200.000 pasos con batch de 64, Adam, learning rate 1e-4 y semilla 1000. No se documenta en la model card el número de tokens, la composición del dataset más allá de las cifras citadas, ni si hubo ajuste por RLHF o DPO (no aplica en este tipo de política). Tampoco se detalla la innovación técnica concreta más allá del propio método Diffusion Policy referenciado.

## Capacidades

- Control visuomotor de un brazo UR3 a partir de estado articular e imágenes frontal y de muñeca.
- Generación de trayectorias de acción multimodales y suaves mediante difusión, adecuadas para manipulación con contactos.
- Imitación de una tarea concreta ("test") a partir de demostraciones teleoperadas.
- Entrada multimodal: estado propioceptivo de 7 dimensiones más dos flujos de imagen RGB de 240x320.
- Salida de acciones de 7 dimensiones (previsiblemente 6 articulaciones más pinza, aunque la model card no lo desglosa).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades generativas fuera del control robótico.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como referencia práctica para validar una instalación de LeRobot 0.6.1 y el pipeline completo de entrenamiento e inferencia sobre un UR3.
- Manipulación con contactos en laboratorio: el enfoque de difusión genera trayectorias suaves que pueden ser útiles en tareas de ensamblaje o inserción donde la regresión directa falla.
- Base para fine-tuning con datos propios: al estar en formato safetensors y cargarse con `lerobot-train`, puede reentrenarse sobre un dataset propio del mismo robot y tarea.
- Docencia y formación en imitation learning: el repositorio incluye comandos de rollout y entrenamiento que permiten montar un taller end-to-end con un UR3 real.
- Evaluación comparativa de métodos de política (diffusion frente a ACT o VQ-BeT) sobre el mismo dataset y robot.
- Prototipado de pipelines de robótica con Hugging Face Hub: integración con `lerobot-rollout` y visualización del dataset mediante el Space oficial de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño de los pesos (89,3 M de parámetros, 0,4 GB en safetensors) es previsible que quepa en cualquier GPU consumer con al menos 4 GB, aunque no se confirma.
- GPU recomendadas: no especificadas por el autor. El nombre del repositorio incluye "H80_A40", lo que sugiere que el entrenamiento se realizó en una NVIDIA A40, pero no se documenta.
- Cabe en GPU consumer: muy probablemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), tal y como indica la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas de LeRobot (ACT, VQ-BeT, TDMPC) ni con otras implementaciones de Diffusion Policy, y no se dispone de métricas para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo experimental de un único autor, con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real de la política.
- Entrenado sobre un dataset con tarea etiquetada como "test": el nombre sugiere un conjunto de pruebas, no una tarea de producción definida.
- Específico para el robot UR3 y para la configuración exacta de cámaras (`front`, `wrist`) y resolución 240x320; no es transferible a otro robot o montaje sin reentrenamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe confundirse con un LLM ni usarse como tal.
- Riesgo de sobreajuste o de comportamiento errático fuera de la distribución de demostraciones; no se documentan análisis de robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y de garantías hace desaconsejable su uso en entornos reales sin validación previa.
- No se documentan sesgos (no aplica en el sentido habitual de modelos de lenguaje), pero sí posibles sesgos de datos derivados de las demostraciones teleoperadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H80_A40_IMG_TRANSFORM_FALSE
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv 2303.04137)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
