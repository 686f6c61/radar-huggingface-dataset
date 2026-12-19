# cruziii/ppocr-historical-ocr-onnx

## Resumen

PP-OCRv6 Historical Script ONNX Collection es un paquete de modelos de reconocimiento optico de caracteres (OCR) especializados en escrituras historicas, publicado por el usuario cruziii. Incluye cuatro modelos de reconocimiento de linea de texto en formato ONNX, derivados de PaddleOCR (PP-OCRv6_small_rec / PPLCNetV4) y ajustados finamente para aleman Fraktur o blackletter, Antiqua de los siglos XVI-XIX, griego antiguo politonico y hebreo con niqqud. Ademas, el paquete Fraktur incluye un detector de lineas multi-escala especifico (`fraktur_det_r2.onnx`).

El conjunto esta disenado para ejecutarse en CPU con ONNX Runtime, con pesos de aproximadamente 6 MB en FP16 y 12 MB en FP32 por modelo, lo que lo hace adecuado para aplicaciones de escritorio sin GPU como ShelfPDF. Su relevancia radica en que cubre scripts historicos que los motores OCR genericos suelen degradar, con metricas publicadas de CER sobre corpus de referencia como los benchmarks BnL de ICDAR 2026, `seal04_test` para griego politonico y `HeOCR/p-mod-open-v0` para hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de reconocimiento de linea de texto basada en PaddleOCR PP-OCRv6_small_rec (PPLCNetV4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de altura 48 px y ancho variable) |
| Tipos de cuantizacion | FP16 y FP32 (ONNX) |
| Idiomas soportados | de (Fraktur/blackletter), grc (griego antiguo politonico), la (latin), en, fr, he (hebreo con niqqud) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

Los modelos son reconocedores de linea de texto derivados de PaddleOCR (`PP-OCRv6_small_rec` / `PPLCNetV4`), ajustados finamente para cada escritura historica. La entrada esperada es una imagen de linea de texto con altura fija de 48 px, canales en orden BGR normalizados al rango [-1, 1], y salida en forma de logits por posicion de caracter que se decodifican con argmax y colapso de repeticiones (CTC-like). Cada modelo se acompana de un fichero de vocabulario (`*_dict.txt`) con el que se construye la tabla de caracteres.

El paquete `fraktur/` incorpora ademas un detector de lineas dedicado (`fraktur_det_r2.onnx`, 2,35 MB) que, segun el autor, reduce el CER de pagina completa en VD-SBB un 27,9 % frente al detector generico `ch_PP-OCRv3_det`. El modelo de hebreo requiere un preprocesado especifico: volteo horizontal de la imagen y estirado horizontal de 1,8x (con tope de 1280 px) antes de la normalizacion BGR; la salida ya se emite en orden logico UTF-8 NFC. Para griego politonico la salida es UTF-8 NFC. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta de los datasets de ajuste fino.

## Capacidades

- Reconocimiento de texto en imagenes de linea para aleman Fraktur/blackletter, preservando caracteres diplomaticos como la s larga (ſ), diacriticos historicos y ligaduras.
- Reconocimiento de Antiqua de los siglos XVI-XIX en ingles, frances y latin moderno temprano, con modernizacion de la s larga a `s`.
- Reconocimiento de griego antiguo politonico con salida UTF-8 NFC, incluyendo cambios de codigo griego-latin.
- Reconocimiento de hebreo vocalizado con niqqud, tanto en documentos modernos RTL/BiDi como en escritura.
- Deteccion de lineas de texto especifica para Fraktur (`fraktur_det_r2.onnx`).
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Decodificacion de linea con colapso de repeticiones y vocabulario externo por script.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente de vision a texto.

## Casos de uso

- Digitalizacion de libros y periodicos alemanes del siglo XIX en Fraktur: el modelo reconoce lineas de texto con caracteres diplomaticos y, combinado con `fraktur_det_r2.onnx`, reduce el CER de pagina completa frente a detectores genericos, lo que lo hace adecuado para proyectos de preservacion digital.
- Reconocimiento de textos academicos en latin moderno temprano y Antiqua: permite transcribir obras de los siglos XVI-XIX con modernizacion automatica de la s larga, util para ediciones criticas y corpus historicos.
- Procesamiento de ediciones de clasicos griegos con acentos y espiritus: la salida en UTF-8 NFC politonico facilita la indexacion y busqueda en corpus de filologia clasica.
- Transcripcion de manuscritos e impresos hebreos vocalizados: el preprocesado RTL y la salida en orden logico permiten integrar el modelo en pipelines de digitalizacion de textos religiosos y academicos.
- Aplicacion de escritorio offline: el tamano de 6 MB por modelo en FP16 y la ejecucion en CPU permiten empaquetar el OCR en aplicaciones Windows sin conexion, como el propio ShelfPDF del autor.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU, el modelo puede desplegarse en contenedores ligeros para digitalizar grandes volumenes de escaneos historicos.
- Integracion en demos web mediante WebAssembly: el autor mantiene una demo en navegador para Fraktur, lo que demuestra la viabilidad de ejecucion en cliente.

## Benchmarks y rendimiento

| Modelo | Benchmark | Metrica | Resultado |
|---|---|---|---|
| fraktur | BnL `lines_fraktur` (3.507 lineas, ICDAR 2026) | CER normalizado / CER bruto zero-shot | 3,87 % / 6,91 % |
| antiqua | BnL `lines_antiqua` (4.821 lineas, ICDAR 2026) | CER bruto | 1,68 % |
| greek | `seal04_test` politonico | CER NFC | 1,11 % (0,67 % en `seal04_dev`; 1,20 % en cambios griego-latin) |
| hebrew | `HeOCR/p-mod-open-v0` (65 paginas) | CER pagina completa zero-shot | 18,57 % (puesto 1 frente a 10 motores) |

El autor indica que el resultado de Antiqua supera las lineas base de la Tabla 4 de ICDAR 2026.

## Requisitos de hardware

- VRAM: no requiere GPU; cada modelo de reconocimiento ocupa aproximadamente 6 MB en FP16 y 12 MB en FP32, mas el detector Fraktur de 2,35 MB.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU. Puede ejecutarse en GPU con el proveedor CUDA de ONNX Runtime si se desea, pero no se publican cifras de rendimiento en GPU.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), WebAssembly para navegador, integracion en aplicaciones de escritorio Windows.
- Latencia y throughput: no disponibles en la informacion proporcionada. Nota tecnica del autor: con ONNX Runtime >= 1.24 ejecutando FP16 en CPU, conviene activar `ORT_ENABLE_BASIC` como nivel de optimizacion de grafo.

## Comparativa con modelos similares

| Modelo | Enfoque | Scripts historicos | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 Historical Script ONNX (este) | OCR de linea especializado, ONNX CPU | Fraktur, Antiqua, griego politonico, hebreo con niqqud | ~6 MB FP16 por modelo | Apache 2.0 | Hugging Face, app web y escritorio |
| PaddleOCR PP-OCRv6 generico | OCR de linea generico | No especializado en scripts historicos | Similar | Apache 2.0 | Publico |
| Tesseract | OCR de pagina completo | Soporte limitado de Fraktur y griego politonico | Mayor | Apache 2.0 | Publico |
| Transkribus / motores comerciales | OCR historico entrenado | Amplio, pero cerrado | No aplica | Propietaria | Servicio comercial |

No se dispone de comparativas numericas directas con estos motores en la informacion proporcionada, salvo la mencion del autor de que el modelo de hebreo ocupa el primer puesto frente a 10 motores en `HeOCR/p-mod-open-v0`.

## Limitaciones y advertencias

- El modelo de hebreo requiere un preprocesado muy especifico (volteo horizontal y estirado de 1,8x); omitirlo degrada gravemente el resultado.
- El CER de pagina completa en hebreo es del 18,57 %, considerablemente mayor que en los otros scripts, por lo que en produccion conviene revisar o corregir la salida.
- Es un modelo de reconocimiento de linea, no de pagina completa: necesita un detector de lineas y una etapa de ordenacion de cajas (de derecha a izquierda en hebreo).
- El autor recomienda desactivar la clasificacion de orientacion de linea de 180 grados y la rotacion vertical CJK de 90 grados en pipelines PaddleOCR.
- Los modelos estan ajustados a scripts concretos; no se garantiza su rendimiento en otros alfabetos o en texto manuscrito no incluido en el ajuste.
- No se publican detalles sobre sesgos, composicion de datos de entrenamiento ni evaluaciones fuera de los benchmarks citados.
- La licencia Apache 2.0 permite uso comercial, pero la precision en documentos reales puede variar respecto a los corpus de benchmark; se recomienda validacion propia antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cruziii/ppocr-historical-ocr-onnx
- Repositorio Fraktur independiente: https://huggingface.co/cruziii/ppocr-fraktur-onnx
- Demo web de Fraktur: https://huggingface.co/spaces/cruziii/fraktur-ocr-demo
- Aplicacion web ShelfPDF: https://shelfpdf.com
- ShelfPDF Fraktur: https://shelfpdf.com/fraktur-ocr/
- ShelfPDF griego antiguo: https://shelfpdf.com/ancient-greek-ocr/
- ShelfPDF Antiqua: https://shelfpdf.com/antiqua-ocr/
- ShelfPDF hebreo: https://shelfpdf.com/hebrew-ocr/
- Aplicacion Windows en Microsoft Store: https://apps.microsoft.com/detail/9P26WT27V4T3
- Repositorio GitHub de ShelfPDF: https://github.com/crurui/ShelfPDF
- Referencia arXiv: arXiv:2604.00725
