# metrika-labs/PP-OCRv6_tiny_rec_cyrillic

## Resumen

PP-OCRv6_tiny_rec_cyrillic es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino (fine-tuning) del modelo base PaddlePaddle/PP-OCRv6_tiny_rec. Se trata de la variante más ligera de una familia de tres modelos (tiny, small y medium) orientados a la transcripción de texto impreso y manuscrito en alfabeto cirílico, con especial énfasis en ruso.

El modelo resuelve el problema de la digitalización de documentos en lenguas cirílicas, un ámbito tradicionalmente menos cubierto por las herramientas OCR dominantes, centradas en alfabeto latino. Metrika Labs entrenó estos modelos sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales de documentos e imágenes sintéticas, lo que permite manejar distorsiones, defectos de impresión y capturas de baja calidad.

La relevancia actual del modelo radica en su tamaño reducido (variante "tiny"), que lo hace apto para inferencia rápida en CPU mediante ONNX/RapidOCR, y en su cobertura de once idiomas cirílicos declarados en la model card. Se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales. La información disponible no detalla el número exacto de parámetros ni la longitud de contexto, por lo que estos datos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento de texto de la familia PP-OCRv6, basado en PaddleOCR) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de línea de texto, no generativo) |
| Tipos de cuantización | No disponible (existe versión ONNX para CPU; cuantizaciones específicas no detalladas) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (además de mk, ba, os, cv, ce, sah, av según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PaddlePaddle (librería PaddleOCR); versión ONNX disponible en repositorio separado |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia PP-OCRv6 de PaddlePaddle, orientada al reconocimiento de texto. Se trata de un modelo de reconocimiento (rec) que opera sobre recortes de líneas de texto, no de un modelo generativo de lenguaje, por lo que conceptos como ventana de contexto o parámetros activos no aplican de la misma forma.

El entrenamiento se realizó mediante ajuste fino del modelo base PaddlePaddle/PP-OCRv6_tiny_rec sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos reales de documentos e imágenes sintéticas. El conjunto de datos incluye muestras con distorsiones, defectos de impresión y baja calidad de imagen. Parte de los ejemplos de escritura manuscrita provienen del dataset AntiplagiatCompany/HWR200. La model card no especifica si se emplearon técnicas de RLHF/DPO (no aplicables a este tipo de modelo) ni detalles sobre la composición exacta del dataset por idioma.

## Capacidades

- Reconocimiento de texto impreso en alfabeto cirílico para once idiomas declarados (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol), además de otros idiomas cirílicos mencionados en la model card (macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar).
- Reconocimiento de texto manuscrito, actualmente limitado al ruso; lee bien la escritura clara pero puede fallar con caligrafía cursiva o poco legible.
- Robustez ante distorsiones, defectos de impresión y capturas de baja calidad, según los benchmarks publicados por el autor.
- Integración en pipeline completo de OCR (detección + reconocimiento) mediante PaddleOCR, combinable con el modelo de detección PP-OCRv6_small_det.
- Inferencia en CPU mediante la versión ONNX con RapidOCR.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de image-to-text, no un modelo de lenguaje generativo.

## Casos de uso

- Digitalización de archivos y documentos administrativos en ruso y otras lenguas cirílicas: el modelo transcribe líneas de texto de escaneos reales, incluyendo documentos con defectos de impresión, integrándose en pipelines de PaddleOCR con detección previa de regiones de texto.
- Procesamiento de formularios y facturas en países de habla cirílica: al ser la variante tiny, permite procesar grandes volúmenes en CPU con bajo coste, extrayendo campos de texto para su posterior validación.
- Indexación y búsqueda de contenido en corpus escaneados: la transcripción de documentos permite construir índices de texto completo sobre archivos históricos o administrativos en ruso, kazajo, ucraniano, etc.
- Digitalización de manuscritos en ruso: para escritura clara, el modelo reconoce texto manuscrito, útil en la transcripción de notas o formularios rellenados a mano, con la advertencia de que la caligrafía cursiva puede generar errores.
- Aplicaciones móviles y de borde (edge): la versión ONNX con RapidOCR permite desplegar OCR cirílico en dispositivos con recursos limitados, sin GPU, para traducción o accesibilidad en tiempo real.
- Extracción de datos para pipelines de NLP: la salida de texto reconocido puede alimentar modelos de lenguaje o sistemas de análisis posteriores en entornos multilingües cirílicos.
- Automatización de la digitalización de bibliotecas y archivos nacionales: la cobertura de múltiples idiomas cirílicos permite abordar colecciones multilingües con un único modelo ligero.

## Benchmarks y rendimiento

La model card incluye gráficas de resultados en benchmarks de OCR para cirílico multilingüe y para ruso (ru-ocr-benchmark-hard), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado cifras concretas de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser la variante tiny, el consumo es reducido, pero no se especifican cifras.
- GPU recomendadas: no disponible; el autor recomienda PaddlePaddle con GPU para inferencia acelerada y la versión ONNX para CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de la variante tiny, aunque no se confirman requisitos concretos.
- Opciones de despliegue: PaddleOCR (con paddlepaddle-gpu para GPU), RapidOCR con ONNX para CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas cirílicos | Licencia | Formato |
|---|---|---|---|---|---|
| PP-OCRv6_tiny_rec_cyrillic (este) | No disponible | No aplica | 11+ | Apache 2.0 | PaddlePaddle / ONNX |
| PP-OCRv6_small_rec_cyrillic | No disponible | No aplica | 11+ | Apache 2.0 | PaddlePaddle / ONNX |
| PP-OCRv6_medium_rec_cyrillic | No disponible | No aplica | 11+ | Apache 2.0 | PaddlePaddle / ONNX |
| PaddlePaddle/PP-OCRv6_tiny_rec (base) | No disponible | No aplica | No especificado | No disponible | PaddlePaddle |

La comparativa se limita a las variantes de la misma familia publicadas por el autor; no se dispone de datos de rendimiento numérico ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El reconocimiento de texto manuscrito solo está soportado en ruso; en otros idiomas cirílicos el modelo está orientado a texto impreso.
- La escritura cursiva o poco legible puede producir errores de reconocimiento, según advierte el autor.
- Es un modelo de reconocimiento de líneas de texto, no un modelo generativo: no soporta razonamiento, tool calling ni conversación.
- No se detallan sesgos específicos, pero al entrenarse sobre escaneos reales puede reflejar las distribuciones de los documentos de origen (tipografías, calidades, dominios concretos).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de errores de transcripción en imágenes de baja calidad o con distorsiones severas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de origen (como HWR200) para usos derivados.
- No se especifican requisitos de hardware ni cifras de rendimiento, lo que dificulta dimensionar despliegues en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Versión ONNX tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Versión small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
- Versión medium: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
