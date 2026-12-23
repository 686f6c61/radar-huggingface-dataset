# Focalcrest/RK3568-Models

## Resumen

Focalcrest/RK3568-Models no es un unico modelo de lenguaje, sino un repositorio que agrupa 28 paquetes de modelos precompilados en formato RKNN para el SoC Rockchip RK3568. El repositorio lo mantiene la organizacion Focalcrest e incluye redes de vision por computador (deteccion, clasificacion, segmentacion y OCR) y un modelo de reconocimiento automatico del habla (Zipformer English). El objetivo es ofrecer artefactos listos para ejecutar en la NPU del RK3568 mediante el runtime RKNN especifico de la placa, sin necesidad de convertir los modelos desde sus formatos originales.

El repositorio ocupa aproximadamente 0,9 GB y se distribuye por carpetas independientes por tarea; el archivo `catalog.json` lista los ficheros necesarios, sus tamanos en bytes y sus hashes SHA-256. La descarga se hace por subconjuntos mediante `hf download` con patrones `--include`, de modo que el desarrollador solo baja el paquete que necesita. No hay informacion sobre parametros, contexto, licencia unificada ni idiomas, porque cada paquete hereda las condiciones de su modelo de origen.

Es relevante ahora para desarrolladores de sistemas embebidos que quieren desplegar inferencia local en placas RK3568 (edge computing, vision industrial, camaras inteligentes) sin asumir el coste de portar y cuantizar cada red manualmente. La contrapartida es que no se trata de un modelo generativo ni conversacional: es un catalogo de modelos discriminativos y de ASR para hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica de forma unica: coleccion de redes convolucionales (YOLO, ResNet, MobileNet, PP-OCR) y un modelo ASR Zipformer; todas compiladas en formato RKNN |
| Parametros totales | No disponible (varia por paquete; el repo pesa 0,9 GB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el ASR opera sobre audio) |
| Tipos de cuantizacion | No disponible de forma explicita; los artefactos son grafos RKNN precompilados, tipicamente cuantizados para la NPU del RK3568 |
| Idiomas soportados | Ingles para el paquete ASR Zipformer English; el resto son modelos de vision independientes del idioma |
| Licencia | No disponible de forma unificada; cada paquete hereda la licencia de su modelo upstream |
| Formato de pesos | RKNN (runtime Rockchip), con `catalog.json` de hashes SHA-256 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta pesos ya entrenados por terceros y los convierte al formato RKNN para ejecutarse en la NPU del RK3568. Las arquitecturas incluidas son:

- Deteccion de objetos: familias YOLOv5 (n, s, m, s_relu), YOLOv6 (n, s, m), YOLOv7 (tiny y completo), YOLOv8 (n, s, m, n-obb), YOLOv10n y YOLOX-s.
- Clasificacion de imagen: MobileNetV2-12 y ResNet50-v2-7.
- Segmentacion: YOLOv5 (n, s, m)-seg y YOLOv8 (n, s, m)-seg.
- OCR: PP-OCRv4.
- Reconocimiento de voz: Zipformer English (164,0 MB).

No hay informacion sobre datos de entrenamiento, numero de tokens, tecnicas de RLHF/DPO ni innovaciones de decodificacion, ya que son modelos de terceros y la model card no documenta esos detalles. La unica indicacion tecnica es que deben usarse con el runtime RKNN especifico de la placa para los grafos de vision y voz.

## Capacidades

- Deteccion de objetos en imagen, incluyendo variantes ligeras (YOLOv5n, 5,0 MB) y variantes de mayor capacidad (YOLOv7, 84,2 MB).
- Deteccion orientada a cajas rotadas con YOLOv8n-obb.
- Clasificacion de imagenes con MobileNetV2 y ResNet50.
- Segmentacion de instancias con YOLOv5-seg y YOLOv8-seg.
- Reconocimiento optico de caracteres con PP-OCRv4 (9,9 MB).
- Reconocimiento automatico del habla en ingles con Zipformer English.
- Ejecucion en NPU del RK3568 mediante runtime RKNN especifico de placa.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades conversacionales.

## Casos de uso

- Vision industrial en placa RK3568: usar YOLOv8n o YOLOv5s para detectar defectos en cinta de produccion a baja latencia, aprovechando que los grafos RKNN ya estan optimizados para la NPU del SoC.
- Camaras inteligentes de bajo consumo: desplegar YOLOv5n (5,0 MB) o YOLOv10n (6,5 MB) para deteccion de personas y vehiculos en dispositivos con presupuesto de memoria muy ajustado.
- Digitalizacion de documentos en edge: integrar PP-OCRv4 para extraer texto de facturas o etiquetas directamente en la placa, sin enviar imagenes a la nube.
- Segmentacion de imagenes medicas o agricolas: emplear YOLOv8s-seg o YOLOv5m-seg para separar regiones de interes en equipos de campo con conectividad limitada.
- Deteccion orientada en imagenes aereas: usar YOLOv8n-obb para localizar objetos rotados (barcos, aviones, cultivos) en drones con RK3568.
- Clasificacion rapida de imagenes en kioscos o terminales: emplear MobileNetV2-12 (7,3 MB) para clasificacion en tiempo real con consumo minimo.
- Transcripcion de voz en ingles en dispositivos empotrados: usar Zipformer English para dictado o comandos de voz locales sin depender de servicios en la nube.
- Prototipado de pipelines de vision: combinar clasificacion, deteccion y OCR en una misma placa para validar flujos completos antes de pasar a hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, WER, accuracy) ni medidas de latencia o throughput para ningun paquete.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3568 con NPU integrada; los grafos RKNN estan compilados especificamente para esta plataforma.
- VRAM/RAM estimada: no disponible de forma explicita; los paquetes van de 5,0 MB (YOLOv5n) a 84,2 MB (YOLOv7), y el repo completo ocupa 0,9 GB, por lo que la memoria en ejecucion depende del paquete seleccionado.
- GPU recomendadas: no aplica; el despliegue es sobre la NPU del RK3568, no sobre GPU de escritorio.
- Cabe en consumer GPU: no aplica, el destino es hardware embebido.
- Opciones de despliegue: runtime RKNN especifico de la placa (indicado en la model card); descarga via `hf download` con `--include` por carpeta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Focalcrest/RK3568-Models | Coleccion de modelos de vision y ASR para RK3568 | RKNN | Variable por paquete | Hugging Face (repo publico) |
| Modelos YOLO upstream (Ultralytics, etc.) | Deteccion/segmentacion | PyTorch, ONNX | AGPL-3.0 o comercial segun version | Repos oficiales de Ultralytics |
| Modelos PP-OCRv4 upstream (PaddleOCR) | OCR | Paddle, ONNX | Apache 2.0 (segun proyecto) | Repos de PaddleOCR |
| Zipformer upstream (k2-fsa / icefall) | ASR | PyTorch | No especificada en el archivo de origen | Repos de icefall |

La ventaja de este repositorio frente a los modelos upstream es que los grafos ya estan compilados para la NPU del RK3568; la desventaja es que no se documentan metricas ni licencias unificadas, y las condiciones deben revisarse paquete a paquete.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Las licencias varian por paquete y no estan unificadas; la model card advierte explicitamente de revisar licencia, origen y avisos de cada paquete antes de usarlo.
- Para Zipformer, el archivo upstream no especifica terminos independientes para los pesos, lo que introduce incertidumbre legal en uso comercial.
- El paquete ASR solo cubre ingles; no hay soporte multilingue documentado.
- No se publican benchmarks, por lo que no es posible comparar precision ni latencia con alternativas sin medir en la propia placa.
- Los artefactos estan acoplados al RK3568 y su runtime RKNN; no son portables a otras plataformas sin reconversion.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si hay riesgo de falsos positivos/negativos en deteccion y errores de transcripcion en ASR, no cuantificados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Focalcrest/RK3568-Models
- Paquete ASR Zipformer English: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/audio/asr/Zipformer-English
- Paquete OCR PP-OCRv4: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/ocr/PP-OCRv4
- Paquete deteccion YOLO11m: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLO11m
- Paquete deteccion YOLO11n: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLO11n
- Paquete deteccion YOLO11s: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLO11s
- Paquete deteccion YOLOv10n: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv10n
- Paquete deteccion YOLOv5m: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv5m
- Paquete deteccion YOLOv5n: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv5n
- Paquete deteccion YOLOv5s: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv5s
- Paquete deteccion YOLOv5s_relu: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv5s_relu
- Paquete deteccion YOLOv6m: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv6m
- Paquete deteccion YOLOv6n: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv6n
- Paquete deteccion YOLOv6s: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv6s
- Paquete deteccion YOLOv7: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv7
- Paquete deteccion YOLOv7-tiny: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv7-tiny
- Paquete deteccion YOLOv8m: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv8m
- Paquete deteccion YOLOv8n: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv8n
- Paquete deteccion YOLOv8n-obb: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv8n-obb
- Paquete deteccion YOLOv8s: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOv8s
- Paquete deteccion YOLOx_s: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/detection/YOLOx_s
- Paquete segmentacion YOLOv5m-seg: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/segmentation/YOLOv5m-seg
- Paquete segmentacion YOLOv5n-seg: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/segmentation/YOLOv5n-seg
- Paquete segmentacion YOLOv5s-seg: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/segmentation/YOLOv5s-seg
- Paquete segmentacion YOLOv8m-seg: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/segmentation/YOLOv8m-seg
- Paquete segmentacion YOLOv8n-seg: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/segmentation/YOLOv8n-seg
- Paquete segmentacion YOLOv8s-seg: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/segmentation/YOLOv8s-seg
- Paquete clasificacion mobilenetv2-12: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/classification/mobilenetv2-12
- Paquete clasificacion resnet50-v2-7: https://huggingface.co/Focalcrest/RK3568-Models/tree/main/vision/classification/resnet50-v2-7
- Catalogo de ficheros y hashes: https://huggingface.co/Focalcrest/RK3568-Models/blob/main/catalog.json
