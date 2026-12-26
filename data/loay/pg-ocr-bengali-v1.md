# loay/pg-ocr-bengali-v1

## Resumen

PG-OCR Bengali v1 es un modelo de OCR para texto impreso en bengalí (bangla) desarrollado por el usuario loay dentro de su familia de modelos PG-OCR (Pretty Good OCR). Se distribuye como modelo ONNX de inferencia pura sobre CPU, sin dependencias de PyTorch, CUDA ni GPU, con un peso de 21,54 MB en cuantización INT8 y un presupuesto de unos 18 millones de parámetros. Su objetivo es la digitalización de libros impresos, escaneos de archivo y documentos estructurados en bengalí con latencia sub-segundo por página (0,47 s/página en CPU).

El modelo es un lector de líneas basado en CTC que, combinado con el runtime compartido `loay/pg-ocr-shared-v1`, ofrece salida estructurada de página completa: detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas a HTML y fórmulas en LaTeX. Además emite indicadores de calidad de página (`page_flags`) en unos 7 ms/página que permiten enrutar automáticamente páginas manuscritas o especialmente degradadas a un VLM mayor.

Su relevancia actual radica en que cubre un idioma con poca oferta de OCR de calidad (bengalí, con un sistema de escritura complejo de conjuntos y matras) con un coste de despliegue mínimo: cabe en cualquier CPU y se integra en pipelines de archivo sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de líneas CTC en ONNX (reconocimiento de texto por líneas; el layout y la segmentación los aporta el runtime compartido `pg-ocr-shared-v1`) |
| Parametros totales | ~18M (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto; ancho dinámico de hasta 2048 px, H=80) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,54 MB) y FP16 (`model_fp16.onnx`, 34,25 MB) |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), más `vocab.json` (336 clases) y `config.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red más allá de que es un modelo CTC de reconocimiento de líneas exportado a ONNX con 336 clases de salida (vocabulario de caracteres bengalíes, incluidos numerales y conjuntos). El pipeline de página completa combina este lector de líneas con el runtime compartido `loay/pg-ocr-shared-v1`, que se encarga de la detección de líneas, la segmentación de layout, el orden de lectura, la extracción de tablas a HTML y la transcripción de fórmulas a LaTeX. El modelo admite anchos dinámicos de hasta 2048 px con altura fija de 80 px.

No se dispone de información sobre el número de tokens o páginas de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (en OCR basado en CTC estos métodos no son habituales). El proyecto se presenta como un trabajo personal independiente del autor, no como un modelo entrenado por una organización grande.

## Capacidades

- Reconocimiento de texto impreso en bengalí (bangla) a nivel de línea y de página completa.
- Preservación de conjuntos bengalíes (`juktakkhor`), matras y numerales bengalíes.
- Salida estructurada de página: Markdown, tablas en HTML y fórmulas en LaTeX (en combinación con el runtime compartido).
- Detección de líneas, segmentación de layout y reconstrucción del orden de lectura (vía `pg-ocr-shared-v1`).
- Enrutador CPU-a-VLM integrado mediante `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`), generado en ~7 ms/página.
- Inferencia pura sobre CPU con `onnxruntime`, sin PyTorch ni GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de OCR especializado, no un LLM.

## Casos de uso

- Digitalización de libros impresos en bengalí: el modelo procesa páginas a 0,47 s/página en CPU con un CER mediano del 1,10 %, lo que permite convertir lotes de escaneos de libros a texto editable sin infraestructura de GPU.
- Archivo y preservación documental: bibliotecas y archivos con fondos en bengalí pueden extraer texto de escaneos históricos localmente, sin enviar material sensible a servicios en la nube.
- Extracción de tablas de documentos administrativos: el runtime compartido convierte tablas impresas en HTML, útil para digitalizar formularios, registros y publicaciones estadísticas.
- Transcripción de fórmulas matemáticas: la salida LaTeX del pipeline compartido sirve para digitalizar textos técnicos y académicos en bengalí.
- Enrutado inteligente en pipelines híbridos: los `page_flags` permiten procesar el 90–95 % de páginas fáciles en CPU y escalar solo las páginas manuscritas o muy dañadas a un VLM mayor, reduciendo coste.
- Procesamiento embebido o sin conexión: al ocupar 21,54 MB en INT8 y no requerir GPU, puede desplegarse en portátiles, servidores modestos o entornos air-gapped.
- Integración en aplicaciones de lectura accesible: conversión de páginas escaneadas a Markdown para lectores de pantalla o para indexación y búsqueda de texto completo.

## Benchmarks y rendimiento

Datos publicados en la model card (bengalí, n=80 páginas, inferencia en CPU):

| Benchmark | Modelo / Motor | CER rel. mediano ↓ | CER rel. micro/media ↓ | CER estricto ↓ | Notas / velocidad |
|---|---|---:|---:|---:|---|
| Bengalí (n=80p) | PG-OCR Bengali v1 (INT8, CPU) | 1,10 % | 3,45 % | 4,32 % | 12,5 % WER · 0,47 s/pág. |
| Bengalí (n=80p) | OCRia-nano-1.5.2 (CPU) | 5,19 % | 13,97 % | 14,92 % | 29,4 % WER · 0,86 s/pág. |
| Bengalí (n=80p) | Tesseract-5.5.0 (CPU) | 9,86 % | 21,04 % | 22,00 % | 41,8 % WER · 0,58 s/pág. |

No se han publicado resultados de benchmarks adicionales (p. ej. MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: `onnxruntime` en CPU, sin GPU, CUDA ni PyTorch.
- Memoria: el modelo INT8 ocupa 21,54 MB; el FP16, 34,25 MB. El consumo total dependera del runtime compartido y del tamaño de imagen (hasta 2048 px de ancho).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier CPU multinúcleo es adecuada.
- Cabe holgadamente en dispositivos de consumo y en servidores modestos (incluidos portátiles y entornos embebidos).
- Opciones de despliegue: `onnxruntime` (Python API `pg_ocr.ctc_model.OnnxLineReader` o CLI `infer.py`); no se mencionan soportes de vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: 0,47 s/página en CPU (INT8) y ~7 ms/página para la generación de `page_flags`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modalidad | CER rel. micro | Licencia | Despliegue |
|---|---|---|---|---|---|
| PG-OCR Bengali v1 | ~18M | OCR de líneas + pipeline de página | 3,45 % | Apache-2.0 | ONNX CPU |
| OCRia-nano-1.5.2 | No disponible | OCR en CPU | 13,97 % | No disponible | CPU |
| Tesseract-5.5.0 | No disponible | OCR generalista | 21,04 % | Apache-2.0 (típicamente) | CPU |

PG-OCR Bengali v1 reduce el error micro relativo unas 4 veces respecto a OCRia-nano-1.5.2 y unas 6 veces respecto a Tesseract en su conjunto de evaluación de 80 páginas, siendo además más rápido por página que ambos. Los datos de parámetros y licencias de los comparadores no están detallados en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para texto impreso y escaneos de archivo; no está pensado para escritura a mano libre o cursiva.
- En páginas gravemente degradadas o con tinta perdida, los VLM de 1B–5B pueden superar a este modelo CTC puro; el enrutado mediante `page_flags` está pensado para cubrir ese caso.
- Soporta únicamente bengalí (bn); no es multilingüe.
- El rendimiento se ha medido sobre 80 páginas del propio autor; no hay evaluación independiente publicada.
- Riesgo de error en vocabulario raro, tipografías ornadas o revistas decorativas, donde se recomienda escalar a un VLM.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft significativas, pero se debe conservar el aviso de licencia.
- Depende del runtime `loay/pg-ocr-shared-v1` para la funcionalidad de página completa; sin él solo ofrece reconocimiento de líneas.
- Proyecto personal independiente, con cero descargas y cero likes en el momento de la ficha; no hay garantía de mantenimiento ni soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-bengali-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe de la familia: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de modelos OCR y layout: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
