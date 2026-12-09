# advanced-control/act_piper_pour_rice_1208

## Resumen

El modelo `act_piper_pour_rice_1208` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705. Lo desarrolla el usuario `advanced-control` y se distribuye a través de Hugging Face con la librería LeRobot, el framework de aprendizaje automático para robótica real de Hugging Face. No se trata de un modelo de lenguaje, sino de un controlador visomotor que mapea observaciones (estado articular y tres cámaras) a acciones de un brazo robótico.

La política está especializada en una única tarea: verter arroz con un robot Piper, según indica el identificador del dataset asociado (`piper_pour_rice_1208`). Consume un vector de estado de 8 dimensiones y tres imágenes de 360x640 píxeles (cámaras de mano, pecho y cenital), y produce un vector de acción de 7 dimensiones. El checkpoint contiene 51.671.687 parámetros y ocupa aproximadamente 0,2 GB en formato safetensors.

Es relevante como ejemplo reproducible de entrenamiento de políticas ACT con LeRobot 0.6.1: incluye la configuración completa de entrenamiento (100.000 pasos, batch 8, AdamW con learning rate 1e-5) y el dataset de 42 episodios y 58.376 fotogramas a 15 FPS. No obstante, no se han publicado resultados de evaluación en robot real ni métricas de éxito, y el modelo no tiene descargas ni interacciones en el Hub en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.671.687 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (8,), `observation.images.camera_hand` (3, 360, 640), `observation.images.camera_chest` (3, 360, 640), `observation.images.camera_top` (3, 360, 640) |
| Salidas | `action` (7,) |
| Libreria | LeRobot 0.6.1 |
| Tamano del repo | 0,2 GB |
| Dataset de entrenamiento | advanced-control/piper_pour_rice_1208 (42 episodios, 58.376 fotogramas, 15 FPS) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (secuencias cortas de comandos) en lugar de pasos individuales, lo que reduce el error de acumulación típico de los controladores paso a paso. La arquitectura combina un codificador de imágenes (habitualmente un ResNet preentrenado) con un transformer que fusiona las representaciones visuales con el estado articular y genera el chunk de acciones. El modelo se entrena con aprendizaje supervisado sobre demostraciones teleoperadas, sin refuerzo ni RLHF.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-5 y semilla 1000. El dataset contiene 42 episodios de la tarea de verter arroz con un robot Piper, grabados a 15 FPS y con tres cámaras sincronizadas. No se especifica en la model card el número de tokens, la composición del dataset ni si hubo aumento de datos o decodificación especulativa; estos datos no están disponibles.

## Capacidades

- Control visomotor de un brazo robótico Piper para la tarea de verter arroz, a partir de tres vistas de cámara y el estado articular.
- Predicción de chunks de acciones de 7 dimensiones, adecuada para control continuo a la frecuencia de entrenamiento (15 FPS).
- Aprendizaje por imitación a partir de demostraciones teleoperadas; no requiere definición explícita de recompensas.
- Integración nativa con el ecosistema LeRobot: comandos `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento explícito ni capacidades de visión general más allá del codificador visual entrenado para esta tarea.

## Casos de uso

- Automatización de una celda de manipulación con robot Piper: la política ejecuta la secuencia de verter arroz de forma autónoma tras el entrenamiento, adecuada para prototipos de laboratorio y demostraciones de imitación.
- Base para fine-tuning en tareas de vertido: al compartir arquitectura ACT y LeRobot, sirve como punto de partida para reentrenar con nuevos datasets de vertido de granulados (azúcar, legumbres) cambiando solo el dataset.
- Evaluación comparativa de métodos de imitación: útil como referencia reproducible de ACT con hiperparámetros documentados para comparar con Diffusion Policy o VQ-BeT en el mismo banco de pruebas.
- Docencia y formación en robótica de imitación: el repositorio incluye comandos completos de entrenamiento y despliegue, lo que facilita reproducir el flujo en cursos y talleres.
- Investigación en robustez visomotora: permite estudiar la sensibilidad de ACT a cambios de iluminación, posición de objetos o calibración de cámaras en una tarea acotada.
- Integración en pipelines de investigación con LeRobot: el checkpoint se carga directamente con `--policy.path` en scripts de rollout, lo que simplifica la experimentación con distintas estrategias de inferencia.
- Prototipado de control multi-cámara: el uso de tres vistas (mano, pecho, cenital) sirve para evaluar la aportación de cada cámara a la precisión de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en safetensors (51,7 M de parámetros); el cuello de botella es el procesamiento de tres imágenes de 360x640 por paso.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomienda una RTX 3060 o superior para mantener 15 FPS con margen.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía principal; al ser un checkpoint PyTorch en safetensors, también puede cargarse con PyTorch estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la frecuencia de captura de las cámaras (15 FPS en entrenamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_1208 | 51,7 M | no aplica | Vertido de arroz con robot Piper | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | no aplica | Manipulación variada | Apache 2.0 | Hugging Face |
| Diffusion Policy (referencia) | no disponible | no aplica | Manipulación visomotora | según implementación | Repositorios de investigación |
| VQ-BeT (referencia) | no disponible | no aplica | Manipulación visomotora | según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política en robot físico.
- Especialización extrema: entrenada para una única tarea (verter arroz) y un único robot (Piper); no generaliza a otras tareas ni plataformas sin reentrenamiento.
- Dependencia de la configuración de cámaras: los nombres y la resolución de las tres cámaras deben coincidir exactamente con los del entrenamiento (`camera_hand`, `camera_chest`, `camera_top`, 360x640).
- Dataset pequeño: 42 episodios y 58.376 fotogramas son insuficientes para garantizar robustez ante cambios de iluminación, posición de objetos o calibración.
- Riesgo de sobreajuste al entorno de grabación y de fallos por acumulación de error si la frecuencia de control difiere de los 15 FPS de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación comunitaria: el repositorio no ha sido contrastado por terceros.
- No aplica sesgo lingüístico ni alucinación textual, pero sí puede presentar comportamientos erráticos ante observaciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_1208
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_1208
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_1208
