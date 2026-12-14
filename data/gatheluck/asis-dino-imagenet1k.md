# gatheluck/asis-dino-imagenet1k

## Resumen

asis-dino-imagenet1k es un codificador de visión (encoder) basado en DINO, un método de aprendizaje autosupervisado, publicado por el equipo Vision Model Baselines del autor gatheluck. Se trata de un ViT-S/16 (Vision Transformer Small con parches de 16×16) que actúa como teacher y que produce representaciones de 1.536 dimensiones concatenando los cuatro últimos tokens CLS. No incluye cabeza de clasificación ni optimizador de entrenamiento: es un extractor de características puro.

El checkpoint se distribuye como artefacto de investigación dentro del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es proporcionar líneas base reproducibles y comparables para modelos de visión en la era del deep learning. Su relevancia radica en que ofrece un encoder DINO preentrenado en ImageNet-1K con pesos en safetensors, licencia MIT y un pipeline de referencia fijado por hash, lo que facilita su uso como extractor de features en tareas downstream.

El modelo reporta un 72,356 % de top-1 en ImageNet-1K en la evaluación original registrada (no remedida durante la exportación). El repo ocupa 0,1 GB y está pensado para extracción de características de imágenes, no para clasificación directa ni generación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Small (ViT-S/16) entrenado con DINO (autosupervisado) |
| Parametros totales | no disponible (ViT-S/16, orden de ~22 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224×224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder.safetensors) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño small con parches de 16×16 (ViT-S/16) entrenado mediante DINO, un paradigma de aprendizaje autosupervisado basado en destilación auto-destilada sin etiquetas. El checkpoint corresponde al teacher del proceso DINO y se exporta como encoder: la salida de features se obtiene concatenando los cuatro últimos tokens CLS, lo que da lugar a un vector de 1.536 dimensiones. No se incluye cabeza de clasificación ni estado de optimizador.

El preentrenamiento se realizó sobre ImageNet-1K, según indica la model card. No se detalla en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo fases adicionales de ajuste. La exportación se validó comparando el checkpoint original y el encoder exportado sobre tres imágenes de validación con preprocesado compartido (redimensionado del lado corto a 256 px con interpolación bicúbica, recorte central a 224×224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]), obteniendo una diferencia absoluta máxima de features de cero. Esta comprobación valida la conversión en tres entradas, no la accuracy completa de validación.

## Capacidades

- Extracción de características de imágenes: genera embeddings de 1.536 dimensiones a partir de imágenes de 224×224 px.
- Representaciones autosupervisadas: útil como backbone congelado para tareas downstream (clasificación lineal, recuperación, clustering).
- Aprendizaje por transferencia: al ser un encoder DINO, sus features suelen ser útiles con pocos datos etiquetados.
- Integración con PyTorch: carga mediante safetensors y la implementación fijada del repositorio VisionModelBaselines.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas, visión-lenguaje, audio ni modo thinking.
- Sin capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Búsqueda y recuperación de imágenes: usar los embeddings de 1.536 dimensiones como índice vectorial para similitud visual en catálogos, archivos fotográficos o sistemas de recomendación visual.
- Clasificación lineal con pocas etiquetas: congelar el encoder y entrenar una regresión logística o un MLP ligero sobre las features para tareas de clasificación con datasets pequeños.
- Detección de duplicados y near-duplicates: comparar embeddings para identificar imágenes repetidas o casi idénticas en pipelines de limpieza de datos.
- Segmentación y detección como backbone: emplear las features del ViT como extractor en arquitecturas downstream (por ejemplo, cabezas de segmentación o detección) que consuman mapas de parches.
- Clustering y exploración de datasets visuales: agrupar imágenes no etiquetadas por similitud semántica para curación de datos o análisis exploratorio.
- Control de calidad y moderación visual: usar distancias entre embeddings para detectar contenido fuera de distribución o anomalías en flujos de imágenes.
- Baseline de investigación: servir como referencia reproducible en comparativas de métodos autosupervisados, dado el pipeline fijado por hash y la licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 72,356 % | Evaluación original registrada (Figura 2, v45); no remedida durante la exportación |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, lineal probe, k-NN, transferencia a otros datasets) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un ViT-S/16 con entrada 224×224 cabe holgadamente en GPUs de consumo (menos de 2 GB en FP32 para el modelo, más activaciones).
- GPU recomendadas: cualquier GPU moderna; RTX 3060/4060 o superiores son suficientes; A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales.
- Opciones de despliegue: PyTorch con safetensors y la implementación fijada del repositorio VisionModelBaselines; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder visual).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| asis-dino-imagenet1k | ViT-S/16 + DINO | no disponible | 224×224 px | 72,356 % top-1 ImageNet-1K | MIT | Hugging Face |
| DINO original (facebookresearch/dino) | ViT-S/16 + DINO | ~22 M (ViT-S) | 224×224 px | Resultados publicados en el paper DINO | Licencia del repositorio original (no MIT) | GitHub / pesos originales |
| Otros encoders autosupervisados (p. ej. MoCo, SimCLR) | ResNet/ViT | variable | 224×224 px | variable según configuración | variable | variable |

No se dispone en la información proporcionada de comparativas numéricas verificadas con alternativas concretas; los datos de la fila DINO original y de otros encoders deben contrastarse con sus respectivas publicaciones.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que su rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- La validación de la exportación se hizo sobre tres imágenes, no sobre el conjunto de validación completo; no garantiza paridad de accuracy.
- No incluye cabeza de clasificación: no puede usarse directamente para clasificar sin entrenar una cabeza adicional.
- Sesgos: al entrenarse en ImageNet-1K, puede heredar sesgos de representación de ese dataset; no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las features pueden no ser fiables fuera de la distribución de ImageNet.
- Limitaciones de idioma: no aplica; es un modelo visual sin capacidades lingüísticas.
- Licencia MIT: permite uso comercial, pero el autor declara el artefacto como investigación y no ofrece garantías.
- Dependencia de una implementación fijada por hash: el código de carga exige verificar hashes concretos, lo que puede complicar la integración en producción.
- Sin datos publicados sobre cuantización, latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/asis-dino-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada (DINO): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/dino
- Configuración del encoder: encoder_config.json (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso: NOTICE (en el repositorio de Hugging Face)
