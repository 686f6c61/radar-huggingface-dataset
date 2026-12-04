# castanetnicolas/diffusion_ur3_ee_H104_A60_IMAGE_TRANSFORM_false

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el método Diffusion Policy, publicado originalmente en el paper arXiv 2303.04137. No se trata de un modelo de lenguaje, sino de una política de robótica que trata el control visuomotor como un proceso generativo de difusión, produciendo trayectorias de acción suaves y multi-paso adecuadas para manipulación con contacto rico. El autor es castanetnicolas y la política se ha entrenado y publicado mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica real.

El modelo está especializado en un robot UR3 con dos cámaras (frontal y de muñeca) y consume un vector de estado de 7 dimensiones junto con dos imágenes de 3x240x320 píxeles, emitiendo una acción de 7 dimensiones. Cuenta con 89.274.311 parámetros en formato safetensors y un tamaño de repositorio de 0,4 GB. El dataset de entrenamiento contiene 100 episodios y 47.701 fotogramas a 30 FPS, con una única tarea denominada "test".

La relevancia de esta ficha es limitada: se trata de un artefacto experimental de un autor individual, sin resultados de evaluación publicados, sin descargas ni interacciones, y entrenado sobre un dataset de prueba. Resulta útil como ejemplo reproducible del flujo de trabajo de LeRobot con Diffusion Policy sobre un UR3, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión) |
| Parametros totales | 89.274.311 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | ur3 |
| Camaras | front, wrist |
| Entrada observation.state | STATE, shape (7,) |
| Entrada observation.images.front | VISUAL, shape (3, 240, 320) |
| Entrada observation.images.wrist | VISUAL, shape (3, 240, 320) |
| Salida action | ACTION, shape (7,) |
| Dataset de entrenamiento | castanetnicolas/ur3_50_test_0_ee (100 episodios, 47.701 fotogramas, 30 FPS) |
| Tarea | "test" |
| Pasos de entrenamiento | 200.000 |
| Batch size | 64 |
| Optimizador | adam |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La política sigue el paradigma de Diffusion Policy: en lugar de regresar directamente una acción, modela la distribución de trayectorias de acción mediante un proceso de difusión, generando secuencias de acciones suaves y multi-paso. Esto resulta especialmente adecuado para tareas de manipulación con contacto, donde las políticas deterministas tienden a producir movimientos bruscos o multimodales mal capturados. La entrada combina el estado propioceptivo del robot (7 dimensiones) con dos flujos visuales (cámara frontal y de muñeca, 3x240x320 cada uno), y la salida es un vector de acción de 7 dimensiones, coherente con un UR3 de 6 grados de libertad más pinza.

El entrenamiento se realizó con LeRobot 0.6.1 durante 200.000 pasos, con batch size de 64, optimizador Adam y learning rate 0,0001, sobre un dataset de 100 episodios y 47.701 fotogramas a 30 FPS capturados en un UR3. No se especifica en la información disponible el número de tokens ni la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este contexto de aprendizaje por imitación). Tampoco se detalla la arquitectura interna de la red de difusión (número de pasos de difusión, tipo de backbone visual, etc.).

## Capacidades

- Generación de trayectorias de acción multi-paso para control visuomotor de un robot UR3.
- Manipulación con contacto rico gracias al modelado generativo por difusión.
- Fusión de información visual de dos cámaras (frontal y de muñeca) con el estado propioceptivo del robot.
- Ejecución de la tarea "test" definida en el dataset de entrenamiento.
- Despliegue mediante el comando `lerobot-rollout` con `--strategy.type=base`.
- Reentrenamiento o ajuste fino mediante `lerobot-train` con `--policy.type=diffusion`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Reproducción del flujo de trabajo de LeRobot con Diffusion Policy: sirve como ejemplo práctico para aprender a entrenar y desplegar una política de imitación sobre un UR3, usando los comandos `lerobot-train` y `lerobot-rollout` documentados en la model card.
- Prototipado de manipulación con contacto en laboratorio: la naturaleza generativa de la difusión produce trayectorias suaves adecuadas para tareas como empujar, ensamblar o insertar objetos, donde las políticas deterministas suelen fallar.
- Evaluación comparativa de métodos de imitación: al estar entrenada con una configuración concreta (200.000 pasos, batch 64, lr 0,0001, semilla 1000), permite replicar el experimento y comparar con otras políticas de LeRobot bajo las mismas condiciones.
- Base para ajuste fino en tareas específicas: el checkpoint puede servir como inicialización para reentrenar con un dataset propio del mismo robot y cámaras, reduciendo el coste frente a entrenar desde cero.
- Docencia y divulgación en robótica de imitación: el repositorio incluye instrucciones completas de instalación, grabación de datos y entrenamiento, lo que lo hace útil como material de formación.
- Integración en pipelines de investigación con LeRobot: al estar en formato safetensors y cargarse con la librería lerobot, se puede incorporar en scripts de evaluación automatizada o en entornos simulados compatibles con la API de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 89,3 millones de parámetros en safetensors y un tamaño de repositorio de 0,4 GB, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo, una RTX 3060, RTX 4090 o cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para inferencia; para entrenamiento con batch 64 y dos flujos visuales se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs modernas con suficiente VRAM para el modelo y los buffers de imagen.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar como referencia metodológica el paper original de Diffusion Policy (arXiv 2303.04137), pero no se ofrecen datos numéricos comparativos de rendimiento entre políticas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_ur3_ee_H104_A60_IMAGE_TRANSFORM_false | 89,3 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado resultados de evaluación: se desconoce la tasa de éxito real de la política en la tarea "test".
- El dataset de entrenamiento se denomina "ur3_50_test_0_ee" y la tarea es "test", lo que sugiere un carácter experimental y no un modelo validado para producción.
- Específica para un robot UR3 con dos cámaras concretas (frontal y de muñeca) y una disposición física determinada; no es portable a otros robots o configuraciones de cámara sin reentrenamiento.
- Solo cubre una única tarea ("test"); no generaliza a otras tareas de manipulación.
- Sin descargas ni interacciones en Hugging Face en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingües.
- Riesgo de sobreajuste al entorno de captura (iluminación, posiciones de objetos, fondo) inherente al aprendizaje por imitación con 100 episodios.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación y el carácter experimental desaconsejan su uso en producción sin validación adicional.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma por no aplicar a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_ee_H104_A60_IMAGE_TRANSFORM_false
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_ee
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_ee
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
