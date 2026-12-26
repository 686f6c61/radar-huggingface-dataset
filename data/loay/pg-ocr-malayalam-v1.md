# loay/pg-ocr-malayalam-v1

## Resumen

PG-OCR Malayalam v1 es un modelo de reconocimiento optico de caracteres (OCR) para malayalam desarrollado por loay como parte de la coleccion Pretty Good OCR (PG-OCR), un conjunto de modelos orientados a digitalizacion de documentos y archivo. El modelo se distribuye en formato ONNX y funciona exclusivamente en CPU mediante `onnxruntime`, sin necesidad de PyTorch, CUDA ni GPU, lo que lo hace adecuado para despliegues locales y entornos con recursos limitados.

El modelo resuelve la transcripcion de texto impreso y escaneado en malayalam con soporte explicito para tipografia chillu y joiner (ZWJ/ZWNJ), con un vocabulario de 199 clases. Con unos 18 millones de parametros, un tamaño de artefacto de 21,48 MB en INT8 y un tiempo declarado de 0,79 s/pagina en CPU, compite con Tesseract 5.5.0 y OCRia-nano-1.5.2 en paginas malayalam, y se integra con el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, extraccion de tablas HTML y formulas LaTeX.

Su relevancia actual reside en la combinacion de coste computacional minimo, soporte de tipografia malayalam poco habitual en OCR ligero y un enrutador integrado de CPU a VLM (`page_flags`) que permite escalar solo las paginas mas dificiles a un modelo de vision-lenguaje mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR CTC sobre lineas de texto, exportado a ONNX (detalles internos de backbone no disponibles) |
| Parametros totales | ~18M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; anchura dinamica de imagen hasta 2048 px con altura H=80 |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,48 MB, recomendado) y FP16 (`model_fp16.onnx`, 34,15 MB) |
| Idiomas soportados | Malayalam (`ml`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`) + `vocab.json` (199 clases) + `surface_freq.tsv.gz` |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC de lineas de texto exportado a ONNX Runtime, con un vocabulario de 199 clases que incluye letras chillu atomicas y ortografia con joiners ZWJ/ZWNJ. La entrada admite anchura dinamica hasta 2048 px con altura fija de 80 px, y el repositorio ocupa aproximadamente 0,1 GB. Se ofrecen dos precisiones: INT8, orientada a velocidad en CPU, y FP16, orientada a precision. El paquete incluye un lexico de frecuencias de superficie (`surface_freq.tsv.gz`) para reescorado opcional de haces CTC.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF o DPO, ni innovaciones de decodificacion especulativa. El modelo se apoya en el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas HTML y formulas LaTeX, y emite indicadores `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por pagina.

## Capacidades

- Reconocimiento de texto impreso y de archivo en malayalam, con preservacion de letras chillu atomicas y ortografia con ZWJ/ZWNJ.
- Salida estructurada de pagina completa en Markdown, con tablas HTML y formulas LaTeX cuando se usa junto con `pg-ocr-shared-v1`.
- Modo de linea individual (`--mode line`) y modo de pagina completa (`--mode page`) con salida JSON opcional que incluye `page_flags` y latencias.
- Enrutador integrado de CPU a VLM: clasifica paginas en ~7 ms/pagina con indicadores `no_text`, `is_handwritten` y `hard_page_recommend_vlm` para derivar paginas complejas a un VLM.
- Reescorado opcional de haces CTC mediante el lexico `surface_freq.tsv.gz`.
- Ejecucion pura en CPU con `onnxruntime`, sin dependencia de PyTorch ni de GPU.
- No soporta otros idiomas fuera de malayalam ni escritura cursiva libre.

## Casos de uso

- Digitalizacion de fondos bibliotecarios y archivos historicos: el modelo procesa paginas escaneadas en malayalam en 0,79 s por pagina en CPU, lo que permite lotes masivos sin infraestructura GPU y con soporte de tipografia chillu presente en impresos antiguos.
- Extraccion de tablas y formulas en documentos tecnicos: combinado con `pg-ocr-shared-v1`, genera tablas HTML y formulas LaTeX listas para integrar en pipelines de conversion a Markdown o a bases de datos estructuradas.
- Triaje automatico de calidad de pagina: los `page_flags` emitidos en ~7 ms permiten descartar laminas en blanco (`no_text`) y marcar paginas manuscritas o muy degradadas (`is_handwritten`, `hard_page_recommend_vlm`) para enviarlas a un VLM, reduciendo el coste de inferencia en GPU.
- Procesamiento en el borde o en portatiles sin GPU: al requerir solo `onnxruntime` y 21,48 MB en INT8, el modelo puede ejecutarse en servidores modestos o equipos de digitalizacion locales.
- Indexacion y busqueda documental en malayalam: la transcripcion con bajo CER en paginas impresas alimenta indices de texto completo sobre colecciones de libros y boletines oficiales.
- Validacion de OCR existente: el modelo puede usarse como referencia independiente frente a Tesseract 5.5.0 (21,97% de CER estricto en el benchmark declarado) para detectar paginas con transcripcion deficiente y decidir reprocesados.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre un conjunto de 80 paginas en malayalam, en CPU con ONNX Runtime:

| Benchmark | Modelo / motor | Median Rel CER | Micro / Mean Rel CER | Strict CER | Notas / velocidad |
|---|---|---:|---:|---:|---|
| Malayalam (n=80p) | PG-OCR Malayalam v1 (INT8 + lexico, CPU) | 1,94% | 11,67% | 12,14% | 29,1% WER - 0,79 s/pg |
| Malayalam (n=80p) | PG-OCR Multilingual v1 (INT8, CPU) | 1,74% | 6,27% | 6,50% | Opcion universal |
| Malayalam (n=80p) | OCRia-nano-1.5.2 (CPU) | 2,64% | 17,98% | 18,33% | 36,9% WER - 1,22 s/pg |
| Malayalam (n=80p) | Tesseract 5.5.0 (CPU) | 8,94% | 21,75% | 21,97% | 60,2% WER - 0,92 s/pg |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de modelos de lenguaje, al no ser un modelo de texto generativo.

## Requisitos de hardware

- Inferencia en CPU unicamente; no requiere GPU ni CUDA. El modelo INT8 ocupa 21,48 MB y el FP16 34,15 MB en disco, con una huella de memoria en RAM muy reducida (por debajo de 1 GB incluyendo el runtime).
- Cabe en cualquier CPU moderna x86 o ARM; el ejemplo de la API indica `num_threads=4`.
- No aplica GPU recomendada; el modelo esta disenado para ejecutarse sin aceleracion.
- Opciones de despliegue: `onnxruntime` (libreria oficial de este repositorio), con scripts `infer.py` para linea y pagina, y descarga automatica del runtime compartido `loay/pg-ocr-shared-v1` mediante `huggingface_hub`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje con pesos GGUF.
- Latencia declarada: 0,79 s por pagina en CPU para INT8 con lexico; aproximadamente 7 ms por pagina para el calculo de `page_flags`. No se dispone de datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Strict CER (ml, n=80p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Malayalam v1 | ~18M | N/A; ONNX CPU, anchura hasta 2048 px | 12,14% | Apache-2.0 | Hugging Face (loay) |
| PG-OCR Multilingual v1 | No disponible | ONNX CPU | 6,50% | No disponible en la informacion | Hugging Face (loay) |
| OCRia-nano-1.5.2 | No disponible | CPU | 18,33% | No disponible en la informacion | No disponible |
| Tesseract 5.5.0 | No aplica (motor clasico) | CPU | 21,97% | Apache-2.0 | Ampliamente distribuido |

El modelo especifico en malayalam es superado por la variante multilingue del mismo proyecto en CER estricto (6,50% frente a 12,14%), pero la variante malayalam mantiene la ventaja de tamaño minimo y especializacion en tipografia chillu y joiners. Ambos superan a OCRia-nano-1.5.2 y a Tesseract 5.5.0 en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- Orientado a impresos, escaneos de archivo y documentos estructurados; no esta pensado para escritura cursiva libre.
- El CER estricto del 12,14% y el WER del 29,1% indican que en paginas degradadas puede ser necesario el reescorado con lexico o la derivacion a un VLM.
- Los modelos VLM de 1B a 5B en GPU pueden superar a este OCR CTC puro en CPU en paginas severamente degradadas donde el contexto semantico ayuda a resolver tinta perdida.
- Limitado al idioma malayalam; no cubre otros idiomas ni mezcla de idiomas en la misma pagina.
- El reescorado con `surface_freq.tsv.gz` es un componente opcional y su efecto debe validarse en el corpus concreto.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar el archivo `LICENSE` del repositorio antes de empaquetarlo en produccion.
- El proyecto es un esfuerzo personal independiente de loay, sin respaldo de una organizacion; la mantenibilidad a largo plazo debe considerarse en decisiones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-malayalam-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion completa de modelos OCR y layout: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
- Paper, blog y demo: no disponibles en la informacion proporcionada.
