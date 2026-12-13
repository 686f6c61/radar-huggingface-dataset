# it-just-works/PE-Core-bigG-14-448-fp16

## Resumen

PE-Core-bigG-14-448-fp16 es una conversión a OpenCLIP del codificador de percepción Perception Encoder (PE) en su variante Core G/14 con resolución de 448 píxeles, desarrollado originalmente por Meta. Este repositorio, publicado por el usuario it-just-works, remapea los pesos originales del modelo de Meta al formato y la interfaz de OpenCLIP, de modo que puede cargarse con la librería `open_clip` sin necesidad de usar el código propietario de Facebook Research. El modelo realiza clasificación de imágenes zero-shot y extracción de características imagen-texto.

La relevancia de este checkpoint radica en que PE-Core G/14 es el modelo principal de la familia Perception Encoder, con 1.880 millones de parámetros en la torre de visión y 470 millones en la torre de texto, y obtiene resultados de referencia en benchmarks difíciles como ImageNet-A (92,6) y ObjectNet (88,2). Al estar disponible en formato OpenCLIP, se integra en pipelines existentes de búsqueda multimodal, etiquetado automático y clasificación sin reentrenamiento.

El repositorio ocupa 19,4 GB y se distribuye con licencia Apache 2.0. No obstante, la ficha del autor es una copia de la model card original de Meta, por lo que los detalles de entrenamiento, sesgos y limitaciones deben consultarse en la documentación del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (vision transformer + text transformer) con attention pooling |
| Parametros totales | 2,35B (1,88B torre de vision + 0,47B torre de texto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 72 tokens de texto; imagen a 448 px |
| Tipos de cuantizacion | fp16 (checkpoint publicado); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con open_clip) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP de dos torres. La torre de visión es un transformer con 50 bloques, anchura 1536, MLP de 8960 y 16 cabezas, que procesa imágenes de 448x448 píxeles y añade un bloque de attention pooling de 8 cabezas sobre la salida. La torre de texto tiene 24 bloques, anchura 1280, MLP de 5120 y 20 cabezas, con una dimensión de proyección CLIP de 1280 y un contexto máximo de 72 tokens.

Según la model card original, PE se entrena con un recetario contrastivo robusto y posteriormente se ajusta con vídeo sintéticamente alineado. La familia Core se destila desde el checkpoint G hacia los modelos L y B. La innovación principal descrita en el informe técnico es que las mejores representaciones visuales no están en la salida final de la red, sino en capas internas, lo que motiva el uso de attention pooling y ajuste de alineamiento para tareas downstream. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Clasificación de imágenes zero-shot mediante comparación de embeddings imagen-texto.
- Extracción de características de imagen y de texto normalizadas para búsqueda y recuperación.
- Recuperación texto-imagen (texto a imagen) y clasificación de vídeo zero-shot, según los benchmarks reportados.
- Buen rendimiento en benchmarks de dominio difícil (ImageNet-A, ObjectNet), lo que sugiere robustez ante distribuciones no vistas.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un codificador, no un modelo generativo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Etiquetado automático de catálogos de imágenes: se generan embeddings de imagen y de un conjunto cerrado de etiquetas de texto, y se asigna la clase con mayor similitud coseno sin entrenamiento adicional.
- Búsqueda multimodal en bases de datos de productos: indexar embeddings de imagen y consultar con descripciones textuales para recuperar los resultados más próximos.
- Moderación de contenido visual: clasificar imágenes frente a categorías definidas por texto para filtrar contenido no deseado en pipelines de ingestión.
- Organización de archivos multimedia: agrupar y etiquetar grandes volúmenes de fotos o vídeos usando similitud entre embeddings, sin necesidad de anotaciones manuales.
- Clasificación de vídeo zero-shot: aplicar el codificador a fotogramas muestreados para categorizar clips en dominios como Kinetics-400, según los resultados reportados.
- Filtrado y curación de datasets de entrenamiento: detectar imágenes que no corresponden a su descripción textual comparando embeddings y descartar pares ruidosos.
- Sistemas de recomendación visual: construir un espacio compartido imagen-texto para recomendar contenido a partir de preferencias expresadas en lenguaje natural.

## Benchmarks y rendimiento

Resultados reportados en la model card original para PE-Core G/14 448px:

| Benchmark | PE-Core G/14 448px | PE-Core L/14 336px | PE-Core B/16 224px |
|---|---|---|---|
| ImageNet-1k (zero-shot) | 85,4 | 83,5 | 78,4 |
| ImageNet-v2 | 80,2 | 77,9 | 71,7 |
| ImageNet-A | 92,6 | 89,0 | 62,4 |
| ObjectNet | 88,2 | 84,7 | 71,9 |
| COCO-T2I | 58,1 | 57,1 | 50,9 |
| Kinetics-400 | 76,9 | 73,4 | 65,6 |
| VTT-T2I | 51,2 | 50,3 | 47,6 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 5-6 GB solo para los pesos (2,35B parámetros), más memoria para activaciones y el lote de imágenes a 448 px.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090 o RTX 3090 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer con al menos 8-12 GB de VRAM en fp16; en fp32 sería necesario más margen.
- Opciones de despliegue: `open_clip` con PyTorch (forma documentada), exportación a ONNX o TensorRT para producción, y servicios de embeddings propios.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core G/14 448 (este) | 2,35B | 448 px | 85,4 | Apache 2.0 | OpenCLIP / timm |
| PE-Core L/14 336 | 0,63B | 336 px | 83,5 | Apache 2.0 | OpenCLIP / timm |
| PE-Core B/16 224 | 0,40B | 224 px | 78,4 | Apache 2.0 | OpenCLIP / timm |
| CLIP ViT-L/14 de OpenAI | ~0,43B | 224 px | ~75,5 | MIT (pesos) | OpenCLIP |

La comparación con CLIP ViT-L/14 de OpenAI se incluye como referencia de categoría; los datos de este último no provienen de la información proporcionada y deben verificarse en su documentación oficial.

## Limitaciones y advertencias

- Es un codificador de doble torre, no un modelo generativo: no produce texto libre ni razona; solo calcula embeddings y similitudes.
- El contexto de texto está limitado a 72 tokens, lo que restringe descripciones largas o prompts complejos.
- Los sesgos del dataset de entrenamiento original de Meta no se documentan en este repositorio; pueden aparecer sesgos de género, raza o cultura en las clasificaciones.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en clasificación zero-shot cuando las etiquetas son ambiguas.
- La model card de este repositorio es una copia de la original; no hay validación independiente de la conversión a OpenCLIP ni resultados reproducidos por el autor del remapeo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo original de Meta y de los datos de entrenamiento.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/it-just-works/PE-Core-bigG-14-448-fp16
- Modelo original de Meta: https://huggingface.co/facebook/PE-Core-G14-448
- Informe técnico (arXiv): https://arxiv.org/abs/2504.13181
- Repositorio GitHub de Perception Models: https://github.com/facebookresearch/perception_models/
- Repositorio GitHub de OpenCLIP: https://github.com/mlfoundations/open_clip
- Publicación de Meta AI Research: https://ai.meta.com/research/publications/perception-encoder-the-best-visual-embeddings-are-not-at-the-output-of-the-network/
- Checkpoint en timm: https://huggingface.co/timm/PE-Core-bigG-14-448
