# metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx

## Resumen

PP-OCRv6 Tiny Cyrillic ONNX es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto cirilico, publicado por Metrika Labs como adaptacion del reconocimiento de PP-OCRv6 de PaddlePaddle. Se distribuye en formato ONNX para inferencia rapida en CPU mediante RapidOCR, y esta pensado para integrarse en pipelines de deteccion mas reconocimiento sobre documentos escaneados reales.

El modelo resuelve el reconocimiento de lineas de texto en once idiomas que emplean el alfabeto cirilico (ruso, kazajo, bielorruso, uzbeco, tayiko, ucraniano, bulgaro, serbio, tatar, kirguis y mongol, entre otros), un nicho mal cubierto por los reconocedores genericos entrenados principalmente en latin e ingles. La variante "tiny" prioriza velocidad y bajo coste computacional frente a la "medium", a costa de una precision algo menor en imagenes degradadas.

Se entreno sobre 27 millones de ejemplos de texto impreso y manuscrito procedentes de escaneos reales e imagenes sinteticas. Es relevante para digitalizacion documental masiva en entornos de habla rusa y de Asia Central, donde el despliegue en CPU sin GPU dedicada es un requisito habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto de PP-OCRv6 (CNN + capa de secuencia), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen normalizada a 3x48x640 (alto 48, ancho 640) |
| Tipos de cuantizacion | no disponible (el repo publica pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otros idiomas en cirilico segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero `inference.onnx`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de texto de la familia PP-OCRv6 de PaddlePaddle, reentrenado por Metrika Labs para el alfabeto cirilico. La arquitectura sigue el esquema de los reconocedores PP-OCR: un extractor de caracteristicas convolucional que procesa la imagen de entrada normalizada (3 canales, 48 de alto, 640 de ancho) y una cabeza de secuencia que produce la transcripcion caracter a caracter. El modelo base es `PaddlePaddle/PP-OCRv6_tiny_rec` y esta exportado a ONNX para su ejecucion con ONNX Runtime.

El entrenamiento se realizo sobre 27 millones de ejemplos de texto impreso y manuscrito, combinando escaneos de documentos reales con imagenes sinteticas, lo que aporta robustez frente a distorsiones, defectos de impresion y baja calidad de imagen. La model card no detalla el numero exacto de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo OCR de este tipo). Como innovacion practica destaca la disponibilidad de pesos ONNX que permiten inferencia en CPU con RapidOCR, ademas de la version PaddlePaddle para GPU.

## Capacidades

- Reconocimiento de texto impreso en once idiomas cirilicos: ruso, kazajo, bielorruso, uzbeco, tayiko, ucraniano, bulgaro, serbio, tatar, kirguis y mongol, ademas de otros idiomas que usan cirilico (macedonio, bashkir, osetio, chuvasio, checheno, yacuto, avar).
- Reconocimiento de texto manuscrito, actualmente solo en ruso; lee bien la escritura clara pero puede fallar con cursiva o trazos poco legibles.
- Robustez frente a distorsiones, defectos de impresion y escaneos de baja calidad.
- Salida de texto con puntuacion de confianza por linea reconocida.
- Integracion en pipeline completo de deteccion mas reconocimiento mediante RapidOCR.
- Ejecucion en CPU con ONNX Runtime; soporte opcional de aceleracion en GPU NVIDIA (onnxruntime-gpu) y en GPU AMD o Intel (onnxruntime-directml).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente image-to-text.

## Casos de uso

- Digitalizacion masiva de archivos y expedientes en ruso y lenguas de Asia Central: el modelo reconoce lineas de texto sobre escaneos reales con defectos de impresion, lo que permite extraer texto indexable de fondos documentales sin GPU dedicada.
- Procesamiento de facturas y documentos administrativos en cirilico: combinado con el detector PP-OCRv6, se integra en un pipeline que localiza y transcribe campos de texto en entornos de back office con CPU.
- Extraccion de texto de imagenes en aplicaciones moviles o de escritorio: al distribuirse en ONNX y ejecutarse con RapidOCR, puede embeberse en aplicaciones sin dependencia de servicios en la nube.
- Reconocimiento de matricula o rotulacion en paises de habla rusa: la robustez ante distorsiones y baja calidad lo hace adecuado para leer texto en fotografias tomadas en condiciones no controladas.
- Digitalizacion de manuscritos en ruso: aunque limitado a escritura clara, cubre la transcripcion de formularios y notas manuscritas legibles en procesos de archivo.
- Preprocesado para pipelines de NLP: la salida de texto con puntuacion de confianza permite alimentar sistemas de busqueda, clasificacion o traduccion con texto extraido de documentos escaneados.
- Procesamiento por lotes en servidores sin GPU: la variante tiny reduce el coste computacional, lo que la hace adecuada para tareas de OCR de gran volumen donde la latencia por linea no es critica.

## Benchmarks y rendimiento

La model card incluye graficas de rendimiento (benchmark multilingue cirilico y benchmark en ruso) sobre el dataset [ru-ocr-benchmark-hard](https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard), pero no se proporcionan los valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo tiny en ONNX esta disenado para ejecucion en CPU y su huella de memoria es reducida.
- GPU recomendadas: no se especifican; la model card menciona soporte opcional mediante onnxruntime-gpu (NVIDIA) y onnxruntime-directml (AMD e Intel).
- Cabe en GPU de consumo: si, al estar orientado a CPU y disponer de aceleracion opcional por GPU; no se detallan modelos concretos.
- Opciones de despliegue: RapidOCR con ONNX Runtime (CPU, CUDA o DirectML), PaddleOCR (version PaddlePaddle para GPU) y descarga de pesos via huggingface_hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PP-OCRv6 Tiny Cyrillic ONNX (este) | no disponible | imagen 3x48x640 | 11 idiomas cirilicos | Apache 2.0 | ONNX |
| PP-OCRv6 Medium Cyrillic (Metrika Labs) | no disponible | imagen 3x48x640 | 11 idiomas cirilicos | Apache 2.0 | PaddlePaddle / ONNX |
| PP-OCRv6 Tiny (PaddlePaddle, base) | no disponible | imagen 3x48x640 | principalmente latin e ingles | Apache 2.0 | PaddlePaddle / ONNX |

La variante medium del mismo autor ofrece mayor precision a costa de mas computo; la variante tiny prioriza velocidad. El modelo base de PaddlePaddle no esta especializado en cirilico, por lo que su cobertura de estos idiomas es inferior.

## Limitaciones y advertencias

- El reconocimiento de texto manuscrito solo esta soportado en ruso y funciona mal con cursiva o escritura poco legible.
- La variante tiny comete mas errores que la medium en imagenes dificiles; en el ejemplo de la model card transcribe "Мир" como "Мар" con puntuacion 0.8984 frente a 0.9989 de la medium.
- Es un modelo de reconocimiento de lineas de texto: requiere un detector previo (por ejemplo, el de PP-OCRv6) para procesar documentos completos.
- Riesgo de alucinacion: como todo modelo OCR, puede producir transcripciones incorrectas en texto degradado; conviene filtrar por la puntuacion de confianza.
- No se detallan sesgos conocidos ni la composicion exacta del dataset de entrenamiento, lo que limita la evaluacion de su comportamiento en dominios especificos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datasets de origen citados en la model card.
- La integracion con RapidOCR requiere ajustar manualmente la forma de imagen de reconocimiento (`rec_image_shape`), tal como muestra el ejemplo de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic_onnx
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Variante medium ONNX: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic_onnx
- Variante medium PaddlePaddle: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante tiny PaddlePaddle: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Coleccion Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de manuscritos HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
