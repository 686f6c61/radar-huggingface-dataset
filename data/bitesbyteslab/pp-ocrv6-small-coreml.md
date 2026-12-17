# BitesBytesLab/PP-OCRv6-Small-CoreML

## Resumen

PP-OCRv6 Small (CoreML · 100% ANE) es una conversión nativa a CoreML del par detector + reconocedor de PP-OCRv6 Small de PaddleOCR, publicada por BitesBytesLab. El paquete incluye `PP-OCRv6_small_det` (2,48 M de parámetros, detector DBNet) y `PP-OCRv6_small_rec` (5,29 M de parámetros, reconocedor con backbone SVTR y cabeza CTC de 18.710 clases), compilados para ejecutarse íntegramente en el Apple Neural Engine (ANE) en iOS 18+ y macOS 15+.

El objetivo es el OCR de documentos multilingüe completamente en dispositivo, sin dependencias de servidor ni puentes ONNX: ambos modelos se exportan directamente desde checkpoints `safetensors` oficiales mediante `coremltools` (especificación MIL v9), con E/S en FP16, MultiFunction con buckets estáticos alineados a 64 bytes y `outputBackings` de copia cero. La huella compilada combinada es de 14,52 MiB, lo que lo hace apto para apps móviles con presupuesto de tamaño estricto.

Su relevancia radica en la optimización agresiva para ANE: plegado de 36 capas BatchNorm2d en FP64, sustitución de activaciones no nativas (GELU, SiLU, Hardsigmoid) por formulaciones exactas basadas en `relu`/`exp`/`div`, y división de la cabeza CTC de 18.710 clases en dos cabezas lineales para respetar el límite de 16.384 canales del ANE. El vocabulario cubre 50 idiomas con 18.708 entradas de diccionario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet (CNN con FPN) + reconocedor con backbone LightSVTR y cabeza CTC dividida en dos lineales |
| Parametros totales | 2,48 M (detector) + 5,29 M (reconocedor) = 7,77 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada detector hasta 1280×960, reconocedor altura 48 px y ancho variable por bucket |
| Tipos de cuantizacion | Detector: FP16 puro. Reconocedor: backbone/SVTR en FP16 + cabezas CTC en LUT8 uniforme determinista (`group_size=32`) |
| Idiomas soportados | 50 idiomas (según model card); vocabulario CTC de 18.710 clases con 18.708 entradas de diccionario |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML compilado (`.mlmodelc`) y sin compilar (`.mlpackage`); checkpoints base en `safetensors` |
| Libreria | coreml |
| Pipeline | image-to-text |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Huella compilada | 14,52 MiB combinada (5,36 MiB detector + 9,16 MiB reconocedor) |

## Arquitectura y entrenamiento

El detector es un DBNet con cuello FPN de cuatro niveles. Para la conversión se refactorizó el `concat([p5, p4, p3, p2]) → Conv2d(96→24)` en cuatro ramas `Conv2d(24→24, 3×3)` paralelas sumadas, y se sustituyeron los dos upsamplers `ConvTranspose2d(k=2, s=2)` por `1×1 Conv2d + PixelShuffle(2)` con paridad FP32 de 119,7 dB. El reconocedor emplea un backbone LightSVTR con atención multi-cabeza de rango ≤4 y una cabeza CTC de 18.710 clases, dividida en `head_0` (9.344 = 146×64) y `head_1` (9.376 = 293×32, rellenada con sesgo -100 y recortada a 9.366) para no superar el límite de 16.384 canales del ANE.

En cuanto al entrenamiento, la model card no documenta datos de entrenamiento propios: se trata de una conversión de los checkpoints oficiales `PaddlePaddle/PP-OCRv6_small_det_safetensors` y `PaddlePaddle/PP-OCRv6_small_rec_safetensors`. Las innovaciones destacadas son de despliegue: plegado de 36 BatchNorm2d en FP64 antes de la conversión a FP16 (0 operaciones `batch_norm` en MIL), eliminación de GELU/SiLU/Hardsigmoid/clip/softplus (0 Inf/NaN en FP16), buckets MultiFunction estáticos con 509/509 y 485/485 operaciones en ANE, y cuantización LUT8 restringida a las cabezas CTC (reducción del ~36 % frente a FP16 con paridad Top-1 del 100,0 % y SNR de 36–41 dB). Se probó y descartó la cuantización W8A16 del detector porque degradaba la SNR en bajo contraste (`low5%`) en -13 dB sin ganancia de latencia.

## Capacidades

- Detección de regiones de texto en imágenes mediante mapa de probabilidad DBNet (`thresh=0.2`, `box_thresh=0.45`, `unclip_ratio=1.4`).
- Reconocimiento de líneas de texto con salida de logits CTC pre-softmax (`logits_0`, `logits_1`) para decodificación posterior.
- OCR multilingüe: 50 idiomas según la model card, con diccionario de 18.708 caracteres.
- Ejecución 100 % en Apple Neural Engine en iOS 18+ y macOS 15+, con configuración recomendada `.cpuAndNeuralEngine`.
- MultiFunction con buckets estáticos: detector en `portrait_960x1280` (por defecto), `landscape_1280x960` y `square_1024x1024`; reconocedor con 5 buckets de ancho.
- E/S en FP16 y `outputBackings` de copia cero para minimizar transferencias entre CPU y ANE.
- No incluye tool calling, function calling, modo de razonamiento ni capacidades de audio o visión general: es un pipeline OCR especializado.

## Casos de uso

- Digitalización de documentos en apps iOS: captura de facturas, recibos o formularios con el bucket `portrait_960x1280` y posterior reconocimiento línea a línea en el ANE, sin enviar datos a la nube.
- Escaneo de documentos en macOS: integración en herramientas de escritorio para macOS 15+ que procesan PDFs o imágenes localmente con 14,52 MiB de huella, apto para apps con límite de tamaño.
- OCR de carteles y pizarras en escenas generales: el bucket `square_1024x1024` cubre recortes casi cuadrados y escenas no documentales.
- Procesamiento de recibos y páginas anchas: el bucket `landscape_1280x960` está pensado para diapositivas, tickets y páginas en horizontal.
- Extracción de texto multilingüe en dispositivos: el vocabulario de 18.710 clases y 50 idiomas permite OCR en apps de traducción o accesibilidad sin modelos adicionales.
- Pipelines de indexación local en Apple Silicon: ejecución por lotes en Mac para indexar texto de imágenes almacenadas, aprovechando la ejecución nativa en ANE y la ausencia de dependencia de ONNX.
- Preprocesado para asistentes documentales: detección de regiones con DBNet y reconocimiento de líneas como etapa previa a un LLM local, con latencia baja al evitar saltos CPU-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la conversión: paridad FP32 de 119,7 dB en los upsamplers `PixelShuffle`, SNR de 36–41 dB en el reconocedor con cabezas LUT8, paridad Top-1 del 100,0 % y degradación de -13 dB en SNR de bajo contraste al cuantizar el detector en W8A16 (motivo por el que se descartó). No hay datos de MMLU, HumanEval, GSM8K ni métricas OCR estándar (precisión, recall, F1) en la información proporcionada.

## Requisitos de hardware

- VRAM/espacio: 14,52 MiB de huella compilada combinada (5,36 MiB detector + 9,16 MiB reconocedor); los `.mlpackage` sin compilar ocupan 5,34 MiB y 9,12 MiB.
- Hardware objetivo: Apple Neural Engine en iOS 18+ y macOS 15+; Apple Silicon (ANE) para ejecución óptima.
- Configuración recomendada: `MLModelConfiguration.computeUnits = .cpuAndNeuralEngine`.
- No está pensado para GPU NVIDIA/AMD ni para CUDA; no hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI.
- Despliegue: CoreML nativo (`.mlmodelc` compilado o `.mlpackage` para recompilación con `coremltools`).
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que los buckets estáticos evitan recompilación y logran el 100 % de aciertos en `outputBackings` de copia cero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PP-OCRv6 Small CoreML (este) | 7,77 M (2,48 M det + 5,29 M rec) | Detector hasta 1280×960; rec altura 48 px | Apache 2.0 | CoreML `.mlmodelc` / `.mlpackage` | 100 % ANE, 14,52 MiB, 50 idiomas |
| BitesBytesLab/PP-OCRv6-CoreML | No disponible en la información | No disponible | Apache 2.0 (según repo) | CoreML | Combina `small_det` + `medium_rec`, 30,3 MB, ejecución `.cpuOnly` |
| PaddlePaddle/PP-OCRv6_small_det_safetensors | 2,48 M (detector) | No disponible | Apache 2.0 | safetensors | Checkpoint base oficial del detector |
| PaddlePaddle/PP-OCRv6_small_rec_safetensors | 5,29 M (reconocedor) | No disponible | Apache 2.0 | safetensors | Checkpoint base oficial del reconocedor |

La diferencia clave frente a `PP-OCRv6-CoreML` es el par completo `small` con ejecución 100 % ANE y una huella menor (14,52 MiB frente a 30,3 MB), a cambio de usar el reconocedor `small` en lugar de `medium`.

## Limitaciones y advertencias

- Es un pipeline OCR especializado: no genera texto libre, no razona y no soporta tool calling ni agentes.
- La model card no documenta sesgos ni evaluación de robustez fuera de las métricas internas de conversión.
- Riesgo de alucinación de caracteres en reconocimiento CTC: la cuantización LUT8 de las cabezas mantiene paridad Top-1 del 100,0 % según el autor, pero no hay evaluación externa independiente.
- El detector en FP16 puro puede perder precisión en imágenes de bajo contraste; la cuantización W8A16 se descartó por degradar la SNR en -13 dB en ese escenario.
- Limitaciones de entrada: altura fija de 48 px en el reconocedor y anchos restringidos a los 5 buckets; las imágenes deben redimensionarse y rellenarse con ceros a la derecha.
- Dependencia de plataforma: requiere iOS 18+ o macOS 15+ y hardware con ANE; no es ejecutable en Linux, Windows ni GPU NVIDIA.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; los checkpoints base de PaddleOCR deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/PP-OCRv6-Small-CoreML
- Repositorio comparado: https://huggingface.co/BitesBytesLab/PP-OCRv6-CoreML
- Checkpoint base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_safetensors
- Checkpoint base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_safetensors
