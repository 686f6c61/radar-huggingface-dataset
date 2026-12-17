# kavin734/onehandedsort_act3

## Resumen

`kavin734/onehandedsort_act3` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. La desarrolla el usuario kavin734 y se distribuye a través del ecosistema LeRobot de Hugging Face, orientado a aprendizaje por imitación en robots reales. El modelo resuelve una tarea concreta de manipulación: recoger un cubo ("pick up the cube") a partir de observaciones de estado y dos cámaras.

La política consume un vector de estado de 8 dimensiones y dos imágenes RGB de 360x360 píxeles (cámaras `right` y `overview`), y produce un vector de acción de 8 dimensiones. En lugar de predecir acciones paso a paso, ACT predice fragmentos cortos de acciones (action chunks), lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación con datos de teleoperación.

El modelo tiene 51.672.712 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. Es relevante como ejemplo reproducible de un pipeline completo de LeRobot: dataset público, configuración de entrenamiento documentada y comandos de despliegue e inferencia listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT) |
| Parametros totales | 51.672.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | specialist |
| Camaras | right, overview |
| Entrada observation.state | STATE, shape (8,) |
| Entrada observation.images.right | VISUAL, shape (3, 360, 360) |
| Entrada observation.images.overview | VISUAL, shape (3, 360, 360) |
| Salida action | ACTION, shape (8,) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos de acciones de longitud fija en lugar de un único paso. La arquitectura combina un codificador de imágenes (resNet o similar, según la implementación de LeRobot) con un transformer que fusiona las representaciones visuales y el estado proprioceptivo para generar el chunk de acciones. Al predecir varios pasos a la vez, el modelo mitiga el sesgo de compuesto (compounding error) típico de las políticas paso a paso y suele alcanzar tasas de éxito altas en tareas de manipulación con datos teleoperados.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `kavin734/onehandedsort`, que contiene 148 episodios y 40.039 fotogramas a 30 FPS, con la tarea "pick up the cube". La configuración documentada es: 80.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo adicionales; el método es puramente supervisado a partir de demostraciones.

## Capacidades

- Generación de acciones robóticas de 8 dimensiones a partir de estado y dos vistas de cámara.
- Aprendizaje por imitación a partir de datos teleoperados (148 episodios, 40.039 fotogramas).
- Predicción de action chunks, lo que reduce la acumulación de errores en tareas de manipulación.
- Fusión multimodal de estado proprioceptivo (8 dimensiones) con dos imágenes RGB de 360x360.
- Ejecución autónoma de la tarea "pick up the cube" en un robot de tipo `specialist`.
- Compatible con el flujo de LeRobot: `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni capacidades multilingües.

## Casos de uso

- Recogida automatizada de objetos en laboratorio: la política ejecuta la tarea "pick up the cube" sobre un robot de tipo `specialist` con dos cámaras, usando `lerobot-rollout` con `--policy.path=kavin734/onehandedsort_act3` y una duración configurable.
- Base para reentrenamiento en nuevas tareas: el repositorio sirve como plantilla para entrenar políticas ACT con `lerobot-train --policy.type=act` sobre datasets propios, reutilizando la configuración documentada (80.000 pasos, batch 32, AdamW, lr 1e-5).
- Investigación en aprendizaje por imitación: permite reproducir el método ACT con un dataset público y una configuración de entrenamiento conocida, útil para comparar variantes de codificadores visuales o de chunk size.
- Evaluación de pipelines de teleoperación: el dataset asociado (148 episodios a 30 FPS) y la política entrenada permiten medir la calidad de las demostraciones y su impacto en la tasa de éxito.
- Integración en cadenas de montaje sencillas: para tareas de pick-and-place con un único objeto y posiciones acotadas, una política ACT entrenada con suficientes episodios puede sustituir a un script de control programado.
- Benchmarking de hardware robótico: al ser una política pequeña (51,7 M de parámetros), es adecuada para medir latencia de inferencia en GPUs de consumo y en equipos embebidos con GPU integrada.
- Docencia y prototipado: el flujo completo (grabar datos, entrenar, desplegar) está documentado en las guías de LeRobot, lo que facilita su uso en cursos y talleres de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 51,7 M de parámetros en fp32, el peso ocupa aproximadamente 0,2 GB; sumando activaciones de dos imágenes de 360x360 y el estado, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente; se recomienda una RTX 3060 o superior para margen.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `lerobot-rollout` (flujo oficial documentado), con `--strategy.type=base` para ejecución sin grabación de episodios. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El modelo opera a 30 FPS según la tasa del dataset, pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/onehandedsort_act3 | 51.672.712 | Estado (8,) + 2 imagenes 360x360 | Pick up the cube (ACT) | no disponible | Hugging Face Hub |
| Otras politicas ACT en LeRobot | no disponible | no disponible | Manipulacion variada | variable | Hugging Face Hub |
| Politicas Diffusion Policy (LeRobot) | no disponible | no disponible | Manipulacion variada | variable | Hugging Face Hub |
| Politicas VLA (p. ej. SmolVLA) | no disponible | imagen + texto | Tareas guiadas por lenguaje | variable | Hugging Face Hub |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas, ya que la model card no publica tasas de éxito. La comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación en robot real; se desconoce la tasa de éxito de la política.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- La política está entrenada para una única tarea ("pick up the cube") y un robot de tipo `specialist`; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Depende de la configuración exacta de cámaras (`right` y `overview`) y de sus índices y resolución; un cambio en la disposición o en las claves de observación invalida la política.
- El dataset de entrenamiento es pequeño (148 episodios, 40.039 fotogramas), lo que limita la robustez frente a variaciones de iluminación, posiciones de objetos o distractores.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni capacidades multilingües.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación indicada en los metadatos (2026-12-17) es posterior a la fecha actual; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/onehandedsort_act3
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/onehandedsort
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/onehandedsort
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
