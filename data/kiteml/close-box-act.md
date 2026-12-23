# kiteml/close-box-act

## Resumen

`kiteml/close-box-act` es una política robótica basada en ACT (Action Chunking with Transformers) entrenada desde cero por Kite sobre el dataset `kiteml/dual-openyam-close-box`. Su tarea es controlar dos brazos robóticos OpenYAM de forma coordinada para cerrar una caja, generando comandos de acción de 14 dimensiones a partir de tres cámaras (muñeca izquierda, muñeca derecha y vista superior) y del estado conjunto de ambos brazos (también 14 dimensiones).

El modelo se distribuye con la librería LeRobot de Hugging Face y un único checkpoint de aproximadamente 51,7 millones de parámetros en formato safetensors, con un tamaño de repositorio de 0,2 GB. Es un ejemplo de política de imitación para manipulación bimanual, entrenada durante 30.000 pasos con tamaño de lote 8, y sirve como referencia práctica para quienes despliegan flujos de entrenamiento e inferencia en robótica con LeRobot.

No es un modelo de lenguaje: no procesa texto ni genera respuestas conversacionales, sino que mapea observaciones visuales y propioceptivas a acciones motoras. Su relevancia radica en que muestra el pipeline completo de ACT en LeRobot (dataset, entrenamiento y checkpoint publicados) aplicado a una tarea concreta de dos brazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de robótica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Entradas | 3 imágenes 3×480×640 (left_wrist, right_wrist, top) + estado de 14 dimensiones |
| Salidas | acción de 14 dimensiones |
| Dataset de entrenamiento | kiteml/dual-openyam-close-box |
| Pasos de entrenamiento | 30.000 |
| Tamaño de lote | 8 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, arXiv:2304.13705) es una arquitectura de imitación diseñada para manipulación robótica que predice bloques de acciones futuras ("chunks") en lugar de una sola acción por paso. El modelo combina un codificador visual (procesa las tres vistas de cámara) con un transformer que integra las observaciones y el estado propioceptivo para generar la secuencia de acciones. En esta configuración, el estado y la acción tienen 14 dimensiones, coherentes con el control conjunto de dos brazos OpenYAM.

El entrenamiento se realizó desde cero sobre el dataset `kiteml/dual-openyam-close-box` durante 30.000 pasos con tamaño de lote 8, según indica la model card. No se documenta en la información disponible el número de episodios, la composición del dataset, ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco se especifica el detalle interno de la configuración del transformer (número de capas, dimensión de atención, resolución de tokens visuales).

## Capacidades

- Generación de acciones motoras de 14 dimensiones para control bimanual de dos brazos OpenYAM.
- Percepción visual multi-cámara: tres flujos de imagen 3×480×640 (muñeca izquierda, muñeca derecha y vista superior).
- Fusión de observación visual con estado propioceptivo de 14 dimensiones.
- Predicción de chunks de acción (característica de ACT) para reducir el error acumulado en tareas de manipulación.
- Ejecución de una tarea específica: cerrar una caja con dos brazos coordinados.
- Integración con LeRobot mediante `get_policy_class("act").from_pretrained(...)` y pre/postprocesadores.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de empaquetado en línea de producción: el modelo cierra cajas con dos brazos coordinados a partir de tres cámaras, adecuado para celdas donde la tarea es repetitiva y el entorno está controlado.
- Investigación en imitación bimanual: sirve como checkpoint de referencia para comparar políticas ACT entrenadas con distintos datasets o configuraciones en LeRobot.
- Punto de partida para fine-tuning: al estar entrenado desde cero sobre un dataset público, permite reentrenar o adaptar la política a variantes de la tarea (otras cajas, otras posiciones) usando el flujo de entrenamiento de Kite.
- Validación de pipelines de robótica: útil para probar la integración de LeRobot con hardware OpenYAM y verificar el formato de observaciones (tres cámaras + estado de 14 dimensiones) antes de desplegar políticas propias.
- Docencia y demostraciones: ejemplo completo y ligero (0,2 GB) de una política ACT funcional para explicar conceptos de action chunking y aprendizaje por imitación.
- Benchmarking interno de infraestructura: permite medir latencia de inferencia y throughput de un modelo de 51,7 M de parámetros en el hardware disponible antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (aproximadamente 0,2 GB en pesos), la huella en memoria es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4090 o GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; no se especifica el mínimo exacto.
- Opciones de despliegue: LeRobot (librería oficial del checkpoint). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/close-box-act | 51.685.006 | no aplica | tasa de éxito no publicada | no disponible | Hugging Face (LeRobot) |
| kiteml/dual-openyam-close-box-act | no disponible | no aplica | no disponible | no disponible | Hugging Face (LeRobot) |
| ACT original (arXiv:2304.13705) | no disponible | no aplica | resultados del paper | no disponible en esta ficha | paper y código de referencia |

El checkpoint hermano `kiteml/dual-openyam-close-box-act` corresponde a la misma tarea con una model card más extensa; no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Tarea altamente específica: la política está entrenada únicamente para cerrar una caja con dos brazos OpenYAM; no generaliza a otras tareas sin reentrenamiento.
- Sin tasa de éxito publicada: no hay evidencia cuantitativa de fiabilidad en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Dependencia de hardware concreto: las observaciones esperadas (tres cámaras 3×480×640 y estado de 14 dimensiones) asumen la configuración de dos brazos OpenYAM; cualquier cambio de sensores o calibración requiere adaptación.
- Riesgo de fallo por cambios de entorno: como toda política de imitación, es sensible a variaciones de iluminación, posición de la caja o fondo no presentes en el dataset.
- Sin información sobre sesgos ni composición del dataset: no se documenta la diversidad de episodios ni posibles sesgos de recogida.
- Sin soporte de lenguaje ni contexto textual: no debe usarse para tareas de NLP.
- El repositorio tiene pocas descargas (6) y ningún like en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/close-box-act
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/dual-openyam-close-box
- Checkpoint hermano: https://huggingface.co/kiteml/dual-openyam-close-box-act
- Paper de ACT: https://huggingface.co/papers/2304.13705
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Web de Kite: https://kiteml.com
