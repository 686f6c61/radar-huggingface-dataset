# loay/pg-ocr-cyrillic-v1

## Resumen

PG-OCR Cyrillic v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto cirílico impreso, publicado por el desarrollador loay dentro de su colección PG-OCR (Pretty Good OCR). Cubre ruso, ucraniano, búlgaro, bielorruso, serbio, macedonio y ortografía histórica prereformista (pre-1918), con un vocabulario de 220 clases que incluye letras arcaicas como `ѣ`, `і`, `ѳ` y `ѵ`.

El modelo está diseñado para ejecutarse íntegramente en CPU mediante ONNX Runtime, sin PyTorch ni GPU, con un tamaño de tan solo 21,49 MB en cuantización INT8. Incorpora un decodificador CTC con opción de re-puntuación mediante léxico de frecuencias (`surface_freq.tsv.gz`) y se complementa con el runtime compartido `loay/pg-ocr-shared-v1` para detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX.

Su relevancia actual radica en la digitalización de archivos y documentos históricos: ofrece un CER mediano del 1,23 % en CPU pura, frente al 2,86 % de Tesseract 5.5.0 y el 11,09 % de PaddleOCR PP-OCRv5 en el mismo conjunto de evaluación, con un router integrado (`page_flags`) que permite escalar selectivamente las páginas manuscritas o degradadas a un VLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto CTC en ONNX; arquitectura detallada no disponible |
| Parámetros totales | ~18 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR por línea; anchura dinámica de entrada hasta 2048 px, altura H=80) |
| Tipos de cuantización | INT8 (`model_int8.onnx`) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Ruso, ucraniano, búlgaro, bielorruso, serbio, macedonio y ortografía cirílica prereformista de 1918 |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), más `vocab.json`, `config.json` y `surface_freq.tsv.gz` |

## Arquitectura y entrenamiento

PG-OCR Cyrillic v1 es un modelo de OCR de línea basado en CTC (Connectionist Temporal Classification) con un vocabulario de 220 clases que cubre tanto el cirílico moderno como la ortografía prereformista. Opera sobre recortes de línea con altura fija de 80 píxeles y anchura dinámica de hasta 2048 píxeles, y se distribuye en dos variantes: INT8 (21,49 MB, recomendada por velocidad) y FP16 (34,16 MB, para flujos sensibles a precisión). El modelo se apoya en el runtime compartido `loay/pg-ocr-shared-v1` para la detección de líneas, la segmentación de layout, la reconstrucción del orden de lectura, la extracción de tablas en HTML y el reconocimiento de fórmulas LaTeX.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. Sí se documenta la existencia de un léxico de frecuencias de superficie (`surface_freq.tsv.gz`, 1,49 MB) para re-puntuación con beam search CTC, así como un router de calidad de página (`page_flags`) que emite las marcas `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en aproximadamente 7 ms por página, permitiendo derivar páginas manuscritas o muy complejas a un VLM.

## Capacidades

- Reconocimiento de texto impreso en cirílico moderno (ru, uk, bg, be, sr, mk) y en ortografía histórica prereformista (pre-1918).
- Decodificación CTC con re-puntuación opcional mediante léxico de frecuencias de palabras.
- Salida estructurada de página completa en Markdown, con extracción de tablas HTML y fórmulas LaTeX cuando se combina con el runtime compartido.
- Detección de líneas y segmentación de layout mediante `loay/pg-ocr-shared-v1`.
- Router de calidad integrado (`page_flags`): detección de páginas sin texto, páginas manuscritas y páginas que conviene escalar a un VLM.
- Inferencia exclusiva en CPU con ONNX Runtime, sin dependencia de PyTorch, CUDA ni GPU.
- Soporte de salida JSON con marcas de página y tiempos de latencia.
- Inferencia sobre imágenes de línea (`--mode line`) y de página completa (`--mode page`).

## Casos de uso

- Digitalización de fondos archivísticos: procesamiento local de escaneos de libros y documentos históricos con ortografía prereformista (ѣ, і, ѳ, ѵ), sin necesidad de GPU, lo que reduce el coste de infraestructura en proyectos de digitalización masiva.
- Extracción de texto de documentos de oficina estructurados en ruso, ucraniano o búlgaro: el modo página genera Markdown con tablas HTML y fórmulas LaTeX, adecuado para pipelines de ingesta documental.
- Conversión de PDF escaneados a texto buscable en entornos sin GPU: la variante INT8 de 21,49 MB cabe en cualquier servidor modesto y permite procesar lotes completos en CPU.
- Enrutado híbrido CPU-VLM en pipelines de OCR a gran escala: el router `page_flags` identifica en ~7 ms por página las páginas manuscritas o especialmente difíciles (`hard_page_recommend_vlm`) para enviarlas a un VLM, procesando localmente el resto.
- Reconocimiento de tablas y fórmulas en literatura técnica cirílica: la extracción de tablas HTML y LaTeX permite reconstruir la estructura de publicaciones científicas o manuales escaneados.
- Digitalización de prensa y revistas históricas en cirílico: el modelo está orientado a texto impreso y admite anchuras de línea de hasta 2048 px, adecuado para columnas densas de periódicos.
- OCR en dispositivos de borde o entornos air-gapped: el requisito de solo ONNX Runtime y la ausencia de dependencias de marcos de deep learning facilitan el despliegue en máquinas aisladas.

## Benchmarks y rendimiento

Evaluación sobre un conjunto cirílico de 120 páginas, en CPU pura:

| Benchmark | Modelo / motor | CER relativo mediano ↓ | CER relativo micro/medio ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Cirílico (n=120p) | PG-OCR Cyrillic v1 (INT8 + léxico, CPU) | 1,23 % | 7,14 % | 7,98 % | WER 11,16 % |
| Cirílico (n=120p) | PG-OCR Multilingual v1 (INT8, CPU) | 1,20 % | 6,28 % | 7,02 % | Opción universal |
| Cirílico (n=120p) | Tesseract 5.5.0 (CPU) | 2,86 % | 10,16 % | 11,10 % | WER 16,95 % |
| Cirílico (n=120p) | kraken-ppocrv6-medium (CPU) | 4,20 % | 9,50 % | — | 210 s/página |
| Cirílico (n=120p) | OCRia-nano-1.5.2 (CPU) | 9,64 % | 11,82 % | 12,54 % | WER 21,58 % |
| Cirílico (n=120p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 11,09 % | 43,59 % | 45,26 % | WER 58,45 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante ONNX Runtime; no requiere GPU ni CUDA.
- Huella de memoria muy reducida: el modelo INT8 ocupa 21,49 MB y el FP16 34,16 MB, más 1,49 MB del léxico opcional.
- Cabe en cualquier CPU de consumo moderna; no se especifican modelos concretos de procesador.
- Opciones de despliegue: ONNX Runtime directamente (Python API `OnnxLineReader` o CLI `infer.py`); compatible con el runtime compartido `loay/pg-ocr-shared-v1`.
- Latencia: el router `page_flags` tarda aproximadamente 7 ms por página; no se proporcionan cifras de latencia o throughput del reconocimiento completo por línea o página.
- No se recomienda su despliegue en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje sino un modelo OCR ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER mediano (cirílico, CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Cyrillic v1 | ~18 M | Línea de hasta 2048×80 px | 1,23 % | Apache-2.0 | Hugging Face (loay) |
| PG-OCR Multilingual v1 | No disponible | No disponible | 1,20 % | No disponible | Hugging Face (loay) |
| Tesseract 5.5.0 | No disponible | Página completa | 2,86 % | Apache-2.0 | Open source |
| kraken-ppocrv6-medium | No disponible | Página completa | 4,20 % | No disponible | Open source |
| PaddleOCR PP-OCRv5 (ONNX) | No disponible | Página completa | 11,09 % | Apache-2.0 | Open source |

## Limitaciones y advertencias

- Orientado a texto impreso y archivístico; no está pensado para escritura manuscrita cursiva.
- En páginas gravemente degradadas, los VLM en GPU de 1B a 5B parámetros pueden superar a los modelos CTC en CPU gracias al contexto semántico.
- El router `page_flags` está pensado para escalar el 5-10 % de páginas más difíciles a un VLM; no sustituye a un modelo de visión de propósito general.
- No se documentan sesgos concretos del modelo en la información disponible.
- Riesgo de alucinación bajo en un modelo CTC de OCR, aunque no se han publicado análisis específicos.
- La cobertura lingüística se limita a idiomas cirílicos; no soporta alfabetos latinos, griegos ni otros.
- La licencia Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft.
- El proyecto es un desarrollo personal independiente de loay, sin garantías de soporte ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-cyrillic-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de OCR y layout: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
