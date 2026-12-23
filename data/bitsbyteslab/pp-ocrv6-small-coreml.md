# bitsbyteslab/PP-OCRv6-Small-CoreML

## Resumen

PP-OCRv6-Small-CoreML es una conversión nativa a CoreML de la pareja detectora y reconocedora de texto PP-OCRv6 Small de PaddlePaddle, publicada por bitsbyteslab. El repositorio empaqueta dos modelos compilados (`det_inference.mlmodelc` y `rec_inference.mlmodelc`) diseñados para ejecutarse íntegramente en la Apple Neural Engine (ANE) de dispositivos iOS 18+ y Apple Silicon con macOS 15+, con un peso combinado de 14,52 MiB.

El detector es un DBNet de 2,48 M de parámetros y el reconocedor un SVTR de 5,29 M con cabeza CTC de 18.710 clases, lo que permite OCR multilingüe (50 idiomas según la model card) sobre documento escaneado en local, sin conexión y sin coste de servidor. La propuesta es relevante porque demuestra que un pipeline OCR completo, tradicionalmente dependiente de ONNX Runtime o de servicios en la nube, cabe en un móvil con ejecución 100 % ANE y latencia de milisegundos.

La conversión aplica optimizaciones específicas de ANE: plegado de BatchNorm en FP64, sustitución de activaciones no soportadas por formulaciones nativas, refactorización del FPN y del cabezal CTC partido en dos para respetar el límite de 16.384 canales lineales de la ANE, y cuantización LUT8 selectiva solo en las cabezas del reconocedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet (backbone convolucional + FPN) y reconocedor SVTR (LightSVTR con atención multi-cabeza) con cabeza CTC; exportados a CoreML MIL spec v9 |
| Parametros totales | 7,77 M (2,48 M detector + 5,29 M reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje); entrada detector 1280×960, 960×1280 o 1024×1024; reconocedor altura fija 48 px y ancho variable por bucket |
| Tipos de cuantizacion | Detector en FP16 puro; reconocedor FP16 en backbone/SVTR y LUT8 uniforme determinista (group_size=32) en las cabezas CTC |
| Idiomas soportados | 50 idiomas (según la model card); vocabulario CTC de 18.710 clases |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` compilado y `.mlpackage` sin compilar (CoreML); diccionario `ppocrv6_dict.txt` en UTF-8 |

## Arquitectura y entrenamiento

El pipeline sigue el esquema clásico de PP-OCR: primero un detector DBNet que genera un mapa de probabilidad de texto (`prob_map`) a partir de la imagen normalizada con ImageNet mean/std en orden de canales BGR, y después un reconocedor SVTR que procesa cada recorte de línea de texto de altura 48 px y produce logits CTC sin softmax. La conversión se realizó directamente desde los checkpoints oficiales en safetensors con `coremltools`, sin puente ONNX.

Las optimizaciones de conversión son el punto técnico más destacable. Se plegaron 36 capas BatchNorm2d en el detector y otras 36 en el reconocedor en FP64 antes de convertir a FP16, eliminando por completo operaciones `batch_norm` en MIL. Se sustituyeron GELU, SiLU, Hardsigmoid y el clamp del gate SE por formulaciones nativas de ANE (`relu`, `exp`, `div`), con cero operaciones `gelu`, `silu`, `sigmoid_hard`, `clip` o `softplus` y cero Inf/NaN en FP16. En el detector, el concat de 4 vías del FPN se dividió en cuatro ramas Conv2d(24→24, 3×3) sumadas, y los dos upsamplers ConvTranspose2d se reemplazaron por Conv2d 1×1 más PixelShuffle(2), con paridad FP32 de 119,7 dB. En el reconocedor, la cabeza CTC de 18.710 clases se partió en dos cabezales lineales (`head_0` de 9.344 y `head_1` de 9.376 con padding y recorte a 9.366) para no superar el límite de 16.384 canales de la ANE. La cuantización LUT8 se aplicó solo a esas dos cabezas porque cuantizar el backbone degradaba la SNR en 10 dB y provocaba pérdida de caracteres; con LUT8 en cabezas se reduce el tamaño del reconocedor un 36 % manteniendo 36-41 dB de SNR y 100 % de paridad Top-1. Ambos modelos usan MultiFunction con buckets estáticos alineados a 64 bytes y `outputBackings` sin copia.

No se dispone de información sobre el dataset de entrenamiento original de PP-OCRv6 Small, el número de tokens o imágenes, ni sobre si hubo etapas de ajuste fino o RLHF en el modelo base de PaddlePaddle.

## Capacidades

- Detección de regiones de texto en imágenes mediante mapa de probabilidad DBNet, con post-procesado recomendado thresh=0,2, box_thresh=0,45 y unclip_ratio=1,4.
- Reconocimiento de líneas de texto con CTC sobre un vocabulario de 18.710 clases y soporte declarado de 50 idiomas.
- Ejecución íntegra en Apple Neural Engine con `MLModelConfiguration.computeUnits = .cpuAndNeuralEngine`, sin caídas a CPU.
- MultiFunction con buckets estáticos: tres resoluciones para el detector (retrato 1280×960, apaisado 960×1280, cuadrado 1024×1024) y cinco anchos para el reconocedor, con despacho sin recompilación.
- Entradas y salidas en Float16, con `outputBackings` de copia cero.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá de imagen a texto OCR.

## Casos de uso

- Digitalización de documentos en apps iOS: el detector en bucket retrato 1280×960 cubre escaneos A4 de móvil y el reconocedor procesa cada línea a 48 px de altura, todo en ANE, lo que permite extraer texto de contratos o facturas sin enviar imágenes a la nube.
- Escaneo de recibos y tickets en comercio: el bucket apaisado 960×1280 está pensado para recibos anchos y diapositivas; el pipeline completo ocupa 14,52 MiB, por lo que puede incluirse en el binario de la app sin descarga adicional.
- Accesibilidad en tiempo real: lectura de carteles, menús o etiquetas con la cámara del iPhone, usando el bucket cuadrado 1024×1024 para recortes y escenas generales y el reconocedor con despacho MultiFunction para evitar recompilaciones durante el uso.
- Extracción de texto en macOS para herramientas de productividad: integración en apps de Apple Silicon (macOS 15+) que indexan PDF escaneados o capturas de pantalla y necesitan OCR local con baja latencia y sin dependencias de red.
- Procesamiento por lotes en servidor Apple Silicon: en Mac con chip M-series se puede ejecutar el pipeline sobre carpetas de imágenes para clasificación documental o archivado, aprovechando la ANE y el formato compilado `.mlmodelc`.
- Verificación y auditoría de documentos con requisitos de privacidad: al no salir la imagen del dispositivo, encaja en flujos de sanidad, banca o legal donde el envío a servicios externos de OCR no es aceptable.
- Preprocesado para pipelines RAG locales: extraer el texto de PDF e imágenes escaneadas en el propio Mac antes de indexarlo en un sistema de búsqueda o en un modelo de lenguaje local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de la conversión: paridad FP32 de 119,7 dB en los upsamplers del detector, SNR de 36-41 dB en el reconocedor con LUT8 en cabezas, 100 % de paridad Top-1, y la observación de que cuantizar el backbone con W8A16 o LUT8 degradaba la SNR entre 10 y 13 dB. No hay datos de precisión OCR (CER/WER) ni de latencia o throughput medidos.

## Requisitos de hardware

- Huella de almacenamiento: 14,52 MiB compilados (5,36 MiB detector + 9,16 MiB reconocedor) más 73 KiB de diccionario.
- VRAM/unified memory: no disponible de forma explícita; por tamaño de pesos (7,77 M de parámetros en FP16 y LUT8) el consumo es del orden de decenas de MiB, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: Apple Neural Engine de iPhone y iPad con iOS 18+, y chips Apple Silicon (M-series) con macOS 15+. No hay soporte para GPU NVIDIA, AMD ni CPU x86 en este repositorio.
- Cabe en hardware consumer: sí, en cualquier dispositivo Apple con ANE; no está pensado para GPUs de escritorio.
- Opciones de despliegue: CoreML nativo en iOS/macOS mediante `MLModelConfiguration` con `.cpuAndNeuralEngine`; los `.mlpackage` permiten recompilación o inspección con `coremltools`. No hay exportación GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| PP-OCRv6-Small-CoreML (este) | 7,77 M (det + rec) | Detector hasta 1280×960; rec 48×W | Apache 2.0 | CoreML, 100 % ANE, iOS 18+/macOS 15+ | 14,52 MiB compilados, 50 idiomas, LUT8 en cabezas CTC |
| BitesBytesLab/PP-OCRv6-CoreML | No disponible | No disponible | Apache 2.0 (según referencia) | CoreML `.cpuOnly` | Combina small_det + medium_rec, 30,3 MB, sin ejecución ANE |
| PP-OCRv6 Small original (PaddlePaddle) | 7,77 M (det + rec) | Igual que el original | Apache 2.0 | PaddlePaddle / PaddleOCR | Checkpoint de referencia en safetensors; requiere runtime Paddle |
| PP-OCRv6_small_det / _rec safetensors | 2,48 M / 5,29 M | Detector y reconocedor por separado | Apache 2.0 | PaddlePaddle | Modelos base de los que deriva esta conversión |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple (iOS 18+, macOS 15+, Apple Silicon); no es desplegable en Linux, Windows ni GPUs NVIDIA.
- El reconocedor tiene altura de entrada fija de 48 px y ancho limitado a los cinco buckets MultiFunction; textos con aspect ratios fuera de esos buckets requieren padding o recorte, lo que puede degradar la precisión.
- La cuantización LUT8 en las cabezas CTC introduce una pérdida de precisión controlada (SNR 36-41 dB) frente a FP16 puro; para aplicaciones con requisitos de exactitud muy altos conviene validar con el conjunto propio.
- La model card advierte de que cuantizar el backbone degrada la SNR 10 dB y provoca pérdida de caracteres, por lo que no se recomienda reducir más el modelo sin reevaluar.
- No hay información sobre sesgos, tasas de alucinación (en OCR, errores de reconocimiento) ni evaluación por idioma; los 50 idiomas declarados no vienen acompañados de métricas por lengua.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de PaddlePaddle y de los checkpoints originales.
- El post-procesado DBNet (umbrales thresh, box_thresh, unclip_ratio) es una recomendación de la model card y afecta directamente a la calidad de la detección; no está incluido en el modelo.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/PP-OCRv6-Small-CoreML
- Repositorio de referencia citado en la model card: https://huggingface.co/BitesBytesLab/PP-OCRv6-CoreML
- Modelo base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_safetensors
- Modelo base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_safetensors
