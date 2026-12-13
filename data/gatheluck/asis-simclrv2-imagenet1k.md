# gatheluck/asis-simclrv2-imagenet1k

## Resumen

El modelo `gatheluck/asis-simclrv2-imagenet1k` es un codificador (encoder) ResNet-50 entrenado con el método de aprendizaje autosupervisado SimCLRv2 sobre ImageNet-1K. Lo desarrolla el equipo Vision Model Baselines de Gatheluck como parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", un estudio que revisa líneas base de visión por computador en la era del deep learning. El checkpoint liberado incluye únicamente el encoder, sin cabeza de clasificación ni estado del optimizador, y produce características de 2048 dimensiones.

El modelo no es un clasificador de extremo a extremo: su propósito es la extracción de características de imagen (pipeline `image-feature-extraction`), de modo que sirve como backbone para tareas downstream como clasificación lineal, recuperación de imágenes o clustering. La relevancia actual radica en que proporciona una referencia reproducible y verificable de SimCLRv2 con pesos en safetensors y comprobaciones de integridad por hash, algo poco habitual en checkpoints de investigación.

La arquitectura subyacente es una ResNet-50 clásica (CNN, no transformer) con alrededor de 23,5 millones de parámetros en el encoder, entrenada de forma autosupervisada y evaluada con una precisión top-1 del 70,544 % en ImageNet-1K según el experimento original registrado. La licencia es MIT y el repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) entrenada con SimCLRv2 (aprendizaje autosupervisado contrastivo) |
| Parametros totales | no disponible (ResNet-50 estándar, aproximadamente 23,5 M en el encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una ResNet-50 entrenada con SimCLRv2, una familia de métodos de aprendizaje autosupervisado contrastivo que aprende representaciones a partir de aumentaciones de la misma imagen sin usar etiquetas. El checkpoint publicado contiene solo el encoder, con una salida aplanada de 2048 dimensiones; no incluye cabeza de clasificación ni estado del optimizador, lo que lo convierte en un extractor de características puro.

El entrenamiento se realizó sobre ImageNet-1K en el marco del estudio de líneas base de visión del equipo. La model card indica que la precisión top-1 del 70,544 % corresponde al experimento original registrado (figura 2, versión v45) y no fue remedida durante la exportación. La exportación se validó comparando el checkpoint original y el encoder exportado sobre tres imágenes de validación con preprocesado compartido (redimensionado del lado corto a 256 píxeles con interpolación bicúbica, recorte central a 224 × 224 y valores RGB en [0, 1]), obteniendo una diferencia absoluta máxima de características de cero. Esta comprobación verifica la conversión en tres entradas, no la precisión sobre el conjunto de validación completo. No se detallan en la información disponible el número de tokens ni la composición exacta del dataset más allá de ImageNet-1K, ni si hubo etapas de ajuste fino supervisado posteriores.

## Capacidades

- Extracción de características de imagen: genera vectores de 2048 dimensiones a partir de imágenes de entrada.
- Aprendizaje por transferencia: las representaciones pueden usarse para clasificación lineal, ajuste fino o tareas downstream.
- Recuperación y similitud de imágenes: los embeddings permiten búsqueda por similitud y clustering.
- Preprocesado documentado: entrada de 224 × 224 con redimensionado bicúbico del lado corto a 256 y recorte central.
- Integración con PyTorch y torchvision: la implementación fijada se carga mediante `runpy` y safetensors.
- Verificación de integridad: hashes SHA-256 publicados para el código fuente y los pesos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes con transferencia: congelar el encoder y entrenar un clasificador lineal sobre las características de 2048 dimensiones para dominios con pocas etiquetas, aprovechando que el backbone ya ha aprendido representaciones útiles de ImageNet-1K.
- Búsqueda visual y recuperación de imágenes: indexar los embeddings de un catálogo y usar similitud coseno para encontrar imágenes parecidas, útil en motores de búsqueda de producto o gestión de activos digitales.
- Clustering y deduplicación de imágenes: agrupar grandes colecciones por similitud visual sin etiquetas, por ejemplo para detectar duplicados o organizar archivos multimedia.
- Detección de anomalías visuales: usar la distancia de las características respecto a una distribución de referencia para identificar imágenes atípicas en control de calidad industrial.
- Preentrenamiento para tareas de segmentación o detección: servir como backbone congelado o ajustable en pipelines que necesitan un extractor de características visual genérico.
- Investigación reproducible en aprendizaje autosupervisado: comparar líneas base de SimCLRv2 frente a otros métodos con un checkpoint verificable por hash y un script de carga fijado.
- Prototipado rápido en visión: validar una idea de producto visual con un encoder ligero (0,1 GB) antes de invertir en modelos más grandes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 70,544 % | Precisión del experimento original registrado (figura 2, v45); no remedida durante la exportación |

No se han publicado en la información disponible resultados adicionales de benchmarks ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una ResNet-50 en precisión FP32 ocupa en torno a 0,1 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en hardware integrado para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con torchvision y safetensors según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/asis-simclrv2-imagenet1k | ResNet-50 (~23,5 M) | 224 × 224 | 70,544 % top-1 en ImageNet-1K (experimento original) | MIT | Hugging Face |
| SimCLRv2 ResNet-50 (referencia original de Google) | ResNet-50 | 224 × 224 | no disponible en la información proporcionada | no disponible | no disponible |
| Otros backbones autosupervisados (p. ej. DINO, MoCo) | variable | 224 × 224 | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación: la model card advierte que su rendimiento en otros datos y configuraciones de despliegue no ha sido evaluado.
- No incluye cabeza de clasificación: para clasificar hay que añadir una capa lineal o ajustar el modelo.
- La precisión del 70,544 % procede del experimento original y no fue remedida durante la exportación; la validación de exportación solo cubrió tres imágenes.
- El preprocesado debe respetarse (redimensionado bicúbico del lado corto a 256, recorte central 224 × 224, RGB en [0, 1]); desviarse puede degradar las características.
- Riesgo de sesgos heredados de ImageNet-1K en las representaciones aprendidas; no se documentan análisis de sesgo.
- Sin capacidades de texto, tool calling ni agentes: no es adecuado para tareas de lenguaje.
- Licencia MIT, que permite uso comercial, pero sin garantías explícitas por parte del autor.
- La carga requiere la implementación fijada y la verificación de hashes; usar otras versiones del código puede romper la compatibilidad de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-simclrv2-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de SimCLRv2: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/simclrv2
- Configuración del encoder: https://huggingface.co/gatheluck/asis-simclrv2-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-simclrv2-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-simclrv2-imagenet1k/blob/main/NOTICE
