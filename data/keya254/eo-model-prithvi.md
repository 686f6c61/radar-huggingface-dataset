# keya254/EO-Model-Prithvi

## Resumen

EO-Model-Prithvi es un checkpoint de segmentación semántica para teledetección obtenido mediante fine-tuning del modelo fundacional Prithvi-EO-2.0-300M-TL (IBM/NASA) con un decodificador UperNet. El autor, keya254, lo ha entrenado sobre el conjunto público de clasificación de cultivos multi-temporal de IBM/NASA, que cubre 13 clases sobre 6 bandas HLS, 3 fechas y resolución de 30 m. El resultado es un modelo especializado en clasificación de cultivos a partir de series temporales de imágenes satelitales.

El interés práctico del modelo reside en que demuestra el patrón de adaptación de un backbone geoespacial preentrenado a una tarea concreta de segmentación, con pesos publicados en formato de checkpoint de PyTorch Lightning y compatibles con la librería TerraTorch. No se trata de un modelo generativo de lenguaje: es un modelo de visión por satélite, por lo que su evaluación debe hacerse con métricas de segmentación (mIoU, F1, exactitud por píxel) y no con benchmarks de texto.

El rendimiento reportado es moderado: mIoU de 0,358, F1 de 0,525 y exactitud por píxel de 0,535 en el split de validación tras 60 épocas. El repositorio ocupa 10,3 GB e incluye checkpoints completos, pesos, configuración resuelta y logs de TensorBoard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Prithvi-EO-2.0-300M-TL) con decodificador UperNet |
| Parametros totales | 300M en el backbone (aproximado, segun nomenclatura del modelo base); total con decodificador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 3 fechas x 6 bandas HLS a 30 m) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch, no se publican variantes GGUF/AWQ) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch Lightning (.ckpt) y state_dict (.ckpt) |

## Arquitectura y entrenamiento

El modelo parte del backbone Prithvi-EO-2.0-300M-TL, un transformer de 300M de parámetros preentrenado por IBM y NASA sobre imágenes de teledetección, y le añade un decodificador UperNet para segmentación semántica densa. La entrada es una serie temporal de 3 fechas con 6 bandas HLS a 30 m de resolución, lo que aprovecha la naturaleza multi-temporal del preentrenamiento de Prithvi.

El fine-tuning se realizó durante 60 épocas sobre el dataset público de clasificación de cultivos de IBM/NASA (13 clases), en una única GPU NVIDIA A10G a través de Modal. No se documentan en la información disponible detalles sobre el número de muestras, la composición exacta del dataset, ni si hubo aumentos de datos o regularización adicionales. La configuración de entrenamiento resuelta se incluye en los ficheros YAML del repositorio.

## Capacidades

- Segmentación semántica densa de imágenes satelitales multiespectrales (6 bandas HLS).
- Clasificación de cultivos en 13 clases sobre series temporales de 3 fechas.
- Procesamiento de entradas multi-temporales a 30 m de resolución.
- Integración con TerraTorch mediante `SemanticSegmentationTask` para carga de checkpoints e inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües, de generación de texto ni de visión general (solo teledetección).

## Casos de uso

- Monitorización agrícola regional: el modelo segmenta parcelas y asigna clases de cultivo sobre mosaicos HLS de 30 m, adecuado para inventarios a escala comarcal o autonómica donde la resolución de 30 m es suficiente.
- Seguimiento de campañas agrícolas: al aceptar 3 fechas, permite comparar la evolución fenológica de parcelas entre pasadas y detectar cambios de uso del suelo dentro de una campaña.
- Generación de capas de cultivo para sistemas de información geográfica: los mapas de segmentación resultantes pueden exportarse como rásteres para su integración en QGIS o ArcGIS.
- Prototipado e investigación en teledetección: sirve como baseline reproducible (configuración y logs incluidos) para comparar nuevas arquitecturas o estrategias de fine-tuning sobre el mismo dataset.
- Análisis de cobertura y planificación de recursos hídricos: la clasificación de cultivos alimenta modelos de demanda de agua por tipo de cultivo a escala de parcela.
- Evaluación de modelos fundacionales geoespaciales: al ser un fine-tuning de Prithvi-EO-2.0, permite medir la transferibilidad del backbone a tareas de segmentación con pocas épocas y una sola GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de validación:

| Metrica | Epoca 29 | Epoca 39 | Epoca 49 |
|---|---|---|---|
| Loss | 1,242 | 1,245 | 1,231 |
| mIoU | 0,335 | 0,358 | 0,358 |
| F1 | 0,499 | 0,525 | 0,524 |
| Exactitud por pixel | 0,508 | 0,533 | 0,535 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un backbone de 300M con decodificador UperNet suele requerir del orden de 2-4 GB en FP32 para lotes pequeños, aunque no se confirma en la documentación.
- GPU de entrenamiento documentada: NVIDIA A10G (una sola unidad).
- GPU recomendadas para inferencia: cualquier GPU con al menos 8 GB de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Despliegue: carga mediante `terratorch.tasks.SemanticSegmentationTask.load_from_checkpoint`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EO-Model-Prithvi (este) | 300M (backbone) | 3 fechas x 6 bandas HLS, 30 m | mIoU 0,358; F1 0,525 | Apache 2.0 | Hugging Face |
| Prithvi-EO-2.0-300M-TL (base) | 300M | Multi-temporal HLS | No disponible en esta ficha | Apache 2.0 (modelo IBM/NASA) | Hugging Face (NASA/IBM) |
| Otros fine-tunings de Prithvi para cultivos | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Rendimiento moderado: mIoU de 0,358 y exactitud por píxel de 0,535 indican que el modelo confunde clases con frecuencia; no es apto para producción sin validación adicional.
- Entrenado en una única GPU y 60 épocas: posible infraentrenamiento y sobreajuste limitado; la curva de validación se estabiliza a partir de la época 39.
- Dominio restringido: solo válido para imágenes HLS de 30 m con 3 fechas y 6 bandas; no generaliza a otros sensores, resoluciones o números de fechas sin reentrenamiento.
- Sin información sobre sesgos del dataset ni sobre la distribución geográfica de las muestras; el rendimiento puede degradarse en regiones distintas a las del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Prithvi-EO-2.0 debe verificarse por separado en cuanto a sus términos.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni utilizarse para tareas generativas.
- El repositorio incluye checkpoints completos (10,3 GB), lo que puede complicar el despliegue en entornos con almacenamiento limitado; se recomienda usar el state_dict en lugar del checkpoint completo.

## Enlaces

- Hugging Face: https://huggingface.co/keya254/EO-Model-Prithvi
- Repositorio de código de entrenamiento: https://github.com/keya254/EO-Model-Prithvi
- Modelo base Prithvi-EO-2.0-300M-TL (IBM/NASA): no disponible en la información proporcionada
- Documentación de TerraTorch: no disponible en la información proporcionada
