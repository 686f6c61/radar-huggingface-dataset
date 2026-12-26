# loay/pg-ocr-urdu-v1

## Resumen

PG-OCR Urdu v1 es un modelo de reconocimiento optico de caracteres (OCR) para urdu, desarrollado por el usuario loay dentro de la familia PG-OCR (Pretty Good OCR). Su objetivo es ofrecer OCR de precision para tipografias urdu Naskh y Nastaliq densa, ejecutandose integramente en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.

El modelo empaqueta unos 18 millones de parametros en un unico archivo ONNX de 21,6 MB (INT8) o 34,4 MB (FP16), con una vocabulario de 484 clases y anchura dinamica de imagen de hasta 2048 pixeles (altura fija de 80 px). Se integra con el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas HTML y formulas LaTeX, y expone un enrutador CPU-a-VLM mediante banderas de pagina (`page_flags`) que tardan unos 7 ms por pagina.

Es relevante porque el urdu en Nastaliq es notoriamente dificil para los motores OCR convencionales: el autor reporta un CER micro relativo del 1,87% frente al 9,41% de OCRia-nano-1.5.2 o el 25,47% de Tesseract 5.5.0 en el mismo conjunto de evaluacion, con un tiempo de unos 1,89 s por pagina en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red OCR basada en CTC (image-to-text), inferida en ONNX Runtime; altura de entrada fija H=80, anchura dinamica hasta 2048 px |
| Parametros totales | Aproximadamente 18 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de reconocimiento de linea/pagina con CTC, no es un LLM) |
| Tipos de cuantizacion | INT8 (recomendado) y FP16 |
| Idiomas soportados | Urdu (`ur`), con soporte para escritura Naskh y Nastaliq |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), con `vocab.json` (484 clases), `config.json` y `surface_freq.tsv.gz` para rescoring de haz CTC |

## Arquitectura y entrenamiento

El modelo es un reconocedor OCR de lineas con decodificacion CTC, implementado unicamente para inferencia en ONNX Runtime. Recibe imagenes de linea de altura fija 80 px y anchura variable (hasta 2048 px) y emite etiquetas de un vocabulario de 484 clases, lo que cubre caracteres y signos del urdu, incluyendo la preservacion de la ortografia con ZWNJ. El repositorio incluye un lexicon opcional de frecuencias de palabras (`surface_freq.tsv.gz`) que se emplea para rescoring del haz CTC y mejora el CER en la evaluacion publicada.

La model card no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de ajuste fino con RLHF o DPO; por tanto, el regimen de entrenamiento (datos, preentrenamiento, aumentos) no esta disponible. Lo que si se describe es el pipeline de inferencia de pagina completa: el modelo de reconocimiento se combina con el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, orden de lectura, salida de tablas en HTML y formulas en LaTeX, ademas de un enrutador ligero que emite `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en unos 7 ms por pagina para derivar al VLM solo las paginas mas complejas (segun el autor, el ~5-10% mas dificil).

## Capacidades

- Reconocimiento de texto urdu impreso, tanto en tipografia Naskh como en Nastaliq densa (poesia, prensa).
- Reconocimiento de lineas individuales (`mode line`) y de paginas completas (`mode page`).
- Salida estructurada de pagina: Markdown, tablas HTML y formulas LaTeX en combinacion con `pg-ocr-shared-v1`.
- Bandera de calidad por pagina (`page_flags`) para enrutamiento a VLM: `no_text`, `is_handwritten`, `hard_page_recommend_vlm`.
- Preservacion de la ortografia con ZWNJ en urdu.
- Rescoring de CTC con lexicon de frecuencias de palabras opcional.
- Inferencia en CPU pura con ONNX Runtime, sin dependencias de PyTorch ni CUDA.
- Salida JSON con banderas de pagina y latencia (`--output-json`).
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un LLM). No tiene vision semantica ni comprension de escena, solo reconocimiento de texto en imagen.

## Casos de uso

- Digitalizacion de archivos y hemerotecas en urdu: procesar escaneos de libros, periodicos y revistas de epoca con Naskh y Nastaliq en CPU, usando el pipeline de pagina completa para obtener Markdown con orden de lectura correcto y sin requerir GPU.
- Extraccion estructurada de documentos de oficina: convertir formularios, informes o tablas impresas en urdu a HTML/LaTeX mediante la combinacion con `pg-ocr-shared-v1`, apropiada para pipelines de ingestion documental en entornos sin acelerador.
- Enrutamiento selectivo en pipelines de archivo: usar las banderas `no_text`, `is_handwritten` y `hard_page_recommend_vlm` para descartar paginas en blanco y enviar solo el 5-10% de paginas mas dificiles a un VLM grande, reduciendo coste de inferencia.
- Busqueda sobre corpus historicos: indexar texto urdu reconocido para busqueda por palabra clave y recuperacion en archivos digitales, aprovechando el lexicon de frecuencias para mejorar la precision en terminos frecuentes.
- OCR en entornos con restricciones de hardware: despliegue en servidores CPU-only, contenedores ligeros o equipos sin GPU donde no es viable cargar PyTorch, gracias al archivo INT8 de 21,6 MB.
- Procesamiento por lotes de gran volumen: a 1,89 s por pagina en CPU, un solo nodo puede procesar decenas de miles de paginas al dia sin licencias adicionales (Apache-2.0).
- Normalizacion y control de calidad de OCR: usar las metricas de salida (CER relativo, flags) para detectar paginas degradadas y priorizar revision humana o reprocesado con el modelo grande `pg-ocr-urdu-large-v1`.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto urdu de `n=160` paginas, inferencia en CPU):

| Benchmark | Modelo / motor | CER rel. mediana ↓ | CER rel. micro/media ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Urdu (n=160p) | PG-OCR Urdu v1 (INT8 + lexicon, CPU) | 1,47% | 1,87% | 2,29% | WER 5,90% · 1,89 s/pagina |
| Urdu (n=160p) | PG-OCR Urdu Large v1 (H=96 INT8, CPU) | 1,21% | 1,74% | 2,20% | WER 5,64% · 3,81 s/pagina |
| Urdu (n=160p) | OCRia-nano-1.5.2 (CPU) | 16,55% | 9,41% | 9,91% | WER 26,87% · 2,05 s/pagina |
| Urdu (n=160p) | Tesseract-5.5.0 (CPU) | 39,67% | 25,47% | 26,08% | WER 45,70% · 2,40 s/pagina |
| Urdu (n=160p) | kraken-ppocrv6-medium (CPU) | 59,34% | 42,69% | no disponible | WER 51,0% · 51,0 s/pagina |
| Urdu (n=160p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 93,42% | 83,23% | 85,21% | WER 95,46% |

No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K, ya que el modelo no es un LLM general. Los datos anteriores son las unicas cifras aportadas en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU. La inferencia es exclusivamente en CPU con ONNX Runtime.
- Memoria: el archivo INT8 ocupa 21,59 MB y el FP16 34,35 MB; el pico de RAM depende del tamaño de pagina procesada (anchura hasta 2048 px) y del runtime compartido.
- GPU recomendadas: ninguna. El modelo esta disenado para CPU; no se documenta soporte de ejecucion en GPU en la informacion disponible.
- Compatibilidad con GPU de consumo: no aplica al no requerir GPU; cualquier CPU x86 o ARM con onnxruntime es suficiente.
- Despliegue: `onnxruntime` (unica dependencia pesada; cero PyTorch), con scripts `infer.py` en modo `line` y `page`, salida JSON opcional. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un LLM.
- Latencia y throughput: 1,89 s por pagina en CPU con INT8 + lexicon; 3,81 s por pagina con el modelo grande; las banderas de pagina `page_flags` tardan unos 7 ms por pagina.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto o entrada | Rendimiento (CER rel. micro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Urdu v1 | ~18 M params, 21,59 MB INT8 | Lineas de 80 px de alto, anchura hasta 2048 px | 1,87% (n=160p) | Apache-2.0 | Hugging Face (onnxruntime) |
| PG-OCR Urdu Large v1 | No disponible, H=96 | Imagen de linea H=96 | 1,74% | No disponible en la informacion | Hugging Face |
| OCRia-nano-1.5.2 | No disponible | No disponible | 9,41% | No disponible en la informacion | Referenciado en la model card |
| Tesseract-5.5.0 | No aplica (motor clasico) | No aplica | 25,47% | No disponible en la informacion | Proyecto Tesseract |
| PaddleOCR PP-OCRv5 | No disponible | No disponible | 83,23% | No disponible en la informacion | Referenciado en la model card |

La comparativa se limita a las cifras publicadas por el autor para el conjunto de evaluacion urdu; no hay datos de modelos comparables en otros conjuntos ni mediciones independientes.

## Limitaciones y advertencias

- Enfocado exclusivamente a texto impreso y escaneos de archivo: no esta pensado para escritura cursiva manuscrita libre; para paginas manuscritas el propio autor recomienda derivar al VLM con `is_handwritten`.
- En paginas severamente degradadas (tinta perdida, ruido) los VLM de tipo 1B-5B en GPU pueden superar a un modelo CTC solo-CPU, segun la model card.
- El rutado a VLM recomienda derivar el ~5-10% de paginas mas dificiles; por debajo de ese umbral puede degradarse el CER en publicaciones ornamentadas o prensa densa.
- La evaluacion se limita a un conjunto urdu de `n=160` paginas; el CER de 1,87% corresponde a ese conjunto y no hay datos de generalizacion a otros dominios o escaneos.
- Riesgo de alucinacion tipica de CTC: puede producir texto espurio en regiones con ruido, marcas o imagenes sin texto, aunque el enrutador `no_text` ayuda a filtrar.
- La licencia Apache-2.0 permite uso comercial; la model card no documenta restricciones adicionales, pero tampoco se detalla la procedencia del corpus de entrenamiento ni sus condiciones.
- Proyecto personal independiente sin proceso de revision comunitaria documentado; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No tiene capacidades de razonamiento, agente ni tool calling; funcionalmente es un reconocedor de texto en imagen.
- Soporte multilingue no disponible: solo urdu (`ur`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-urdu-v1
- Runtime compartido (`pg-ocr-shared-v1`): https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue (`pg-ocr-multilingual-v1`): https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
