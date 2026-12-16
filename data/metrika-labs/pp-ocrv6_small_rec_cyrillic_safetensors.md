# metrika-labs/PP-OCRv6_small_rec_cyrillic_safetensors

## Resumen

PP-OCRv6_small_rec_cyrillic_safetensors es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino del reconocimiento PP-OCRv6_small_rec de PaddlePaddle. El modelo resuelve la tarea de image-to-text: dada una imagen de una línea de texto, devuelve la transcripción y una puntuación de confianza. Su relevancia radica en que cubre un hueco poco atendido en OCR open source: el cirílico multilingüe (ruso, kazajo, bielorruso, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol, entre otros) con un modelo ligero de apenas 3,13 millones de parámetros.

Se distribuye en formato safetensors para su uso con PaddleOCR (motor de inferencia en GPU) y cuenta con variantes ONNX para CPU con RapidOCR. El modelo está entrenado sobre 27 millones de ejemplos de texto impreso y manuscrito procedentes de escaneos reales de documentos e imágenes sintéticas, lo que lo orienta a documentos degradados, con defectos de impresión y baja calidad. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR (PP-OCRv6), orientada a clasificación de secuencias sobre recortes de línea de texto; arquitectura interna no detallada en la información disponible |
| Parametros totales | 3.131.796 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo OCR, no de lenguaje; la entrada es una imagen de línea de texto con forma de recorte 3x48x640 en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible (existen variantes ONNX para CPU; no se detallan cuantizaciones) |
| Idiomas soportados | Ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol (etiquetas del Hub); la model card añade macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar y otras lenguas con alfabeto cirílico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también disponible en ONNX en repositorios hermanos) |

## Arquitectura y entrenamiento

Se trata de un modelo de reconocimiento de texto de la familia PP-OCRv6 de PaddlePaddle, ajustado por Metrika Labs para cirílico. El reconocedor opera sobre recortes de línea de texto (en el ejemplo de uso, imágenes normalizadas a 3x48x640 píxeles) y produce la secuencia de caracteres junto con puntuaciones de confianza. El modelo base es PaddlePaddle/PP-OCRv6_small_rec, y esta versión es un fine-tune del mismo.

El entrenamiento se realizó sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos reales de documentos e imágenes sintéticas, con énfasis en condiciones difíciles (distorsiones, defectos de impresión y baja calidad). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en OCR). Algunos ejemplos de manuscrito provienen del dataset AntiplagiatCompany/HWR200.

## Capacidades

- Reconocimiento de texto impreso en alfabeto cirílico para ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol y otras lenguas cirílicas.
- Reconocimiento de texto manuscrito, actualmente solo en ruso; lee bien la escritura clara, pero puede fallar con cursiva o manuscrito poco legible.
- Salida image-to-text con transcripción y puntuación de confianza por línea.
- Funcionamiento en documentos degradados: distorsiones, defectos de impresión y baja calidad de imagen.
- Integración con el pipeline completo de PaddleOCR (detección + reconocimiento), usando PP-OCRv6_small_det como detector.
- Inferencia en CPU mediante variantes ONNX y RapidOCR, y en GPU mediante PaddlePaddle.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo OCR especializado, no un modelo de lenguaje.

## Casos de uso

- Digitalización de archivos y documentos históricos en cirílico: el modelo reconoce líneas de texto escaneadas de libros, actas o periódicos en ruso, ucraniano o búlgaro, y su entrenamiento sobre escaneos reales degradados lo hace adecuado para fondos documentales con defectos de impresión.
- Extracción de datos de formularios y facturas en ruso: combinado con el detector PP-OCRv6_small_det, permite segmentar y transcribir campos de documentos administrativos, con puntuaciones de confianza para filtrar líneas dudosas en revisión humana.
- Procesamiento de documentos en varias lenguas cirílicas de Asia Central: cubre kazajo, uzbeko, tayiko, kirguís y tártaro, útil para entidades que operan en varios países de la región y necesitan un único modelo ligero.
- OCR en dispositivos sin GPU: las variantes ONNX con RapidOCR permiten ejecutar el reconocimiento en CPU en entornos de borde o servidores sin acelerador, con un modelo de 3,13 millones de parámetros.
- Indexación y búsqueda de texto en repositorios escaneados: el modelo transcribe líneas para alimentar índices de búsqueda full-text o pipelines de RAG sobre documentos en cirílico.
- Reconocimiento de notas manuscritas en ruso: para formularios, apuntes o cartas con escritura clara, el modelo ofrece transcripción con confianza, aunque conviene prever revisión humana en cursiva.
- Integración en pipelines de digitalización masiva: el código de ejemplo de la model card permite sustituir el preprocesado estándar por uno personalizado y ejecutar el reconocimiento sobre lotes de recortes, encajando en procesos batch de digitalización.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye imágenes de resultados comparativos en benchmarks de OCR cirílico y ruso (con distorsiones, defectos de impresión y baja calidad), pero los valores concretos no aparecen en el texto proporcionado. El benchmark ruso utilizado se publica como dataset: metrika-labs/ru-ocr-benchmark-hard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3,13 millones de parámetros, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, pero no se publican cifras exactas.
- GPU recomendadas: no se especifican modelos concretos; la model card recomienda PaddlePaddle para GPU y las variantes ONNX (RapidOCR) para CPU.
- Cabe en GPU consumer: sí, por el tamaño del modelo (3,13 millones de parámetros), aunque no se detallan requisitos mínimos.
- Opciones de despliegue: PaddleOCR con motor "transformers" (ejemplo oficial de la model card), RapidOCR con ONNX para CPU, y el pipeline estándar de PaddleOCR con detección PP-OCRv6_small_det.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6_small_rec_cyrillic_safetensors (este) | 3.131.796 | OCR de reconocimiento, cirílico | 11+ lenguas cirílicas | Apache 2.0 | Hugging Face (safetensors) y variantes ONNX |
| PP-OCRv6_small_rec_cyrillic (PaddlePaddle) | No disponible | Mismo modelo en formato Paddle | Cirílico | Apache 2.0 | Hugging Face |
| PP-OCRv6_small_rec_cyrillic_onnx | No disponible | Misma familia en ONNX para CPU | Cirílico | Apache 2.0 | Hugging Face |
| PaddlePaddle/PP-OCRv6_small_rec (base) | No disponible | OCR de reconocimiento, multilingüe general | No detallado | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento numérico para comparar con alternativas de otros autores (por ejemplo, Tesseract o EasyOCR) en la información proporcionada.

## Limitaciones y advertencias

- El reconocimiento de manuscrito solo está soportado en ruso; en otras lenguas cirílicas el modelo está orientado a texto impreso.
- El manuscrito en cursiva o poco legible puede producir errores; la model card recomienda cautela en esos casos.
- Es un modelo de reconocimiento, no de detección: necesita un detector (como PP-OCRv6_small_det) para localizar líneas de texto en la imagen.
- No se detallan sesgos conocidos ni tasas de alucinación; al ser un modelo OCR, el riesgo principal son errores de transcripción en imágenes degradadas, mitigables con las puntuaciones de confianza.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio tiene un tamaño de 0.0 GB en el Hub y 17 descargas en el momento de la consulta; conviene verificar la integridad de los pesos antes de desplegar en producción.
- No se publican requisitos de hardware ni latencias, por lo que el dimensionamiento debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_safetensors
- Repositorio GitHub del proyecto: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Colección Cyrillic OCR en Hugging Face: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscrito HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio original de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio de RapidOCR: https://github.com/RapidAI/RapidOCR
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Variante ONNX small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
- Variante PaddlePaddle small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
