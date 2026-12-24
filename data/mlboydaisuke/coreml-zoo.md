# mlboydaisuke/coreml-zoo

## Resumen

Core ML Models Zoo es una coleccion de 30 modelos de vision por computador, generacion de imagen, texto a voz y separacion de fuentes convertidos de PyTorch a Core ML en formato `.mlpackage`, publicada por el usuario mlboydaisuke. El repositorio actua como almacen de pesos y manifiesto (`models.json`) para la aplicacion Models Zoo de la App Store y para el repositorio de ejemplos en SwiftUI CoreML-Models. No es un modelo unico, sino un catalogo de modelos pequenos (de 4 MB a casi 1 GB por paquete) pensados para inferencia en dispositivo en iPhone, iPad y Mac.

Los modelos cubren tareas muy diversas: deteccion de objetos (YOLO11s, YOLO26s, YOLOv10n, RF-DETR Nano, YOLO-World), segmentacion (MobileSAM, RMBG-1.4, Face Parsing, MatAnyone), estimacion de profundidad (Depth Anything 3 Base y Small), superresolucion e image-to-image (Real-ESRGAN 4x, SinSR, DDColor Tiny, Pixelization), generacion texto-a-imagen (Hyper-SD 1-Step, Nitro-E 4-Step), clasificacion cero disparo (SigLIP), vision-lenguaje (Florence-2) y deteccion de puntos clave faciales (3DDFA V2). Cada modelo enlaza a su propio repositorio con model card y demo.

Su relevancia actual radica en que facilita el despliegue de modelos de vision y generativas en el ecosistema Apple sin necesidad de servidores, usando la Neural Engine y la GPU integrada de los dispositivos. El repositorio ocupa 9,0 GB (6,78 GB de paquetes comprimidos), tiene licencia mixta por modelo y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: CNN, ViT, DETR-like, difusion (UNet/DiT), SAM-like, VLM (Florence-2); cada modelo tiene la suya |
| Parametros totales | No disponible de forma agregada; 30 modelos independientes |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelos mayoritariamente de vision; Florence-2 tiene contexto de texto limitado, no especificado) |
| Tipos de cuantizacion | No disponible (los `.mlpackage` suelen usar FP16/INT8 segun coremltools, pero no se detalla por modelo) |
| Idiomas soportados | No disponibles (mayoritariamente modelos de vision, sin idioma; Florence-2 soporta texto en ingles principalmente, no confirmado) |
| Licencia | Mixta por modelo (`mixed-per-model`, `other`); incluye MIT, Apache-2.0, BSD-3-Clause, AGPL-3.0, GPL-3.0, CC BY-NC-SA 4.0, OpenRAIL-M, Bria RMBG-1.4 License, S-Lab License 1.0 y "Research use only" |
| Formato de pesos | `.mlpackage` (Core ML), empaquetados en `.zip` dentro del repo |
| Libreria | coreml (coremltools) |
| Tamano del repositorio | 9,0 GB (6,78 GB de paquetes segun la model card) |
| Plataformas objetivo | iOS, iPadOS, macOS (Apple Silicon) |
| Numero de modelos | 30 |

## Arquitectura y entrenamiento

Los modelos incluidos no comparten una arquitectura comun; son conversiones independientes de proyectos upstream de PyTorch a Core ML mediante `coremltools`. Entre las familias representadas figuran detectores tipo YOLO (YOLO11s, YOLO26s, YOLOv10n), detectores tipo DETR (RF-DETR Nano), segmentadores tipo SAM (MobileSAM), modelos de segmentacion de primer plano (RMBG-1.4), estimadores de profundidad monocular (Depth Anything 3), modelos de superresolucion (Real-ESRGAN 4x, SinSR), modelos de difusion para generacion de imagen (Hyper-SD 1-Step, Nitro-E 4-Step), codificadores de imagen-lenguaje (SigLIP), un modelo vision-lenguaje (Florence-2) y un modelo de puntos clave faciales (3DDFA V2).

No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones de entrenamiento, ya que se trata de conversiones de modelos upstream y no de modelos entrenados por el autor. El valor tecnico anadido es la conversion a Core ML con scripts reproducibles y, para la mayoria, aplicaciones SwiftUI de ejemplo. La model card cita 26 referencias arXiv en los tags, correspondientes a los papers de los modelos upstream incluidos.

## Capacidades

- Deteccion de objetos: YOLO11s, YOLO26s y YOLOv10n para deteccion generica; RF-DETR Nano como alternativa tipo DETR; YOLO-World para deteccion cero disparo con vocabulario abierto.
- Segmentacion: MobileSAM para generacion de mascaras, RMBG-1.4 y Face Parsing para segmentacion de primer plano y cara, MatAnyone para segmentacion de video con propagacion.
- Estimacion de profundidad monocular: Depth Anything 3 Base (173 MB) y Small (44 MB) a resolucion 504×504.
- Superresolucion e image-to-image: Real-ESRGAN 4x, SinSR (3 paquetes), DDColor Tiny para coloreado y Pixelization.
- Generacion texto-a-imagen: Hyper-SD (1 paso, 4 paquetes, 905 MB) y Nitro-E (4 pasos, 3 paquetes, 987 MB).
- Vision-lenguaje: Florence-2 base (image-to-text-to-text, 3 paquetes, 229 MB).
- Clasificacion cero disparo de imagen: SigLIP base patch16-224 (2 paquetes, 358 MB).
- Puntos clave faciales 3D: 3DDFA V2 (6 MB).
- Inferencia en dispositivo en Apple Neural Engine y GPU integrada.
- Integracion con SwiftUI mediante apps de ejemplo y con la app Models Zoo para ejecucion sin codigo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Edicion de fotos en apps iOS: usar RMBG-1.4 (37 MB) para recortar sujetos con mascara de primer plano y Real-ESRGAN 4x (59 MB) para reescalar imagenes antes de guardarlas, todo en el dispositivo y sin subir datos a un servidor.
- Retoque y analisis facial en apps de belleza: Face Parsing (47 MB) segmenta regiones faciales y 3DDFA V2 (6 MB) estima puntos clave 3D para filtros y efectos de realidad aumentada con baja latencia.
- Deteccion de objetos en tiempo real en camara del iPhone: YOLOv10n (4 MB) o YOLO11s (17 MB) ejecutados en la Neural Engine permiten deteccion por fotograma en flujos de camara sin conexion.
- Busqueda visual con vocabulario abierto: YOLO-World (134 MB, 2 paquetes) permite deteccion cero disparo de categorias definidas por texto, util en apps de inventario o accesibilidad.
- Generacion de imagenes bajo demanda en macOS: Hyper-SD 1-Step (905 MB) genera imagenes en un solo paso, adecuado para prototipado rapido o apps creativas donde el coste de servidor no es viable.
- Asistentes de descripcion de imagen sin conexion: Florence-2 base (229 MB) puede generar descripciones o responder preguntas sobre imagenes locales en apps de accesibilidad.
- Segmentacion de video para postproduccion: MatAnyone (83 MB, 5 paquetes) propaga mascaras a lo largo de fotogramas, util para sustituir fondos en apps de edicion en iPad.
- Estimacion de profundidad para efectos de retrato: Depth Anything 3 Small (44 MB) produce mapas de profundidad que alimentan desenfoque de fondo o reconstruccion 3D ligera.
- Clasificacion de imagenes con etiquetas arbitrarias: SigLIP (358 MB) permite clasificacion cero disparo definiendo textos candidatos, util en apps de organizacion de fotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (mAP, PSNR, latencia) para ninguno de los modelos del zoo.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: cada `.mlpackage` ocupa entre 4 MB (YOLOv10n) y 987 MB (Nitro-E); el pico de memoria en dispositivo depende del paquete, por lo que modelos como Florence-2, SigLIP, Hyper-SD y Nitro-E requieren del orden de 1 a 2 GB.
- GPU/SoC recomendados: Apple A14 o superior para los modelos pequenos; modelos de difusion (Hyper-SD, Nitro-E) y Florence-2 precisan Apple Silicon (M1 en adelante) o chips A16/A17 con Neural Engine.
- Encaje en consumer GPU: en el ecosistema Apple se ejecutan en iPhone, iPad y Mac; no son paquetes para GPU NVIDIA/AMD directamente (habria que reconvertir desde PyTorch).
- Opciones de despliegue: Core ML en aplicaciones nativas (Swift/Objective-C/SwiftUI), `coremltools` para carga programatica, app Models Zoo de la App Store, y repositorio CoreML-Models con ejemplos.
- Latencia y throughput: no disponibles; no se publican cifras.

## Comparativa con modelos similares

No disponible: no existen catalogos comparables de un mismo autor con esta mezcla de tareas y licencias. Se ofrecen referencias upstream de los modelos equivalentes en PyTorch, que son las alternativas naturales cuando se quiere ejecutar fuera de Apple.

| Aspecto | Core ML Models Zoo | Modelos PyTorch upstream | ONNX Runtime |
|---|---|---|---|
| Formato | `.mlpackage` | `.pt`/`.pth` | `.onnx` |
| Plataformas | iOS, iPadOS, macOS | Multiplataforma | Multiplataforma |
| Aceleracion Apple | Neural Engine + GPU via Core ML | Requiere conversion | Requiere Core ML EP |
| Licencias | Mixta por modelo | Segun upstream | Segun upstream |
| Empaquetado | 30 modelos, 9 GB | Separados | Separados |

## Limitaciones y advertencias

- Licencia mixta por modelo: incluye modelos AGPL-3.0 (YOLO11s, YOLO26s, YOLOv10n), GPL-3.0 (YOLO-World), CC BY-NC-SA 4.0 (SinSR), OpenRAIL-M (Hyper-SD), S-Lab License 1.0 (MatAnyone) y "Research use only" (Pixelization). Es imprescindible revisar la licencia de cada paquete antes de uso comercial.
- Nitro-E combina licencia MIT del modelo con la Llama 3.2 Community License del codificador de texto, lo que anade restricciones.
- El repositorio depende directamente de la app Models Zoo y del archivo `models.json`, que el autor describe como "machine-owned": cambios en el manifiesto pueden afectar consumidores automaticos.
- No hay informacion sobre cuantizacion, precision numerica ni degradacion respecto a los modelos upstream en dispositivos concretos.
- Riesgo de alucinacion relevante solo para Florence-2 y SigLIP (componente de texto); los modelos de vision pura no generan texto libre.
- No se especifican idiomas soportados ni evaluacion multilingue; Florence-2 se entrena principalmente en ingles segun el upstream, no confirmado en esta ficha.
- No se publican benchmarks ni latencias; la idoneidad debe validarse en el dispositivo objetivo.
- Tamanos de paquete pueden ser mayores al descomprimir (el repositorio ocupa 9 GB con paquetes comprimidos de 6,78 GB).
- El repositorio registra 0 descargas y una licencia "other", lo que sugiere un proyecto joven sin adopcion verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/coreml-zoo
- Repositorio de ejemplos SwiftUI: https://github.com/john-rocky/CoreML-Models
- App Models Zoo en la App Store: https://apps.apple.com/app/id6762083207
- Repositorios individuales por modelo (enlazados desde la model card): p. ej. https://huggingface.co/mlboydaisuke/Face-Parsing-CoreML, https://huggingface.co/mlboydaisuke/MobileSAM-CoreML, https://huggingface.co/mlboydaisuke/RMBG-1.4-CoreML, https://huggingface.co/mlboydaisuke/DDColor-Tiny-CoreML, https://huggingface.co/mlboydaisuke/Pixelization-CoreML, https://huggingface.co/mlboydaisuke/Real-ESRGAN-x4-CoreML, https://huggingface.co/mlboydaisuke/SinSR-CoreML, https://huggingface.co/mlboydaisuke/RF-DETR-Nano-CoreML, https://huggingface.co/mlboydaisuke/YOLO-World-V2-S-CoreML, https://huggingface.co/mlboydaisuke/YOLO11s-CoreML, https://huggingface.co/mlboydaisuke/YOLO26s-CoreML, https://huggingface.co/mlboydaisuke/YOLOv10n-CoreML, https://huggingface.co/mlboydaisuke/Depth-Anything-3-Base-CoreML, https://huggingface.co/mlboydaisuke/Depth-Anything-3-Small-CoreML, https://huggingface.co/mlboydaisuke/Florence-2-base-CoreML, https://huggingface.co/mlboydaisuke/SigLIP-base-patch16-224-CoreML, https://huggingface.co/mlboydaisuke/3DDFA-V2-CoreML, https://huggingface.co/mlboydaisuke/Hyper-SD-1step-CoreML, https://huggingface.co/mlboydaisuke/Nitro-E-CoreML, https://huggingface.co/mlboydaisuke/MatAnyone-CoreML
- Repositorios upstream destacados: https://github.com/zllrunning/face-parsing.PyTorch, https://github.com/ChaoningZhang/MobileSAM, https://huggingface.co/briaai/RMBG-1.4, https://github.com/piddnad/DDColor, https://github.com/WuZongWei6/Pixelization, https://github.com/xinntao/Real-ESRGAN, https://github.com/wyf0912/SinSR, https://github.com/roboflow/rf-detr, https://github.com/AILab-CVC/YOLO-World, https://github.com/ultralytics/ultralytics, https://github.com/THU-MIG/yolov10, https://github.com/ByteDance-Seed/Depth-Anything-3, https://huggingface.co/microsoft/Florence-2-base, https://github.com/google-research/big_vision, https://github.com/cleardusk/3DDFA_V2, https://huggingface.co/ByteDance/Hyper-SD, https://huggingface.co/amd/Nitro-E, https://github.com/pq-yang/MatAnyone
- Enlaces de licencia: https://huggingface.co/mlboydaisuke/coreml-zoo#licenses
