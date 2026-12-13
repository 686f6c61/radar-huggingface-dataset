# gatheluck/asis-mocov1-imagenet1k

## Resumen

ASIS-MoCoV1-ImageNet1K es un codificador ResNet-50 entrenado con el método de aprendizaje autosupervisado MoCo v1 sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines (usuario gatheluck) como parte del proyecto "Revisiting Vision Model Baselines in the Deep Learning Era", un esfuerzo por ofrecer checkpoints de referencia reproducibles para investigación en visión por computador. El modelo no incluye cabeza de clasificación ni estado de optimizador: es un extractor de características de 2.048 dimensiones.

El checkpoint se distribuye en formato safetensors (encoder.safetensors, unos 0,1 GB) y está pensado para extracción de características de imagen mediante el pipeline `image-feature-extraction`. Su relevancia actual es la de servir como línea base reproducible y verificable (el autor publica hashes SHA-256 del código y de los pesos) para comparar métodos autosupervisados en la era del deep learning moderno.

La evaluación original reporta un 59,002 % de top-1 en ImageNet-1K, cifra tomada del experimento registrado y no remedida durante la exportación. El autor advierte explícitamente que se trata de un artefacto de investigación cuyo rendimiento en otros datos y despliegues no ha sido evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (codificador de MoCo v1, red query) |
| Parametros totales | no disponible (ResNet-50 estándar, ~25,5 M en el backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 utilizada como codificador dentro del marco MoCo v1 (Momentum Contrast), un método de aprendizaje autosupervisado por contraste que mantiene una cola de ejemplos negativos y un codificador momentum para generar representaciones consistentes. El checkpoint publicado corresponde al backbone del codificador query (`encoder_q.backbone.`), sin la cabeza de proyección ni la cabeza de clasificación lineal. La salida es un vector de 2.048 dimensiones tras el pooling global.

El entrenamiento se realizó sobre ImageNet-1K con el pipeline del repositorio VisionModelBaselines (commit fijado 77fb5e0). No se detalla en la información disponible el número de tokens/imágenes vistas, la composición exacta del dataset más allá de ImageNet-1K, ni si hubo etapas de ajuste fino supervisado posteriores. El autor verifica la integridad de la conversión comparando las características del checkpoint original y el exportado en tres imágenes de validación con preprocesado compartido (redimensionado del lado corto a 256 px, recorte central a 224 × 224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]), obteniendo una diferencia absoluta máxima de cero.

## Capacidades

- Extracción de características de imagen: genera embeddings de 2.048 dimensiones a partir de imágenes RGB de 224 × 224 píxeles.
- Aprendizaje autosupervisado: representaciones entrenadas sin etiquetas, útiles para transferencia a tareas downstream.
- Evaluación lineal (linear probing): el propio autor reporta la precisión top-1 mediante una cabeza lineal sobre las características congeladas.
- Sin cabeza de clasificación: no realiza predicciones de clase directamente; requiere entrenar un clasificador sobre los embeddings.
- Sin capacidades de texto, visión-lenguaje, tool calling, agentes ni multilingüismo.
- No soporta generación ni razonamiento multi-paso.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: usar los embeddings de 2.048 dimensiones como índice vectorial para similitud coseno en catálogos o archivos fotográficos, aprovechando que el codificador está entrenado de forma autosupervisada y generaliza razonablemente a dominios distintos de ImageNet.
- Clasificación con pocas etiquetas: congelar el codificador y entrenar una regresión logística o un MLP ligero sobre las características para tareas de clasificación con presupuesto de anotación reducido (linear probing), tal como se evalúa en el proyecto original.
- Detección y segmentación como backbone: integrar el ResNet-50 en pipelines tipo Faster R-CNN o Mask R-CNN como extractor de características congelado o con ajuste fino parcial.
- Línea base en investigación: comparar nuevos métodos autosupervisados (SimCLR, BYOL, DINO, MoCo v2/v3) contra este checkpoint con protocolo reproducible y hashes verificables.
- Preprocesado de datasets visuales: generar embeddings para deduplicación, clustering o detección de outliers en grandes colecciones de imágenes antes de entrenar otros modelos.
- Sistemas de recomendación visual: representar productos o contenido visual para similitud y ranking en motores de recomendación, usando la distancia entre embeddings como señal.
- Control de calidad industrial: extraer características de imágenes de inspección y entrenar clasificadores ligeros de defectos sobre ellas, con la ventaja de no requerir un backbone preentrenado supervisado con etiquetas de la tarea.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 (evaluación original) | 59,002 % | Cifra del experimento registrado (Figura 2, v45); no remedida en la exportación |

No se han publicado en la información disponible resultados adicionales (linear probing detallado, transferencia a otros datasets, etc.) ni comparaciones numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños; el checkpoint ocupa unos 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna (por ejemplo RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch con torchvision y safetensors, siguiendo el ejemplo del autor; exportable a TorchScript u ONNX para servir con ONNX Runtime o Triton.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Top-1 ImageNet-1K | Licencia |
|---|---|---|---|---|---|
| ASIS-MoCoV1-ImageNet1K | ResNet-50 (MoCo v1) | ~25,5 M (backbone) | 224 × 224 px | 59,002 % | MIT |
| MoCo v1 oficial (Facebook AI) | ResNet-50 (MoCo v1) | ~25,5 M | 224 × 224 px | ~60,6 % (linear probing, referencia pública) | CC BY-NC 4.0 |
| SimCLR (ResNet-50) | ResNet-50 (SimCLR) | ~25,5 M | 224 × 224 px | ~69,3 % (referencia pública) | Apache 2.0 (implementación) |
| DINO (ViT-S/16) | Vision Transformer | ~21 M | 224 × 224 px | ~77,0 % (referencia pública) | Apache 2.0 |

Las cifras de los modelos comparados son referencias públicas de sus respectivos papers y no han sido verificadas en esta ficha; se incluyen solo como orientación de magnitud. La ventaja de este checkpoint es su licencia MIT permisiva y la verificabilidad de los pesos mediante hashes.

## Limitaciones y advertencias

- Rendimiento modesto: 59,002 % top-1 en ImageNet-1K es bajo frente a métodos autosupervisados más recientes (SimCLR, DINO, MoCo v3), por lo que no es adecuado como backbone de producción de alta precisión.
- Artefacto de investigación: el autor advierte que no se ha evaluado su rendimiento en otros datos ni configuraciones de despliegue.
- Sin cabeza de clasificación: requiere entrenar una cabeza downstream; no sirve como clasificador listo para usar.
- Sesgos: al entrenarse solo con ImageNet-1K, hereda los sesgos de composición y etiquetado de ese dataset (predominio de categorías occidentales, desequilibrios de clase).
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas fuera de la distribución de entrenamiento.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías; conviene revisar el archivo NOTICE del repositorio para el alcance exacto.
- Reproducibilidad: el ejemplo de uso exige verificar hashes SHA-256 del código y de los pesos; cualquier modificación del repositorio rompe la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/asis-mocov1-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Repositorio GitHub (commit fijado): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/mocov1
- Configuración del codificador: https://huggingface.co/gatheluck/asis-mocov1-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-mocov1-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-mocov1-imagenet1k/blob/main/NOTICE
