# loay/pg-ocr-malayalam-v1

## Resumen

PG-OCR Malayalam v1 es un modelo de reconocimiento optico de caracteres (OCR) especializado en malayalam, desarrollado por loay como parte de la coleccion Pretty Good OCR (PG-OCR) v1. Se distribuye en formato ONNX para ejecutarse en CPU pura mediante `onnxruntime`, sin dependencias de PyTorch ni GPU, con un modelo INT8 de 21,48 MB y aproximadamente 18 millones de parametros.

El modelo resuelve la digitalizacion de libros impresos, escaneos de archivo y documentos estructurados en malayalam, incluyendo la ortografia moderna y tradicional de letras chillu y ZWJ/ZWNJ (199 clases). Se complementa con el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, reconstruccion de orden de lectura, extraccion de tablas HTML y formulas LaTeX.

Es relevante para proyectos de archivo y digitalizacion con infraestructura limitada: procesa una pagina en 0,79 s en CPU pura con un CER relativo mediano del 1,94% y emite detectores de calidad (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) para enrutar maquinadas complejas a un VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR basado en reconocimiento CTC con backbone convolucional; configuracion de inferencia en `config.json` (detalle arquitectonico completo no disponible) |
| Parametros totales | ~18M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no aplica (imagen-to-text); altura de entrada H=80 y anchura dinamica hasta 2048 px |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | malayalam (codigo `ml`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnxruntime`); vocab en `vocab.json`; lexico opcional `surface_freq.tsv.gz` |
| Clases de vocabulario | 199 (incluye chillu y ZWJ/ZWNJ) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto por linea con decodificacion CTC, disenado para inferencia en CPU con `onnxruntime`. La entrada se normaliza a una altura fija de 80 px con anchura dinamica de hasta 2048 px, y la salida usa un vocabulario de 199 clases que codifica el malayalam preservando chillu atomicos y los joiners ZWJ/ZWNJ de forma diferenciada. Se ofrecen dos precisiones: un checkpoint INT8 destinado a maxima velocidad en CPU y un checkpoint FP16 para flujos sensibles a la precision.

Para la extraccion de pagina completa, el modelo se apoya en `loay/pg-ocr-shared-v1`, que aporta deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas a HTML y reconocimiento de formulas LaTeX. Ademas se incluye `surface_freq.tsv.gz`, un lexico de frecuencias de palabras de 1,12 MB que permite reescorar las hipotesis del decodificador CTC en modo beam. El modelo tambien expone `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por pagina para enrutar paginas al procesamiento selectivo con un VLM.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre procesos de ajuste con RLHF/DPO.

## Capacidades

- Reconocimiento de texto impreso en malayalam linea a linea, con 199 clases que cubren chillu y joiners ZWJ/ZWNJ.
- OCR de pagina completa en modo `page`, con salida en Markdown, tablas HTML y formulas LaTeX combinado con `pg-ocr-shared-v1`.
- Reescoring con lexico de frecuencias (`surface_freq.tsv.gz`) para mejoras adicionales sobre el decodificador CTC.
- Clasificacion ligera de calidad de pagina (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por pagina.
- Inferencia pura en CPU mediante `onnxruntime`, sin PyTorch, CUDA ni GPU.
- Salida estructurada en JSON con `page_flags` y latencias mediante `--output-json`.
- Ejecucion sobre documentos escaneados y libros de archivo en calidad de impresion, no para escritura manuscrita cursiva.

## Casos de uso

- Digitalizacion de archivos historicos en malayalam: el modelo procesa escaneos de libros y documentos de archivo en CPU con 0,79 s por pagina y CER relativo mediano del 1,94%, lo que permite procesar lotes completos en un servidor sin GPU.
- Elaboracion de catalogos y OPAC bibliotecarios: integrado en una pipeline con `pg-ocr-shared-v1`, extrae lineas, orden de lectura y tablas HTML para convertir fichas catalograficas escaneadas en registros estructurados.
- Extraccion de tablas de documentos administrativos: el modo `page` produce tablas en HTML directamente desde la pagina escaneada, util para digitalizar registros y formularios en malayalam.
- Automatizacion de tareas de transcription en editorial publica: libros y revistas malayalam impresos pueden convertirse a Markdown con formulas LaTeX embebidas, aprovechando la sensibilidad del vocabulario a chillu y joiners.
- Preprocesado para un pipeline con VLM: los `page_flags` enrutados en aproximadamente 7 ms permiten descartar paginas en blanco (`no_text`) y escalar solo el 5-10% mas complejo a un VLM, reduciendo costes de GPU.
- Reconocimiento en entornos sin GPU: aplicaciones de escritorio, servidores de bajo recursos o contenedores ligeros donde instalar PyTorch no es viable, gracias a la distribucion ONNX de 21,48 MB (INT8).
- OCR de lineas aisladas para validacion: el modo `--mode line` con `OnnxLineReader` en Python permite integrar el modelo en etapas propias de pre y postprocesado cuando el layout ya esta segmentado.

## Benchmarks y rendimiento

Evaluacion en pagina completa malayalam (`n=80p`) en CPU pura con ONNX:

| Benchmark | Motor | CER rel. mediano ↓ | CER rel. micro/medio ↓ | CER estricto ↓ | WER / TEDS / velocidad |
|---|---|---:|---:|---:|---|
| PG-OCR Malayalam v1 (INT8 + lexico) | ONNX CPU | 1,94% | 11,67% | 12,14% | 29,1% WER · 0,79 s/pg |
| PG-OCR Multilingual v1 (INT8) | ONNX CPU | 1,74% | 6,27% | 6,50% | Opcion universal |
| OCRia-nano-1.5.2 | CPU | 2,64% | 17,98% | 18,33% | 36,9% WER · 1,22 s/pg |
| Tesseract-5.5.0 | CPU | 8,94% | 21,75% | 21,97% | 60,2% WER · 0,92 s/pg |

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU pura con `onnxruntime` (el checkpoint INT8 ocupa 21,48 MB en disco y el FP16 34,15 MB).
- GPU recomendadas: no aplica; el modelo esta disenado para ejecutarse en CPU. No se documenta soporte GPU especifico.
- Cabida en GPU de consumo: irrelevante, ya que no necesita GPU; el requisito es CPU estandar.
- Opciones de despliegue: `onnxruntime` en Python (con `PIL` y `huggingface_hub` para resolver `pg-ocr-shared-v1`), mediante `infer.py` en linea de comandos o con la API `OnnxLineReader`. No se documentan otros servidores (vLLM, TGI, Ollama, llama.cpp).
- Latencia y throughput: 0,79 s por pagina procesada en CPU con INT8 y lexico; aproximadamente 7 ms por pagina para el calculo de `page_flags`. No se especifican la CPU concreta ni hilos; el ejemplo de API usa `num_threads=4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER estricto ↓ (malayalam, CPU) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PG-OCR Malayalam v1 (INT8) | ~18M | H=80, anchura hasta 2048 px | 12,14% | Apache-2.0 | ONNX en Hugging Face |
| PG-OCR Multilingual v1 (INT8) | no disponible | no disponible | 6,50% | Apache-2.0 | ONNX en Hugging Face |
| OCRia-nano-1.5.2 | no disponible | no disponible | 18,33% | no disponible | CPU |
| Tesseract-5.5.0 | no disponible | no restringido | 21,97% | No disponible en esta ficha | Motor OCR abierto |

El modelo multilingue de la misma coleccion obtiene mejor CER en el conjunto medido; PG-OCR Malayalam v1 sigue mejorando sobre OCRia-nano-1.5.2 y Tesseract-5.5.0 en CER estricto y WER, a un tiempo cercano o inferior por pagina.

## Limitaciones y advertencias

- Orientado a texto impreso y de archivo: no se recomienda para escritura manuscrita cursiva.
- Paginas severamente degradadas, revistas ornamentadas o texto muy danado pueden requerir un VLM; los `page_flags` estan disenados para escalar solo esas paginas (aproximadamente 5-10% del total).
- En documentos gravemente degradados, VLMs de 1B-5B en GPU pueden superar al modelo CTC en CPU cuando el contexto semantico ayuda a resolver tinta ausente.
- Solo cubre malayalam; no hay soporte documentado para otros idiomas.
- El CER micro/medio (11,67%) es mas alto que el mediano (1,94%), lo que indica variabilidad alta entre paginas; conviene validar en el dominio propio.
- La extraccion de layout, tablas y formulas requiere `loay/pg-ocr-shared-v1`; el modelo por si solo produce reconocimiento de linea.
- Licencia Apache-2.0 permite uso comercial y modificacion con las obligaciones de atribucion y avisos; no se detectan restricciones adicionales en la informacion disponible.
- Posibles sesgos derivados del dominio de entrenamiento (libros impresos y documentos de archivo) no cuantificados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-malayalam-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue de la coleccion: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
