# loay/pg-ocr-persian-v1

## Resumen
PG-OCR Persian (Farsi) v1 es un modelo de reconocimiento optico de caracteres (OCR) para persa/farsi desarrollado por el usuario loay dentro de la coleccion Pretty Good OCR (PG-OCR) v1. Se distribuye en formato ONNX y esta disenado para ejecutarse integramente en CPU mediante `onnxruntime`, sin depender de PyTorch, CUDA ni GPU, lo que lo hace adecuado para entornos locales de digitalizacion y archivo documental.

El modelo cuenta con aproximadamente 18 millones de parametros y 198 clases en su vocabulario de caracteres, y emplea decodificacion CTC sobre recortes de linea con anchura dinamica de hasta 2048 pixeles. Su rasgo distintivo es la preservacion calibrada del caracter ZWNJ (Zero-Width Non-Joiner, `U+200C`) en palabras compuestas y prefijos verbales del persa, un aspecto critico para la correccion ortografica en libros impresos y documentos archivisticos.

Se publica en tres precisiones (`model_int8.onnx` de 21,48 MB, `model_fp16.onnx` de 34,14 MB y un lexico opcional `surface_freq.tsv.gz` de 0,53 MB) bajo licencia Apache-2.0, y se complementa con el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, reconstruccion de orden de lectura, extraccion de tablas HTML y formulas LaTeX.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | OCR basado en CTC (reconocimiento de linea, image-to-text) sobre ONNX |
| Parametros totales | ~18M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR); anchura de imagen dinamica hasta 2048 px (H=80) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,48 MB) y FP16 (`model_fp16.onnx`, 34,14 MB) |
| Idiomas soportados | Persa / farsi (`fa`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecucion via `onnxruntime`) |

## Arquitectura y entrenamiento
El modelo es un reconocedor de lineas de texto basado en CTC con un vocabulario de 198 clases, disenado para operar sobre recortes de linea de hasta 2048 pixeles de anchura y 80 pixeles de altura. La inferencia se realiza en `onnxruntime` puro sobre CPU, con dos variantes de precision (INT8 y FP16). El pipeline completo de pagina (deteccion de lineas, segmentacion de layout, orden de lectura, tablas HTML y formulas LaTeX) se delega al runtime compartido `loay/pg-ocr-shared-v1`, que tambien proporciona un enrutador CPU-a-VLM con indicadores de calidad de pagina (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) calculados en unos 7 ms por pagina.

No se dispone de informacion detallada sobre el corpus de entrenamiento, el numero de tokens o imagenes utilizadas, ni sobre si se aplicaron tecnicas de ajuste fino con RLHF o DPO. La model card menciona que el modelo esta orientado a libros impresos, escaneos archivisticos y documentos estructurados, y que se acompana de un lexico de frecuencias de superficie (`surface_freq.tsv.gz`) para el reescalado de hipotesis en la decodificacion CTC con beam search.

## Capacidades
- Reconocimiento de texto persa/farsi en lineas y paginas completas de libros impresos y documentos archivisticos.
- Preservacion calibrada del caracter ZWNJ (`U+200C`) en palabras compuestas y prefijos verbales.
- Salida estructurada de pagina completa (Markdown, tablas HTML y formulas LaTeX) cuando se combina con `loay/pg-ocr-shared-v1`.
- Deteccion de lineas, segmentacion de layout y reconstruccion del orden de lectura mediante el runtime compartido.
- Enrutador de calidad de pagina en CPU (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) para derivar paginas dificiles a un VLM.
- Ejecucion pura en CPU con `onnxruntime`, sin necesidad de GPU ni de PyTorch.
- Decodificacion CTC con reescalado opcional mediante lexico de frecuencias de superficie.

## Casos de uso
- Digitalizacion masiva de libros persas impresos: el modelo procesa paginas completas en CPU a unos 2,37 s/pagina con un CER mediano del 2,30% en el conjunto de libros persas evaluado, lo que permite digitalizar lotes grandes sin infraestructura GPU.
- Archivo documental y preservacion historica: su enfoque en escaneos archivisticos y la preservacion de ZWNJ lo hacen adecuado para transcribir documentos oficiales persas donde la ortografia correcta es critica para la busqueda posterior.
- Extraccion de tablas y formulas en documentos estructurados: combinado con `pg-ocr-shared-v1`, genera tablas HTML y formulas LaTeX utiles para pipelines de conversion a formatos editables.
- Enrutamiento hibrido CPU/VLM: el indicador `hard_page_recommend_vlm` permite procesar localmente el 90-95% de paginas faciles y derivar solo las paginas manuscritas o danadas a un VLM mayor, reduciendo costes de inferencia.
- Digitalizacion en entornos sin GPU: al ejecutarse con `onnxruntime` puro, puede desplegarse en servidores de bajo coste, portatiles o equipos de archivo sin aceleracion hardware.
- Procesamiento de documentos con orden de lectura RTL: el modelo esta disenado para texto persa de derecha a izquierda, lo que facilita la reconstruccion correcta de parrafos en libros y articulos.
- Filtrado automatico de paginas en blanco o no textuales: el indicador `no_text` calculado en ~7 ms permite descartar laminas vacias antes de ejecutar el OCR completo.

## Benchmarks y rendimiento
| Benchmark | Modelo / Motor | CER rel. mediano ↓ | CER rel. micro/medio ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Libros persas (n=80p) | PG-OCR Persian v1 (INT8 + lexico, CPU) | 2,30% | 2,49% | 4,37% (ZWNJ) | 15,7% WER · 2,37 s/pg |
| Persa impreso (n=75p) | PG-OCR Persian v1 (INT8 + lexico, CPU) | 22,39% | 36,04% | 40,43% (ZWNJ) | 3,43 s/pg |
| Persa impreso (n=75p) | OCRia-nano-1.5.2 (CPU) | 23,77% | 36,99% | 41,10% (ZWNJ) | 3,61 s/pg |
| Persa impreso (n=75p) | kraken-ppocrv6-medium (CPU) | 41,77% | 42,93% | no disponible | 58,8 s/pg |
| Persa impreso (n=75p) | Tesseract-5.5.0 (CPU) | 51,24% | 47,95% | 51,19% (ZWNJ) | 0,43 s/pg |
| Persa impreso (n=75p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 59,28% | 61,28% | 66,23% (ZWNJ) | 3,15 s/pg |

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: no requerida. Puede ejecutarse en cualquier CPU estandar con `onnxruntime`.
- Compatibilidad con GPU de consumo: no aplica (inferencia CPU); no se documenta uso en GPU.
- Opciones de despliegue: `onnxruntime` en Python (API `OnnxLineReader`), CLI `infer.py` con modos `line` y `page`, y salida JSON estructurada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~2,37 s/pagina en libros persas y ~3,43 s/pagina en persa impreso con INT8 + lexico en CPU; el enrutador de calidad de pagina tarda ~7 ms/pagina. No se especifica el hardware CPU exacto de las mediciones.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / alcance | CER (persa impreso) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Persian v1 (INT8) | ~18M | Lineas hasta 2048 px, paginas via runtime compartido | 22,39% mediano | Apache-2.0 | Hugging Face (ONNX) |
| OCRia-nano-1.5.2 | no disponible | no disponible | 23,77% mediano | no disponible | CPU |
| kraken-ppocrv6-medium | no disponible | no disponible | 41,77% mediano | no disponible | CPU |
| Tesseract-5.5.0 | no disponible | no disponible | 51,24% mediano | Apache-2.0 | Open source |
| PaddleOCR PP-OCRv5 (ONNX) | no disponible | no disponible | 59,28% mediano | Apache-2.0 | Hugging Face / GitHub |

## Limitaciones y advertencias
- Orientado a texto impreso, escaneos archivisticos y documentos estructurados; no esta pensado para escritura cursiva libre.
- En paginas severamente degradadas, los VLM de GPU de 1B-5B parametros pueden superar a los modelos CTC puros en CPU gracias al contexto semantico profundo.
- El rendimiento depende de la precision: INT8 es el valor por defecto recomendado, mientras que FP16 se ofrece para flujos sensibles a la precision; no se detallan diferencias cuantitativas entre ambas.
- El lexico `surface_freq.tsv.gz` es opcional pero afecta a los resultados reportados; sin el, el CER puede variar.
- El pipeline de pagina completa (layout, tablas, formulas) depende del runtime compartido `loay/pg-ocr-shared-v1`; el modelo aislado solo realiza reconocimiento de linea.
- No se documentan sesgos especificos ni tasas de alucinacion (es un modelo OCR, no generativo).
- Solo se soporta persa/farsi; no hay soporte multilingue declarado (existe un modelo separado `loay/pg-ocr-multilingual-v1` en la coleccion).
- Licencia Apache-2.0 permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-persian-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
