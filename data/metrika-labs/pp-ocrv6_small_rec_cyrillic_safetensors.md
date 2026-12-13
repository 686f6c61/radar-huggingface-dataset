# metrika-labs/PP-OCRv6_small_rec_cyrillic_safetensors

## Resumen

PP-OCRv6_small_rec_cyrillic_safetensors es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, desarrollado por Metrika Labs como un ajuste fino (finetune) del reconocimiento de texto PP-OCRv6_small_rec de PaddlePaddle. Resuelve el problema del reconocimiento de texto impreso y manuscrito en ruso, kazajo, bielorruso, ucraniano y otras lenguas que emplean el alfabeto cirílico, un nicho escasamente cubierto por los OCR genéricos de propósito general.

El modelo es deliberadamente pequeño: 3.131.796 parámetros totales, lo que lo sitúa en la categoría de modelos ultraligeros aptos para inferencia en CPU. Se distribuye en formato safetensors y se integra en el ecosistema PaddleOCR, con la opción de exportarse a ONNX para su uso con RapidOCR. Está entrenado sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales e imágenes sintéticas.

Su relevancia actual radica en la combinación de tres factores: cobertura multilingüe cirílica amplia (más de una decena de idiomas declarados), licencia Apache 2.0 permisiva para uso comercial y un tamaño que permite despliegue masivo en entornos con recursos limitados. La versión "small" del modelo base ofrece un equilibrio entre precisión y velocidad, situándose entre las variantes tiny y medium de la familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR (PP-OCRv6_small_rec); arquitectura interna no detallada en la información disponible |
| Parámetros totales | 3.131.796 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantización | No disponible en la información proporcionada; se ofrece variante ONNX para CPU |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otros idiomas con alfabeto cirílico según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también disponible en ONNX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de PaddlePaddle/PP-OCRv6_small_rec, un reconocedor de texto de la familia PP-OCRv6 de PaddlePaddle. La arquitectura interna concreta (tipo de backbone, módulo de atención, etc.) no se detalla en la información proporcionada; la model card lo describe como un modelo ligero de reconocimiento de texto orientado a velocidad. El pipeline de uso combina un detector de texto (PP-OCRv6_small_det) con este reconocedor, ambos orquestados a través de PaddleOCR.

El entrenamiento se realizó sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos de documentos reales e imágenes sintéticas. Según la model card, el modelo maneja bien el texto impreso en todos los idiomas declarados, mientras que el soporte de escritura manuscrita se limita al ruso, con buen rendimiento en caligrafía clara pero con posibles errores en cursiva o escritura poco legible. No se especifica en la información disponible si se emplearon técnicas de RLHF, DPO ni detalles sobre la composición exacta del dataset.

## Capacidades

- Reconocimiento de texto impreso en cirílico para ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís, mongol y otras lenguas cirílicas.
- Reconocimiento de texto manuscrito, limitado actualmente al ruso y con mejor rendimiento en escritura clara que en cursiva.
- Salida de texto con puntuación de confianza (score) por línea reconocida.
- Integración con el pipeline completo de detección y reconocimiento de PaddleOCR.
- Exportación a ONNX para inferencia rápida en CPU mediante RapidOCR.
- Procesamiento de imágenes de documentos con distorsiones, defectos de impresión y baja calidad, según los benchmarks del autor.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puro de imagen a texto.

## Casos de uso

- Digitalización de archivos y documentos históricos en cirílico: el modelo reconoce texto impreso en ruso, ucraniano, búlgaro y otras lenguas, lo que permite convertir escaneos de bibliotecas y hemerotecas en texto indexable sin depender de servicios en la nube.
- Procesamiento masivo de facturas y formularios en ruso o kazajo: con solo 3,1 millones de parámetros, puede ejecutarse en CPU a gran escala dentro de un pipeline de PaddleOCR, extrayendo líneas de texto con su score de confianza para validación posterior.
- Extracción de texto en aplicaciones móviles o de escritorio: la variante ONNX permite inferencia local en dispositivos sin GPU, útil para apps de escaneo de documentos en regiones de habla cirílica.
- Enriquecimiento de corpus para entrenamiento de modelos de lenguaje: el modelo puede transcribir grandes volúmenes de documentos escaneados en cirílico para construir datasets de texto, aprovechando su licencia Apache 2.0.
- Automatización de archivo y gestión documental en administraciones públicas de países cirílicos: reconocimiento de documentos oficiales impresos con distorsiones o defectos de impresión, donde el modelo declara buen rendimiento en benchmarks exigentes.
- Reconocimiento de matrículas, carteles y señalética en ruso: al ser un reconocedor de líneas de texto, puede combinarse con un detector para leer texto en imágenes de escenas, aunque su orientación principal es documento escaneado.
- Digitalización de notas manuscritas en ruso: con las limitaciones indicadas (mejor en escritura clara), puede emplearse para transcribir apuntes o formularios rellenados a mano.

## Benchmarks y rendimiento

La model card incluye gráficas de benchmarks (benchmark multilingüe cirílico y benchmark en ruso) y menciona el dataset ru-ocr-benchmark-hard, pero no se proporcionan cifras numéricas en la información textual disponible. El único dato concreto es un ejemplo cualitativo de reconocimiento: para la imagen de muestra, PP-OCRv6 Small obtiene la transcripción "Мир меняется быстро" con score 0,98.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (3,1 millones de parámetros); en la práctica, la huella es mínima y el cuello de botella suele ser el detector de texto del pipeline, no el reconocedor.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; una RTX 4090, A100 o H100 lo ejecutan con holgura, pero no son necesarias. El modelo está pensado para CPU.
- Cabe en cualquier GPU de consumo, e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: PaddleOCR con backend PaddlePaddle (recomendado para GPU) o RapidOCR con ONNX (recomendado para CPU).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que las variantes ONNX están optimizadas para inferencia rápida en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas cirílicos | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| PP-OCRv6_small_rec_cyrillic (este) | 3.131.796 | Sí, amplio (ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn...) | safetensors, ONNX | Apache 2.0 | OCR cirílico ligero |
| PP-OCRv6_medium_rec_cyrillic (Metrika Labs) | No disponible | Sí, amplio | PaddlePaddle, ONNX | Apache 2.0 | OCR cirílico, mayor precisión |
| PP-OCRv6_tiny_rec_cyrillic (Metrika Labs) | No disponible | Sí, amplio | PaddlePaddle, ONNX | Apache 2.0 | OCR cirílico, menor latencia |
| PaddlePaddle/PP-OCRv6_small_rec (base) | No disponible | No específico de cirílico | PaddlePaddle | Apache 2.0 | OCR genérico multilingüe |

La comparativa se limita a la propia familia PP-OCRv6 de Metrika Labs y al modelo base de PaddlePaddle, ya que no se dispone de datos de benchmarks numéricos frente a alternativas externas como Tesseract o EasyOCR en la información proporcionada.

## Limitaciones y advertencias

- El soporte de escritura manuscrita se limita al ruso; en otros idiomas cirílicos solo se garantiza texto impreso.
- El reconocimiento de cursiva o escritura poco legible puede producir errores, según advierte la propia model card.
- Es un modelo de reconocimiento de líneas de texto: requiere un detector previo (por ejemplo, PP-OCRv6_small_det) para funcionar sobre documentos completos.
- No dispone de capacidades de razonamiento, tool calling ni comprensión semántica; su única salida es texto transcrito con score.
- Riesgo de alucinación inherente a los modelos OCR: puede generar caracteres plausibles en regiones de imagen borrosas o corruptas, por lo que se recomienda usar el score de confianza para filtrar.
- La lista de idiomas de la model card incluye más lenguas (macedonio, bashkir, osetio, chuvasio, checheno, yakuto, avar) que las declaradas en los metadatos del repositorio; conviene validar el rendimiento en cada idioma antes de producción.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece garantía alguna por parte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_safetensors
- Repositorio GitHub del proyecto: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Colección Cyrillic OCR en Hugging Face: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de escritura manuscrita HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio original de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio de RapidOCR: https://github.com/RapidAI/RapidOCR
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Variante ONNX para CPU: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
