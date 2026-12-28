# Mahasamut-Lab/phukradueng-ocr-th

## Resumen

Phu Kradueng OCR (ภูกระดึง) es un sistema de reconocimiento óptico de caracteres (OCR) para documentos impresos en tailandés e inglés, desarrollado por Mahasamut Lab y publicado en Hugging Face bajo el identificador `Mahasamut-Lab/phukradueng-ocr-th`. Recibe su nombre de la meseta de Phu Kradueng, en la provincia tailandesa de Loei, y durante su desarrollo se denominó SiamGlyph. No es un modelo de lenguaje ni un modelo visión-lenguaje: se compone de un detector de texto y un reconocedor de líneas exportados en ONNX, por lo que no admite instrucciones en lenguaje natural ni funciona con la librería `transformers`.

Su relevancia radica en que ofrece OCR en tailandés ejecutable íntegramente en CPU, sin GPU, con tres tamaños de reconocedor (63 MB, 8,2 MB y 2,6 MB) y un rendimiento que, según la model card, supera a alternativas como AksonOCR-Lite, OpenThai OCR Text, PP-OCRv5 Thai, EasyOCR y Tesseract en la mayoría de los conjuntos de prueba evaluados. En el benchmark OpenThaiOCR-Bench (415 páginas) registra una tasa de error de caracteres del 11,53 % con el modelo `accurate`, frente al 14,77 % de AksonOCR-Lite y el 28,77 % de Tesseract.

El repositorio ocupa 0,7 GB y la licencia es CC BY-SA 4.0, lo que condiciona el uso comercial. El modelo fue creado y actualizado el 28 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de OCR en dos etapas: detector de texto y reconocedor de líneas en ONNX (no es un transformer generativo ni un VLM) |
| Parametros totales | No disponible de forma agregada; el reconocedor varía entre 2,6 y 63 MB según la variante, y los modelos de layout suman 329 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de secuencia textual); procesa páginas completas, líneas o regiones recortadas |
| Tipos de cuantizacion | No disponible; el artefacto distribuido es ONNX y no se documentan cuantizaciones específicas |
| Idiomas soportados | Tailandés (`th`) e inglés (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime; no carga con `transformers`) |

## Arquitectura y entrenamiento

El modelo es un sistema OCR clásico de dos etapas compuesto por un detector de texto y un reconocedor de líneas, ambos exportados a ONNX y ejecutados con ONNX Runtime. Para el procesamiento de páginas completas se añaden modelos de layout de 329 MB, y la opción `--flatten` incorpora dos modelos adicionales (`dewarp_grid.onnx` y `dewarp_mask.onnx`, 293 MB) para descurvar páginas fotografiadas o inclinadas. Se ofrecen tres reconocedores de distinto tamaño orientados a precisión o velocidad: `accurate` (63 MB), `balanced` (8,2 MB) y `fast` (2,6 MB).

La model card no detalla la arquitectura interna de las redes, el número de tokens de entrenamiento ni la composición exacta del dataset. Sí menciona que el entrenamiento utilizó imágenes del conjunto TEMS (letreros, etiquetas y menús) y que, para esa prueba, se realizó una evaluación adicional eliminando líneas de test parecidas a las de entrenamiento. La card también indica que la evaluación se hizo con el mismo código para todos los sistemas y que las versiones de los modelos se fijaron sobre datos de desarrollo antes de ejecutar las pruebas.

## Capacidades

- Reconocimiento de texto impreso en tailandés e inglés en documentos, páginas de libro y PDF.
- Detección de layout de página y lectura línea a línea (`--lines`) para recibos, campos individuales y líneas recortadas.
- Corrección de perspectiva y curvatura en páginas fotografiadas (`--flatten`).
- Salida en texto plano o en JSON (un objeto por página con `--json`).
- Procesamiento local y sin conexión tras la primera descarga, con los archivos del usuario almacenados en su máquina.
- Inferencia exclusivamente en CPU, con tiempos de 2 a 8 segundos por página completa o 0,3 segundos con `--lines`.
- No dispone de tool calling, generación de texto libre, razonamiento multi-paso ni capacidades de agentes.

## Casos de uso

- Digitalización de documentos legales y libros antiguos: el modelo está entrenado para tipografías antiguas y sellos tenues; en la página de ejemplo de 1939 obtiene un 9,3 % de error de página frente al 40,1 % de Tesseract, lo que lo hace útil para archivística.
- Automatización de recibos y gastos: con `--lines` lee recibos línea por línea sin modelo de layout en 0,3 segundos por página, adecuado para pipelines de contabilidad que procesan grandes volúmenes en CPU.
- Extracción de datos de carteles, etiquetas y menús: en TEMS obtiene un 0,84 % de error con `accurate`, por lo que es apropiado para inventario y catálogo a partir de fotografías.
- Subtitulado de vídeo en tailandés: con un 2,45 % de error en subtítulos de vídeo tailandeses (620 muestras) puede alimentar sistemas de transcripción y traducción de vídeo.
- Procesamiento de facturas y páginas contables: con un 14,11 % de error en Netra (páginas de contabilidad sintéticas) es viable para extracción semi-automática con revisión humana.
- Despliegue en entornos sin GPU y con privacidad elevada: al funcionar en CPU y de forma offline, encaja en administraciones públicas, hospitales o entornos industriales que no pueden enviar documentos a servicios en la nube.
- Aplicaciones móviles o de escritorio integradas: los reconocedores `fast` (2,6 MB) y `balanced` (8,2 MB) permiten empaquetar OCR en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Tasa de error de caracteres en porcentaje; menor es mejor. Todos los sistemas fueron evaluados con el mismo código.

| Test set | Items | accurate | balanced | fast | AksonOCR-Lite | OpenThai OCR Text | PP-OCRv5 Thai | EasyOCR | Tesseract |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OpenThaiOCR-Bench, documentos | 415 | **11,53** | 11,71 | 12,09 | 14,77 | 17,91 | 21,31 | 29,73 | 28,77 |
| ThaiOCRBench, página completa | 197 | **8,62** | 8,81 | 9,17 | 9,80 | 18,25 | 19,71 | 32,81 | 24,28 |
| ThaiOCRBench, texto en caja marcada | 206 | **7,79** | 8,90 | 10,80 | 10,36 | 27,67 | 20,05 | 28,30 | 47,66 |
| Netra, páginas de contabilidad (sintético) | 120 | **14,11** | 14,18 | 14,33 | 19,49 | 16,00 | 16,40 | 36,54 | 32,83 |
| MDPBench Thai, mayoritariamente fotos de página | 160 | 34,42 | 34,51 | 35,22 | **33,43** | 44,11 | 40,03 | 63,99 | 61,82 |
| Líneas de recibo, grandes (sintético) | 904 | **4,05** | 4,13 | 5,54 | 4,62 | 11,47 | 7,51 | 12,99 | 10,44 |
| Líneas de recibo, pequeñas (sintético) | 358 | **2,67** | 3,60 | 5,09 | 7,17 | 11,78 | 7,32 | 10,36 | 14,64 |
| Letreros, etiquetas, menús (TEMS)* | 514 | **0,84** | 1,37 | 2,40 | 2,49 | 11,79 | 3,87 | 20,42 | 16,74 |
| Subtítulos de vídeo en tailandés | 620 | **2,45** | 2,70 | 3,78 | 4,89 | 16,29 | 6,61 | 7,92 | 27,97 |
| Subtítulos de vídeo en inglés | 620 | 1,80 | 1,71 | 2,07 | 1,78 | 4,11 | **1,57** | 40,37 | 2,80 |

\* El autor advierte que se entrenó con otras imágenes de la misma colección TEMS, por lo que existe ventaja en ese conjunto. Al eliminar líneas de test parecidas a las de entrenamiento, `accurate` obtiene 0,85 frente a 2,40 de AksonOCR-Lite.

Bootstrap pareado con intervalo de confianza del 95 % sobre los diez conjuntos (mejor / sin diferencia clara / peor):

| | AksonOCR-Lite | OpenThai | PP-OCRv5 Thai | EasyOCR | Tesseract |
|---|---:|---:|---:|---:|---:|
| accurate | 7 / 3 / 0 | 10 / 0 / 0 | 9 / 0 / 1 | 10 / 0 / 0 | 10 / 0 / 0 |
| balanced | 7 / 3 / 0 | 10 / 0 / 0 | 9 / 1 / 0 | 10 / 0 / 0 | 10 / 0 / 0 |
| fast | 4 / 4 / 2 | 10 / 0 / 0 | 9 / 0 / 1 | 10 / 0 / 0 | 10 / 0 / 0 |

## Requisitos de hardware

- Solo CPU: el modelo está diseñado para funcionar sin GPU mediante ONNX Runtime.
- Memoria en disco y caché: 340 a 410 MB para páginas completas, 5 a 65 MB con `--lines` y 293 MB adicionales con `--flatten`.
- Tiempos por página en Apple M4 con 4 hilos: 7,5 segundos con `accurate`, 3,3 segundos con `balanced`, 2,3 segundos con `fast` y 0,3 segundos con `fast --lines`. AksonOCR-Lite tarda 2,3 segundos en las mismas páginas.
- GPU recomendadas: no aplica; no se documenta soporte para CUDA ni aceleración por GPU.
- Despliegue: paquete Python `phukradueng_ocr-1.0.0-py3-none-any.whl` instalado con `pip`, con CLI (`phukradueng page.jpg file.pdf --model accurate`) y API Python (`phukradueng.load(...)`).
- Descarga de modelos desde el repositorio de Hugging Face en el primer uso, con caché local que permite trabajar después sin conexión.
- Herramienta de evaluación local incluida (`try.py`), que levanta una interfaz web en `http://127.0.0.1:8765`.
- Latencia y throughput documentados únicamente para M4 con 4 hilos; no se ofrecen datos de otras plataformas ni servidores.

## Comparativa con modelos similares

| Modelo | Reconocedor / tamaño | Tasa de error en OpenThaiOCR-Bench (documentos) | Tiempo por página | Licencia / disponibilidad |
|---|---|---|---|---|
| Phu Kradueng OCR `accurate` | 63 MB (+ 329 MB de layout) | 11,53 % | 7,5 s en M4 CPU | CC BY-SA 4.0 |
| AksonOCR-Lite | No disponible en la información | 14,77 % | 2,3 s en M4 CPU | No disponible |
| OpenThai OCR Text | No disponible | 17,91 % | No disponible | No disponible |
| PP-OCRv5 Thai | No disponible | 21,31 % | No disponible | No disponible |
| EasyOCR | No disponible | 29,73 % | No disponible | No disponible |
| Tesseract | No disponible | 28,77 % | No disponible | No disponible |

En el conjunto de fotos de página MDPBench Thai, AksonOCR-Lite supera ligeramente a Phu Kradueng (33,43 % frente a 34,42 %), y en subtítulos de vídeo en inglés PP-OCRv5 Thai obtiene el mejor resultado (1,57 % frente a 1,80 %). El detalle de tamaños, licencias y disponibilidad de los modelos de comparación no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce texto impreso; no está pensado para escritura manuscrita (la model card no menciona soporte para manuscritos).
- Restringido a tailandés e inglés; otros idiomas no están soportados.
- No es un modelo generativo ni un VLM: no admite prompts, no genera respuestas y no puede cargarse con `transformers`.
- Rendimiento sensiblemente peor en fotografías de página (34,42 % en MDPBench Thai) y en páginas contables sintéticas (14,11 %) que en documentos escaneados o subtítulos.
- Ventaja declarada en TEMS por coincidencia del entrenamiento con la colección; el propio autor aconseja interpretar ese resultado con cautela.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede limitar su uso en productos comerciales cerrados.
- Sesgos conocidos no documentados explícitamente; al ser un sistema de OCR, los errores se traducen en caracteres incorrectos o sustituciones que conviene revisar en contextos jurídicos o contables.
- Riesgo de errores en tipografías antiguas, sellos y fondos con ruido, como ilustra el ejemplo de la página de 1939, donde se introduce texto espurio.
- Repositorio sin descargas ni valoraciones en el momento de la consulta: ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mahasamut-Lab/phukradueng-ocr-th
- Model card en tailandés (referenciada como `README_th.md` en el repositorio)
- Repositorio de distribución del paquete Python: https://huggingface.co/Mahasamut-Lab/phukradueng-ocr-th/resolve/main/dist/phukradueng_ocr-1.0.0-py3-none-any.whl
- Fuente del ejemplo de página: https://th.wikisource.org (CC BY-SA 4.0)
