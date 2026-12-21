# Extempo/eomt-small-576

## Resumen

EoMT Small 576 es una conversión a Core ML del modelo EoMT Small (COCO panoptic) desarrollado por el Mobile Perception Systems Lab de la Universidad de Eindhoven (TU/e) y publicado en el paper "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025). La conversión la firma Extempo y está pensada para su uso en la aplicación de escritorio Extempo para macOS, donde el modelo identifica los elementos presentes en una imagen (pared, suelo, persona, taza, etc.) en archivos analizados de antemano.

Se trata de un modelo de segmentación semántica y panóptica basado en Vision Transformer (ViT) que reformula la segmentación como una tarea de predicción de máscaras mediante queries, sin necesidad de cabezas específicas de segmentación. La versión aquí descrita está convertida a Core ML en precisión media (FP16) con una entrada de 576 × 576 píxeles y una única salida `scores` de forma `[1, 133, h, w]` que representa la probabilidad por píxel de cada una de las 133 categorías de COCO panóptico.

Su relevancia radica en que permite ejecutar segmentación panóptica de alta calidad de forma local en hardware Apple (CPU, GPU o Neural Engine) sin depender de la nube, con un peso de aproximadamente 47,7 MB en disco y licencia MIT, lo que facilita su integración en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) adaptado a segmentación panóptica (EoMT) |
| Parametros totales | no disponible (peso del fichero Core ML: 47.733.952 bytes en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 576 × 576 píxeles) |
| Tipos de cuantizacion | FP16 (half precision) en la conversión Core ML |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage`, con `weight.bin`, `model.mlmodel` y `Manifest.json`) |

## Arquitectura y entrenamiento

El modelo original es EoMT (Encoder-only Mask Transformer), una arquitectura que parte de un Vision Transformer estándar y lo convierte en un modelo de segmentación panóptica añadiendo un conjunto de queries aprendibles que se procesan junto con los tokens de imagen. La predicción se obtiene mediante la interacción entre queries y tokens de parche a través de las capas de atención, produciendo directamente máscaras por clase sin necesidad de decodificadores específicos ni propuestas de región. El paper asociado, "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025), describe esta reformulación.

El modelo base `tue-mps/coco_panoptic_eomt_small_640_2x` fue entrenado sobre el conjunto COCO panóptico, que cubre 133 categorías (cosas y stuff). La conversión a Core ML realizada por Extempo no implica reentrenamiento: se ha convertido el modelo original a precisión media con `coremltools`, se ha fijado la entrada a 576 × 576 píxeles y se han redimensionado las codificaciones posicionales a esa rejilla. La salida es un tensor `scores` de forma `[1, 133, h, w]` y los nombres de las 133 categorías se almacenan como JSON en los metadatos del modelo bajo la clave `extempo.labels`.

## Capacidades

- Segmentación panóptica de imágenes: asigna a cada píxel una de las 133 categorías de COCO panóptico (objetos contables y regiones de fondo como pared, suelo o cielo).
- Segmentación semántica: al ser una salida por clase, puede derivarse una máscara semántica tomando la clase de mayor puntuación por píxel.
- Procesamiento local en macOS: la conversión Core ML permite ejecución en CPU, GPU o Neural Engine de Apple sin conexión a red.
- Entrada de imagen de tamaño fijo 576 × 576 píxeles.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe, al ser un modelo puramente visual.
- No dispone de modo de razonamiento (thinking), visión aumentada ni audio.

## Casos de uso

- Etiquetado automático de imágenes en aplicaciones de escritorio macOS: la app Extempo usa el modelo para nombrar los elementos presentes en una imagen (pared, suelo, persona, taza) en archivos analizados de antemano, aprovechando la ejecución local en Core ML y el tamaño reducido del paquete (≈ 47,7 MB).
- Organización y búsqueda de fototecas personales: al generar máscaras por categoría, la aplicación puede indexar imágenes por contenido (por ejemplo, "fotos con personas" o "fotos con comida") sin subir datos a la nube.
- Edición fotográfica asistida por regiones: las máscaras por clase permiten aplicar ajustes selectivos (exposición, color) a regiones concretas como cielo, vegetación o personas.
- Herramientas de accesibilidad: descripción del contenido de una imagen para usuarios con discapacidad visual, generando etiquetas de las categorías detectadas en cada región.
- Análisis de capturas de pantalla o documentos escaneados: identificar regiones de fondo y objetos en imágenes de escritorio para tareas de recorte o reencuadre automático.
- Prototipado de pipelines de visión en macOS: servir como componente de segmentación en aplicaciones Swift/Core ML sin necesidad de infraestructura de servidor ni GPU dedicada.
- Automatización de flujos de trabajo con imágenes en macOS: clasificación y segmentación por lotes de carpetas de imágenes aprovechando la aceleración del Neural Engine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 47.733.952 bytes en FP16 (≈ 47,7 MB), por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: al ser un modelo Core ML, está orientado a hardware Apple (Apple Silicon con Neural Engine o GPU integrada). No se proporcionan recomendaciones para GPU NVIDIA.
- Cabe en GPU de consumo: sí, con un peso de menos de 50 MB en FP16 y una entrada de 576 × 576, es apto para equipos de gama baja y portátiles.
- Opciones de despliegue: Core ML (formato nativo `.mlpackage`), ejecutable en macOS mediante la librería Core ML; no se distribuye en formatos GGUF, safetensors ni ONNX en este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EoMT Small 576 (este) | no disponible (peso 47,7 MB FP16) | Imagen 576 × 576 | Segmentación panóptica COCO (133 clases) | MIT | Core ML en Hugging Face |
| `tue-mps/coco_panoptic_eomt_small_640_2x` (original) | no disponible | Imagen 640 × 640 | Segmentación panóptica COCO | MIT | Hugging Face (formato original) |
| Otros modelos de segmentación panóptica de COCO | no disponible | no disponible | Segmentación panóptica | no disponible | no disponible |

La comparativa detallada con alternativas de la misma categoría (por ejemplo, Mask2Former o MaskFormer) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni tiene capacidades de razonamiento, generación o tool calling.
- Entrada fija de 576 × 576 píxeles: imágenes de otra resolución deben redimensionarse, lo que puede afectar a la precisión en objetos pequeños.
- Entrenado sobre COCO panóptico: las 133 clases están limitadas al vocabulario de COCO; no reconoce categorías fuera de ese conjunto.
- Riesgo de errores de segmentación en escenas complejas, objetos ocluidos o categorías poco representadas en COCO.
- La conversión a FP16 puede introducir una ligera pérdida de precisión frente al modelo original en FP32.
- Restricciones de licencia: MIT permite uso comercial, pero se recomienda conservar el aviso de copyright incluido en el fichero `LICENSE`.
- Distribuido "as is", sin garantía; no se han publicado métricas de rendimiento ni evaluaciones independientes de esta conversión concreta.
- El repositorio indica un tamaño de 0.0 GB y 0 descargas, lo que sugiere que la información de uso público es escasa; conviene verificar la integridad de los ficheros mediante los SHA-256 incluidos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Extempo/eomt-small-576
- Modelo original: https://huggingface.co/tue-mps/coco_panoptic_eomt_small_640_2x
- Repositorio de código EoMT: https://github.com/tue-mps/eomt
- Paper: "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025), referenciado en la model card (sin URL directa en la información disponible)
