# metrika-labs/PP-OCRv6_medium_rec_cyrillic

## Resumen

PP-OCRv6_medium_rec_cyrillic es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un fine-tuning del reconocimiento de texto de PaddleOCR (PP-OCRv6_medium_rec). Resuelve el problema de la baja cobertura del cirílico en los modelos OCR genéricos, ofreciendo reconocimiento de alta calidad tanto para texto impreso como manuscrito en ruso y otras diez lenguas que emplean el alfabeto cirílico.

El modelo forma parte de una familia de tres tamaños (tiny, small y medium) publicada por Metrika Labs, y se distribuye en dos variantes: pesos nativos de PaddlePaddle para inferencia en GPU y una versión ONNX optimizada para CPU a través de RapidOCR. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja su naturaleza ligera y su orientación a despliegues de producción con requisitos de latencia ajustados.

Es relevante ahora porque cubre un hueco importante en el ecosistema OCR open source: la mayoría de los modelos punteros están optimizados para latín, chino o inglés, mientras que el cirílico —presente en decenas de millones de documentos, escaneos administrativos y formularios— queda relegado a soluciones comerciales. Con licencia Apache 2.0 y entrenamiento sobre 27 millones de ejemplos, el modelo permite integrar OCR cirílico en pipelines propios sin coste de licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto de PP-OCRv6 (familia PaddleOCR), orientada a image-to-text |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de reconocimiento de líneas de texto, no generativo) |
| Tipos de cuantización | No disponible (existe variante ONNX para CPU; no se detallan cuantizaciones) |
| Idiomas soportados | Ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, macedonio, tártaro, kirguís, mongol, bashkir, osetio, chuvasio, checheno, yakuto, avar y otras lenguas con alfabeto cirílico |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle (nativo) y ONNX (variante separada para CPU) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de la familia PP-OCRv6 de PaddlePaddle, pensado para la etapa de reconocimiento dentro de un pipeline OCR completo (detección de cajas de texto más reconocimiento del contenido). No es un transformer generativo ni un modelo de lenguaje: procesa recortes de líneas de texto y devuelve la transcripción junto con una puntuación de confianza. El checkpoint base es `PaddlePaddle/PP-OCRv6_medium_rec`, sobre el que Metrika Labs aplica un fine-tuning específico para cirílico.

El entrenamiento se realizó con 27 millones de ejemplos variados de texto impreso y manuscrito, procedentes de escaneos reales de documentos e imágenes sintéticas. Esta combinación busca robustez frente a distorsiones, defectos de impresión y baja calidad de imagen, que son los escenarios donde los OCR genéricos fallan con más frecuencia. La model card no detalla la composición exacta del dataset, el número de tokens (no aplica en este tipo de modelo) ni si se emplearon técnicas de aumento específicas más allá de la mención a datos sintéticos.

Como innovación práctica destacable, la model card incluye un ajuste del preprocesado de redimensionado (`resize_norm_img`) para adaptar la relación de aspecto de las líneas de texto al formato esperado por el reconocedor, lo que mejora la transcripción de documentos con proporciones no estándar. El modelo solo soporta escritura manuscrita en ruso; el resto de lenguas se cubren en formato impreso.

## Capacidades

- Reconocimiento de texto impreso en once lenguas cirílicas declaradas (ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, macedonio, tártaro, kirguís, mongol y otras).
- Reconocimiento de texto manuscrito en ruso, con buen rendimiento en escritura clara y errores esperables en cursiva o caligrafía poco legible.
- Salida de transcripción acompañada de puntuación de confianza por línea, útil para filtrado y control de calidad.
- Integración con el pipeline completo de PaddleOCR (detección, clasificación de orientación y reconocimiento).
- Variante ONNX para inferencia rápida en CPU mediante RapidOCR.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto libre: es un modelo discriminativo de image-to-text.
- No dispone de modo thinking, visión general, audio ni capacidades de agente.

## Casos de uso

- Digitalización de archivos administrativos en ruso y otras lenguas cirílicas: el modelo transcribe líneas de documentos escaneados y devuelve confianza por línea, lo que permite marcar para revisión manual las transcripciones dudosas en lugar de revisar todo el lote.
- Extracción de datos de formularios y facturas: combinado con la detección de PP-OCRv6, se pueden aislar campos y transcribir su contenido en pipelines de ingesta documental, con la ventaja de que el modelo está entrenado específicamente sobre escaneos reales con defectos de impresión.
- Procesamiento de correspondencia y expedientes en organismos públicos de países de la CEI y los Balcanes: el soporte de kazajo, uzbeko, serbio, búlgaro y ucraniano permite cubrir corpus multilingües con un único modelo en lugar de encadenar varios OCR por idioma.
- Digitalización de manuscritos rusos en archivos históricos o personales: aunque limitado a escritura clara, el modelo puede acelerar la transcripción asistida de documentos manuscritos en ruso, dejando la revisión humana para los casos de cursiva compleja.
- Indexación y búsqueda full-text sobre corpus escaneados: la transcripción alimenta motores de búsqueda o bases de datos documentales; el tamaño reducido del modelo (0,1 GB) permite ejecutarlo en lote sobre volúmenes grandes sin coste de GPU.
- Despliegue en entornos sin GPU: la variante ONNX con RapidOCR está pensada explícitamente para CPU, lo que habilita OCR cirílico en servidores modestos, contenedores ligeros o dispositivos de borde donde no hay acelerador disponible.
- Preprocesado para pipelines de NLP posteriores: la salida del OCR puede alimentar clasificadores, extractores de entidades o sistemas de resumen sobre documentos en cirílico, actuando como primera etapa de un pipeline más amplio.

## Benchmarks y rendimiento

La model card incluye gráficas de resultados sobre benchmarks de OCR cirílico y ruso (conjuntos con distorsiones, defectos de impresión e imágenes de baja calidad), pero no publica los valores numéricos en texto. Los datos de referencia están en las imágenes `benchmark-cyrillic.png` y `benchmark-russian.png` del repositorio de GitHub, y el benchmark ruso es público en el dataset `metrika-labs/ru-ocr-benchmark-hard`.

| Benchmark | Resultado | Notas |
|---|---|---|
| Benchmark cirílico multilingüe | No disponible en texto (solo gráfica) | Incluye distorsiones, defectos de impresión y baja calidad |
| Benchmark ruso (ru-ocr-benchmark-hard) | No disponible en texto (solo gráfica) | Dataset público de evaluación |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (0,1 GB) sugiere un modelo muy ligero que cabe holgadamente en cualquier GPU consumer, pero no se publican cifras exactas de memoria.
- GPU recomendadas: cualquier GPU con soporte de PaddlePaddle; por el tamaño del modelo, tarjetas de gama media o incluso integradas son suficientes. No se especifican modelos concretos.
- GPU consumer: sí, con alta probabilidad cabe en cualquier GPU consumer moderna e incluso en hardware modesto, dado el tamaño del checkpoint; no hay cifras oficiales de VRAM.
- Despliegue: PaddleOCR con PaddlePaddle en GPU (recomendado por el autor para GPU) y RapidOCR con ONNX en CPU (recomendado para CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor solo indica que la variante ONNX está optimizada para inferencia rápida en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas cirílicos | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_medium_rec_cyrillic (este) | OCR de reconocimiento, fine-tuning | Sí, 11+ lenguas declaradas | Apache 2.0 | PaddlePaddle, ONNX | Entrenado sobre 27 M de ejemplos; manuscrito solo en ruso |
| PP-OCRv6_medium_rec (base) | OCR de reconocimiento | Cobertura cirílica limitada (modelo genérico) | Apache 2.0 | PaddlePaddle | Modelo original de PaddlePaddle sin fine-tuning cirílico |
| PP-OCRv6_small_rec_cyrillic / tiny | OCR de reconocimiento | Sí | Apache 2.0 | PaddlePaddle, ONNX | Variantes de menor tamaño de la misma familia, para menor latencia |
| Tesseract (ruso) | OCR clásico | Sí (ruso y otros) | Apache 2.0 | Propio | Motor tradicional, no basado en deep learning; sin datos comparativos publicados aquí |

No se dispone de comparativas numéricas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El manuscrito solo está soportado en ruso y funciona bien con escritura clara; la cursiva o caligrafía poco legible produce errores.
- Es un modelo de reconocimiento de líneas, no un OCR completo por sí solo: requiere un detector de texto (por ejemplo, PP-OCRv6_medium_det) para funcionar sobre documentos.
- No es un modelo generativo: no razona, no responde preguntas ni ejecuta herramientas; cualquier expectativa de ese tipo es un mal uso.
- Los benchmarks publicados son gráficas sin valores numéricos en texto, lo que dificulta la comparación rigurosa con alternativas.
- No se detalla la composición del dataset de entrenamiento ni posibles sesgos por dominio (tipo de documento, fuente, calidad de escaneo), por lo que el rendimiento en dominios muy distintos a los de entrenamiento es incierto.
- La lista de idiomas de la model card incluye más lenguas que los tags de Hugging Face (que listan once); la cobertura real por lengua no está cuantificada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de las dependencias (PaddleOCR, PaddlePaddle, RapidOCR) en el despliegue final.
- La fecha de creación del repositorio (2026) y el volumen de descargas (223) indican un modelo reciente y con poca validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Colección Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Variante ONNX medium: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
- Variante tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
