# metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx

## Resumen

PP-OCRv6 Medium Cyrillic ONNX es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico, publicado por Metrika Labs como adaptación del reconocedor PP-OCRv6_medium_rec de PaddlePaddle. Se distribuye en formato ONNX para inferencia rápida en CPU mediante RapidOCR y está pensado para leer texto impreso y manuscrito en ruso, kazajo, bielorruso, uzbeko, tayiko, ucraniano, búlgaro, serbio, tártaro, kirguís y mongol, entre otras lenguas que emplean el alfabeto cirílico.

El modelo es un reconocedor de líneas de texto (image-to-text): recibe un recorte de imagen ya detectado y devuelve la cadena de caracteres junto con una puntuación de confianza. No incluye el detector; para un pipeline completo se combina con el detector estándar de PP-OCRv6. Su relevancia actual radica en cubrir el hueco de OCR cirílico de calidad en entornos sin GPU, donde las alternativas multilingües genéricas rinden peor sobre alfabeto cirílico.

Metrika Labs entrenó la familia sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales e imágenes sintéticas. El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR de PaddleOCR (PP-OCRv6, red convolucional para reconocimiento de lineas de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen con forma 3x48x640 (alto 48 px, ancho hasta 640 px) |
| Tipos de cuantizacion | no disponible (el repo distribuido es ONNX; el modelo base tiene una variante cuantizada) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (la model card menciona ademas mk, ba, os, cv, ce, sah, av y otras lenguas cirilicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inference.onnx); el modelo base esta en formato PaddlePaddle |
| Tamano del repositorio | ~0,1 GB |
| Entrada | Imagen RGB normalizada, 3x48x640 |
| Salida | Secuencia de texto y puntuacion de confianza por linea |

## Arquitectura y entrenamiento

Se trata de un reconocedor de texto de la familia PP-OCRv6 de PaddlePaddle, una red convolucional diseñada para convertir recortes de lineas de texto en secuencias de caracteres. La variante "medium" es el punto intermedio de la familia (frente a "tiny"), y en este repositorio se ha exportado a ONNX para ejecutarse con ONNX Runtime a traves de RapidOCR. La entrada se normaliza a 3x48x640 y la salida es una secuencia decodificada con su confianza.

El entrenamiento lo realizo Metrika Labs sobre 27 millones de ejemplos de texto impreso y manuscrito, combinando escaneos reales de documentos e imagenes sinteticas. La model card no detalla el numero exacto de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles. El modelo base es PaddlePaddle/PP-OCRv6_medium_rec, sobre el que se ha especializado el reconocimiento al alfabeto cirilico. El soporte de escritura manuscrita se limita actualmente al ruso.

## Capacidades

- Reconocimiento de texto impreso en alfabeto cirilico para once idiomas declarados y otras lenguas cirilicas adicionales.
- Lectura de escritura manuscrita en ruso (funciona bien con caligrafia clara, con errores en cursiva o trazos poco legibles).
- Salida de texto con puntuacion de confianza por linea, util para filtrar resultados de baja calidad.
- Inferencia en CPU mediante ONNX Runtime y RapidOCR, con soporte opcional de CUDA y DirectML.
- Integracion en pipelines OCR completos junto al detector estandar de PP-OCRv6.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puro de image-to-text.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de documentos en ruso y otras lenguas cirilicas: el modelo reconoce lineas de texto de escaneos reales, por lo que encaja en flujos de conversion de PDF e imagenes a texto indexable.
- Procesamiento de facturas y formularios: combinado con el detector de PP-OCRv6, permite extraer campos de documentos administrativos en ruso o kazajo y validar la confianza de cada linea antes de pasarla a un sistema de extraccion estructurada.
- Archivo y preservacion documental: bibliotecas y archivos con fondos en cirilico pueden aplicar OCR masivo en CPU sin depender de GPUs, gracias a su tamano reducido y al formato ONNX.
- Atencion al cliente con documentos adjuntos: integrado en un backend, permite leer capturas o fotos de documentos enviadas por usuarios en ruso y devolver el texto al sistema de gestion.
- Digitalizacion de manuscritos rusos: para notas y formularios escritos a mano con caligrafia clara, el modelo ofrece reconocimiento directo, con la advertencia de que la cursiva puede generar errores.
- Procesamiento en el borde o en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU, es adecuado para entornos con recursos limitados o para despliegues en contenedores ligeros.
- Enriquecimiento de datasets: puede usarse para transcribir automaticamente imagenes cirilicas y generar corpus de entrenamiento o evaluacion para otros modelos.

## Benchmarks y rendimiento

La model card incluye graficos de resultados sobre benchmarks de OCR cirilico y ruso (con distorsiones, defectos de impresion e imagenes de baja calidad), pero no publica los valores numericos en la informacion disponible. El unico dato concreto es un ejemplo cualitativo: para la imagen de muestra, PP-OCRv6 Medium obtiene "Мир меняется быстро" con puntuacion 0,9989, frente a "Мар меняется быстро" con 0,8984 de la variante Tiny.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio pesa unos 0,1 GB, por lo que la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (por ejemplo RTX 3060, RTX 4090, A100, H100) o GPU AMD/Intel via DirectML; el modelo esta optimizado principalmente para CPU.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: RapidOCR con ONNX Runtime (CPU), onnxruntime-gpu (NVIDIA), onnxruntime-directml (AMD/Intel); la variante PaddlePaddle se ejecuta con PaddleOCR.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo ligero de reconocimiento de lineas, se espera un coste bajo por linea en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 Medium Cyrillic ONNX (este) | Reconocedor OCR PP-OCRv6 medium, ONNX | Cirilico (11+ idiomas) | Imagen 3x48x640 | Apache 2.0 | Hugging Face |
| PP-OCRv6 Tiny Cyrillic ONNX | Reconocedor OCR PP-OCRv6 tiny, ONNX | Cirilico | Imagen 3x48x640 | Apache 2.0 (segun repo hermano) | Hugging Face |
| PP-OCRv6 Medium Cyrillic (PaddlePaddle) | Reconocedor OCR PP-OCRv6 medium, formato Paddle | Cirilico | Imagen 3x48x640 | Apache 2.0 | Hugging Face |
| PP-OCRv6_medium_rec (base) | Reconocedor OCR PP-OCRv6 medium original | Multilingue generico | Imagen 3x48x640 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros desarrolladores (por ejemplo, Tesseract o TrOCR) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El manuscrito solo esta soportado en ruso; en otras lenguas cirilicas el reconocimiento se limita a texto impreso.
- La escritura cursiva o poco legible puede producir errores incluso en ruso.
- Es un reconocedor de lineas: requiere un detector previo (por ejemplo, el de PP-OCRv6) para procesar documentos completos.
- No se han publicado datos detallados sobre sesgos del modelo; al entrenarse con escaneos y datos sinteticos, puede tener peor rendimiento en dominios muy alejados (fuentes decorativas, ruido extremo, imagenes de baja resolucion).
- Riesgo de alucinacion en OCR: el modelo puede producir caracteres plausibles en zonas ilegibles; conviene usar la puntuacion de confianza para filtrar.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y verificar las condiciones del modelo base PaddlePaddle/PP-OCRv6_medium_rec.
- El repositorio no incluye el detector ni utilidades de preprocesado; el ejemplo de uso requiere ajustes manuales en RapidOCR (redimensionado personalizado).
- No apto para tareas de generacion de texto, razonamiento o agentes; su unica funcion es transcribir imagenes de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Coleccion Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Variante Tiny ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Variante Medium PaddlePaddle: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
