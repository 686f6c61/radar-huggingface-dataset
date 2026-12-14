# gatheluck/asis-ijepa-imagenet1k

## Resumen

ASIS-I-JEPA ImageNet-1K es un codificador de imágenes basado en la arquitectura I-JEPA (Joint-Embedding Predictive Architecture), concretamente un Vision Transformer ViT-H/14 entrenado de forma auto-supervisada sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines de gatheluck como parte de su trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", un esfuerzo por ofrecer checkpoints reproducible y comparables de métodos auto-supervisados bajo condiciones de evaluación homogéneas.

El modelo no incluye cabeza de clasificación ni optimizador: es un extractor de características que produce embeddings de 1280 dimensiones a partir de imágenes de 224×224 píxeles. Esto lo sitúa en el pipeline de `image-feature-extraction`, útil como backbone congelado para tareas aguas abajo (clasificación lineal, recuperación, detección, segmentación) o como referencia de comparación frente a otros métodos auto-supervisados.

Su relevancia actual es metodológica: I-JEPA propone predecir representaciones en el espacio latente en lugar de reconstruir píxeles, lo que reduce el coste computacional frente a enfoques generativos y evita sesgos de reconstrucción de bajo nivel. El checkpoint se distribuye en safetensors (2,5 GB) con licencia MIT, lo que facilita su uso comercial y su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-H/14 (I-JEPA, joint-embedding predictive) |
| Parametros totales | no disponible (ViT-H/14, del orden de 630 M según la familia ViT-H) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224×224 píxeles, parches de 14×14) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ViT-H/14 que sigue el esquema I-JEPA: un codificador de contexto y un codificador objetivo (target) con actualización por media móvil exponencial, entrenados para predecir representaciones latentes de bloques enmascarados de la imagen a partir del contexto visible. La salida que se exporta es el codificador objetivo con pooling medio, que genera un vector de 1280 dimensiones por imagen.

El entrenamiento se realizó de forma auto-supervisada sobre ImageNet-1K, sin etiquetas. El checkpoint publicado no incluye cabeza de clasificación ni estado del optimizador. La model card indica que la precisión top-1 reportada (71,594 %) procede del experimento original registrado y no fue remedida durante la exportación. La verificación de exportación se limitó a tres imágenes de validación con preprocesado compartido (redimensionado del lado corto a 256 px con interpolación bicúbica, recorte central a 224×224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]), con diferencia máxima absoluta de características igual a cero. No se valida la precisión completa en validación.

## Capacidades

- Extracción de características de imagen: genera embeddings de 1280 dimensiones por imagen de entrada 224×224.
- Backbone congelado para clasificación lineal (linear probe) sobre ImageNet-1K y otros conjuntos.
- Base para tareas aguas abajo de visión: recuperación de imágenes, detección, segmentación y agrupamiento, mediante adaptación de la cabeza.
- Aprendizaje auto-supervisado: no requiere etiquetas para el preentrenamiento, lo que facilita el ajuste a dominios con pocos datos etiquetados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo de razonamiento (thinking mode), visión generativa ni audio.

## Casos de uso

- Clasificación lineal sobre ImageNet-1K u otros conjuntos: se congela el codificador y se entrena una regresión logística sobre los embeddings de 1280 dimensiones, aprovechando la reproducibilidad del checkpoint para comparar métodos auto-supervisados.
- Recuperación de imágenes por similitud: se indexan embeddings de un catálogo y se consultan por distancia coseno o euclídea; el pooling medio y la dimensión 1280 ofrecen una representación compacta y estable.
- Detección y segmentación con backbone congelado: se conecta el codificador a cabezas tipo ViTDet o Mask R-CNN para tareas con datos limitados, reduciendo el coste de ajuste fino.
- Benchmarking de métodos auto-supervisados: sirve como referencia I-JEPA en la comparativa del equipo Vision Model Baselines frente a DINO, MAE, SimCLR u otros, con condiciones de evaluación homogéneas.
- Preentrenamiento para dominios específicos: se parte del codificador y se ajusta con datos propios (médicos, satelitales, industriales) cuando el etiquetado es escaso.
- Investigación en aprendizaje auto-supervisado: permite reproducir experimentos con un checkpoint verificado por hash y una implementación fijada (commit `77fb5e0`), lo que facilita la replicabilidad.
- Filtrado y deduplicación de datasets de imágenes: los embeddings permiten agrupar imágenes visualmente similares antes de un pipeline de curación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 (linear probe) | 71,594 % | Dato del experimento original (Figura 2, v45); no remedido en la exportación |

No se han publicado en la información disponible otros resultados de benchmarks (por ejemplo, recuperación, detección o segmentación) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un ViT-H/14 (del orden de 630 M de parámetros) en fp32 ocupa aproximadamente 2,5 GB de pesos, más activaciones para lotes pequeños.
- GPU recomendadas: A100, H100 o RTX 4090 para lotes grandes; una RTX 3090 o 4080 es suficiente para inferencia con lotes moderados a 224×224.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM para lotes pequeños en fp32; en fp16 el consumo de pesos se reduce a la mitad.
- Opciones de despliegue: la model card fija una implementación concreta en PyTorch + torchvision + safetensors; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ASIS-I-JEPA ImageNet-1K (este) | ViT-H/14 I-JEPA | no disponible (ViT-H) | 224×224 px | 71,594 % top-1 IN-1K | MIT | Hugging Face |
| DINO ViT-H/14 | ViT-H/14 auto-supervisado | no disponible (ViT-H) | 224×224 px | no disponible en esta ficha | no disponible | no disponible |
| MAE ViT-H/14 | ViT-H/14 enmascarado | no disponible (ViT-H) | 224×224 px | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos comparativos verificados en la información proporcionada para establecer una comparación numérica fiable con alternativas; la comparativa anterior es orientativa y se limita a la categoría (ViT-H/14 auto-supervisado).

## Limitaciones y advertencias

- Es un artefacto de investigación: la model card advierte que su rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- La precisión top-1 reportada (71,594 %) procede de un experimento registrado y no fue remedida durante la exportación; la verificación se limita a tres imágenes.
- No incluye cabeza de clasificación ni optimizador; para clasificación hay que añadir una cabeza y entrenarla.
- No se han publicado evaluaciones de sesgos, robustez ni comportamiento fuera de ImageNet-1K.
- El preprocesado está fijado (redimensionado a 256 px, recorte central 224×224, normalización con media y desviación de ImageNet); desviarse de él puede degradar las características.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar `LICENSE` y `NOTICE` para el alcance exacto.
- No es un modelo generativo ni multimodal: no produce texto, no responde a instrucciones y no soporta tool calling.
- La implementación de referencia exige una versión fijada del repositorio (commit `77fb5e0`) y comprobación de hash; cambios en el código pueden romper la carga estricta del state dict.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/asis-ijepa-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación I-JEPA fijada: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/ijepa
- Configuración del codificador: https://huggingface.co/gatheluck/asis-ijepa-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-ijepa-imagenet1k/blob/main/LICENSE
- Aviso: https://huggingface.co/gatheluck/asis-ijepa-imagenet1k/blob/main/NOTICE
