# nathanb1/scm-onnx

## Resumen

scm-onnx es una exportación a formato ONNX de DINOv2-small, el modelo de visión auto-supervisado desarrollado por Meta AI Research y publicado originalmente como `facebook/dinov2-small`. No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto de conversión de formato mantenido por el usuario nathanb1 para uso interno dentro del proyecto SCM (encoder registry), que fija esta revisión concreta como dependencia del manifiesto del golden-set.

El modelo subyacente, DINOv2-small, es un Vision Transformer de aproximadamente 21 millones de parámetros que produce representaciones visuales densas y genéricas sin necesidad de etiquetas, entrenado con un objetivo auto-supervisado combinado (DINO + iBOT). Su relevancia práctica reside en que sirve como extractor de features congelado para tareas de visión (clasificación lineal, segmentación, recuperación de imágenes) sin reentrenamiento.

Este repositorio concreto tiene un alcance muy limitado: es una exportación "legacy" que el autor conserva únicamente porque el manifiesto del golden-set de SCM referencia una revisión específica. Para usos nuevos, el propio autor redirige a `nathanb1/scm-dinov2-small-onnx`. El repo ocupa 0,1 GB y contiene un único archivo `dinov2-small.onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de DINOv2, exportado a ONNX |
| Parametros totales | no disponible en la informacion proporcionada (DINOv2-small ronda los 21 M según el paper original, no confirmado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el tag `quantized` aparece en los metadatos de Hugging Face pero la model card no detalla el esquema |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`dinov2-small.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DINOv2-small: un Vision Transformer que procesa parches de imagen y genera embeddings visuales. El entrenamiento original de DINOv2 combina una pérdida auto-destilada (DINO) con una pérdida de predicción de tokens enmascarados (iBOT), sobre un corpus curado de imágenes sin anotaciones. Los detalles exactos de composición del dataset y número de tokens de entrenamiento no se recogen en la información disponible de esta ficha; deben consultarse en el paper arXiv:2304.07193.

Esta exportación concreta no documenta ninguna innovación técnica propia más allá de la conversión a ONNX. La model card únicamente especifica el archivo resultante, su hash SHA-256 (`240d9a8a3f21b91970ad7daffeb6883295cbcc8f5839eb82f37b89f408cfc937`) y la revisión fijada por el manifiesto (`6f461f3b10a7d5b2706e1f1b37927329a66d35ea`). No se indica si la exportación incluye optimizaciones de grafo, operadores fusionados ni si conserva el preprocesado de imagen original.

## Capacidades

- Extracción de features visuales densas a partir de imágenes, en formato de embeddings por parche y por imagen.
- Base para clasificación lineal sobre features congelados (linear probing).
- Base para tareas de segmentación semántica y recuperación de imágenes por similitud.
- Inferencia mediante runtime ONNX (ONNX Runtime, etc.), sin dependencia de PyTorch en producción.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder visual puro.
- Capacidades multilingües: no aplica.
- Modo thinking, visión generativa o audio: no disponibles.

## Casos de uso

- Extracción de embeddings de imagen en pipelines de búsqueda visual: el modelo convierte cada imagen en un vector que puede indexarse en una base vectorial para recuperación por similitud, usando ONNX Runtime como backend ligero.
- Clasificación de imágenes con linear probing: congelar el encoder y entrenar una capa lineal sobre los embeddings para tareas de clasificación con pocos datos etiquetados.
- Reproducibilidad de pipelines existentes: el caso de uso real de este repo es servir como dependencia fijada por revisión en el golden-set de SCM, garantizando que las pruebas de regresión del encoder produzcan resultados idénticos.
- Despliegue en entornos sin PyTorch: al estar en ONNX, puede ejecutarse en runtimes ligeros o en hardware con soporte ONNX limitado, reduciendo el peso de dependencias.
- Preprocesado de imágenes para sistemas de moderación o deduplicación: los embeddings permiten detectar imágenes duplicadas o casi duplicadas por distancia coseno.
- Base para prototipos de segmentación: los features por parche de DINOv2 se usan habitualmente como entrada a cabezas de segmentación ligeras en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de ningún tipo para esta exportación ONNX ni comparaciones con la versión PyTorch original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un modelo de ~21 M de parámetros (cifra del paper original, no confirmada aquí), la huella debería ser reducida, pero el repo no publica mediciones.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar ejecución en GPU consumer, pero no hay datos que lo confirmen para esta exportación.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: ONNX Runtime (backend principal implícito por el formato); otras opciones no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| scm-onnx (esta ficha) | no disponible (base DINOv2-small) | no aplica | Apache-2.0 | ONNX | Hugging Face, repo de 0,1 GB |
| facebook/dinov2-small | no disponible en esta ficha | no aplica | Apache-2.0 | PyTorch (safetensors/bin) | Hugging Face oficial de Meta |
| nathanb1/scm-dinov2-small-onnx | no disponible | no aplica | no disponible en esta ficha | ONNX | Hugging Face, exportación actual del mismo autor |

La comparativa con alternativas de otra familia (p. ej. CLIP o SigLIP) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto legacy: el propio autor indica que esta exportación se mantiene solo por compatibilidad con el manifiesto del golden-set; para usos nuevos recomienda `nathanb1/scm-dinov2-small-onnx`.
- Sin documentación de preprocesado: la model card no especifica normalización, resolución de entrada ni tamaño de parche, lo que dificulta su uso correcto fuera del pipeline SCM.
- Sin benchmarks: no hay métricas que permitan verificar que la exportación ONNX reproduce fielmente el comportamiento del modelo PyTorch original.
- Esquema de cuantización no documentado: el tag `quantized` aparece en los metadatos, pero no se detalla qué precisión ni qué operadores se han cuantizado.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar por su cuenta la cadena de licencias del modelo base.
- No es un modelo de lenguaje: no debe evaluarse con criterios de contexto, alucinación o sesgo lingüístico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-onnx
- Exportación actual recomendada por el autor: https://huggingface.co/nathanb1/scm-dinov2-small-onnx
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Paper DINOv2: https://arxiv.org/abs/2304.07193
