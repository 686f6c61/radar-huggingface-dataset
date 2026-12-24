# larsrefs/prism-people-mask

## Resumen

`prism-people-mask` es un repositorio de modelos ONNX en el que el autor `larsrefs` agrupa tres exportaciones destinadas a la mascara de personas con un clic de la aplicacion de fotografia Prism. El componente principal es `eomt_base_person.onnx`, una exportacion de `tue-mps/coco_panoptic_eomt_base_640_2x` (EoMT, "Your ViT is Secretly an Image Segmentation Model", CVPR 2025) que devuelve las salidas crudas de consulta para que la persona que invoca seleccione y fusione las instancias de la clase COCO `person` (id 0).

El repositorio es de caracter utilitario mas que de investigacion: no entrena un modelo nuevo, sino que adapta un modelo base de segmentacion panoptica a un formato de inferencia portable (ONNX, opset 17) y lo acompana de dos modelos auxiliares de Google (MediaPipe Selfie Multiclass y MediaPipe Face Mesh V2) convertidos desde TFLite para refinar la mascara de pelo, piel, ropa y puntos faciales. El tamano total del repo es de 0,4 GB, la libreria declarada es `onnx` y la licencia combinada es MIT y Apache-2.0.

Su relevancia es limitada fuera del contexto de la aplicacion: cuenta con 0 descargas y 0 likes en el momento de la consulta, y no publica idiomas soportados ni resultados de benchmarks propios. Resulta util como referencia de un pipeline de segmentacion de personas en ONNX con modelo base ViT, pero no como un modelo generalista evaluado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con consultas aprendidas estilo Mask2Former (EoMT) para el modelo principal; redes ligeras de segmentacion y deteccion de landmarks en los modelos auxiliares |
| Parametros totales | No disponible (el repo ocupa 0,4 GB, incluyendo tres archivos ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen 640x640 en el modelo principal, 256x256 en los auxiliares |
| Tipos de cuantizacion | No disponible (el base model aparece como `base_model:quantized:tue-mps/coco_panoptic_eomt_base_640_2x`, sin detalle del esquema) |
| Idiomas soportados | No disponible (modelo de vision, sin interfaz de texto) |
| Licencia | MIT y Apache-2.0 (`mit-and-apache-2.0`) |
| Formato de pesos | ONNX (opset 17 para el modelo principal) |

Detalle de entradas y salidas por archivo:

| Archivo | Entrada | Salida |
|---|---|---|
| `eomt_base_person.onnx` | `pixel_values` [1,3,640,640] float32, normalizado ImageNet, lado largo escalado a 640 y relleno con ceros | `class_logits` [1,200,134] (133 clases panopticas COCO mas "no object") y `mask_logits` [1,200,160,160] |
| `selfie_multiclass_256x256.onnx` | `input_29` [1,256,256,3] float32, RGB 0..1, NHWC | `Identity` [1,256,256,6] con probabilidades por pixel: 0 fondo, 1 pelo, 2 piel de cuerpo, 3 piel de cara, 4 ropa, 5 otros |
| `face_landmarks_detector.onnx` | `input_12` [N,256,256,3] float32, RGB 0..1, NHWC, recorte vertical de una cara | `Identity` [N,1,1,1434] (478 landmarks x, y, z en pixeles de entrada), `Identity_1` [N,1,1,1] (presencia de cara, logit), `Identity_2` [N,1] |

## Arquitectura y entrenamiento

El modelo principal es una exportacion de EoMT (`tue-mps/coco_panoptic_eomt_base_640_2x`, revision `1ac497947a2410fdb05279c5907c5209af37b9f1`), un segmentador panoptico que reutiliza un ViT con consultas aprendidas y predice `class_logits` y `mask_logits` por consulta (200 consultas, 134 clases incluyendo "no object", mascaras de 160x160). La exportacion mantiene el mismo forward que la variante Sky, pero elimina la cabeza de cielo, de modo que el repositorio devuelve las salidas crudas y delega en el llamador la seleccion y fusion de las instancias de la clase `person`. La exportacion se realizo con el exportador TorchScript en opset 17. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens o imagenes, ni si hubo etapas de ajuste fino adicionales por parte de `larsrefs`.

Los otros dos archivos son conversiones desde TFLite de modelos de Google: MediaPipe Selfie Multiclass para segmentacion semantica de seis clases a 256x256 y MediaPipe Face Mesh V2 para 478 landmarks faciales mas una cabecera de presencia de cara. No se especifica el proceso de conversion ni si se aplico cuantizacion durante la exportacion. No hay informacion sobre tecnicas como decodificacion especulativa, atencion lineal o RLHF, que no aplican a este tipo de modelo.

## Capacidades

- Segmentacion panoptica de imagenes a 640x640 con 133 clases COCO mas la clase "no object", con extraccion posterior de las instancias de persona (id 0).
- Segmentacion semantica por pixel en seis categorias (fondo, pelo, piel de cuerpo, piel de cara, ropa, otros).
- Deteccion de 478 landmarks faciales en 3D mas una puntuacion de presencia de cara.
- Ejecucion en runtime ONNX sin dependencias de PyTorch en produccion.
- Integracion de las tres salidas para construir una mascara de personas refinada (silueta, pelo, piel y ropa).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni uso como agente.
- No dispone de capacidades multilingues; es un modelo puramente visual.

## Casos de uso

- Mascara de personas con un clic en una aplicacion de edicion fotografica: se ejecuta `eomt_base_person.onnx`, se filtran las consultas con clase `person` y se fusionan sus mascaras; la salida cruda de consultas permite al llamador aplicar sus propios umbrales.
- Recorte y sustitucion de fondo en fotos de retrato: combinando la mascara panoptica de persona con `selfie_multiclass_256x256.onnx` se separan pelo, piel y ropa para mejores bordes y descontaminacion de color.
- Retoque facial y filtros de belleza: `face_landmarks_detector.onnx` aporta 478 puntos para alinear ojos, boca y contorno, y la cabecera de presencia de cara permite descartar recortes sin rostro.
- Procesado por lotes de galerias fotograficas: los tres grafos son ONNX con entradas de tamano fijo o variable en el eje de lote (en el detector de landmarks), por lo que se pueden encadenar en un pipeline de CPU o GPU sin cargar PyTorch.
- Aplicaciones moviles o de escritorio con inferencia local: el peso total del repo (0,4 GB) y las resoluciones de 640 y 256 permiten despliegues en dispositivos con recursos moderados.
- Anonimizacion o difuminado selectivo de personas en conjuntos de imagenes: la mascara de instancias de persona permite aplicar desenfoque solo a figuras humanas antes de publicar material.
- Etiquetado asistido para datasets de segmentacion: las salidas `class_logits` y `mask_logits` de las 200 consultas sirven como preanotaciones para revisar manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de IoU, mAP ni latencias para ninguno de los tres grafos, salvo la advertencia del modelo auxiliar de segmentacion sobre un IoU de 68,3 para los tonos de piel mas oscuros frente a 77,2 global reportado por Google para MediaPipe Selfie Multiclass.

## Requisitos de hardware

- VRAM estimada para el modelo principal: no disponible en la model card; con un ViT base a 640x640 y 200 consultas, el pico de activaciones es el factor dominante frente a los pesos.
- VRAM estimada para los auxiliares: reducida, al operar a 256x256; no se publican cifras.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT) deberia ejecutar los tres grafos. En CPU, las resoluciones bajas de los auxiliares los hacen viables.
- Encaje en GPU de consumo: no hay datos publicados; el tamano del repo (0,4 GB) sugiere que cabe en GPU de gama media y de consumo, pero no se confirma.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT), OpenVINO, directml o cualquier runtime compatible con ONNX opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `larsrefs/prism-people-mask` (este repo) | ViT panoptico EoMT + dos auxiliares MediaPipe, ONNX | 640x640 y 256x256 | 133 clases COCO + 6 clases semanticas + 478 landmarks | MIT y Apache-2.0 | Hugging Face, 0 descargas |
| `tue-mps/coco_panoptic_eomt_base_640_2x` | Modelo base EoMT original | 640x640 | Segmentacion panoptica COCO | MIT | Hugging Face |
| MediaPipe Selfie Multiclass | Segmentacion semantica ligera (TFLite original) | 256x256 | 6 clases por pixel | Apache-2.0 | Google / MediaPipe |
| MediaPipe Face Mesh V2 | Deteccion de landmarks (TFLite original) | 256x256 | 478 landmarks + presencia | Apache-2.0 | Google / MediaPipe |

Frente a los modelos originales, este repositorio no aporta mejoras de calidad medibles: su diferencia es el empaquetado en ONNX y la eliminacion de la cabeza de cielo en la exportacion de EoMT. Cualquier alternativa centrada unicamente en segmentacion de personas (por ejemplo, variantes especializadas de segmentacion humana) no esta documentada en la informacion disponible para comparar con cifras.

## Limitaciones y advertencias

- Sin metricas publicadas: no hay evaluacion propia de calidad de la mascara de personas ni de la fusion de las tres salidas.
- Sesgo documentado en el modelo auxiliar: MediaPipe Selfie Multiclass reporta un IoU de 68,3 en tonos de piel mas oscuros frente a 77,2 global, lo que afecta a la precision de la segmentacion de piel y pelo en esos casos.
- Riesgo de alucinacion de mascaras: como cualquier segmentador panoptico, puede predecir instancias de persona en fondos complejos o con reflejos; el llamador debe aplicar umbrales sobre `class_logits` y descartar consultas con baja confianza.
- Resolucion fija: la exportacion principal asume 640x640 con relleno a ceros y normalizacion ImageNet; no admite resolucion nativa distinta sin reexportar.
- Eliminacion de la cabeza de cielo: la exportacion de EoMT no devuelve la clase cielo, por lo que no sirve para segmentacion de paisajes completa.
- Instancias sin etiquetar: la salida son logits crudos, no un mapa etiquetado; el uso directo requiere postprocesado (seleccion de consultas de clase 0 y fusion de mascaras).
- Licencia: el paquete combina MIT (EoMT, TU/e) y Apache-2.0 (componentes de Google), con archivos `LICENSE` y `NOTICE` separados; cualquier redistribucion debe conservar ambos y sus avisos. El campo `license: other` en Hugging Face puede complicar la deteccion automatica de cumplimiento.
- Sin garantias de mantenimiento: el repositorio se creo el 15 de diciembre de 2026, no tiene descargas ni likes, y no consta soporte del autor.
- No hay informacion sobre cuantizacion aplicada, por lo que no se puede garantizar la latencia ni el uso de memoria en produccion sin medirlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsrefs/prism-people-mask
- Modelo base EoMT: https://huggingface.co/tue-mps/coco_panoptic_eomt_base_640_2x
- Paper de EoMT, "Your ViT is Secretly an Image Segmentation Model" (CVPR 2025), citado en la model card; no se proporciona URL en la informacion disponible.
- MediaPipe Selfie Multiclass y MediaPipe Face Mesh V2 (Google, Apache-2.0), citados en la model card; no se proporcionan URL en la informacion disponible.
