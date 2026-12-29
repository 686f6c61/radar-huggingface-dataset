# loay/pg-ocr-khmer-v1

## Resumen

PG-OCR Khmer v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura jemer (camboyana), desarrollado por el usuario independiente loay como parte de la colección Pretty Good OCR (PG-OCR) v1. Resuelve el reconocimiento de texto impreso y de archivo en jemer, un script con consonantes suscritas apiladas (coeng) y topografías complejas que los OCR genéricos tienden a fallar.

El modelo se distribuye en formato ONNX y está diseñado para inferencia pura en CPU con onnxruntime, sin dependencias de PyTorch ni de GPU. Con unos 18 millones de parámetros y un peso INT8 de 21,54 MB, prioriza el despliegue local ligero en flujos de digitalización documental. Su relevancia actual radica en la combinación de baja latencia (32 ms por línea en CPU), precisión en jemer frente a Tesseract-5.5.0 y OCRia-nano-1.5.2, y un sistema opcional de enrutado a un VLM para páginas difíciles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para reconocimiento de línea de texto (OCR), exportada a ONNX |
| Parámetros totales | ~18M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen con anchura dinámica hasta 2048 px, H=80) |
| Tipos de cuantización | INT8 (model_int8.onnx) y FP16 (model_fp16.onnx) |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_int8.onnx, model_fp16.onnx); vocabulario en vocab.json; léxico opcional surface_freq.tsv.gz |

## Arquitectura y entrenamiento

PG-OCR Khmer v1 es un modelo de reconocimiento de línea basado en CTC (Connectionist Temporal Classification) con 351 clases de salida, pensado para decodificar caracteres jemer incluyendo las consonantes suscritas (coeng). La entrada admite anchura dinámica de hasta 2048 píxeles con altura fija de 80 píxeles, y el modelo se sirve como grafo ONNX para ejecución en CPU mediante onnxruntime.

El modelo se integra con el runtime compartido loay/pg-ocr-shared-v1, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX, además de un enrutador CPU-a-VLM basado en indicadores de calidad de página (no_text, is_handwritten, hard_page_recommend_vlm) que se calcula en aproximadamente 7 ms por página. Incluye un léxico opcional de frecuencias (surface_freq.tsv.gz) para re-puntuación con beam search CTC. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto impreso en jemer (camboyano), optimizado para libros impresos, escaneos de archivo y documentos estructurados.
- Decodificación precisa de consonantes suscritas (coeng) con 351 clases de salida.
- Salida estructurada de página completa cuando se combina con loay/pg-ocr-shared-v1: Markdown, tablas HTML y fórmulas LaTeX.
- Detección de líneas, segmentación de layout y reconstrucción del orden de lectura (mediante el runtime compartido).
- Enrutado automático de páginas a un VLM mediante indicadores no_text, is_handwritten y hard_page_recommend_vlm.
- Re-puntuación opcional con léxico de frecuencias para beam search CTC.
- Ejecución en CPU sin PyTorch ni GPU mediante onnxruntime.
- No dispone de soporte de tool calling, agentes, visión general ni razonamiento multi-paso.

## Casos de uso

- Digitalización de archivos históricos en jemer: procesamiento por lotes de escaneos de libros y documentos impresos en CPU, con 32 ms por línea y exportación a Markdown o JSON estructurado para indexación posterior.
- Pipelines de OCR con enrutado híbrido: usar el indicador hard_page_recommend_vlm y is_handwritten para derivar solo el 5–10% de páginas más difíciles a un VLM, manteniendo el resto en CPU local.
- Extracción de tablas en documentos de oficina: combinado con pg-ocr-shared-v1, convertir tablas impresas en jemer a HTML estructurado para su carga en bases de datos.
- Digitalización de formularios y documentos administrativos: ejecución en entornos sin GPU (servidores modestos, portátiles) donde no se puede instalar PyTorch ni CUDA.
- Extracción de fórmulas matemáticas en material académico impreso: el runtime compartido produce LaTeX a partir de escaneos jemer con notación matemática.
- Clasificación y filtrado de páginas en digitalización masiva: detectar páginas en blanco (no_text) en ~7 ms por página antes de ejecutar el OCR completo, ahorrando cómputo en colecciones de láminas y anexos.

## Benchmarks y rendimiento

| Benchmark | Modelo / Motor | CER relativo mediano ↓ | CER relativo micro/media ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Jemer (n=266 líneas) | PG-OCR Khmer v1 (INT8 + léxico, CPU) | 1,32% | 4,77% | 6,05% | 29,8% WER · 32 ms/línea |
| Jemer (n=266 líneas) | Tesseract-5.5.0 (CPU) | 7,26% | 12,59% | 14,16% | 51,9% WER · 610 ms/línea |
| Jemer (n=266 líneas) | OCRia-nano-1.5.2 (CPU) | 10,69% | 15,57% | 17,20% | 57,1% WER · 110 ms/línea |

## Requisitos de hardware

- Inferencia pura en CPU con onnxruntime; no requiere GPU ni CUDA.
- Modelo INT8 de 21,54 MB y modelo FP16 de 34,26 MB; huella de memoria muy baja, apto para portátiles y servidores sin GPU.
- El runtime compartido (pg-ocr-shared-v1) se descarga como dependencia adicional.
- Latencia medida: 32 ms por línea en CPU (INT8 + léxico) y ~7 ms por página para los indicadores de calidad.
- Despliegue mediante onnxruntime (librería `onnxruntime`, script `infer.py`, API `OnnxLineReader`).
- No se dispone de datos de throughput para GPU ni de soporte en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | CER mediano jemer | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| PG-OCR Khmer v1 | OCR CTC ONNX CPU | ~18M | Imagen 80×2048 px | 1,32% | Apache-2.0 | Hugging Face (loay) |
| Tesseract-5.5.0 | OCR clásico CPU | No disponible | No disponible | 7,26% | Apache-2.0 | Open source |
| OCRia-nano-1.5.2 | OCR neuronal CPU | No disponible | No disponible | 10,69% | No disponible | No disponible |

## Limitaciones y advertencias

- Diseñado para texto impreso y escaneos de archivo; no está destinado a escritura cursiva manuscrita libre.
- En páginas gravemente degradadas puede obtener peores resultados que VLMs en GPU de 1B–5B parámetros con contexto semántico amplio.
- Soporta únicamente jemer (km); no es un modelo multilingüe.
- Puede producir errores en texto dañado o muy complejo; se recomienda el enrutado a VLM para esas páginas.
- Licencia Apache-2.0, permisiva para uso comercial, con atribución.
- La inferencia en CPU depende del runtime compartido pg-ocr-shared-v1 para el procesamiento de página completa.
- Riesgo de alucinación: no se han publicado datos específicos sobre tasas de alucinación; al ser un modelo CTC de OCR, el riesgo principal son errores de transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-khmer-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
