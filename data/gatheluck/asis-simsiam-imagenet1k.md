# gatheluck/asis-simsiam-imagenet1k

## Resumen

El modelo `gatheluck/asis-simsiam-imagenet1k` es un codificador (encoder) de visión por computador basado en una arquitectura ResNet-50, entrenado con el método de aprendizaje autosupervisado SimSiam sobre el conjunto de datos ImageNet-1K. Lo desarrolla el equipo Vision Model Baselines de Gatheluck, en el contexto de su trabajo "Revisiting Vision Model Baselines in the Deep Learning Era". Su propósito no es la clasificación directa, sino la extracción de características visuales: genera vectores de 2.048 dimensiones a partir de imágenes de entrada.

El checkpoint no incluye cabeza de clasificación ni estado del optimizador; es exclusivamente el backbone entrenado. Esto lo convierte en un artefacto de investigación pensado para servir de base a tareas posteriores (transfer learning, clustering, recuperación de imágenes, evaluación de métodos autosupervisados) más que en un modelo listo para producción. Su relevancia radica en ofrecer un punto de referencia reproducible y verificado criptográficamente dentro de un estudio comparativo de baselines de visión.

El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y un tamaño de repositorio de 0,1 GB, coherente con un ResNet-50. La evaluación original reporta un 68,122 % de top-1 en ImageNet-1K, aunque esa cifra proviene del experimento registrado y no fue remedida durante la exportación del encoder.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (backbone convolucional) entrenado con SimSiam |
| Parametros totales | no disponible (ResNet-50 estándar, ~25,6 M en el backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional ResNet-50 utilizada como backbone dentro del marco SimSiam, un método de aprendizaje autosupervisado que entrena representaciones mediante dos ramas siamesas con un predictor y sin pares negativos ni momentum encoder. El objetivo es aprender representaciones invariantes a aumentaciones de la imagen. El entrenamiento se realizó sobre ImageNet-1K; la model card no detalla el número de tokens, épocas ni la composición exacta del dataset más allá de la referencia al conjunto estándar.

El checkpoint exportado contiene únicamente los pesos del backbone (prefijo `backbone.`), sin cabeza de clasificación ni estado del optimizador. La salida del codificador es un vector aplanado de 2.048 dimensiones. La model card documenta una verificación de exportación: compararon el checkpoint original y el exportado sobre tres imágenes de validación con preprocesado compartido y la diferencia absoluta máxima de características fue cero, lo que valida la conversión pero no la precisión completa en validación. El preprocesado de referencia redimensiona el lado corto a 256 píxeles con interpolación bilineal, recorta centralmente a 224 × 224 y normaliza con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225].

## Capacidades

- Extracción de características visuales: genera embeddings de 2.048 dimensiones por imagen.
- Aprendizaje autosupervisado: representaciones entrenadas sin etiquetas, útiles como base para transfer learning.
- Visión por computador general: adecuado para tareas de clasificación lineal sobre características congeladas, recuperación de imágenes y clustering.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión generativa, audio ni ninguna capacidad multimodal más allá de la extracción de features.

## Casos de uso

- Clasificación lineal sobre características congeladas: se extraen los embeddings de 2.048 dimensiones de un dataset propio y se entrena un clasificador lineal encima, aprovechando que el backbone ya ha aprendido representaciones de ImageNet-1K sin etiquetas.
- Recuperación de imágenes por similitud: los vectores de 2.048 dimensiones permiten indexar un corpus de imágenes y buscar las más cercanas mediante distancia coseno o euclídea.
- Clustering y análisis exploratorio de datasets visuales: agrupar imágenes no etiquetadas a partir de sus embeddings para descubrir categorías latentes.
- Baseline en investigación de aprendizaje autosupervisado: sirve como punto de comparación reproducible frente a otros métodos (SimCLR, MoCo, BYOL) en estudios de representación visual.
- Preentrenamiento para fine-tuning con pocas etiquetas: el backbone puede afinarse con un conjunto reducido de datos para tareas específicas de dominio.
- Detección de duplicados y near-duplicates en pipelines de datos: comparar embeddings para identificar imágenes repetidas o casi idénticas en un repositorio.
- Extracción de features en pipelines de visión clásicos: integrar el encoder como extractor en sistemas de clasificación, segmentación o detección que consuman características preentrenadas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 68,122 % | Cifra del experimento registrado (Figura 2, v45); no remedida durante la exportación |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, transferencia a otros datasets) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ResNet-50 en precisión FP32 ocupa aproximadamente 100 MB de pesos; con activaciones y batch pequeño, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU moderna; para alto throughput, A100 o H100; para desarrollo, RTX 3090/4090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: PyTorch con torchvision y safetensors según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-simsiam-imagenet1k | ResNet-50 + SimSiam | ~25,6 M (backbone) | 224 × 224 | 68,122 % top-1 ImageNet-1K | MIT | Hugging Face |
| ResNet-50 supervisado (torchvision) | ResNet-50 | ~25,6 M | 224 × 224 | ~76 % top-1 ImageNet-1K | BSD-3 | torchvision |
| SimCLR ResNet-50 | ResNet-50 + SimCLR | ~25,6 M | 224 × 224 | ~69-70 % top-1 (lineal) | variable | múltiples repositorios |

La comparación con alternativas se basa en arquitecturas de referencia ampliamente conocidas; los valores de rendimiento de los modelos comparados no provienen de la información proporcionada y deben verificarse en sus respectivas fuentes.

## Limitaciones y advertencias

- Es un artefacto de investigación: la model card indica explícitamente que su rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- No incluye cabeza de clasificación: para clasificar hay que añadir una capa y entrenarla.
- La precisión de 68,122 % top-1 corresponde al experimento original y no fue remedida durante la exportación; la verificación de exportación se limitó a tres imágenes.
- Riesgo de sesgos heredados de ImageNet-1K en las representaciones aprendidas.
- No es un modelo generativo: no produce texto ni imágenes, por lo que no aplican riesgos de alucinación lingüística, pero sí posibles representaciones sesgadas en tareas downstream.
- Sin capacidades multilingües ni de contexto textual.
- Licencia MIT: permite uso comercial, pero el autor lo describe como artefacto de investigación y no garantiza idoneidad para producción.
- Requiere reproducir el código fijado (hash SHA-256 verificado) para cargar los pesos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-simsiam-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de SimSiam: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/simsiam
- Configuración del encoder: encoder_config.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso: NOTICE (en el repositorio del modelo)
