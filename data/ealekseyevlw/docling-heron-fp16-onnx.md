# ealekseyevlw/docling-heron-fp16-onnx

## Resumen

Docling Heron FP16 ONNX es una cuantización selectiva a FP16 del modelo de detección de layout documental `docling-project/docling-layout-heron`, publicada por el usuario ealekseyevlw. El modelo original forma parte del ecosistema Docling, la herramienta de conversión y análisis de documentos desarrollada por IBM Research, y se encarga de detectar los elementos estructurales de una página (texto, títulos, tablas, figuras, listas, etc.) para alimentar el pipeline de extracción posterior.

La aportación de esta variante no es un nuevo modelo, sino una optimización de despliegue: convierte los pesos a FP16 de forma selectiva, manteniendo en FP32 las regiones del grafo donde la cuantización degrada la precisión (los 18 nodos `GridSample` y el segundo camino de refinamiento de cajas del decodificador). El resultado es un ONNX de 83 MB que conserva prácticamente la precisión del FP32 original (0,6875 mAP frente a 0,6909) y resulta 1,68 veces más rápido en una RTX 5090 con ONNX Runtime y el execution provider CUDA.

Es relevante para quienes despliegan Docling en producción y necesitan reducir latencia y huella de memoria sin reentrenar ni recalibrar el modelo. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo DETR (transformer encoder-decoder con decodificador de cajas), base docling-layout-heron |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 640x640) |
| Tipos de cuantizacion | FP16 selectivo (mayoría del grafo en FP16, regiones críticas en FP32) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 83 MB) |

## Arquitectura y entrenamiento

El modelo base es un detector de layout documental con arquitectura transformer de tipo DETR, que predice directamente conjuntos de cajas y etiquetas sin necesidad de anclas ni supresión no máxima. La entrada son imágenes RGB redimensionadas a 640x640 (`images`, uint8) junto con los tamaños originales (`orig_target_sizes`, int64); la salida son hasta 300 detecciones con etiquetas, cajas en píxeles de la imagen original y puntuaciones de confianza.

Esta variante no reentrena el modelo: parte del ONNX FP32 oficial `docling-project/docling-layout-heron-onnx` (revisión `40bde044036bb181c130ddf6c51792187268748f`) y aplica una conversión selectiva a FP16. Se mantienen en FP32 los 18 nodos `GridSample`, porque el execution provider CUDA de ONNX Runtime no ejecuta esa operación en FP16 sobre GPU y provocaría caídas a CPU, y el segundo camino de refinamiento de cajas del decodificador (nodos 623-638, incluyendo `model.decoder.dec_bbox_head.1` y la actualización hasta `sigmoid_2`), donde el trazado de activaciones detectó un aumento brusco del error al cuantizar. El grafo conserva los mismos nombres de entrada/salida, tipos de tensor, preprocesado y etiquetas que el original.

## Capacidades

- Detección de layout documental: identifica regiones como texto, títulos, tablas, figuras, listas, pies de página y encabezados en imágenes de páginas.
- Salida estructurada de detección de objetos: etiquetas, cajas delimitadoras en coordenadas xyxy y puntuaciones, hasta 300 detecciones por imagen.
- Procesamiento por lotes: la entrada admite batch (`[batch, 3, 640, 640]`) y tamaños originales por imagen.
- Integración con Docling: sustituye al modelo de layout en el pipeline de conversión de documentos.
- Ejecución con ONNX Runtime en CPU o GPU (execution provider CUDA).
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades multimodales más allá de la visión para layout.

## Casos de uso

- Conversión de PDF a Markdown/JSON en producción: el detector identifica la estructura de cada página y el pipeline de Docling extrae el contenido respetando tablas, títulos y figuras; la variante FP16 reduce el coste por página en servidores con GPU.
- Procesamiento masivo de archivos escaneados: con 343,94 imágenes/s en una RTX 5090 (batch 8), permite digitalizar grandes volúmenes documentales con menor tiempo de GPU.
- Digitalización de archivos históricos o administrativos: la alta recall (0,9471) reduce el riesgo de omitir regiones de contenido relevantes.
- Extracción de tablas y figuras para pipelines de datos: las etiquetas de layout permiten recortar y enrutar tablas a módulos de OCR de tablas y figuras a módulos de captioning.
- Indexación documental para RAG: la segmentación por regiones facilita trocear documentos respetando su estructura antes de generar embeddings.
- Despliegue en entornos con memoria limitada: el ONNX de 83 MB cabe en GPUs de consumo y en CPU, lo que permite ejecutar el análisis de layout en estaciones de trabajo sin aceleradores de datacenter.
- Servicios de accesibilidad documental: la detección de orden de lectura y bloques sirve para generar versiones reflowables de documentos.

## Benchmarks y rendimiento

Precisión en DocLayNet (subconjunto de 2.679 páginas, métricas COCO, precisión y recall a umbral 0,3 e IoU 0,5):

| Métrica | FP32 original | FP16 completo | FP16 selectivo (`model.onnx`) |
|---|---:|---:|---:|
| mAP @ IoU 0.50:0.95 | 0,6909 | 0,5239 | 0,6875 |
| AP50 | 0,8612 | 0,7164 | 0,8603 |
| AP75 | 0,7484 | 0,5820 | 0,7466 |
| AR@100 | 0,7929 | 0,7467 | 0,7918 |
| Precisión | 0,5920 | 0,5038 | 0,5918 |
| Recall | 0,9477 | 0,8243 | 0,9471 |

Throughput en RTX 5090, ONNX Runtime 1.31.0, batch 8, límite de asignador CUDA de 10 GB, mediana de cinco ejecuciones con 10 lotes de calentamiento y 100 lotes cronometrados:

| Modelo | Imágenes/s | Latencia media por lote |
|---|---:|---:|
| FP32 original | 204,55 | 39,11 ms |
| FP16 completo | 52,71 | 151,76 ms |
| FP16 selectivo | 343,94 | 23,26 ms |

El FP16 selectivo pierde solo 0,0035 mAP (aproximadamente 0,5 % relativo) frente al FP32 y es 1,68 veces más rápido. El FP16 completo es más lento que FP32 porque sus operaciones `GridSample` en FP16 no soportadas caen a CPU.

## Requisitos de hardware

- Huella en disco: 83 MB (fichero ONNX único).
- VRAM estimada para inferencia: no disponible de forma explícita; el benchmark usó un límite de asignador CUDA de 10 GB con batch 8, pero el modelo es pequeño y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 5090 (medido), cualquier GPU NVIDIA con soporte CUDA para ONNX Runtime; también ejecutable en CPU.
- Cabe en GPU de consumo: sí, por tamaño (83 MB) y por la naturaleza del modelo.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA execution provider); integrable en el pipeline de Docling.
- Latencia y throughput: 23,26 ms por lote de 8 imágenes y 343,94 imágenes/s en RTX 5090; el rendimiento en otras GPUs no está publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión (mAP DocLayNet) | Throughput | Licencia | Formato |
|---|---|---:|---|---|---|
| Docling Heron FP16 selectivo (este) | ONNX FP16 selectivo | 0,6875 | 343,94 img/s (RTX 5090) | Apache 2.0 | ONNX |
| Docling Heron FP32 | ONNX FP32 | 0,6909 | 204,55 img/s (RTX 5090) | Apache 2.0 | ONNX |
| Docling Heron FP16 completo | ONNX FP16 | 0,5239 | 52,71 img/s (RTX 5090) | Apache 2.0 | ONNX |

No se dispone en la información proporcionada de datos comparativos frente a otros detectores de layout (por ejemplo, LayoutLMv3 o DiT) en las mismas condiciones de evaluación.

## Limitaciones y advertencias

- El modelo solo detecta layout; no realiza OCR ni extracción de texto por sí mismo, requiere módulos adicionales del pipeline Docling.
- La evaluación se limita a DocLayNet y a un subconjunto de 2.679 páginas; el comportamiento en otros dominios documentales no está validado en la información disponible.
- Los benchmarks de rendimiento se midieron únicamente en una RTX 5090 con ONNX Runtime 1.31.0; el rendimiento en otras GPUs o versiones de runtime puede diferir.
- El FP16 selectivo depende de la ejecución en CUDA para las operaciones `GridSample`; en otros execution providers el comportamiento y la velocidad pueden variar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber falsos positivos o detecciones espurias en páginas con layouts atípicos.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado sobre DocLayNet, puede estar sesgado hacia los tipos de documento de ese corpus.
- Licencia Apache 2.0, permisiva para uso comercial, sujeta a las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicación de terceros, no oficial de Docling, por lo que conviene validar el fichero (SHA-256 `c61f00c73cb545cdf049255e96f6e11cca77e52790439fad80aacb70d6454bcd`) antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ealekseyevlw/docling-heron-fp16-onnx
- Modelo base: https://huggingface.co/docling-project/docling-layout-heron
- ONNX FP32 de origen: https://huggingface.co/docling-project/docling-layout-heron-onnx
