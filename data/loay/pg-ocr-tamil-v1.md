# loay/pg-ocr-tamil-v1

## Resumen

PG-OCR Tamil v1 es un modelo de OCR (reconocimiento óptico de caracteres) para documentos y libros impresos en tamil, desarrollado por el usuario loay dentro de la familia PG-OCR (Pretty Good OCR). Se distribuye como modelo ONNX de unos 18 millones de parámetros y 21,52 MB en cuantización INT8, diseñado para ejecutarse íntegramente en CPU con `onnxruntime`, sin PyTorch ni GPU.

El modelo resuelve la digitalización de texto impreso en tamil, un idioma con relativamente pocos recursos en OCR, con un enfoque en velocidad y precisión sobre escaneos de archivo y documentos estructurados. Se empareja con el runtime compartido `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas LaTeX, además de un router CPU-to-VLM basado en `page_flags`.

Es relevante ahora porque demuestra que un modelo CTC compacto de ~18 M de parámetros puede superar en precisión y velocidad a Tesseract, PaddleOCR PP-OCRv5 y OCRia-nano en tamil sobre CPU pura, con un CER mediano del 0,85 % y 0,83 s por página. La arquitectura es de tipo CTC sobre características de línea (decodificación CTC, 297 clases), con anchura dinámica de hasta 2048 px y altura de entrada de 80 px; el tamaño de contexto no aplica porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR de líneas basado en CTC (image-to-text), entrada H=80 px, anchura dinámica hasta 2048 px, 297 clases |
| Parametros totales | ~18 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión/OCR, no de lenguaje) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,52 MB) y FP16 (`model_fp16.onnx`, 34,22 MB) |
| Idiomas soportados | Tamil (`ta`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnxruntime`), con `vocab.json` (297 clases) y `config.json` |

## Arquitectura y entrenamiento

PG-OCR Tamil v1 es un lector de líneas OCR que combina un extractor de características visuales con una cabeza de decodificación CTC sobre un vocabulario de 297 clases. Las entradas son recortes de línea con altura fija de 80 px y anchura dinámica de hasta 2048 px, lo que permite procesar líneas de longitud variable sin recortes agresivos. El modelo se distribuye en dos precisiones: INT8 (recomendada por defecto para CPU) y FP16 para flujos sensibles a la precisión.

El despliegue se completa con `loay/pg-ocr-shared-v1` (versión 2.0.0), que realiza detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas a HTML y reconocimiento de fórmulas matemáticas en LaTeX. La model card no detalla el número de tokens, la composición del dataset ni si hubo entrenamiento con RLHF o DPO; el entrenamiento es supervisado sobre imágenes de líneas con transcripciones y decodificación CTC. El runtime compartido emite además indicadores `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por página, lo que permite enrutar páginas difíciles a un VLM.

## Capacidades

- OCR de texto impreso en tamil sobre libros, escaneos de archivo y documentos estructurados.
- Decodificación CTC de recortes de línea (`--mode line`) y de página completa (`--mode page`).
- Salida estructurada en Markdown, con tablas en HTML y fórmulas matemáticas en LaTeX cuando se usa junto con `loay/pg-ocr-shared-v1`.
- Salida JSON opcional con `page_flags` y métricas de latencia (`--output-json`).
- Detección de páginas en blanco (`no_text`) y de páginas manuscritas o complejas (`is_handwritten`, `hard_page_recommend_vlm`) en ~7 ms por página.
- Ejecución en CPU sin GPU ni PyTorch, mediante `onnxruntime`.
- API de Python (`pg_ocr.ctc_model.OnnxLineReader`) e interfaz de línea de comandos (`infer.py`).
- No soporta otros idiomas distintos del tamil, ni multimodalidad general de VLM (no hay razonamiento, generación libre ni diálogo).

## Casos de uso

- Digitalización de archivo de libros impresos en tamil: se procesan páginas completas con `--mode page` y el runtime compartido reconstruye líneas, layout y orden de lectura; el CER mediano del 0,85 % y el coste de 0,83 s por página en CPU lo hacen viable para colecciones grandes sin infraestructura GPU.
- Extracción de tablas de informes y formularios en tamil: el pipeline convierte tablas a HTML con un TEDS de 47,42 sobre DocAtlas-Bench, útil para migrar documentos administrativos a formatos estructurados.
- OCR de bajo coste en servidores sin GPU: al requerir solo `onnxruntime` y un modelo INT8 de 21,52 MB, se puede desplegar en contenedores CPU, instancias económicas de nube o equipos de escritorio.
- Enrutado selectivo a VLM: los indicadores `page_flags` permiten descartar páginas en blanco y enviar solo un 5–10 % de páginas manuscritas o muy complejas a un modelo VLM mayor, reduciendo el coste computacional total.
- Preservación de fórmulas y documentos técnicos: el runtime compartido extrae fórmulas en LaTeX, aplicable a libros de texto y publicaciones científicas antiguas en tamil.
- Digitalización en el borde (edge) o en entornos aislados: el tamaño reducido y la ausencia de dependencias pesadas permiten ejecutar la inferencia en equipos modestos o sin conexión.
- Complemento en pipelines de reconocimiento de documentos (RAG documental): la salida Markdown/JSON se puede indexar directamente en sistemas de búsqueda o bases vectoriales sobre fondos archivísticos en tamil.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (sin verificación independiente).

| Benchmark | Modelo / motor | CER rel. mediano | CER rel. micro/media | CER estricto | Notas |
|---|---|---:|---:|---:|---|
| Tamil (`n=80p`) | PG-OCR Tamil v1 (INT8, CPU) | 0,85 % | 4,76 % | 5,27 % | 13,1 % WER · 0,83 s/pg |
| Tamil (`n=80p`) | OCRia-nano-1.5.2 (CPU) | 1,48 % | 7,10 % | 7,74 % | 16,7 % WER · 1,55 s/pg |
| Tamil (`n=80p`) | Tesseract-5.5.0 (CPU) | 1,38 % | 10,29 % | 11,38 % | 27,7 % WER · 1,02 s/pg |
| Tamil (`n=80p`) | PaddleOCR PP-OCRv5 (ONNX CPU) | 4,77 % | 13,38 % | 14,67 % | 44,3 % WER · 3,68 s/pg |

| Benchmark público (con `pg-ocr-shared-v1` v2.0.0) | Split | Métricas oficiales | PG-OCR Tamil v1 (CPU) |
|---|---|---|---|
| `ahmedheakl/DocAtlas-Bench` | Tamil | Text Edit / RO Edit / Table TEDS / Overall | Text 0,267 · RO 0,051 · TEDS 47,42 · Overall 60,34 |

## Requisitos de hardware

- Inferencia en CPU con `onnxruntime`; no requiere GPU ni PyTorch.
- Huella de memoria baja: el modelo INT8 ocupa 21,52 MB y el FP16 34,22 MB; el consumo total depende de la resolución de página y del pipeline de layout compartido.
- Cabe con holgura en cualquier GPU de consumo y en CPU de portátil o servidor; no se publican requisitos específicos de VRAM.
- Opciones de despliegue documentadas: `onnxruntime` (CPU), CLI `infer.py` y API de Python. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y rendimiento: 0,83 s/página en CPU (INT8) y ~7 ms/página para el cálculo de `page_flags`, según el autor. El throughput exacto depende del número de hilos configurado (`num_threads` en la API).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Precisión en tamil (CER rel. mediano) | Velocidad CPU | Licencia |
|---|---|---:|---:|---:|---|
| PG-OCR Tamil v1 | OCR CTC ONNX, CPU | ~18 M (INT8: 21,52 MB) | 0,85 % | 0,83 s/pg | Apache-2.0 |
| OCRia-nano-1.5.2 | OCR CPU | No disponible | 1,48 % | 1,55 s/pg | No disponible |
| Tesseract-5.5.0 | OCR clásico CPU | No disponible | 1,38 % | 1,02 s/pg | No disponible |
| PaddleOCR PP-OCRv5 | OCR ONNX CPU | No disponible | 4,77 % | 3,68 s/pg | No disponible |

Comparativa centrada en los motores incluidos en los benchmarks del autor; no se dispone de datos de otros modelos de OCR en tamil (por ejemplo, VLMs) en la información proporcionada.

## Limitaciones y advertencias

- Orientado a texto impreso y escaneos de archivo; no está pensado para escritura cursiva libre ni manuscritos.
- Solo cubre el idioma tamil (`ta`); no reconoce otros idiomas.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- Existen modelos VLM en GPU de 1B–5B parámetros que pueden superar a modelos CTC en CPU sobre páginas muy difíciles; para esos casos se recomienda el enrutado a VLM mediante `page_flags`.
- El rendimiento en páginas muy complejas (revistas ornamentadas, texto dañado) requiere validación previa en el conjunto objetivo.
- Licencia Apache-2.0: uso comercial permitido con atribución y aviso de cambios; conviene revisar las condiciones de los modelos y datasets de terceros usados en el pipeline (`pg-ocr-shared-v1`, DocAtlas-Bench).
- La extracción de tablas (TEDS 47,42) y la edición de texto (0,267) en DocAtlas-Bench indican margen de mejora en la estructura de tablas.
- El modelo no genera texto libre ni mantiene contexto conversacional; su uso es estrictamente OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-tamil-v1
- Runtime compartido PG-OCR: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe PG-OCR: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset de benchmarks DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
