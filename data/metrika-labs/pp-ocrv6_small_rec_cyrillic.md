# metrika-labs/PP-OCRv6_small_rec_cyrillic

## Resumen

PP-OCRv6_small_rec_cyrillic es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un fine-tuning del modelo base PaddlePaddle/PP-OCRv6_small_rec. Forma parte de una familia de modelos de reconocimiento de texto ligeros y rápidos de PaddlePaddle, orientados a la transcripción de texto impreso y manuscrito en imágenes de documentos reales. El modelo resuelve el problema de la baja cobertura de OCR de calidad para lenguas cirílicas distintas del ruso, cubriendo idiomas como kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol, entre otros.

La relevancia de este modelo radica en su entrenamiento sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos de documentos reales e imágenes sintéticas, con especial énfasis en condiciones difíciles como distorsiones, defectos de impresión e imágenes de baja calidad. Se distribuye bajo licencia Apache 2.0 y está disponible tanto en formato PaddlePaddle para inferencia en GPU como en formato ONNX para inferencia rápida en CPU mediante RapidOCR.

El modelo se presenta en tres variantes de tamaño (Tiny, Small y Medium), siendo esta la variante Small, que ofrece un equilibrio entre precisión y coste computacional. La versión actual soporta texto manuscrito únicamente en ruso, con buen rendimiento en escritura clara pero con posibles errores en cursiva o escritura poco legible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR (PP-OCRv6), basada en CNN + capa de secuencia para decodificación CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas de texto, no de contexto largo) |
| Tipos de cuantizacion | no disponible (existe variante ONNX para CPU; no se detallan cuantizaciones) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otras lenguas cirílicas como macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar) |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle (nativo); variante ONNX disponible en repositorio separado |
| Tamano del repositorio | 0.0 GB (no disponible con precisión) |
| Modelo base | PaddlePaddle/PP-OCRv6_small_rec |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de reconocimiento de texto de la familia PP-OCRv6 de PaddlePaddle, diseñada para ser ligera y rápida. Se trata de un modelo de reconocimiento de líneas de texto que combina un extractor de características convolucional con una capa de secuencia y decodificación CTC para producir la transcripción de caracteres. No es un modelo de lenguaje generativo ni un transformer de contexto largo, sino un reconocedor especializado en image-to-text.

El entrenamiento se realizó mediante fine-tuning del modelo base PaddlePaddle/PP-OCRv6_small_rec sobre 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos de documentos reales e imágenes sintéticas. El conjunto de entrenamiento incluye condiciones adversas como distorsiones, defectos de impresión y baja calidad de imagen, lo que refuerza la robustez del modelo en escenarios reales. No se detalla en la información disponible si se emplearon técnicas de RLHF, DPO u otras optimizaciones posteriores, ni la composición exacta del dataset por idioma.

## Capacidades

- Reconocimiento de texto impreso en cirílico para múltiples lenguas (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol y otras).
- Reconocimiento de texto manuscrito en ruso (escritura clara; puede fallar en cursiva o escritura poco legible).
- Transcripción de líneas de texto en imágenes de documentos, con puntuación de confianza por línea (rec_scores).
- Funcionamiento robusto ante distorsiones, defectos de impresión y baja calidad de imagen.
- Integración con el pipeline completo de PaddleOCR (detección + reconocimiento) mediante la API de PaddleOCR.
- Disponibilidad en formato ONNX para inferencia rápida en CPU con RapidOCR.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step; es un modelo puramente de OCR.
- No dispone de modo thinking, visión general, audio ni capacidades generativas.

## Casos de uso

- Digitalización de archivos y documentos históricos en cirílico: el modelo transcribe líneas de texto de escaneos de baja calidad, lo que permite convertir fondos documentales en texto buscable sin necesidad de reintroducir manualmente el contenido.
- Procesamiento de facturas y documentos administrativos en ruso y lenguas de Asia Central: al integrarse en el pipeline de PaddleOCR con detección de texto, permite extraer campos de documentos escaneados en entornos de back office.
- OCR en dispositivos de borde o servidores sin GPU: la variante ONNX con RapidOCR permite ejecutar el reconocimiento en CPU con latencia baja, adecuada para aplicaciones móviles o servicios con recursos limitados.
- Extracción de texto de imágenes en aplicaciones de accesibilidad: el modelo puede transcribir texto cirílico presente en capturas de pantalla o fotografías para lectores de pantalla y herramientas de asistencia.
- Procesamiento de formularios manuscritos en ruso: permite leer escritura clara en formularios y encuestas, con puntuación de confianza para derivar casos dudosos a revisión humana.
- Indexación y búsqueda de contenido en repositorios multilingües de Asia Central y Europa del Este: al cubrir kazajo, uzbeko, tártaro, kirguís y otras lenguas, facilita la construcción de índices de texto searchable sobre corpus escaneados.
- Automatización de la digitalización de matrículas, carteles y señalización en países cirílicos: el reconocimiento de líneas cortas y claras encaja con la lectura de rótulos y placas en imágenes.

## Benchmarks y rendimiento

La model card menciona dos benchmarks visuales (un benchmark multilingüe cirílico y un benchmark en ruso) presentados como imágenes, pero no se proporcionan los valores numéricos en el texto disponible. El benchmark ruso se referencia como `metrika-labs/ru-ocr-benchmark-hard`. No se han publicado resultados numéricos de benchmarks en la información textual disponible.

| Benchmark | Resultado |
|---|---|
| Benchmark multilingüe cirílico (imagen) | no disponible en texto |
| Benchmark ruso `ru-ocr-benchmark-hard` (imagen) | no disponible en texto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al ser un modelo de reconocimiento ligero (variante Small), la huella de memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU compatible con PaddlePaddle-GPU; para producción, GPU de gama media o superior. No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; para CPU se recomienda la variante ONNX con RapidOCR.
- Opciones de despliegue: PaddleOCR (GPU, con `paddlepaddle-gpu`), RapidOCR con ONNX (CPU), y el pipeline completo de PaddleOCR con detección `PP-OCRv6_small_det`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas cirílicos | Manuscrito | Licencia | Formato |
|---|---|---|---|---|---|
| PP-OCRv6_small_rec_cyrillic (este) | OCR reconocimiento | Amplia cobertura cirílica | Solo ruso | Apache 2.0 | PaddlePaddle / ONNX |
| PP-OCRv6_medium_rec_cyrillic | OCR reconocimiento | Amplia cobertura cirílica | Solo ruso | Apache 2.0 | PaddlePaddle / ONNX |
| PP-OCRv6_tiny_rec_cyrillic | OCR reconocimiento | Amplia cobertura cirílica | Solo ruso | Apache 2.0 | PaddlePaddle / ONNX |
| PaddleOCR PP-OCRv6 base (sin fine-tuning cirílico) | OCR reconocimiento | Limitada | no disponible | Apache 2.0 | PaddlePaddle |

La comparativa se limita a la propia familia de modelos de Metrika Labs y al modelo base de PaddlePaddle, ya que no se dispone de datos de benchmarks numéricos frente a alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- El soporte de texto manuscrito se limita al ruso; otras lenguas cirílicas solo se cubren en texto impreso.
- El reconocimiento de escritura cursiva o poco legible puede producir errores, incluso en ruso.
- No se dispone de métricas numéricas de benchmarks en el texto de la model card, por lo que la evaluación cuantitativa debe realizarse con el dataset `ru-ocr-benchmark-hard`.
- El modelo está diseñado para reconocimiento de líneas de texto; requiere un modelo de detección previo (por ejemplo, `PP-OCRv6_small_det`) para el pipeline completo.
- Posibles sesgos derivados de la composición del dataset de entrenamiento (27 millones de ejemplos), no detallada por idioma ni por dominio.
- Riesgo de alucinación bajo en tanto que es un modelo discriminativo de OCR, pero puede producir transcripciones incorrectas en imágenes de baja calidad o con caracteres ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datasets de origen (por ejemplo, HWR200) si se redistribuyen datos derivados.
- No apto para tareas generativas, razonamiento, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Variante ONNX Small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
- Variante Medium: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante Tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Dataset de benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset HWR200 (ejemplos de manuscrito): https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
