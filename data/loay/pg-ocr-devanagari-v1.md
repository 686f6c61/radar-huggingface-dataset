# loay/pg-ocr-devanagari-v1

## Resumen

PG-OCR Devanagari v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura devanagari, orientado a hindi, marati, nepalí y sánscrito. Lo desarrolla el autor independiente loay como parte de la familia Pretty Good OCR (PG-OCR), un conjunto de modelos de visión, maquetación y OCR publicados bajo licencia Apache-2.0.

El modelo resuelve la digitalización de libros impresos, escaneos de archivo y documentos estructurados en escrituras devanagari con un enfoque poco habitual: inferencia exclusiva en CPU mediante ONNX Runtime, sin PyTorch ni GPU. Con unos 18 millones de parámetros y un archivo INT8 de 21,55 MB, está pensado para ejecutarse localmente en equipos modestos y para integrarse en pipelines de archivo a gran escala.

Su relevancia actual radica en la combinación de tamaño reducido, coste de despliegue nulo en GPU y una precisión competitiva en sánscrito y devanagari impreso: según la model card, obtiene un CER micro relativo del 8,07 % en devanagari y del 5,11 % en sánscrito (con el modelo de lenguaje de caracteres opcional), frente a alternativas como OCRia-nano, PaddleOCR PP-OCRv5 o Tesseract. Además incorpora un enrutador de calidad de página (`page_flags`) que decide en unos 7 ms por página si conviene escalar a un VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente con decodificacion CTC (inferencia ONNX; detalles internos de capas no disponibles) |
| Parametros totales | Aproximadamente 18 millones (segun la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto); anchura dinamica de entrada de hasta 2048 px con H=80 |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Hindi (hi), marati (mr), sánscrito (sa), nepalí (ne) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`) con `vocab.json` y `config.json` |

Archivos del repositorio:

| Archivo | Tamano | Notas |
|---|---:|---|
| `model_int8.onnx` | 21,55 MB | Opcion recomendada; inferencia CPU mas rapida; anchura dinamica hasta 2048 px; H=80; 379 clases |
| `model_fp16.onnx` | 34,28 MB | Pesos FP16 de mayor precision para flujos sensibles a la exactitud |
| `vocab.json` | 0,004 MB | Vocabulario de caracteres (379 clases) |
| `config.json` | 0,000 MB | Configuracion de arquitectura y decodificacion |
| `sa_charlm6.npz` | 2,49 MB | Modelo de lenguaje de caracteres de 6-gramas opcional para revalorizacion con haz CTC en sánscrito |

## Arquitectura y entrenamiento

El modelo es un lector de lineas de texto con salida CTC (Connectionist Temporal Classification) sobre un vocabulario de 379 clases, empaquetado como grafo ONNX para ejecucion en CPU con `onnxruntime`. La model card describe una arquitectura de inferencia pura (sin fases de entrenamiento en el grafo) con entrada de altura fija de 80 px y anchura dinamica de hasta 2048 px, lo que permite procesar desde recortes de una linea hasta lineas de pagina completa. La decodificacion puede ser directa o con haz CTC apoyado en el modelo de caracteres de 6-gramas `sa_charlm6.npz`, optimizado para sánscrito.

No se dispone de informacion publicada sobre el volumen de datos de entrenamiento, la composicion del dataset, el proceso de anotacion ni si se emplearon tecnicas de ajuste por refuerzo o preferencias. Tampoco se documentan innovaciones mas alla del propio diseno de inferencia CPU-only, la integracion con el runtime compartido `loay/pg-ocr-shared-v1` y el enrutador `page_flags`. Este ultimo emite indicadores ligeros de calidad de pagina (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por pagina para saltar laminas en blanco o derivar paginas manuscritas o muy complejas a un VLM.

## Capacidades

- Reconocimiento de texto impreso en devanagari, con manejo de ligaduras complejas (`halant`, conjuntos consonanticos) y puntuacion vedica y sánscrita.
- Cobertura unificada de hindi, marati, nepalí y sánscrito, incluidas ediciones impresas historicas.
- Lectura de recortes de linea individuales (`--mode line`) y de paginas completas (`--mode page`).
- Salida estructurada de pagina: Markdown con tablas HTML y formulas LaTeX cuando se combina con el runtime compartido `loay/pg-ocr-shared-v1`.
- Deteccion de lineas, segmentacion de maquetacion y reconstruccion del orden de lectura, delegadas en `loay/pg-ocr-shared-v1`.
- Enrutador de calidad de pagina (`page_flags`): `no_text`, `is_handwritten`, `hard_page_recommend_vlm`.
- Revalorizacion CTC opcional con modelo de caracteres de 6-gramas para sánscrito.
- Salida JSON estructurada con indicadores de pagina y latencias (`--output-json`).
- Inferencia en CPU sin PyTorch, CUDA ni GPU.
- No soporta tool calling, razonamiento multimodal generativo, audio ni modo de pensamiento: es un modelo de imagen a texto puro.

## Casos de uso

- Digitalizacion masiva de archivo impreso en hindi, marati, nepalí y sánscrito: ejecutando `infer.py --mode page` sobre escaneos de libros se obtiene texto y maquetacion sin infraestructura GPU, con unos 1,98 s por pagina en CPU, lo que permite desplegar el tratamiento en nodos de computo convencionales.
- Extraccion de tablas de documentos administrativos en devanagari: la combinacion con `loay/pg-ocr-shared-v1` produce tablas HTML que pueden convertirse a CSV o JSON para su carga en sistemas de gestion documental.
- Procesamiento de ediciones vedicas y textos sánscritos academicos: el modelo de caracteres `sa_charlm6.npz` reduce el CER micro relativo al 5,11 % y el WER al 25,2 % en el conjunto de evaluacion de sánscrito, con manejo de puntuacion vedica.
- Filtrado previo y enrutado de calidad en corpus de digitalizacion: el enrutador `page_flags` identifica paginas en blanco (`no_text`) y manuscritas o demasiado complejas (`hard_page_recommend_vlm`) en unos 7 ms por pagina, de modo que solo el 5-10 % de paginas mas dificiles se envia a un VLM mayor, con el consiguiente ahorro de coste.
- Digitalizacion de prensa y publicaciones periodicas historicas en hindi o marati: el modelo esta entrenado para libros impresos y escaneos de archivo, y las paginas con multiples columnas pueden segmentarse con el runtime compartido antes del reconocimiento.
- Busqueda y recuperacion documental en fondos en devanagari: el texto extraido puede indexarse en un motor de busqueda o sistema RAG, dado que el modelo trabaja sin GPU y puede ejecutarse junto al proceso de indexacion.
- Automatizacion de digitalizacion en entornos con recursos limitados: al usar ONNX Runtime INT8 de 21,55 MB y no requerir CUDA ni PyTorch, es viable en servidores sin GPU, contenedores pequenos o equipos de campo.

## Benchmarks y rendimiento

Resultados publicados en la model card (inferencia ONNX pura en CPU):

| Benchmark | Modelo / motor | Median Rel CER | Micro / Mean Rel CER | Strict CER | Notas |
|---|---|---:|---:|---:|---|
| Devanagari (n=120 paginas) | PG-OCR Devanagari v1 (INT8, CPU) | 1,91 % | 8,07 % | 8,87 % | 1,98 s/pagina |
| Devanagari (n=120 paginas) | OCRia-nano-1.5.2 (CPU) | 2,96 % | 12,68 % | 14,00 % | 1,68 s/pagina |
| Devanagari (n=120 paginas) | PaddleOCR PP-OCRv5 (ONNX CPU) | 14,12 % | 25,96 % | 27,26 % | 3,63 s/pagina |
| Devanagari (n=120 paginas) | Tesseract-5.5.0 (CPU) | 3,52 % | 32,56 % | 32,88 % | 0,25 s/pagina |
| Sánscrito (n=90 paginas) | PG-OCR Devanagari v1 (+ `sa_charlm6.npz`) | 2,63 % | 5,11 % | 6,44 % | 25,2 % WER |
| Sánscrito (n=90 paginas) | OCRia-nano-1.5.2 (CPU) | 13,29 % | 15,10 % | 16,60 % | 57,7 % WER |
| Sánscrito (n=90 paginas) | Tesseract-5.5.0 (san) (CPU) | 17,94 % | 20,88 % | 22,46 % | 63,3 % WER |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ya que el modelo no realiza tareas de lenguaje generativo ni de razonamiento simbolico.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. El modelo esta disenado para ejecutarse con `onnxruntime` en CPU estandar (`num_threads` configurable, por ejemplo 4 hilos en el ejemplo de API).
- Memoria: los archivos pesan 21,55 MB (INT8) y 34,28 MB (FP16), por lo que la huella de pesos es minima; el consumo dominante es el de la imagen de entrada (altura 80 px, anchura hasta 2048 px) y las activaciones intermedias.
- GPU recomendadas: no aplica; la model card no documenta ejecucion en GPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` con `python infer.py` (modos `line` y `page`, con `--output-json`) o la API Python `pg_ocr.ctc_model.OnnxLineReader`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de pesos GGUF.
- Latencia y rendimiento estimados: 1,98 s por pagina en devanagari con INT8 en CPU (frente a 1,68 s de OCRia-nano, 3,63 s de PaddleOCR PP-OCRv5 y 0,25 s de Tesseract); aproximadamente 7 ms por pagina para el enrutador `page_flags`.

## Comparativa con modelos similares

| Caracteristica | PG-OCR Devanagari v1 | OCRia-nano-1.5.2 | PaddleOCR PP-OCRv5 (ONNX CPU) | Tesseract-5.5.0 |
|---|---|---|---|---|
| Enfoque | OCR devanagari CPU-only | OCR ligero | OCR multilingue generalista | OCR clasico con modelos por idioma |
| Parametros | Aproximadamente 18 M | No disponible | No disponible | No disponible (no neuronal) |
| Tamano de artefacto | 21,55 MB (INT8) | No disponible | No disponible | No disponible |
| Ejecucion en CPU | Si, nativa (ONNX Runtime) | Si | Si (ONNX CPU) | Si |
| Idiomas devanagari | Hindi, marati, nepalí, sánscrito | No especificado | Multilingue, con soporte parcial | Modelos por idioma (incluido `san`) |
| CER micro relativo en devanagari | 8,07 % | 12,68 % | 25,96 % | 32,56 % |
| CER micro relativo en sánscrito | 5,11 % (con `sa_charlm6.npz`) | 15,10 % | No evaluado en la model card | 20,88 % |
| Salida estructurada (maquetacion, tablas, LaTeX) | Si, con `loay/pg-ocr-shared-v1` | No disponible | Si, pipeline de maquetacion | No |
| Enrutador de calidad de pagina | Si (`page_flags`) | No | No | No |
| Licencia | Apache-2.0 | No disponible | Apache-2.0 (proyecto PaddleOCR) | Apache-2.0 |

## Limitaciones y advertencias

- Orientado a texto impreso y escaneos de archivo: no esta pensado para escritura manuscrita libre o cursiva.
- En paginas gravemente degradadas, con tinta perdida que requiere contexto semantico amplio, los VLM en GPU de 1B a 5B parametros pueden superar a este modelo CTC en CPU. La propia model card recomienda enrutar esas paginas mediante `hard_page_recommend_vlm`.
- La cobertura linguistica se limita a hindi, marati, nepalí y sánscrito; no se documenta soporte para otras lenguas que usan escritura devanagari (por ejemplo, konkani, bodo o maithili) ni para texto en alfabeto latino.
- El uso del modelo de caracteres de 6-gramas para sánscrito es opcional; los resultados de CER del 5,11 % se obtienen solo con el activado.
- La salida de pagina estructurada (maquetacion, tablas HTML, LaTeX) no la genera este modelo por si solo: depende del repositorio auxiliar `loay/pg-ocr-shared-v1`, que debe estar disponible en disco o descargarse mediante `huggingface_hub`.
- Posible riesgo de alucinacion de caracteres en pasajes ilegibles: al ser un modelo CTC sin componente generativo, la decodificacion tiende a producir texto plausible en lugar de marcar zonas ilegibles; conviene validar el resultado en documentos criticos.
- No hay informacion publicada sobre sesgos, composicion del dataset de entrenamiento, procedencia de las imagenes ni evaluacion de sesgos linguisticos o regionales.
- Proyecto personal independiente: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni garantias de soporte.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales documentadas, pero conviene conservar el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-devanagari-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion completa de modelos de vision, maquetacion y OCR: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
