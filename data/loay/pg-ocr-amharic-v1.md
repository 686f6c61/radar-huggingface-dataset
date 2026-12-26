# loay/pg-ocr-amharic-v1

## Resumen

PG-OCR Amharic (Ethiopic) v1 es un modelo de reconocimiento óptico de caracteres (OCR) para texto impreso y escaneado en escritura etiópica (fidel o ge'ez), que cubre amárico, tigriña y ge'ez. Lo desarrolla el autor independiente loay como parte de la colección PG-OCR (Pretty Good OCR), orientada a digitalización documental y OCR de archivo.

El modelo funciona en ONNX Runtime sobre CPU, sin dependencias de PyTorch, CUDA ni GPU, y ocupa 21,62 MB en su variante INT8. Incluye un vocabulario de 561 clases que abarca el silabario etiópico completo y la puntuación etiópica, con una arquitectura de unos 18 millones de parámetros y anchura dinámica de hasta 2048 píxeles (altura fija de 80).

Su relevancia radica en la combinación de coste computacional mínimo y precisión sobre el estado de la técnica en CPU: según la model card, obtiene un CER mediano del 0,00 % y un CER micro del 3,64 % sobre 300 líneas de amárico, frente al 4,54 % / 7,79 % de Tesseract-5.5.0. Se acompaña de un runtime compartido (`pg-ocr-shared-v1`) para segmentación de layout, detección de líneas, tablas HTML y fórmulas LaTeX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red CTC de reconocimiento de líneas (modelo ONNX de inferencia pura, altura fija H=80, anchura dinámica hasta 2048 px) |
| Parametros totales | Aproximadamente 18 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR linea a linea; imagen de entrada hasta 2048 px de ancho) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,62 MB) y FP16 (`model_fp16.onnx`, 34,41 MB) |
| Idiomas soportados | Amárico (am), tigriña (ti) y ge'ez (gez) en escritura etiópica; 561 clases de fidel y puntuación |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`); vocabulario en `vocab.json`; léxico opcional `surface_freq.tsv.gz` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de que se trata de un modelo CTC (Connectionist Temporal Classification) exportado a ONNX, con entrada de altura fija H=80, anchura dinámica hasta 2048 píxeles y una cabeza de 561 clases. El reconocimiento se hace línea a línea mediante la clase `OnnxLineReader`; la salida estructurada de página completa (detección de líneas, segmentación de layout, orden de lectura, extracción de tablas HTML y fórmulas LaTeX) proviene del runtime compartido `loay/pg-ocr-shared-v1`.

No se proporcionan datos sobre el corpus de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO (no disponible). El único recurso auxiliar documentado es `surface_freq.tsv.gz`, un léxico de frecuencias de palabras para remuestreo (rescoring) con beam search CTC. También se incluye un enrutador CPU-a-VLM que emite indicadores de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por página.

## Capacidades

- Reconocimiento de texto impreso y de archivo en escritura etiópica completa (561 clases: amárico, tigriña y ge'ez, incluida la puntuación `።`, `፣`, `፤`).
- Inferencia en CPU con ONNX Runtime sin PyTorch, CUDA ni GPU.
- Modo línea (`--mode line`) y modo página (`--mode page`) con salida en Markdown, tablas HTML y fórmulas LaTeX.
- Segmentación de layout, detección de líneas y reconstrucción del orden de lectura al combinarse con `pg-ocr-shared-v1`.
- Enrutamiento automático de páginas mediante `page_flags`: detección de páginas sin texto, manuscritas o que conviene escalar a un VLM.
- Salida JSON estructurada con indicadores de página y latencia.
- Remuestreo CTC con léxico de frecuencias (`surface_freq.tsv.gz`) para mejorar la precisión.
- No dispone de tool calling, capacidades de agente ni visión general: es un modelo OCR especializado.

## Casos de uso

- Digitalización de libros impresos en amárico: procesar páginas escaneadas con `--mode page` en CPU para obtener Markdown con texto, tablas y fórmulas, sin necesidad de GPUs.
- OCR de archivo a gran escala: el coste por línea de 116 ms en CPU y los 21,62 MB del modelo permiten procesar corpus archivísticos en servidores convencionales.
- Preselección en pipelines mixtos: usar `page_flags` (unos 7 ms por página) para descartar láminas en blanco y escalar solo el 5-10 % de páginas manuscritas o deterioradas a un VLM.
- Extracción de tablas en documentos administrativos: la integración con `pg-ocr-shared-v1` genera tablas HTML directamente a partir de formularios y registros impresos.
- Digitalización de prensa y publicaciones en tigriña: el vocabulario cubre el silabario etiópico completo, por lo que es aplicable a material impreso en tigriña y ge'ez.
- Procesamiento en dispositivos sin GPU: despliegue local en portátiles o entornos aislados mediante `onnxruntime` y `uv pip install -r requirements.txt`.
- Enriquecimiento de corpus para modelos de lenguaje: conversión de escaneos en amárico a texto limpio en Markdown y JSON para alimentar pipelines de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 líneas de amárico/etiópico en CPU:

| Benchmark | Modelo / motor | CER rel. mediano ↓ | CER rel. micro/medio ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Amárico / etiópico (n=300 líneas) | PG-OCR Amharic v1 (INT8 + léxico, CPU) | 0,00 % | 3,64 % | 4,16 % | WER 6,29 % · 116 ms/línea |
| Amárico / etiópico (n=300 líneas) | Tesseract-5.5.0 (CPU) | 4,54 % | 7,79 % | 7,81 % | WER 22,1 % · 460 ms/línea |
| Amárico / etiópico (n=300 líneas) | kraken-ppocrv6-medium (CPU) | 8,38 % | 11,53 % | No disponible | 4,16 s/línea |
| Amárico / etiópico (n=300 líneas) | OCRia-nano-1.5.2 (CPU) | 2,25 % | 14,80 % | 15,28 % | WER 23,5 % · 310 ms/línea |

El enrutador `page_flags` tarda aproximadamente 7 ms por página según la model card.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU pura con `onnxruntime`.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU estándar; si se usa GPU, solo aportaría opcionalmente ONNX Runtime con proveedor CUDA.
- Cabe en hardware consumer: sí, en cualquier ordenador; el artefacto INT8 ocupa 21,62 MB y el FP16 34,41 MB.
- Opciones de despliegue: ONNX Runtime con la librería `onnxruntime` y el código `pg_ocr.ctc_model.OnnxLineReader`; interfaz de línea de comandos `infer.py` (`--mode line`, `--mode page`, `--output-json`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 116 ms por línea para reconocimiento con INT8 y léxico en CPU; aproximadamente 7 ms por página en el enrutador `page_flags` (valores de la model card, hardware de referencia no disponible).

## Comparativa con modelos similares

| Modelo | Tipo | CER micro/medio | WER | Velocidad por línea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PG-OCR Amharic v1 (INT8 + léxico) | CTC ONNX, CPU | 3,64 % | 6,29 % | 116 ms | Apache-2.0 | Hugging Face (onnxruntime) |
| Tesseract-5.5.0 | OCR clásico, CPU | 7,79 % | 22,1 % | 460 ms | Apache-2.0 | Software libre |
| kraken-ppocrv6-medium | OCR CTC, CPU | 11,53 % | No disponible | 4,16 s | No disponible | No disponible |
| OCRia-nano-1.5.2 | OCR, CPU | 14,80 % | 23,5 % | 310 ms | No disponible | No disponible |
| VLM de 1B-5B en GPU | VLM | No disponible | No disponible | No disponible | No disponible | Requiere GPU |

Según la model card, PG-OCR obtiene más de 2× menos CER que Tesseract y 4× menos que OCRia-nano-1.5.2; los VLM de 1B-5B en GPU pueden superarlo en páginas gravemente degradadas donde el contexto semántico ayuda a reconstruir tinta perdida.

## Limitaciones y advertencias

- Orientado a texto impreso, escaneos de archivo y documentos estructurados; no está pensado para escritura cursiva libre.
- En páginas manuscritas, revistas ornamentadas o texto muy dañado, conviene escalar a un VLM mediante los indicadores `is_handwritten` y `hard_page_recommend_vlm` de `pg-ocr-shared-v1`.
- Los VLM de 1B-5B en GPU pueden obtener mejores resultados en páginas severamente degradadas donde el contexto semántico resuelve tinta ausente.
- No se documentan sesgos específicos del corpus ni tasas de alucinación (no disponible); el riesgo de errores se concentra en la calidad del reconocimiento de glifos en escaneos degradados.
- El modelo solo cubre escritura etiópica (amárico, tigriña y ge'ez); no reconoce otros alfabetos ni idiomas.
- La licencia Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Es un proyecto personal independiente de loay; no se documenta soporte empresarial ni mantenimiento garantizado.
- La salida de página completa depende del runtime compartido `pg-ocr-shared-v1`, que debe descargarse o indicarse con `--shared-dir` o la variable `PG_OCR_SHARED_DIR`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-amharic-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
