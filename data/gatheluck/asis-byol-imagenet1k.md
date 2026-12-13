# gatheluck/asis-byol-imagenet1k

## Resumen

El modelo `gatheluck/asis-byol-imagenet1k` es un codificador ResNet-50 entrenado con el método de aprendizaje autosupervisado BYOL (Bootstrap Your Own Latent) sobre ImageNet-1K. Lo publica el equipo Vision Model Baselines dentro del proyecto "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es ofrecer puntos de referencia reproducibles y comparables de arquitecturas y métodos de visión por computador. El checkpoint se distribuye como artefacto de investigación para extracción de características, no como modelo de clasificación listo para producción.

El modelo produce representaciones de 2.048 dimensiones a partir de imágenes RGB de 224 × 224. No incluye cabeza de clasificación ni estado del optimizador: es únicamente el codificador "online" del esquema BYOL, exportado en formato safetensors. Su relevancia radica en servir como baseline reproducible para experimentos de self-supervised learning y para pipelines de visión que necesiten un extractor de features preentrenado con licencia MIT.

La información disponible es escasa: no hay datos publicados sobre composición del dataset de entrenamiento más allá de ImageNet-1K, número de épocas, hiperparámetros de aumento de datos ni evaluación completa tras la exportación. El autor advierte explícitamente que el rendimiento en otros datos y entornos de despliegue no ha sido evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (codificador BYOL, rama online) |
| Parametros totales | no disponible (ResNet-50 estándar, ~25,6 M en el backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |
| Dimension de features | 2.048 |
| Preprocesado | resize lado corto 256 (bicúbico), center crop 224 × 224, normalización ImageNet (mean [0.485, 0.456, 0.406], std [0.229, 0.224, 0.225]) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un ResNet-50 utilizado como codificador dentro del marco BYOL, un método de aprendizaje autosupervisado que entrena dos redes (online y target) para predecir representaciones de distintas vistas aumentadas de la misma imagen, sin usar etiquetas ni pares negativos. El checkpoint exportado contiene exclusivamente los pesos de la rama online (`online_encoder.`), sin la cabeza de proyección/predicción ni el optimizador, lo que lo convierte en un extractor de características puro.

El entrenamiento se realizó sobre ImageNet-1K, según indica la model card, aunque no se detallan el número de épocas, el tamaño de batch, la política de aumentos ni si se aplicaron técnicas adicionales. La model card reporta una precisión top-1 del 74,018 % en la evaluación original registrada (Figura 2, versión v45), cifra que no fue re-medida durante la exportación. La verificación de la conversión se limitó a tres imágenes de validación, donde la diferencia absoluta máxima de features fue cero, lo que confirma la integridad del export pero no la precisión global.

## Capacidades

- Extracción de características de imágenes: genera un vector de 2.048 dimensiones por imagen de entrada.
- Aprendizaje autosupervisado: representaciones entrenadas sin etiquetas, adecuadas para transferencia a tareas downstream.
- Base para clasificación lineal o fine-tuning: al no incluir cabeza, requiere añadir un clasificador para tareas supervisadas.
- Búsqueda por similitud visual: los embeddings pueden usarse para recuperación de imágenes o clustering.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Baseline de investigación en self-supervised learning: sirve como referencia reproducible para comparar nuevos métodos de SSL sobre ImageNet-1K, ya que el autor publica la implementación fijada por commit y hashes SHA-256 de los archivos.
- Extracción de features para clasificación lineal: congelar el codificador y entrenar una regresión logística sobre los vectores de 2.048 dimensiones para tareas de clasificación con pocos datos etiquetados.
- Recuperación de imágenes por similitud: indexar los embeddings en una base vectorial y realizar búsquedas de vecinos más cercanos para motores de búsqueda visual.
- Clustering y análisis no supervisado de datasets de imágenes: agrupar imágenes por contenido visual sin necesidad de etiquetas.
- Preentrenamiento para fine-tuning en dominios específicos: usar los pesos como inicialización en tareas de visión médica, industrial o satelital cuando el dataset propio es reducido.
- Detección de duplicados y near-duplicates en colecciones de imágenes: comparar embeddings para identificar imágenes repetidas o casi idénticas.
- Validación de pipelines de exportación: el propio autor lo emplea como caso de verificación de conversión de checkpoints, comparando features antes y después del export.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 74,018 % | Evaluación original registrada (Figura 2, v45); no re-medida tras la exportación |

No se han publicado en la información disponible resultados de otros benchmarks (linear probe, fine-tuning, transferencia a otras tareas) ni comparaciones numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch pequeño, dado el tamaño del repo (0,1 GB) y la arquitectura ResNet-50 (~25,6 M de parámetros en el backbone).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante).
- Opciones de despliegue: la model card solo documenta el uso con PyTorch, torchvision y safetensors mediante la implementación fijada en el repositorio `gatheluck/VisionModelBaselines`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | ImageNet-1K top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-byol-imagenet1k | ResNet-50 + BYOL | ~25,6 M (backbone) | 224 × 224 | 74,018 % (reportado) | MIT | Hugging Face |
| SimCLR ResNet-50 (referencia) | ResNet-50 + SimCLR | ~25,6 M | 224 × 224 | no disponible en esta ficha | varía | múltiples repositorios |
| MoCo v2 ResNet-50 (referencia) | ResNet-50 + MoCo | ~25,6 M | 224 × 224 | no disponible en esta ficha | varía | múltiples repositorios |
| DINO ResNet-50 (referencia) | ResNet-50 + DINO | ~25,6 M | 224 × 224 | no disponible en esta ficha | varía | múltiples repositorios |

No se dispone de datos numéricos verificados de los modelos alternativos en la información proporcionada; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara explícitamente que el rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- Sin cabeza de clasificación: no puede usarse directamente para predecir clases; requiere añadir un clasificador y entrenarlo.
- Evaluación limitada: la verificación de la exportación se hizo sobre tres imágenes, no sobre el conjunto de validación completo.
- Sesgos de ImageNet-1K: las representaciones heredan los sesgos de la distribución de clases y anotaciones de ImageNet-1K, incluyendo desequilibrios demográficos y geográficos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios alejados del entrenamiento.
- Limitaciones de dominio: al estar entrenado solo con imágenes naturales de ImageNet-1K, su transferencia a dominios muy distintos (imágenes médicas, satelitales, industriales) no está validada.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación, pero el autor no ofrece garantías de idoneidad para producción.
- Dependencia de implementación: el código de carga requiere el repositorio fijado por commit y verificación de hashes SHA-256, lo que añade fricción operativa.
- Sin cuantizaciones ni formatos alternativos publicados: no hay versiones GGUF, ONNX ni TensorRT, lo que limita el despliegue en entornos no PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-byol-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación BYOL fijada por commit: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/byol
- Configuración del codificador: `encoder_config.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (MIT, en el repositorio del modelo)
- Aviso legal: `NOTICE` (en el repositorio del modelo)
