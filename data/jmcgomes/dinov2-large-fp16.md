# jmcgomes/dinov2-large-fp16

## Resumen

DINOv2-large-fp16 es una copia no oficial en precisión float16 del modelo de visión por computador facebook/dinov2-large, publicada por el usuario jmcgomes en Hugging Face. DINOv2 (Distillation with NO labels v2) es una familia de modelos de representación visual auto-supervisada desarrollada por Meta AI, diseñada para extraer características visuales de propósito general sin necesidad de etiquetas durante el entrenamiento. El modelo base tiene 304.368.640 parámetros (aproximadamente 304 millones) y está orientado a tareas de visión como clasificación, segmentación, detección o recuperación de imágenes mediante embeddings.

La relevancia de esta ficha concreta es práctica: el autor ofrece una versión en float16 que, según la model card, es bit-idéntica a cargar el modelo original con `dtype=torch.float16`, pero ocupa la mitad de espacio (0,6 GB) y se distribuye con la misma licencia Apache 2.0. Esto facilita el despliegue en entornos con VRAM limitada o la integración en pipelines de inferencia donde el modelo se usa como extractor de características congelado. No es un modelo generativo ni un modelo de lenguaje: no produce texto ni responde instrucciones, sino que genera embeddings y mapas de características visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) auto-supervisado, familia DINOv2 |
| Parametros totales | 304.368.640 (aproximadamente 304 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; procesa imágenes, no secuencias de texto) |
| Tipos de cuantizacion | Float16 (única precisión publicada en este repo) |
| Idiomas soportados | No disponible (modelo visual, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, facebook/dinov2-large, es un Vision Transformer de tipo "large" dentro de la familia DINOv2 de Meta AI. DINOv2 se entrena de forma auto-supervisada combinando destilación de conocimiento con objetivos de tipo DINO (auto-destilación sin etiquetas) e iBOT (modelado de imágenes enmascaradas), lo que permite aprender representaciones visuales densas y de propósito general a partir de grandes colecciones de imágenes sin anotaciones. El resultado es un backbone que produce embeddings de alta calidad tanto a nivel de imagen completa como a nivel de parche, útiles para tareas downstream con poca o ninguna adaptación.

La versión publicada por jmcgomes no introduce cambios arquitectónicos ni de entrenamiento: es una conversión de precisión del checkpoint original `facebook/dinov2-large` (commit `47b73eefe95e8d44ec3623f8890bd894b6ea2d6c`) a float16. Según la model card, los pesos son bit-idénticos a los obtenidos al cargar el modelo original con `dtype=torch.float16`, por lo que el comportamiento numérico es el mismo que el de la carga en media precisión del modelo oficial. No se dispone de información sobre el número exacto de tokens o imágenes de entrenamiento, la composición del dataset ni detalles de regularización en la información proporcionada.

## Capacidades

- Extracción de características visuales de propósito general a partir de imágenes.
- Generación de embeddings de imagen completa (clase CLS) y de parches (patch tokens) para tareas densas.
- Base para clasificación de imágenes, segmentación semántica, detección, estimación de profundidad y recuperación de imágenes por similitud.
- Aprendizaje por transferencia con pocas muestras o con cabezas lineales sobre las características congeladas.
- No soporta generación de texto, razonamiento lingüístico, código ni matemáticas.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Recuperación de imágenes por similitud: usar los embeddings de imagen completa como índice vectorial para búsqueda visual en catálogos, archivos fotográficos o bases de datos de productos, aprovechando que el modelo produce representaciones compactas y discriminativas sin necesidad de reentrenamiento.
- Clasificación de imágenes con pocas muestras: congelar el backbone y entrenar una regresión logística o un clasificador ligero sobre los embeddings extraídos, útil cuando se dispone de pocas imágenes etiquetadas por clase.
- Segmentación semántica y detección: emplear los patch tokens como características densas de entrada para cabezas de segmentación o detectores, aprovechando la resolución espacial de los tokens del ViT.
- Control de calidad visual en producción: calcular la distancia entre el embedding de una imagen entrante y el de una referencia para detectar defectos, anomalías o desviaciones en líneas de fabricación.
- Indexación y moderación de contenido visual: generar embeddings para agrupar, deduplicar o filtrar imágenes en plataformas con grandes volúmenes, con un coste de inferencia reducido gracias a la precisión float16 y al tamaño de 0,6 GB.
- Preprocesado para modelos multimodales: usar DINOv2 como extractor visual congelado en pipelines que alimentan características visuales a modelos de lenguaje o a sistemas de visión-lenguaje, reduciendo el coste de entrenamiento del componente visual.
- Búsqueda visual en comercio electrónico: indexar imágenes de producto y permitir búsquedas por similitud visual entre catálogos, con despliegue en GPU de gama media gracias a la versión float16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación; únicamente indica que los pesos son bit-idénticos a la carga en float16 del modelo original `facebook/dinov2-large`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para los pesos en float16, más el espacio de activaciones y el lote de imágenes procesado; en la práctica, entre 1 y 2 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; adecuada para RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs de datacenter o consumer de gama media.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con 2 GB o más de VRAM.
- Opciones de despliegue: PyTorch con `transformers` (cargando el modelo con `AutoModel`), exportación a ONNX, TensorRT o integración en servidores de inferencia personalizados; no es un modelo de lenguaje, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware, del tamaño de imagen de entrada y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jmcgomes/dinov2-large-fp16 | 304 M | Imágenes (ViT) | No disponible | Apache 2.0 | Hugging Face |
| facebook/dinov2-large | 304 M | Imágenes (ViT) | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| facebook/dinov2-base | No disponible en esta ficha | Imágenes (ViT) | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| facebook/dinov2-small | No disponible en esta ficha | Imágenes (ViT) | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia DINOv2 porque no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada. La diferencia principal de esta ficha frente al modelo oficial es el formato: float16 y 0,6 GB frente al checkpoint original, con pesos bit-idénticos a la carga en media precisión.

## Limitaciones y advertencias

- Es una copia no oficial: no está mantenida por Meta AI ni por el equipo original de DINOv2, por lo que no hay garantía de actualizaciones ni de soporte.
- La model card solo garantiza que los pesos son bit-idénticos a la carga en float16 del modelo original; no se documentan evaluaciones propias de esta conversión.
- El modelo es exclusivamente visual: no procesa texto, no genera lenguaje y no responde instrucciones.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de robustez en la información proporcionada.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí existe riesgo de errores en tareas downstream si se usa sin adaptación o con datos fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `facebook/dinov2-large` y de los datos de entrenamiento originales, que no se detallan en esta ficha.
- El uso en producción requiere validar el comportamiento numérico en float16 frente al modelo original en las tareas concretas, ya que la precisión reducida puede afectar a la estabilidad de algunas cabezas downstream.
- No se proporcionan métricas de latencia, throughput ni requisitos de memoria medidos, por lo que las estimaciones de hardware son orientativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jmcgomes/dinov2-large-fp16
- Modelo base: https://huggingface.co/facebook/dinov2-large
- Commit del modelo base referenciado: `47b73eefe95e8d44ec3623f8890bd894b6ea2d6c`
