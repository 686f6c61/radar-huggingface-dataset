# kamus1018/bib_c2

## Resumen

`kamus1018/bib_c2` es una política de robótica entrenada con LeRobot que implementa el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. No es un modelo de lenguaje: es un modelo de aprendizaje por imitación que, a partir de observaciones visuales y del estado del robot, predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error acumulado y mejora la estabilidad en tareas de manipulación.

El modelo lo publica el usuario kamus1018 y se ha entrenado sobre el dataset `kamus1018/bib`, presumiblemente con teleoperación de un brazo robótico tipo SO-100 (la documentación de LeRobot usa `so100_follower` como ejemplo de evaluación). Cuenta con 51.596.934 parámetros en formato safetensors y un repositorio de 0,4 GB, un tamaño típico para políticas ACT con encoder visual ResNet y un transformer encoder-decoder compacto.

Su relevancia es práctica: permite reproducir un pipeline completo de entrenamiento y evaluación de políticas robóticas con la CLI de LeRobot, bajo licencia Apache 2.0, y sirve como punto de partida para quien quiera adaptar ACT a su propio robot o dataset. Al ser un modelo de robótica y no de texto, muchas de las secciones habituales de una ficha de LLM (idiomas, contexto, benchmarks de lenguaje) no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer encoder-decoder con encoder visual, aprendizaje por imitación |
| Parametros totales | 51.596.934 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada/salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un encoder visual (típicamente ResNet preentrenado) que procesa las imágenes de las cámaras del robot con un transformer encoder-decoder que fusiona la observación visual, el estado de las articulaciones y una representación latente de la variable de estilo (z). La salida es un chunk de acciones de longitud fija, lo que mitiga el problema de la predicción de un solo paso y el consiguiente error compuesto. El paper original introduce además el *temporal ensembling*, que promedia predicciones solapadas entre chunks consecutivos para suavizar la trayectoria.

El entrenamiento es de imitación supervisada sobre datos de teleoperación: el dataset `kamus1018/bib` contiene episodios demostrados por un operador humano, y la política aprende a reproducir la distribución de acciones condicionada a las observaciones. No se documenta en la información disponible el número de episodios, la composición exacta del dataset, el número de pasos de entrenamiento ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco se indica el robot objetivo ni la configuración de cámaras.

## Capacidades

- Predicción de chunks de acciones para control de robots manipuladores (aprendizaje por imitación).
- Procesamiento de observaciones multimodales: imágenes de cámara y estado de articulaciones del robot.
- Ejecución de tareas de manipulación aprendidas de demostraciones humanas (teleoperación).
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Soporte de evaluación sobre robot real mediante la CLI de LeRobot y el tipo de robot `so100_follower`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un LLM.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: la política predice chunks de acciones que reducen el error acumulado, adecuada para tareas de pick-and-place con un brazo SO-100 y cámaras cenitales.
- Reproducción de tareas demostradas por teleoperación: un operador graba episodios y el modelo aprende a replicarlos, útil para prototipado rápido de nuevas habilidades sin programación explícita.
- Investigación en aprendizaje por imitación: sirve como baseline reproducible de ACT para comparar con otros métodos (Diffusion Policy, VQ-BeT) sobre el mismo dataset.
- Docencia y formación en robótica: el pipeline de LeRobot permite entrenar y evaluar la política en pocas horas con hardware asequible, lo que facilita prácticas de laboratorio.
- Automatización de tareas repetitivas en entornos controlados: una vez validada la política, puede desplegarse en una celda de trabajo para tareas de ensamblaje sencillas.
- Generación de datos sintéticos de trayectorias: las predicciones del modelo pueden usarse para aumentar datasets de teleoperación con variaciones de estilo (muestreando la variable latente z).
- Evaluación comparativa de hardware: al ser un modelo pequeño (51,6 M de parámetros), permite medir latencia y éxito en distintas GPUs y configuraciones de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, número de episodios de evaluación ni comparaciones con otras políticas sobre el dataset `kamus1018/bib`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (51,6 M de parámetros), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; para entrenamiento se recomienda al menos 8-12 GB de VRAM por el encoder visual y el batch de imágenes.
- Cabe en GPU consumer: sí, en todas las NVIDIA modernas e incluso en iGPU con suficiente memoria compartida para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput: no disponibles en la información proporcionada; dependerá de la resolución de las cámaras y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kamus1018/bib_c2 (ACT) | 51,6 M | no aplica | no disponible | Apache 2.0 | Hugging Face (58 descargas) |
| ACT original (paper 2304.13705) | ~80 M (referencia) | no aplica | tasas de éxito reportadas en el paper | MIT (código de referencia) | GitHub / paper |
| Diffusion Policy | no disponible | no aplica | no disponible | MIT | GitHub / paper |
| VQ-BeT | no disponible | no disponible | no disponible | no disponible | GitHub |

La comparación se limita a la categoría de políticas de imitación para manipulación; no se dispone de métricas comparables publicadas para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo específico para el robot y la configuración de cámaras del dataset `kamus1018/bib`; no generaliza a otros robots sin reentrenamiento.
- Riesgo de sobreajuste a las condiciones de iluminación, posiciones de objetos y fondo presentes en las demostraciones.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbólico.
- Sin datos publicados de tasa de éxito ni de robustez ante perturbaciones, por lo que no se recomienda su despliegue en producción sin una evaluación propia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El dataset de entrenamiento no está documentado en detalle (número de episodios, diversidad de objetos), lo que dificulta estimar su cobertura.
- La evaluación con `lerobot-record` requiere hardware físico o un simulador compatible; no se incluyen entornos simulados en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamus1018/bib_c2
- Dataset de entrenamiento: https://huggingface.co/datasets/kamus1018/bib
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
