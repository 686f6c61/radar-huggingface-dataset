# gatheluck/asis-simclrv1-imagenet1k

## Resumen

El modelo `gatheluck/asis-simclrv1-imagenet1k` es un codificador (encoder) ResNet-50 entrenado con el método de aprendizaje autosupervisado SimCLR sobre el conjunto de datos ImageNet-1K. Lo desarrolla el equipo Vision Model Baselines del proyecto gatheluck, en el marco del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era". No es un modelo generativo ni un clasificador: su función es extraer representaciones visuales de 2.048 dimensiones a partir de imágenes, que luego pueden usarse para tareas posteriores como clasificación lineal, recuperación de imágenes o clustering.

El checkpoint se distribuye como un artefacto de investigación orientado a la extracción de características de imagen (pipeline `image-feature-extraction`). No incluye cabecera de clasificación ni estado del optimizador, por lo que su uso previsto es como extractor de embeddings congelado, no como modelo listo para predecir etiquetas directamente. La arquitectura es una CNN ResNet-50 clásica, sin mecanismos de atención ni transformers.

Su relevancia es fundamentalmente metodológica: sirve como referencia base (baseline) reproducible para comparar enfoques de aprendizaje autosupervisado en visión. La licencia MIT y el formato safetensors facilitan su integración en pipelines de PyTorch. El repositorio ocupa 0,1 GB, coherente con un ResNet-50 en precisión estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) entrenada con SimCLR v1 |
| Parametros totales | no disponible (ResNet-50 estandar, del orden de 25 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 × 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |
| Dimension de caracteristicas | 2.048 |
| Preprocesado de entrada | redimensionar lado corto a 256 px (bicubica), recorte central 224 × 224, RGB en [0, 1] |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNet-50 entrenada con el marco SimCLR v1, un método de aprendizaje autosupervisado contrastivo que aprende representaciones maximizando el acuerdo entre vistas aumentadas de la misma imagen y minimizando el acuerdo con otras imágenes del lote. La implementación de referencia está fijada en el repositorio GitHub del proyecto (commit `77fb5e0f`), y la model card verifica la integridad del código y de los pesos mediante hashes SHA-256.

No se detalla en la información disponible el número de tokens/imágenes vistas, la composición exacta del dataset más allá de ImageNet-1K, ni si hubo fases de ajuste posteriores. El checkpoint exportado contiene únicamente el encoder, sin cabecera de clasificación ni estado del optimizador. La validación de la exportación se limitó a tres imágenes de validación, con diferencia máxima absoluta de características igual a cero respecto al checkpoint original; se trata de una comprobación de conversión, no de una reevaluación completa de precisión.

## Capacidades

- Extracción de características visuales: genera embeddings de 2.048 dimensiones por imagen.
- Aprendizaje autosupervisado: representaciones entrenadas sin etiquetas, útiles para transferencia.
- Clasificación lineal: las características pueden alimentar un clasificador lineal entrenado aparte (la precisión reportada de 68,972 % en ImageNet-1K top-1 corresponde a esa evaluación).
- Recuperación de imágenes y búsqueda por similitud mediante embeddings.
- Clustering y análisis no supervisado de imágenes.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No incluye cabecera de clasificación ni modo de razonamiento.

## Casos de uso

- Clasificación lineal sobre características congeladas: extraer embeddings con el encoder y entrenar una regresión logística encima para tareas de clasificación con pocas etiquetas, aprovechando el entrenamiento autosupervisado.
- Búsqueda y recuperación de imágenes: indexar un corpus de imágenes por sus embeddings de 2.048 dimensiones y resolver consultas por similitud coseno o producto escalar.
- Detección de duplicados y near-duplicates: comparar embeddings para identificar imágenes repetidas o casi idénticas en catálogos y archivos.
- Filtrado y curación de datasets: agrupar imágenes por similitud para detectar clases desbalanceadas, ruido o ejemplos atípicos antes de entrenar otros modelos.
- Preentrenamiento de transferencia para visión: usar el encoder como inicialización en tareas downstream (detección, segmentación con cabeceras específicas), dado que SimCLR produce representaciones genéricas.
- Baseline reproducible en investigación: servir como referencia controlada para comparar nuevos métodos autosupervisados bajo la misma configuración y preprocesado.
- Sistemas de recomendación visual: generar vectores de producto a partir de imágenes para alimentar motores de recomendación basados en similitud.

## Benchmarks y rendimiento

| Benchmark | Resultado | Nota |
|---|---|---|
| ImageNet-1K top-1 (evaluación lineal) | 68,972 % | Cifra del experimento original (Figura 2, v45); no remedida en la exportación |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, transferencia a otros datasets, mAP de recuperación o latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1-2 GB en FP32 para un ResNet-50 con lotes pequeños; menor en FP16.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; RTX 3060/4090, A100 o H100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales.
- Opciones de despliegue: PyTorch con torchvision y safetensors (vía la implementación fijada del repositorio); exportación a ONNX o TorchScript posible, aunque no documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| gatheluck/asis-simclrv1-imagenet1k | ResNet-50 + SimCLR v1 | no disponible (~25 M) | 224 × 224 px | 68,972 % top-1 lineal | MIT |
| SimCLR ResNet-50 original (paper) | ResNet-50 + SimCLR | ~25 M | 224 × 224 px | ~69 % top-1 lineal (referencia) | codigo abierto |
| Otros baselines del mismo proyecto | no disponible | no disponible | no disponible | no disponible | MIT |

No se dispone en la información proporcionada de comparativas detalladas con alternativas concretas más allá de la referencia al SimCLR original.

## Limitaciones y advertencias

- Es un artefacto de investigación: el autor advierte que su rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- No incluye cabecera de clasificación: no predice etiquetas directamente; requiere un clasificador entrenado aparte.
- La validación de la exportación se hizo sobre tres imágenes, no sobre el conjunto de validación completo.
- Sesgos: al entrenarse sobre ImageNet-1K, hereda los sesgos de representación y las limitaciones de cobertura de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables en dominios muy distintos al de entrenamiento (por ejemplo, imágenes médicas o industriales).
- Dependencia de la implementación fijada: el ejemplo de uso exige el commit concreto del repositorio y verifica hashes; cambios en el código pueden romper la carga.
- Licencia MIT: permite uso comercial, pero conviene revisar el archivo NOTICE por si impone condiciones adicionales de atribución.
- Sin cuantizaciones publicadas: no hay variantes GGUF ni INT8 listas para usar.
- No disponible información sobre latencia, throughput ni consumo energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-simclrv1-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada (SimCLR v1): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/simclrv1
- Configuración del encoder: https://huggingface.co/gatheluck/asis-simclrv1-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-simclrv1-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-simclrv1-imagenet1k/blob/main/NOTICE
