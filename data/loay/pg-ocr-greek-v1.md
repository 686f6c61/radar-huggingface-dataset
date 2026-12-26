# loay/pg-ocr-greek-v1

## Resumen
PG-OCR Greek v1 es un modelo especializado en reconocimiento óptico de caracteres (OCR) para griego, publicado por el usuario loay dentro de la familia PG-OCR (Pretty Good OCR). El modelo está empaquetado exclusivamente como grafos ONNX para inferencia en CPU con `onnxruntime`, sin dependencia de PyTorch ni de GPU, y cubre tanto griego moderno monotónico como griego clásico politónico (`el` y `grc`), con un vocabulario de 484 clases que preserva respiraciones, acentos y diacríticos arcaicos.

El objetivo del proyecto es ofrecer OCR local, ligero y de alta precisión para digitalización de libros impresos, escaneos de archivo y documentos estructurados. Se distribuye en dos precisiones (INT8 de 21,59 MB y FP16 de 34,35 MB) con un total de aproximadamente 18 millones de parámetros, y se acompaña de un runtime compartido (`loay/pg-ocr-shared-v1`) que aporta detección de líneas, segmentación de layout, reconstrucción de orden de lectura, extracción de tablas a HTML y fórmulas en LaTeX.

Su relevancia inmediata radica en el rendimiento declarado en CPU pura: 0,00 % de CER mediano y 2,17 % de CER micro sobre 300 líneas del benchmark griego, con 69 ms por línea, frente a baselines abiertos como Kraken, OCRia-nano, Tesseract 5.5 y PaddleOCR PP-OCRv5. Incluye además un enrutador CPU-a-VLM basado en `page_flags` que clasifica páginas en unos 7 ms para derivar manuscritos o páginas difíciles a un VLM mayor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo neural de OCR con decodificación CTC (familia PG-OCR, "PG-OCR Greek v1"), exportado a ONNX para ejecución en CPU |
| Parámetros totales | Aproximadamente 18 M (`~18M` según la model card; también citado como "top 1B–5B" solo para VLMs alternativos, no para este modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto por línea; anchura dinámica de imagen hasta 2048 px, altura 80 px) |
| Tipos de cuantización | INT8 (`model_int8.onnx`, 21,59 MB) y FP16 (`model_fp16.onnx`, 34,35 MB) |
| Idiomas soportados | Griego moderno (`el`) y griego clásico/politónico (`grc`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), con `vocab.json` (484 clases) y `config.json` de arquitectura/decodificación |
| Clases de salida | 484 clases de caracteres (incluye diacríticos politónicos) |
| Biblioteca de inferencia | `onnxruntime` (sin PyTorch) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un lector de líneas OCR basado en una red neuronal de reconocimiento de texto con decodificación CTC, exportada a ONNX. La model card indica que la inferencia se realiza íntegramente con `onnxruntime` en CPU y que el archivo de configuración (`config.json`) contiene la arquitectura pura de inferencia y la configuración de decodificación. El vocabulario (`vocab.json`) define 484 clases de caracteres orientadas a griego monotónico y politónico.

No se detallan en la información disponible el número de tokens o páginas de entrenamiento, la composición del dataset ni si hubo fases de ajuste por RLHF o DPO. Tampoco se describen innovaciones como decodificación especulativa o atención lineal; la especificidad técnica declarada se centra en la exportación ONNX para CPU, el soporte de anchura dinámica hasta 2048 px con altura 80 px, la salida estructurada de página completa en combinación con `loay/pg-ocr-shared-v1`, y el enrutador ligero `page_flags` (marcas `no_text`, `is_handwritten`, `hard_page_recommend_vlm`) con un coste aproximado de 7 ms por página.

## Capacidades
- Reconocimiento OCR de texto griego moderno monotónico y griego clásico politónico, preservando respiraciones, acentos y diacríticos.
- Salida de texto por línea con decodificación CTC y anchura de imagen dinámica de hasta 2048 px.
- Inferencia pura en CPU mediante `onnxruntime`, sin necesidad de GPU, CUDA ni PyTorch.
- Salida de página completa cuando se combina con `loay/pg-ocr-shared-v1`: detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas a HTML y fórmulas matemáticas en LaTeX.
- Enrutador CPU-a-VLM mediante `page_flags`: emite marcas de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en torno a 7 ms/página para derivar páginas manuscritas o muy complejas a un VLM.
- Soporte de API Python (`OnnxLineReader` en `pg_ocr.ctc_model`) y de CLI (`infer.py`) con modos `line` y `page`, y salida JSON estructurada con `page_flags` y latencia.
- No se declaran capacidades de generación de texto libre, razonamiento, tool calling, agentes ni visión general más allá del OCR y del layout facilitado por el runtime compartido.

## Casos de uso
- Digitalización de fondos bibliográficos griegos en archivo: el modelo procesa escaneos de libros impresos en CPU local y preserva diacríticos politónicos, lo que resulta adecuado para corpus clásicos y ediciones antiguas donde otros OCR pierden respiraciones y acentos.
- Digitalización de prensa y publicaciones griegas modernas: al cubrir griego monotónico con 484 clases y una latencia declarada de 69 ms por línea en CPU, permite lotes masivos en servidores sin GPU.
- Extracción de tablas de documentos administrativos u hojas de cálculo impresas en griego: combinado con `loay/pg-ocr-shared-v1`, devuelve HTML de tablas y reconstruye el orden de lectura de la página.
- Procesamiento de documentos con fórmulas matemáticas en griego: el runtime compartido aporta extracción de fórmulas en LaTeX, útil en materiales académicos y técnicos.
- Filtrado automático de páginas en pipelines de digitalización: las marcas `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) permiten descartar láminas en blanco y derivar solo el 5–10 % de páginas más difíciles a un VLM, reduciendo coste de cómputo.
- OCR embebido en entornos sin GPU: por su tamaño (21,59 MB en INT8 y 34,35 MB en FP16) y su dependencia exclusiva de `onnxruntime`, puede integrarse en estaciones de trabajo, servidores modestos o contenedores ligeros.
- Enrutado híbrido CPU/VLM en pipelines de archivo: las páginas marcadas como manuscritas o `hard_page_recommend_vlm` se escalan a un VLM mayor mientras el resto se procesa localmente con PG-OCR Greek v1.

## Benchmarks y rendimiento
Datos publicados en la model card para el benchmark griego de 300 líneas, en ejecución CPU:

| Benchmark | Modelo / motor | CER relativo mediano ↓ | CER relativo micro/medio ↓ | CER estricto ↓ | Notas / velocidad |
|---|---|---:|---:|---:|---|
| Griego (n=300 líneas) | PG-OCR Greek v1 (INT8, CPU) | 0,00 % | 2,17 % | 2,33 % | 8,61 % WER; 69 ms/línea |
| Griego (n=300 líneas) | `kraken-ppocrv6-medium` (CPU) | 3,23 % | 15,49 % | — | 2,31 s/línea |
| Griego (n=300 líneas) | `OCRia-nano-1.5.2` (CPU) | 12,22 % | 16,79 % | 16,64 % | 55,8 % WER |
| Griego (n=300 líneas) | `Tesseract-5.5.0` (CPU) | 5,88 % | 18,73 % | 20,29 % | 44,4 % WER |
| Griego (n=300 líneas) | `PaddleOCR PP-OCRv5` (ONNX CPU) | 15,54 % | 19,98 % | 21,06 % | 61,4 % WER |

La model card afirma además que el error micro es 7 veces menor que en los baselines abiertos de CPU incluidos en la comparativa. No se han publicado otros benchmarks (como MMLU o HumanEval) porque el modelo no es un LLM generalista.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo está diseñado para inferencia exclusiva en CPU con `onnxruntime` (sin CUDA ni GPU).
- Tamaño en disco: 21,59 MB (`model_int8.onnx`) y 34,35 MB (`model_fp16.onnx`), más `vocab.json` y `config.json` de pocos KB.
- CPU: funciona en CPU estándar; la API Python permite configurar `num_threads` (por ejemplo, 4 hilos en los ejemplos de la model card).
- GPU recomendadas: no se requieren. La model card menciona que VLMs de 1B–5B en GPU pueden superar a modelos CTC de CPU en páginas gravemente degradadas, pero no se recomienda GPU para este modelo.
- Despliegue: `onnxruntime` (Python), CLI `infer.py` y API `OnnxLineReader`; el runtime compartido `loay/pg-ocr-shared-v1` se localiza por `--shared-dir`, variable de entorno `PG_OCR_SHARED_DIR`, directorio hermano `../pg-ocr-shared-v1` o descarga automática vía `huggingface_hub`.
- Latencia declarada: 69 ms por línea en INT8 CPU (benchmark de 300 líneas) y aproximadamente 7 ms por página para la emisión de `page_flags`. No se detalla throughput agregado por página completa ni hardware exacto de medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | Rendimiento griego (CER micro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Greek v1 (INT8, CPU) | ~18 M | Línea y página (vía runtime compartido) | 2,17 % | Apache-2.0 | Hugging Face, ONNX, CPU |
| Kraken `ppocrv6-medium` (CPU) | No disponible | Línea/página | 15,49 % | No disponible en la información | No disponible |
| OCRia-nano-1.5.2 (CPU) | No disponible | Línea/página | 16,79 % | No disponible en la información | No disponible |
| Tesseract 5.5.0 (CPU) | No disponible (motor clásico) | Página | 18,73 % | No disponible en la información | No disponible |
| PaddleOCR PP-OCRv5 (ONNX CPU) | No disponible | Página | 19,98 % | No disponible en la información | No disponible |

Nota: los datos de comparativa proceden del benchmark griego de 300 líneas publicado en la model card; no hay otros modelos griegos comparados en la información disponible.

## Limitaciones y advertencias
- Enfoque en impreso y archivo: la model card indica explícitamente que el modelo está pensado para libros impresos, escaneos de archivo y documentos estructurados de oficina, y que no está destinado a escritura cursiva libre.
- Manuscritos y páginas muy dañadas: para manuscritos, revistas ornamentadas o texto con tinta perdida se recomienda usar las marcas `page_flags` del runtime compartido para escalar esas páginas a un VLM; la model card reconoce que VLMs de 1B–5B en GPU pueden superar a modelos CTC de CPU en páginas gravemente degradadas.
- Riesgo de errores en páginas complejas: aunque el CER micro sea bajo en el benchmark, páginas con layout complejo, tablas o fórmulas dependen del runtime compartido `pg-ocr-shared-v1`; el modelo por sí solo es un lector de líneas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo de OCR entrenado sobre datos de impresión griega, su precisión puede degradarse ante tipografías no representadas o idiomas distintos del griego (`el`/`grc`).
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con atribución y sin garantías; no se especifican restricciones adicionales.
- Estado del proyecto: es un proyecto personal independiente de loay, con 0 descargas y 0 likes en el momento de los metadatos consultados; conviene validar el modelo sobre el dominio propio antes de producción.
- Datos no disponibles: no se detallan el dataset de entrenamiento, la composición lingüística, los métodos de ajuste (RLHF/DPO), ni benchmarks de latencia sobre hardware concreto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-greek-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección OCR completa: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
