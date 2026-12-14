# gatheluck/asis-mocov3-imagenet1k

## Resumen

El modelo `gatheluck/asis-mocov3-imagenet1k` es un codificador visual basado en ViT-B/16 entrenado con el método de aprendizaje auto-supervisado MoCo v3 sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines de gatheluck como parte del proyecto "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es ofrecer puntos de referencia reproducibles y comparables para modelos de visión en la era del deep learning. El checkpoint es un artefacto de investigación: contiene únicamente el codificador base y no incluye cabeza de clasificación ni estado del optimizador.

El modelo produce representaciones de 768 dimensiones a partir de imágenes de 224 × 224 píxeles y está pensado para extracción de características (image feature extraction), no para clasificación directa. Su relevancia radica en servir como baseline estandarizado para comparar arquitecturas y métodos de preentrenamiento auto-supervisado, con un pipeline de exportación verificado y pesos en formato safetensors.

La información disponible es escasa: no se detallan el número exacto de parámetros, el volumen de datos de entrenamiento ni los hiperparámetros de MoCo v3. La model card reporta una precisión top-1 de 76,472 % en ImageNet-1K procedente del experimento original, no remedida durante la exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 con preentrenamiento MoCo v3 |
| Parametros totales | no disponible (ViT-B/16, del orden de 86 M en el backbone, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224 × 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo visual, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`, ~0,3 GB) |

## Arquitectura y entrenamiento

El codificador es un Vision Transformer de tamaño base con parches de 16 × 16 (ViT-B/16), entrenado mediante MoCo v3, un método de aprendizaje contrastivo auto-supervisado que mantiene un codificador de momento (momentum encoder) y una cola de claves negativas para aprender representaciones sin etiquetas. El resultado es un backbone que genera embeddings de 768 dimensiones por imagen, sin cabeza de clasificación.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset (más allá de ImageNet-1K), ni si hubo etapas de ajuste fino supervisado posteriores. La model card indica que el checkpoint exportado se comparó con el original sobre tres imágenes de validación con preprocesado compartido (redimensionado del lado corto a 256 px con interpolación bilineal, recorte central a 224 × 224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]), obteniendo una diferencia absoluta máxima de cero en las características. Se trata de una comprobación de conversión, no de una validación completa de precisión.

## Capacidades

- Extracción de características visuales: genera embeddings de 768 dimensiones por imagen para tareas downstream (clasificación lineal, recuperación, clustering).
- Aprendizaje por transferencia: al ser un backbone auto-supervisado, sirve como inicialización para ajuste fino en tareas de visión.
- Procesamiento de imágenes RGB de 224 × 224 píxeles con preprocesado estándar de ImageNet.
- No incluye cabeza de clasificación ni capacidad de generar etiquetas de forma directa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Baseline para investigación en aprendizaje auto-supervisado: permite comparar nuevos métodos de SSL contra un ViT-B/16 MoCo v3 con precisión top-1 de referencia del 76,472 % en ImageNet-1K, usando el mismo pipeline de evaluación.
- Clasificación lineal sobre características congeladas: extraer los embeddings de 768 dimensiones y entrenar un clasificador lineal encima para tareas de imagen médica, satelital o industrial con pocos datos etiquetados.
- Recuperación de imágenes por similitud: indexar los embeddings y usar búsqueda vectorial (FAISS, etc.) para sistemas de búsqueda visual o deduplicación de imágenes.
- Clustering y exploración de datasets visuales: agrupar imágenes no etiquetadas para auditar colecciones, detectar duplicados o descubrir categorías latentes.
- Inicialización para ajuste fino en dominios específicos: partir del backbone preentrenado y ajustar en tareas de detección o segmentación con cabezas específicas, aprovechando las representaciones aprendidas sin supervisión.
- Componente en pipelines multimodales: usar el codificador como torre visual de un sistema visión-lenguaje que necesite un extractor de características estándar y reproducible.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 76,472 % | Reportado en la Figura 2 (v45) del experimento original; no remedido durante la exportación |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, tareas de transferencia como CIFAR, Places o detección) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños (backbone ViT-B/16, ~0,3 GB de pesos); en FP16 aproximadamente 0,2 GB más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch con torchvision y timm según el ejemplo de la model card; exportación a ONNX o TorchScript posible aunque no documentada; no hay soporte oficial en vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| gatheluck/asis-mocov3-imagenet1k | ViT-B/16 + MoCo v3 | no disponible | 224 × 224 px | 76,472 % top-1 ImageNet-1K | MIT |
| facebook/dino-vitb16 | ViT-B/16 + DINO | ~86 M | 224 × 224 px | ~78,2 % top-1 (lineal, referencia externa) | Apache 2.0 |
| facebook/moco-v3-vit-b | ViT-B/16 + MoCo v3 | ~86 M | 224 × 224 px | ~76,7 % top-1 (referencia externa) | CC BY-NC 4.0 |

Los datos de los modelos comparables provienen de referencias externas y no de la información proporcionada; se incluyen solo como orientación y deben verificarse en sus respectivas model cards. La ventaja principal de este checkpoint frente a alternativas es su licencia MIT, más permisiva que la CC BY-NC de MoCo v3 original de Meta.

## Limitaciones y advertencias

- Artefacto de investigación: la model card advierte explícitamente que su rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- No incluye cabeza de clasificación: no puede usarse directamente para etiquetar imágenes sin entrenar una cabeza adicional.
- Sesgos: al entrenarse sobre ImageNet-1K, hereda los sesgos de representación de ese dataset (predominio de categorías occidentales, desequilibrios de clase y demografía).
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables en dominios muy alejados de ImageNet.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el uso recae en el usuario.
- Dependencia de una implementación fijada: el ejemplo de uso requiere el repositorio VisionModelBaselines en un commit concreto y verifica hashes SHA-256 de código y pesos, lo que añade fricción para integraciones en producción.
- Verificación limitada: la equivalencia entre checkpoint original y exportado se comprobó solo sobre tres imágenes, no sobre el conjunto de validación completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-mocov3-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de MoCo v3: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/mocov3
- Configuración del codificador: https://huggingface.co/gatheluck/asis-mocov3-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-mocov3-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-mocov3-imagenet1k/blob/main/NOTICE
