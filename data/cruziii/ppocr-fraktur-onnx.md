# cruziii/ppocr-fraktur-onnx

## Resumen

`cruziii/ppocr-fraktur-onnx` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto en alemán impresas en tipografía Fraktur o Blackletter, es decir, la escritura gótica empleada en libros y prensa centroeuropea entre los siglos XVI y XX. Lo publica el usuario `cruziii` y deriva de la arquitectura de reconocimiento de PaddleOCR (PPLCNet + SVTR + CTC), exportada a ONNX Runtime para su uso completamente offline.

El modelo resuelve un problema muy concreto de las humanidades digitales: la digitalización fiable de corpus históricos en alemán, donde los OCR genéricos fallan de forma sistemática por la morfología de los glifos Fraktur y por las convenciones ortográficas antiguas. Incluye un vocabulario diplomático de 152 caracteres que preserva grafías históricas como la s larga (`ſ`), las vocales con diéresis volada (`aͤ`, `oͤ`, `uͤ`) o la doble barra (`⸗`).

Su relevancia práctica radica en el tamaño (5,95 MB en FP16 y 11,80 MB en FP32), la velocidad en CPU (unas 39 a 69 líneas por segundo en x86 con FP32) y la licencia Apache 2.0, lo que permite integrarlo en aplicaciones de escritorio, pipelines de digitalización o demos en el navegador vía WebAssembly sin dependencias de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPLCNet + SVTR + CTC (reconocimiento de líneas de PaddleOCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto; entrada `float32[batch, 3, 48, W]` con anchura dinámica) |
| Tipos de cuantizacion | FP16 (5,95 MB) y FP32 (11,80 MB); sin cuantizaciones INT8 publicadas |
| Idiomas soportados | Alemán (impreso histórico, Fraktur/Blackletter) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ppocrv6_fraktur_fp16.onnx`, `ppocrv6_fraktur_fp32.onnx`) + diccionario `fraktur_dict.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de reconocimiento de líneas de PaddleOCR: un extractor de características ligero PPLCNet seguido de un codificador SVTR y una cabeza CTC para la decodificación, con salida `float32[batch, T, 154]` donde `T ≈ W // 8`. La entrada es una imagen de línea normalizada a altura 48 píxeles, en orden de canales BGR y con normalización `(pixel - 127.5) / 127.5`. La decodificación es CTC voraz: el índice 0 es el símbolo blanco, los índices 1 a 152 corresponden a `fraktur_dict.txt` y el índice 153 es el espacio.

El ajuste fino se realizó sobre el corpus GT4HistOCR, que reúne impresos alemanes de 1487 a 1898. Los dos ficheros ONNX se optimizaron mediante constant folding (de 1.060 a 503 nodos) y el autor declara una concordancia exacta del 100,00 % a nivel de carácter frente a los pesos originales de Paddle en 1.500 líneas de prueba. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste adicionales más allá del fine-tuning sobre GT4HistOCR.

## Capacidades

- Reconocimiento de líneas de texto impresas en alemán con tipografía Fraktur o Blackletter.
- Fidelidad diplomática: conserva glifos históricos (`ſ`, `aͤ`, `oͤ`, `uͤ`, `⸗`, `ꝛ`) de forma nativa, sin normalización moderna.
- Funcionamiento 100 % offline con ONNX Runtime, sin llamadas a servicios externos.
- Entrada de anchura variable, lo que permite procesar líneas de longitud arbitraria manteniendo la altura fija de 48 píxeles.
- Ejecución en CPU x86 con buen rendimiento (39 a 69 líneas por segundo en FP32) y también en GPU o en navegador vía WebAssembly.
- Integración con pipelines de página completa usando el detector `ch_PP-OCRv3_det` de PaddleOCR; el autor recomienda desactivar la clasificación de orientación de líneas chinas (`use_cls = False`) y la rotación vertical CJK.
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni visión general más allá del reconocimiento de líneas.

## Casos de uso

- Digitalización de libros impresos en Fraktur: el modelo reconoce líneas individuales extraídas por un detector de página y, combinado con `ch_PP-OCRv3_det`, permite reconstruir el texto completo de volúmenes de los siglos XVI a XIX con un CER del 0,62 % en el conjunto de prueba de GT4HistOCR.
- Procesamiento de prensa histórica alemana: en el corpus de periódicos luxemburgueses BnL obtiene un 3,87 % de CER en modo zero-shot, lo que lo hace adecuado para proyectos de digitalización de hemerotecas sin reentrenamiento previo.
- Aplicaciones de escritorio offline: el proyecto ShelfPDF integra el modelo para OCR de libros completos en Windows sin conexión, aprovechando que los pesos FP32 ocupan solo 11,80 MB.
- Demos interactivas en navegador: el espacio de Hugging Face usa WebAssembly para ejecutar el modelo en cliente sin subir imágenes, útil para que investigadores prueben la calidad sobre sus propios escaneos.
- Investigación en humanidades digitales: la preservación de glifos históricos permite construir ediciones diplomáticas y estudios lingüísticos sobre ortografía antigua sin post-procesado manual.
- Pipelines de CI/CD de digitalización: la API de ONNX Runtime y el reducido tamaño permiten empaquetar el modelo en contenedores ligeros o en scripts por lotes que procesen miles de líneas por minuto en CPU.
- Extracción de metadatos en archivos históricos: combinado con detectores de región, sirve para localizar y transcribir encabezados, pies de página o anotaciones marginales en digitalizaciones de bibliotecas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / corpus | Tipo | Muestra | CER |
|---|---|---:|---:|
| GT4HistOCR, conjunto de prueba completo | En distribución (held-out) | 27.254 líneas | 0,62 % |
| GT4HistOCR · DTA19 (estratificado) | En distribución | 800 líneas | 0,14 % (94,63 % de líneas exactas) |
| GT4HistOCR · RIDGES (estratificado) | En distribución | 200 líneas | 2,50 % (60,0 % de líneas exactas) |
| BnL Historical Newspapers | Zero-shot, fuera de dominio | 3.507 líneas | 3,87 % |
| Grimm's Fairy Tales (libro escaneado) | Zero-shot, página completa con `ch_PP-OCRv3_det` | 5 páginas (9.716 caracteres) | 3,13 % |
| OCR-D-GT-VD-SBB (Biblioteca Estatal de Berlín) | Zero-shot, siglos XVI-XVIII | 300 líneas (12.982 caracteres) | 10,42 % moderno / 11,51 % diplomático |
| NZZ-black-letter-gt | Zero-shot, prensa suiza ruidosa | 300 líneas (11.426 caracteres) | 13,99 % moderno / 16,05 % diplomático |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en inferencia; el modelo FP16 pesa 5,95 MB y el FP32 11,80 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML); no requiere modelos de gama alta como A100 o H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 4090, RTX 3060, integradas con DirectML) y también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), ejecución en navegador vía WebAssembly, integración con PaddleOCR para detección de página, y empaquetado en aplicaciones de escritorio (el proyecto ShelfPDF es un ejemplo).
- Latencia y throughput: aproximadamente 39 a 69 líneas por segundo en CPU x86 pura con FP32; el autor indica que FP32 es unas 1,4 veces más rápido que FP16 en CPU. Con ONNX Runtime 1.24 o superior en CPU con el modelo FP16, se recomienda `GraphOptimizationLevel.ORT_ENABLE_BASIC`.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos de OCR Fraktur (como los incluidos en OCR-D o en los modelos de la Biblioteca Estatal de Berlín). A modo de referencia estructural:

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cruziii/ppocr-fraktur-onnx` | OCR de líneas Fraktur (ONNX) | 5,95 MB FP16 / 11,80 MB FP32 | Apache 2.0 | Hugging Face, ONNX Runtime |
| PaddleOCR reconocimiento genérico | OCR de líneas multilingüe | variable | Apache 2.0 | PaddlePaddle, ONNX |
| Modelos OCR-D (calamari, Tesseract Fraktur) | OCR histórico | variable | mixta | Repositorios OCR-D y Tesseract |

La comparación cuantitativa de CER frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para alemán impreso en Fraktur; no reconoce manuscritos, tipos modernos ni otros idiomas.
- El CER se degrada apreciablemente en corpus ruidosos o muy alejados del dominio de entrenamiento: 10,42 % en OCR-D-GT-VD-SBB y 13,99 % en NZZ-black-letter-gt, frente al 0,62 % en GT4HistOCR.
- En el conjunto RIDGES la tasa de líneas exactas cae al 60,0 %, por lo que en textos científicos antiguos puede requerir corrección posterior.
- El vocabulario de 152 caracteres limita la salida a ese conjunto; caracteres fuera del diccionario no pueden generarse.
- Para página completa es necesario un detector de líneas externo (por ejemplo, `ch_PP-OCRv3_det`); el modelo solo reconoce líneas ya recortadas.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye sin garantías y el autor no documenta sesgos específicos más allá de los propios del corpus GT4HistOCR.
- No se han publicado datos sobre parámetros totales ni sobre el proceso exacto de entrenamiento, lo que dificulta reproducir el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cruziii/ppocr-fraktur-onnx
- Demo en el navegador (WebAssembly): https://huggingface.co/spaces/cruziii/fraktur-ocr-demo
- Aplicación de escritorio ShelfPDF (GitHub): https://github.com/crurui/ShelfPDF
- Sitio web de ShelfPDF: https://shelfpdf.com
- Dataset GT4HistOCR: https://huggingface.co/datasets/GT4HistOCR (referenciado en la model card)
- Dataset BnL Historical Newspaper OCR: https://huggingface.co/datasets/MarcoPerson/bnl-historical-newspaper-ocr
