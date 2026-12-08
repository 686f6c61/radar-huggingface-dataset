# metrika-labs/PP-OCRv6_tiny_rec_cyrillic

## Resumen

PP-OCRv6_tiny_rec_cyrillic es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino (fine-tuning) del modelo base PaddlePaddle/PP-OCRv6_tiny_rec. Forma parte de la familia PP-OCRv6 de PaddlePaddle, orientada a reconocimiento de texto rápido y ligero, y en esta variante concreta se ha entrenado para cubrir un amplio espectro de lenguas que emplean el alfabeto cirílico, incluyendo ruso, kazajo, bielorruso, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol y uzbeko, entre otras.

El modelo resuelve el problema del reconocimiento de texto impreso y manuscrito en documentos reales con distorsiones, defectos de impresión e imágenes de baja calidad, un escenario habitual en digitalización de archivos, facturas y formularios en países de Europa del Este y Asia Central. La variante "tiny" está pensada para inferencia rápida en CPU, con una versión paralela en formato ONNX para RapidOCR.

Su relevancia actual radica en que la mayoría de los sistemas OCR de código abierto están optimizados para latín o chino, dejando el cirílico multilingüe con coberturas irregulares. Este modelo cubre once idiomas cirílicos con licencia Apache 2.0 y un tamaño de repositorio de 0 GB (modelo de pesos muy reducido), lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento de texto PP-OCRv6 de PaddlePaddle, familia de OCR ligero) |
| Parámetros totales | No disponible (variante "tiny" de PP-OCRv6) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión para reconocimiento de líneas de texto) |
| Tipos de cuantización | No disponible (existe versión ONNX para CPU; cuantizaciones específicas no detalladas) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otros idiomas con alfabeto cirílico mencionados en la model card: macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle (inferencia con PaddleOCR); versión ONNX disponible en repo separado para RapidOCR |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de reconocimiento de texto de PP-OCRv6 de PaddlePaddle, una familia de modelos OCR ligeros y rápidos. Se trata de un ajuste fino sobre PaddlePaddle/PP-OCRv6_tiny_rec, la variante de menor tamaño de la familia, orientada a inferencia de baja latencia. La model card no detalla la arquitectura interna concreta (tipo de backbone, módulo de secuencia o decodificador) ni el número exacto de parámetros.

El entrenamiento se realizó sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos reales de documentos e imágenes sintéticas. Esta composición mixta busca robustez frente a distorsiones, defectos de impresión y baja calidad de imagen. No se especifica si hubo etapas de RLHF, DPO u otras técnicas de alineación, algo por otra parte poco habitual en modelos OCR. El soporte de escritura manuscrita se limita actualmente al ruso: lee bien la escritura clara, pero puede cometer errores con cursiva o caligrafía poco legible.

## Capacidades

- Reconocimiento de texto impreso en once idiomas cirílicos (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol) y otros idiomas cirílicos adicionales.
- Reconocimiento de texto manuscrito en ruso (escritura clara; errores en cursiva o caligrafía difícil).
- Salida de texto con puntuación de confianza por línea reconocida (rec_scores).
- Integración en pipeline completo de OCR (detección + reconocimiento) mediante PaddleOCR.
- Inferencia en CPU mediante la versión ONNX con RapidOCR.
- Inferencia en GPU mediante PaddlePaddle.
- Robustez frente a distorsiones, defectos de impresión e imágenes de baja calidad.
- No soporta tool calling, agentes ni razonamiento multi-paso, al ser un modelo de visión especializado.

## Casos de uso

- Digitalización de archivos y documentos históricos en cirílico: el modelo reconoce texto impreso en ruso, ucraniano, búlgaro y otras lenguas cirílicas, lo que permite convertir escaneos de baja calidad en texto indexable para archivos digitales y bibliotecas.
- Procesamiento de facturas y formularios en Europa del Este y Asia Central: integrado en un pipeline PaddleOCR con detección previa, extrae líneas de texto de documentos comerciales en ruso, kazajo o uzbeko para su volcado a sistemas de gestión.
- Digitalización de documentos manuscritos en ruso: aunque limitado a escritura clara, permite transcribir notas y formularios manuscritos en ruso con puntuaciones de confianza que ayudan a filtrar resultados dudosos.
- OCR en dispositivos de borde o servidores sin GPU: la variante tiny y su versión ONNX para RapidOCR permiten ejecutar reconocimiento en CPU con baja latencia, adecuado para escáneres conectados o aplicaciones de escritorio.
- Extracción de texto en aplicaciones móviles de traducción: al ser un modelo ligero, puede empaquetarse para reconocer texto cirílico en imágenes capturadas con cámara y pasarlo a un motor de traducción.
- Automatización de la entrada de datos en administraciones públicas de países cirílicos: reconocimiento de formularios y documentos oficiales impresos para reducir la transcripción manual, con la ventaja de cubrir múltiples lenguas con un único modelo.
- Indexación de contenido multilingüe para motores de búsqueda: el soporte de once idiomas cirílicos permite construir índices de texto a partir de imágenes y PDFs escaneados sin necesidad de un modelo distinto por idioma.

## Benchmarks y rendimiento

La model card incluye gráficas de resultados en benchmarks de OCR difíciles (con distorsiones, defectos de impresión e imágenes de baja calidad), tanto para el conjunto multilingüe cirílico como para ruso, y referencia el dataset ru-ocr-benchmark-hard. Sin embargo, los valores numéricos concretos no están disponibles en el texto proporcionado (solo se muestran como imágenes). El único dato numérico textual es un ejemplo cualitativo:

| Ejemplo | PP-OCRv6 Medium | PP-OCRv6 Tiny |
|---|---|---|
| Texto "Мир меняется быстро" | "Мир меняется быстро" (score 0.9989) | "Мар меняется быстро" (score 0.8984) |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una variante "tiny" de OCR, el consumo es muy reducido, apto para CPU.
- GPU recomendadas: no se especifican; la model card recomienda PaddlePaddle con paddlepaddle-gpu para GPU y la versión ONNX/RapidOCR para CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, dado el tamaño reducido del modelo (repositorio de 0 GB), aunque no se detallan requisitos exactos.
- Opciones de despliegue: PaddleOCR (con PaddlePaddle en CPU o GPU), RapidOCR con formato ONNX para CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas cirílicos | Tamaño | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_tiny_rec_cyrillic (este) | 11+ | Variante tiny (parámetros no disponibles) | Apache 2.0 | PaddlePaddle, ONNX | Enfoque CPU/rápido, manuscrito solo en ruso |
| PP-OCRv6_medium_rec_cyrillic (Metrika Labs) | 11+ | Variante medium | Apache 2.0 | PaddlePaddle, ONNX | Mayor precisión, recomendado para GPU |
| PP-OCRv6_tiny_rec (PaddlePaddle, base) | No especificado (modelo base) | Variante tiny | No disponible en la información | PaddlePaddle | Modelo base sin ajuste cirílico |
| Tesseract (referencia OCR clásica) | Amplio, pero cobertura cirílica variable | No aplica (motor clásico) | Apache 2.0 | Motor propio | No es un modelo neuronal comparable directamente |

No se dispone de datos de benchmarks numéricos para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El soporte de escritura manuscrita se limita al ruso y funciona mal con cursiva o caligrafía poco legible.
- Es un modelo de reconocimiento de líneas de texto: requiere un modelo de detección previo (por ejemplo, PP-OCRv6_small_det) para procesar documentos completos.
- La variante tiny comete más errores que la medium, como muestra el ejemplo cualitativo ("Мар" en lugar de "Мир").
- No se detallan sesgos específicos ni composición demográfica del dataset de entrenamiento.
- Riesgo de alucinación inherente al OCR: puede producir caracteres plausibles pero incorrectos en imágenes degradadas; conviene usar las puntuaciones de confianza para filtrar.
- La cobertura de idiomas es amplia pero no se especifica el rendimiento por idioma; el rendimiento en lenguas minoritarias (tártaro, kirguís, mongol, etc.) puede ser inferior al del ruso.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias del modelo base y de los datasets de entrenamiento (incluido HWR200) para producción.
- El tamaño del repositorio indicado (0 GB) sugiere pesos muy reducidos, pero no se confirma el número exacto de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Versión ONNX para RapidOCR: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante medium: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante medium ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset HWR200 (ejemplos de manuscrito): https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
