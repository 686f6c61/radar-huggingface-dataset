# metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx

## Resumen

PP-OCRv6_small_rec_cyrillic_onnx es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto cirilico, publicado por Metrika Labs como un fine-tuning del reconocimiento de PP-OCRv6 de PaddlePaddle. El modelo toma recortes de lineas de texto (imagenes) y devuelve la cadena de caracteres reconocida, formando la segunda etapa de un pipeline OCR clasico de deteccion mas reconocimiento. Su interes principal radica en que cubre un conjunto amplio de lenguas que usan el alfabeto cirilico (ruso, kazajo, ucraniano, bulgaro, serbio, entre otras) con un modelo ligero y exportado a ONNX para inferencia rapida en CPU.

La variante "small" se situa en el punto medio de la familia (tiny, small, medium) y se distribuye exclusivamente en formato ONNX, lo que permite desplegarla con RapidOCR y onnxruntime sin depender de PaddlePaddle. El modelo fue entrenado sobre 27 millones de ejemplos de texto impreso y manuscrito procedentes de escaneos reales e imagenes sinteticas, segun la model card del autor.

Se trata de un modelo de vision por computador de tipo image-to-text, no de un modelo de lenguaje: no genera texto libre ni razona, sino que transcribe el contenido de una imagen de linea de texto. Su licencia Apache 2.0 y su tamano contenido lo hacen adecuado para pipelines de digitalizacion documental en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto PP-OCRv6 (vision, image-to-text); arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen con forma 3x48x640 (alto 48, ancho 640) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y, segun la model card, macedonio, bashkir, osetio, chuvasio, checheno, yacuto, avar y otras lenguas cirilicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`inference.onnx`) |

## Arquitectura y entrenamiento

El modelo es la etapa de reconocimiento (rec) de la familia PP-OCRv6 de PaddlePaddle, una linea de modelos ligeros de OCR disenados para velocidad. La arquitectura interna concreta (tipo de backbone, cabeza de decodificacion CTC o attention) no se detalla en la informacion disponible; la model card solo indica que es un modelo de reconocimiento de texto y que la entrada se normaliza a una imagen de 3x48x640. El autor no publica el numero de parametros ni el desglose de capas.

Segun la model card, Metrika Labs entreno el modelo sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos reales de documentos e imagenes sinteticas. No se documentan en la informacion disponible detalles sobre el uso de RLHF, DPO ni sobre la composicion exacta del dataset. La version actual soporta escritura manuscrita unicamente en ruso; el resto de lenguas estan orientadas a texto impreso.

## Capacidades

- Reconocimiento de texto impreso en multiples lenguas cirilicas (ruso, kazajo, bielorruso, uzbeco, tayiko, ucraniano, bulgaro, serbio, tatar, kirguis, mongol y otras).
- Reconocimiento de escritura manuscrita en ruso (la model card advierte que lee bien la letra clara pero puede fallar con cursiva o escritura poco legible).
- Funciona como etapa de reconocimiento dentro de un pipeline OCR completo junto a un modelo de deteccion (por ejemplo, la deteccion estandar de PP-OCRv6 via RapidOCR).
- Inferencia en CPU mediante ONNX Runtime y RapidOCR, con soporte opcional de aceleracion por GPU (CUDA para NVIDIA, DirectML para AMD/Intel).
- Devuelve, junto al texto, una puntuacion de confianza por linea reconocida.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo puro de transcripcion imagen-a-texto.

## Casos de uso

- Digitalizacion de documentos en ruso y otras lenguas cirilicas: el modelo transcribe lineas de texto de escaneos de contratos, facturas o formularios, integrandose tras una etapa de deteccion de cajas de texto.
- Procesamiento por lotes en servidores sin GPU: al distribuirse en ONNX y ejecutarse con onnxruntime en CPU, permite digitalizar grandes volumenes de documentos en infraestructura convencional.
- Extraccion de texto en aplicaciones de movil o escritorio: su tamano ligero (variante small) y el formato ONNX facilitan el despliegue en entornos con recursos limitados.
- Archivado y busqueda documental: convertir imagenes de archivos historicos o administrativos en texto indexable para motores de busqueda internos.
- Digitalizacion de documentos en lenguas minoritarias cirilicas (kazajo, tatar, kirguis, mongol, etc.), donde otros modelos OCR genericos rinden peor por falta de cobertura.
- Lectura de notas manuscritas en ruso: transcripcion asistida de formularios o apuntes con letra clara, con la advertencia de que la cursiva puede degradar la precision.
- Preprocesamiento para pipelines de NLP: generar texto a partir de imagenes para alimentar etapas posteriores de analisis (clasificacion, extraccion de entidades) sobre corpus en ruso.

## Benchmarks y rendimiento

La model card incluye graficas de resultados en benchmarks de OCR cirilico y ruso (con distorsiones, defectos de impresion e imagenes de baja calidad), pero los valores numericos no estan disponibles en el texto proporcionado. El autor publica el conjunto de evaluacion en ruso `metrika-labs/ru-ocr-benchmark-hard`.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ligero de reconocimiento y distribuirse en ONNX para CPU, el consumo de memoria es reducido, aunque no se publican cifras.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona soporte de CUDA (NVIDIA) y DirectML (AMD/Intel) a traves de onnxruntime.
- Cabe en GPU de consumo: previsiblemente si, dado el caracter ligero de la familia PP-OCRv6 y su ejecucion por defecto en CPU, aunque no se confirma con cifras.
- Opciones de despliegue: RapidOCR con onnxruntime (CPU), onnxruntime-gpu (CUDA) u onnxruntime-directml (AMD/Intel); tambien PaddleOCR para las variantes no ONNX de la familia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas cirilicos | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_small_rec_cyrillic_onnx (este) | no disponible | Amplia cobertura (ru, kk, uk, bg, sr, etc.) | ONNX | Apache 2.0 | Variante small, orientada a CPU |
| PP-OCRv6_tiny_rec_cyrillic (Metrika Labs) | no disponible | Misma familia | PaddlePaddle / ONNX | Apache 2.0 | Mas rapido, menor precision (ejemplo de la model card: error en una palabra) |
| PP-OCRv6_medium_rec_cyrillic (Metrika Labs) | no disponible | Misma familia | PaddlePaddle / ONNX | Apache 2.0 | Mayor precision, mayor coste computacional |
| PP-OCRv6_small_rec (PaddlePaddle, base) | no disponible | Cobertura original del modelo base | PaddlePaddle | Apache 2.0 | Modelo base sin el fine-tuning cirilico de Metrika Labs |

## Limitaciones y advertencias

- El reconocimiento de escritura manuscrita solo esta soportado en ruso; en el resto de lenguas el modelo esta pensado para texto impreso.
- La propia model card advierte de errores con cursiva o escritura poco legible incluso en ruso.
- Es un modelo de transcripcion, no de comprension: no corrige errores gramaticales ni interpreta el contenido; los fallos de reconocimiento se propagan al texto de salida.
- No se documentan sesgos especificos, pero al entrenarse sobre escaneos reales y datos sinteticos puede tener menor rendimiento en dominios no representados (fuentes tipograficas inusuales, ruido extremo, documentos degradados).
- El rendimiento depende de la etapa de deteccion previa: cajas de texto mal recortadas degradan el reconocimiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de origen (por ejemplo, HWR200) si se redistribuyen datos derivados.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion en produccion.
- No se publican cifras de parametros, latencia ni benchmarks numericos, lo que dificulta una evaluacion cuantitativa previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
- Coleccion Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Repositorio GitHub de Metrika Labs: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Dataset de benchmark en ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset de escritura manuscrita HWR200: https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
