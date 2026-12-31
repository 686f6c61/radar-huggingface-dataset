# mlboydaisuke/coreml-zoo

## Resumen
CoreML Zoo es una coleccion de modelos convertidos a Core ML (`.mlpackage`) para inferencia en dispositivo en iPhone, iPad y Mac. La mantiene el autor de Hugging Face mlboydaisuke y agrupa conversiones de modelos PyTorch de terceros dedicadas a vision por computador, generacion de imagen, separacion de fuentes de audio y sintesis de voz.

El repositorio cubre 28 modelos empaquetados en 6,71 GB (9,0 GB de tamano total del repo), con scripts de conversion legibles y, en la mayoria de los casos, aplicaciones de ejemplo en SwiftUI en el repositorio CoreML-Models. Es relevante para desarrolladores de ecosistema Apple que necesitan ejecutar cargas de vision o audio sin conexion y sin depender de servidores, con un formato directamente consumible por Core ML.

No es un modelo unico sino un catalogo heterogeneo: cada entrada tiene su propio repositorio, su propia licencia (de MIT a AGPL-3.0 o CC BY-NC-SA 4.0) y su propio origen upstream. El manifiesto `models.json` alimenta la aplicacion Models Zoo de la App Store.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Heterogenea por modelo (CNN, ViT, DETR, difusion, U-Net, separadores de audio); no disponible de forma agregada |
| Parametros totales | No disponible (28 modelos independientes; el repo pesa 9,0 GB y los paquetes 6,71 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (catalogo de vision y audio, no de texto generativo) |
| Tipos de cuantizacion | No disponible de forma explicita; los pesos se distribuyen como `.mlpackage` ya convertidos, con precisiones variables por modelo |
| Idiomas soportados | No disponibles (el catalogo es multimodal no textual; las etiquetas de texto dependen de los codificadores de cada modelo) |
| Licencia | Mixta por modelo (`other` / `mixed-per-model`), con enlace a la seccion de licencias del repo |
| Formato de pesos | `.mlpackage` (Core ML), empaquetado en `.zip` dentro del repositorio |

## Arquitectura y entrenamiento
El repositorio no entrena modelos: convierte artefactos PyTorch de terceros a Core ML mediante `coremltools`. Cada entrada conserva la arquitectura de su proyecto upstream: segmentacion de caras (face-parsing.PyTorch), generacion de mascaras (MobileSAM), coloreado (DDColor), superresolucion (Real-ESRGAN, SinSR), deteccion de objetos (RF-DETR, YOLO-World, YOLO11s, YOLO26s, YOLOv10n), estimacion de profundidad (Depth Anything 3 Base y Small a 504x504), vision-lenguaje (Florence-2), clasificacion cero-shot (SigLIP), keypoints faciales 3D (3DDFA V2), generacion texto-a-imagen (Hyper-SD 1-step, Nitro-E 4-step), matting (MatAnyone), separacion de audio (HTDemucs) y conversion de voz (OpenVoice V2).

No se detallan en la informacion disponible los volumenes de datos de entrenamiento, la composicion de los datasets ni si hubo RLHF o DPO, porque cada modelo upstream tiene su propio proceso. La innovacion practica del catalogo es la estandarizacion del despliegue: paquetes listos para Core ML, scripts de conversion reproducibles y un manifiesto `models.json` consumido por la aplicacion, lo que reduce el trabajo de integracion en iOS y macOS.

## Capacidades
- Segmentacion de imagenes y parsing facial (Face Parsing, MatAnyone) con 1 a 5 paquetes por modelo.
- Generacion de mascaras de objetos (MobileSAM) y coloreado automatico de imagenes (DDColor Tiny).
- Superresolucion de imagen con Real-ESRGAN 4x (59 MB) y SinSR (517 MB en 3 paquetes).
- Deteccion de objetos y deteccion cero-shot (RF-DETR Nano, YOLO-World, YOLO11s, YOLO26s, YOLOv10n).
- Estimacion de profundidad monoculo con Depth Anything 3 en variantes Base (173 MB) y Small (44 MB).
- Vision-lenguaje con Florence-2-base (`image text to text`).
- Clasificacion de imagen cero-shot con SigLIP.
- Deteccion de keypoints faciales 3D con 3DDFA V2 (6 MB).
- Generacion texto-a-imagen con Hyper-SD en un paso y Nitro-E en cuatro pasos.
- Separacion de fuentes de audio con HTDemucs y conversion de voz con OpenVoice V2.
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento en la informacion disponible.

## Casos de uso
- Edicion fotografica sin conexion en iOS: usar DDColor y Real-ESRGAN 4x en una app de retoque para colorear fotos antiguas y reescalarlas a 4x directamente con Core ML, sin subir imagenes a un servidor.
- Eliminacion de fondo y matting en apps de video: MatAnyone (5 paquetes, 83 MB) permite procesar fotogramas en dispositivo, util para videollamadas o edicion en movil con privacidad total.
- Deteccion de objetos en camara en tiempo real: YOLOv10n (4 MB) y YOLO11s (17 MB) son lo bastante pequenos para ejecutarse en el Neural Engine de iPhone junto al flujo de captura.
- Escaneo de profundidad para RA: Depth Anything 3 Small (44 MB) proporciona mapas de profundidad para superposicion de elementos 3D en aplicaciones de realidad aumentada en dispositivos Apple.
- Descripcion y analisis de imagenes para accesibilidad: Florence-2-base procesa imagen y texto para generar leyendas o responder preguntas sobre una foto sin salida a red.
- Separacion de pistas en apps de audio: HTDemucs (75 MB) permite separar voz, bateria y acompanamiento en un Mac antes de exportar stems.
- Generacion de imagenes local: Hyper-SD en un paso (905 MB) y Nitro-E en cuatro pasos (987 MB) reducen el numero de evaluaciones del modelo de difusion, lo que hace viable la generacion en Mac con GPU Apple Silicon.
- Clasificacion y busqueda visual: SigLIP (358 MB) permite clasificacion cero-shot y comparacion imagen-texto en carpetas locales sin etiquetado previo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: no disponible de forma agregada; las cargas varian segun el modelo. Los paquetes van de 4 MB (YOLOv10n) a 987 MB (Nitro-E), lo que orienta el pico de memoria por encima del tamano en disco del paquete.
- GPU recomendadas: Apple Silicon (M1 o superior) para Mac; Neural Engine y GPU de iPhone o iPad para las variantes pequenas. No hay soporte documentado para CUDA ni para GPU de NVIDIA, AMD o Intel mediante Core ML.
- Encaje en GPU de consumo: si, en GPU integradas de Apple Silicon; los modelos de generacion de imagen (Hyper-SD, Nitro-E) y Florence-2 son los mas exigentes en memoria y latencia.
- Opciones de despliegue: Core ML, `coremltools` para conversion, Xcode con SwiftUI, y la aplicacion Models Zoo de la App Store que descarga los paquetes desde este repositorio. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Criterio | CoreML Zoo | ONNX Model Zoo | TensorFlow Hub / Lite | Repos upstream individuales |
|---|---|---|---|---|
| Formato | `.mlpackage` (Core ML) | `.onnx` | `.tflite` / SavedModel | PyTorch (`.pt`) |
| Plataforma objetivo | iOS, iPadOS, macOS | Multiplataforma (ONNX Runtime) | Android, web, movil | Servidor y GPU generica |
| Numero de modelos | 28 | No disponible en la informacion | No disponible en la informacion | Uno por repositorio |
| Licencia | Mixta por modelo | Mixta | Mixta | La de cada proyecto |
| Uso en dispositivo Apple | Directo con Core ML | Requiere conversion | Requiere conversion | Requiere conversion |
| Tareas cubiertas | Deteccion, segmentacion, profundidad, matting, difusion, TTS, separacion de audio | Catalogo general de vision | Catalogo general de vision y audio | Especifica de cada proyecto |

## Limitaciones y advertencias
- Licencias heterogeneas: YOLO11s, YOLO26s y YOLOv10n usan AGPL-3.0; YOLO-World combina GPL-3.0 (AILab-CVC) y AGPL-3.0 (Ultralytics); SinSR usa CC BY-NC-SA 4.0, que prohibe el uso comercial; Nitro-E incluye un codificador de texto bajo Llama 3.2 Community License; Hyper-SD usa OpenRAIL-M. Hay que revisar modelo a modelo antes de distribuirlo.
- No hay un modelo de texto generativo general ni ventana de contexto: el catalogo es de vision y audio, por lo que no sirve para tareas de razonamiento o chat.
- La calidad y los sesgos dependen del modelo upstream y de su dataset original; no hay evaluacion de sesgos en este repositorio.
- `models.json` esta identificado como manifiesto controlado por la aplicacion: no debe editarse manualmente sin coordinar con el flujo de la app.
- La informacion publicada no detalla cuantizaciones ni metricas de precision tras la conversion, por lo que las diferencias de rendimiento frente a los pesos PyTorch originales deben validarse en cada caso.
- Soporte limitado al ecosistema Apple: no es portable a servidores con CUDA sin reconvertir desde el origen.
- El repositorio tiene 0 descargas y 1 like en la informacion disponible, con lo que la comunidad de validacion es practicamente inexistente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/coreml-zoo
- Repositorio de aplicaciones de ejemplo: https://github.com/john-rocky/CoreML-Models
- Aplicacion Models Zoo en la App Store: https://apps.apple.com/app/id6762083207
- Seccion de licencias del repositorio: https://huggingface.co/mlboydaisuke/coreml-zoo#licenses
- Repositorios por modelo: https://huggingface.co/mlboydaisuke/Face-Parsing-CoreML, https://huggingface.co/mlboydaisuke/MobileSAM-CoreML, https://huggingface.co/mlboydaisuke/DDColor-Tiny-CoreML, https://huggingface.co/mlboydaisuke/Real-ESRGAN-x4-CoreML, https://huggingface.co/mlboydaisuke/SinSR-CoreML, https://huggingface.co/mlboydaisuke/RF-DETR-Nano-CoreML, https://huggingface.co/mlboydaisuke/YOLO-World-V2-S-CoreML, https://huggingface.co/mlboydaisuke/YOLO11s-CoreML, https://huggingface.co/mlboydaisuke/YOLO26s-CoreML, https://huggingface.co/mlboydaisuke/YOLOv10n-CoreML, https://huggingface.co/mlboydaisuke/Depth-Anything-3-Base-CoreML, https://huggingface.co/mlboydaisuke/Depth-Anything-3-Small-CoreML, https://huggingface.co/mlboydaisuke/Florence-2-base-CoreML, https://huggingface.co/mlboydaisuke/SigLIP-base-patch16-224-CoreML, https://huggingface.co/mlboydaisuke/3DDFA-V2-CoreML, https://huggingface.co/mlboydaisuke/Hyper-SD-1step-CoreML, https://huggingface.co/mlboydaisuke/Nitro-E-CoreML, https://huggingface.co/mlboydaisuke/MatAnyone-CoreML, https://huggingface.co/mlboydaisuke/HTDemucs-CoreML, https://huggingface.co/mlboydaisuke/OpenVoice-V2-CoreML
- Proyectos upstream: https://github.com/zllrunning/face-parsing.PyTorch, https://github.com/ChaoningZhang/MobileSAM, https://github.com/piddnad/DDColor, https://github.com/xinntao/Real-ESRGAN, https://github.com/wyf0912/SinSR, https://github.com/roboflow/rf-detr, https://github.com/AILab-CVC/YOLO-World, https://github.com/ultralytics/ultralytics, https://github.com/THU-MIG/yolov10, https://github.com/ByteDance-Seed/Depth-Anything-3, https://huggingface.co/microsoft/Florence-2-base, https://github.com/google-research/big_vision, https://github.com/cleardusk/3DDFA_V2, https://huggingface.co/ByteDance/Hyper-SD, https://huggingface.co/amd/Nitro-E, https://github.com/pq-yang/MatAnyone, https://github.com/adefossez/demucs, https://github.com/myshell-ai/OpenVoice
