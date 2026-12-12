# BitesBytesLab/PP-OCRv6-CoreML

## Resumen

PP-OCRv6-CoreML es una conversión híbrida a CoreML del sistema OCR PP-OCRv6 de PaddlePaddle, empaquetada por BitesBytesLab para ejecución local en dispositivos iOS 18+ y macOS 15+ sobre Apple Silicon. El paquete combina un detector de texto DBNet (`PP-OCRv6_small_det`, FP16) con un reconocedor de texto (`PP-OCRv6_medium_rec`, cuantización selectiva W8A16) en una huella compilada de 30,3 MB, frente a los 132,7 MB del `medium` completo en FP32.

El modelo resuelve el problema del OCR multilingüe en el dispositivo sin conexión a servicios en la nube: detecta regiones de texto en una imagen y reconoce las líneas resultantes con un vocabulario CTC de 18.710 clases que cubre 50 idiomas. La relevancia actual reside en su tamaño reducido, su latencia de milisegundos en hardware de consumo (iPhone 17 Pro) y su licencia Apache-2.0, que permite uso comercial sin restricciones.

No se trata de un modelo generativo de lenguaje, sino de un pipeline de visión por computador especializado (image-to-text) orientado a la digitalización de documentos, tickets, carteles y capturas de pantalla directamente en el terminal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector DBNet (backbone convolucional) + reconocedor LightSVTR con cabeza CTC |
| Parámetros totales | No disponible (no se publica el recuento; el tamaño compilado es de 30,3 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen dinámica: detector `H, W ∈ [32, 1920]` (múltiplos de 32), reconocedor `W ∈ [32, 3200]` con altura fija 48 |
| Tipos de cuantización | Detector FP16; reconocedor W8A16 selectivo simétrico INT8 (`per_block=32`) con capas sensibles en FP16 |
| Idiomas soportados | 50 idiomas (según la model card); vocabulario CTC de 18.710 clases |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML compilado (`.mlmodelc`) y `.mlpackage` sin compilar; origen en safetensors y ONNX |

## Arquitectura y entrenamiento

El sistema es un pipeline clásico de OCR en dos fases. El detector `PP-OCRv6_small_det` es una red DBNet que produce un mapa de probabilidad de texto (`[1, 1, H, W]`) a partir de una imagen BGR normalizada con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`; el post-procesado oficial usa `thresh = 0.2`, `box_thresh = 0.45` y `unclip_ratio = 1.4`. El reconocedor `PP-OCRv6_medium_rec` emplea una arquitectura LightSVTR con atención y una cabeza de clasificación CTC de `18710×192`.

La conversión a CoreML se realizó directamente desde los safetensors nativos (PyTorch `PPOCRV6SmallRecForTextRecognition`), plegando 39 pares Conv+BN y emitiendo operaciones nativas de CoreML (`layer_norm`, `gelu`, `silu`), lo que resulta en 492 operaciones MIL frente a las 1.658 de una conversión vía puente ONNX. Se sustituyeron los reshapes 5D de QKV por operaciones de rango ≤4 con `chunk(3)` y reshapes dinámicos `-1`, verificados para anchos `W ∈ [64, 192, 320, 640, 1536, 3200]`. La cuantización selectiva W8A16 mantiene en FP16 las capas sensibles: `stem1..4`, todas las `token_conv` depthwise, las capas lineales de atención y MLP de LightSVTR, la cabeza CTC final y las cuatro proyecciones residuales `channel_conv2` más sensibles.

No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF), ya que esta ficha describe una conversión y no el entrenamiento del modelo base.

## Capacidades

- Detección de texto en imágenes con resolución dinámica de hasta 1920×1920 píxeles.
- Reconocimiento de líneas de texto con un vocabulario de 18.710 clases CTC (18.708 caracteres + índice en blanco + espacio).
- OCR multilingüe: 50 idiomas según la model card.
- Procesamiento de documentos, tickets, carteles y capturas de pantalla.
- Ejecución totalmente local en iOS 18+ y macOS 15+ sobre Apple Silicon, sin conexión a red.
- Entrada de imagen en orden de canales BGR, con normalización específica por etapa.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre: es un modelo image-to-text especializado.

## Casos de uso

- Digitalización de documentos en apps iOS: el pipeline detecta y reconoce líneas de texto en fotografías de páginas, con una latencia de 7 ms por línea de 384 píxeles de ancho en iPhone 17 Pro, lo que permite escanear documentos en tiempo real sin salir del dispositivo.
- Lectura de tickets y recibos: el detector DBNet localiza regiones de texto en imágenes con fondos variables y el reconocedor extrae importes, fechas y establecimientos, manteniendo los datos financieros en el terminal.
- Accesibilidad visual: integración en apps de lectura para personas con discapacidad visual, usando la cámara del iPhone para leer carteles o menús en voz alta con latencia de milisegundos.
- Extracción de datos de formularios: procesado por lotes de formularios escaneados en macOS, con el modelo ejecutándose en CPU y sin dependencia de servicios externos.
- Traducción asistida por cámara: captura de texto en un idioma y reconocimiento en el dispositivo antes de pasarlo a un motor de traducción local, aprovechando el soporte de 50 idiomas.
- Digitalización de archivos históricos o multilingües: reconocimiento de documentos con mezcla de alfabetos latinos, cirílicos o asiáticos sin enviar material sensible a la nube.
- Automatización de notas manuscritas impresas: extracción de texto de pizarras o apuntes fotografiados en entornos educativos, con ejecución offline en el aula.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de precisión OCR y de latencia en hardware concreto.

Precisión del reconocedor (227 líneas de documentos multilingües reales, 5.337 caracteres, frente a ONNX FP32 oficial):

| Configuración | CER global | CER en líneas de alta confianza (≥ 0.85) | Coincidencia exacta de línea |
|---|---:|---:|---:|
| W8A16 selectivo (este paquete) | 0,543 % | 0,241 % | 94,1 % |
| W8A16 completo ingenuo | 2,323 % | No disponible | No disponible |

Latencia del reconocedor en iPhone 17 Pro (modelo de 25,5 MB):

| `computeUnits` | Carga en frío | Frío W384 | Caliente W128 | Caliente W384 | Caliente W768 | Caliente W1536 | Delta de memoria |
|---|---:|---:|---:|---:|---:|---:|---:|
| `.cpuOnly` (recomendado) | 130,8 ms | 9,0 ms | 3,1 ms | 7,0 ms | 12,9 ms | 34,0 ms | +35,5 MB |
| `.cpuAndNeuralEngine` | 574,5 ms | 9,4 ms | 3,2 ms | 7,3 ms | 13,2 ms | 25,9 ms | No disponible |
| `.all` | 465,2 ms | 509,1 ms | 4,0 ms | 4,8 ms | 8,3 ms | 15,3 ms | +260,1 MB |
| `.cpuAndGPU` | 596,6 ms | 2055,0 ms | 4,5 ms | 4,8 ms | 10,1 ms | 17,1 ms | +221,5 MB |

La salida es idéntica en todos los modos de cómputo (MAE = 0,000000).

## Requisitos de hardware

- Huella compilada total de 30,3 MB (detector 4,8 MB + reconocedor 25,5 MB), muy inferior a los 132,7 MB del `medium` FP32.
- Ejecución en iPhone y iPad con iOS 18+ y en Mac con macOS 15+ sobre Apple Silicon (M1 o posterior).
- El modo recomendado es `.cpuOnly`: carga en frío de 130,8 ms, sin compilación en el primer arranque y con un delta de memoria de +35,5 MB.
- El modo `.all` acelera las anchuras grandes (15,3 ms en W1536 frente a 34,0 ms en CPU), pero dispara el consumo de memoria a +260,1 MB y penaliza la primera inferencia en frío (509,1 ms).
- Despliegue mediante el framework CoreML de Apple; no se distribuyen pesos en GGUF ni se contempla vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado: una línea de 384 píxeles de ancho se procesa en 7 ms en caliente con CPU, lo que permite decenas de líneas por segundo en un solo hilo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| PP-OCRv6-CoreML (este) | OCR detección + reconocimiento | 30,3 MB compilado | 50 | Apache-2.0 | CoreML (iOS/macOS) |
| PP-OCRv6 medium (original) | OCR detección + reconocimiento | 132,7 MB FP32 | 50 | Apache-2.0 | PaddlePaddle / ONNX |
| Tesseract OCR | OCR clásico | Depende del paquete de idioma | ~100 | Apache-2.0 | Multiplataforma (CPU) |
| Apple Vision (VNRecognizeTextRequest) | OCR integrado en el sistema | No disponible | Depende de la versión de iOS | Propietaria | CoreML / API del sistema |

La ventaja frente al PP-OCRv6 original es el tamaño (4,4 veces menor) y la ausencia de dependencias de PaddlePaddle; frente a Tesseract, la precisión en documentos multilingües y la latencia en hardware móvil; frente a Apple Vision, la portabilidad y la licencia permisiva, aunque no se han publicado comparativas directas de precisión entre ambos.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; el reconocimiento puede degradarse en alfabetos o estilos de escritura poco representados en el vocabulario de 18.710 clases.
- Riesgo de error en texto de baja calidad, manuscrito o con ruido de fondo; el CER del 0,543 % corresponde a líneas de documentos limpios y multilingües.
- El detector y el reconocedor esperan imágenes en orden BGR; usar RGB sin conversión produce resultados incorrectos.
- El reconocedor exige altura fija de 48 píxeles y relleno a cero a la derecha hasta el ancho objetivo; un preprocesado incorrecto invalida las métricas publicadas.
- El contexto de entrada está limitado a 1920 píxeles por lado en el detector y 3200 píxeles de ancho en el reconocedor.
- El paquete depende de CoreML y de iOS 18+/macOS 15+; no es portable a Android, Linux ni Windows sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución a PaddlePaddle y a BitesBytesLab.
- El repositorio tiene 0 GB de tamaño declarado y solo 11 descargas, lo que indica una validación comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BitesBytesLab/PP-OCRv6-CoreML
- Modelo base del detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Modelo base del reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- Colección oficial PP-OCRv6 de PaddlePaddle: https://huggingface.co/collections/PaddlePaddle/pp-ocrv6
