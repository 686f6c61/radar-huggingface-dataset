# loay/pg-ocr-persian-v1

## Resumen

PG-OCR Persian (Farsi) v1 es un modelo de reconocimiento óptico de caracteres (OCR) para persa/farsi desarrollado por el usuario loay dentro de su proyecto personal Pretty Good OCR (PG-OCR). Resuelve la digitalización de libros impresos y documentos de archivo en persa sobre CPU, sin necesidad de GPU ni de PyTorch, mediante un grafo ONNX ejecutado con `onnxruntime`.

El modelo es un lector de líneas basado en CTC con aproximadamente 18 millones de parámetros, altura de entrada fija de 80 píxeles y anchura dinámica de hasta 2048 píxeles, con un vocabulario de 198 clases. Se acompaña de un runtime compartido (`loay/pg-ocr-shared-v1`) que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas LaTeX, además de un enrutador CPU-a-VLM con indicadores de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) calculados en unos 7 ms por página.

Su relevancia actual reside en que ofrece preservación calibrada del ZWNJ (Zero-Width Non-Joiner, `U+200C`) en palabras compuestas y prefijos verbales persas, un detalle ortográfico que suele degradarse en motores OCR genéricos, y en que publica resultados comparativos frente a Tesseract, PaddleOCR, kraken y OCRia ejecutándose todos en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de lectura de líneas con decodificacion CTC (grafo ONNX, entrada H=80, anchura dinamica hasta 2048 px) |
| Parametros totales | Aproximadamente 18 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto; la "ventana" equivale a la anchura maxima de 2048 px por linea) |
| Tipos de cuantizacion | INT8 (dinamica, `model_int8.onnx`, 21,48 MB) y FP16 (`model_fp16.onnx`, 34,14 MB) |
| Idiomas soportados | Persa / farsi (`fa`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), acompanado de `vocab.json`, `config.json` y `surface_freq.tsv.gz` |

Datos adicionales del repositorio: tamano total de 0,1 GB, biblioteca `onnxruntime`, pipeline `image-to-text`, vocabulario de 198 clases y lexico opcional de frecuencias de superficie (`surface_freq.tsv.gz`, 0,53 MB) para reescorado con haz CTC.

## Arquitectura y entrenamiento

El modelo es un lector de lineas de tipo imagen-a-secuencia con cabecera CTC, exportado a ONNX para inferencia en CPU. La entrada se normaliza a una altura fija de 80 píxeles y admite anchura dinamica hasta 2048 píxeles, lo que permite procesar lineas de longitud variable sin recortes rigidos. La salida se decodifica sobre un vocabulario de 198 clases que incluye el caracter ZWNJ (`U+200C`) como simbolo explicito, y puede refinarse mediante decodificacion por haz con el lexico de frecuencias incluido en el repositorio.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO ni sobre innovaciones de entrenamiento especificas. La documentacion disponible solo indica que el modelo esta orientado a libros impresos, escaneos de archivo y documentos estructurados, y que se integra con el runtime compartido `loay/pg-ocr-shared-v1` para la parte de deteccion de lineas, layout, tablas y formulas. El lector de lineas se expone mediante la clase Python `OnnxLineReader` (`pg_ocr.ctc_model`) y mediante el script `infer.py` con modos `line` y `page`.

## Capacidades

- Reconocimiento de texto persa/farsi impreso en lineas individuales y en paginas completas.
- Preservacion calibrada de ZWNJ (`U+200C`) en palabras compuestas y prefijos de plural o verbo (por ejemplo, `می‌رود`, `کتاب‌ها`).
- Salida de pagina completa estructurada en Markdown, con tablas en HTML y formulas matematicas en LaTeX cuando se usa junto al runtime compartido.
- Deteccion de lineas, segmentacion de layout y reconstruccion del orden de lectura (via `loay/pg-ocr-shared-v1`).
- Enrutador integrado CPU-a-VLM mediante `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) con un coste aproximado de 7 ms por pagina.
- Salida JSON estructurada con indicadores de calidad de pagina y latencia (`--output-json`).
- Ejecucion sobre CPU con `onnxruntime`, sin GPU, CUDA ni PyTorch.
- No soporta tool calling, function calling ni razonamiento en varios pasos: es un modelo puramente perceptivo de OCR.
- No cubre escritura manuscrita libre ni idiomas distintos del persa.

## Casos de uso

- Digitalizacion de libros persas de dominio publico: el modelo procesa paginas escaneadas a razon de 2,37 s por pagina en CPU con un CER mediano relativo del 2,30 % sobre el conjunto de libros persas, lo que permite convertir catalogos completos sin infraestructura GPU.
- Archivo y preservacion documental: con el runtime compartido se obtiene Markdown con orden de lectura reconstruido, adecuado para repositorios de bibliotecas y hemerotecas que necesitan texto indexable y trazable.
- Extraccion de tablas de documentos oficiales: la salida HTML de tablas y el indicador `page_flags` permiten separar paginas de formularios o registros contables del resto del lote y volcar los datos a un pipeline posterior.
- Digitalizacion de prensa y revistas historicas: el enrutador `hard_page_recommend_vlm` permite enviar solo el 5-10 % de paginas mas complejas (manuscritos, ilustraciones densas, tinta degradada) a un VLM mayor, manteniendo el resto en CPU local.
- Normalizacion ortografica de corpus persas: la preservacion explicita de ZWNJ reduce el postprocesado necesario en corpus linguisticos destinados a entrenamiento de modelos o a analisis morfologico (`4,37 %` de CER estricto en ZWNJ frente a valores de hasta el 66,23 % de motores comparados).
- Busqueda y recuperacion en acervos escaneados: la generacion de texto limpio con baja tasa de error sobre libros impresos alimenta indices de busqueda full-text sobre fondos que solo existen como imagen.
- Preprocesado de lotes masivos en servidores sin GPU: al ocupar 21,48 MB el fichero INT8 y no requerir PyTorch, multiples instancias pueden convivir en una maquina modesta o en contenedores pequenos junto a otros servicios.
- Clasificacion previa de lotes documentales: los indicadores `no_text` y `is_handwritten` permiten descartar laminas en blanco y detectar paginas que necesitan tratamiento distinto antes de ejecutar el OCR completo.

## Benchmarks y rendimiento

Los resultados publicados corresponden a inferencia exclusiva en CPU con ONNX, comparando CER relativo mediano, CER micro/medio, CER estricto de ZWNJ y velocidad por pagina.

| Benchmark | Modelo / motor | CER mediano rel. ↓ | CER micro/medio rel. ↓ | CER estricto ↓ | Notas / velocidad |
|---|---|---:|---:|---:|---|
| Libros persas (n=80 p) | PG-OCR Persian v1 (INT8 + lexico, CPU) | 2,30 % | 2,49 % | 4,37 % (ZWNJ) | 15,7 % WER · 2,37 s/pg |
| Impresos persas (n=75 p) | PG-OCR Persian v1 (INT8 + lexico, CPU) | 22,39 % | 36,04 % | 40,43 % (ZWNJ) | 3,43 s/pg |
| Impresos persas (n=75 p) | OCRia-nano-1.5.2 (CPU) | 23,77 % | 36,99 % | 41,10 % (ZWNJ) | 3,61 s/pg |
| Impresos persas (n=75 p) | kraken-ppocrv6-medium (CPU) | 41,77 % | 42,93 % | No disponible | 58,8 s/pg |
| Impresos persas (n=75 p) | Tesseract-5.5.0 (CPU) | 51,24 % | 47,95 % | 51,19 % (ZWNJ) | 0,43 s/pg |
| Impresos persas (n=75 p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 59,28 % | 61,28 % | 66,23 % (ZWNJ) | 3,15 s/pg |

No se han publicado resultados de otros benchmarks (por ejemplo MMLU o HumanEval) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante `onnxruntime`; no requiere GPU, CUDA ni PyTorch.
- Peso del modelo: 21,48 MB en INT8 y 34,14 MB en FP16, por lo que la huella de memoria es minima (el modelo cabe en cualquier equipo con unos pocos cientos de MB libres junto al runtime).
- GPU recomendadas: no aplica como requisito; el modelo no esta pensado para ejecucion en GPU. El autor propone escalar a un VLM GPU de 1B-5B parametros solo para el 5-10 % de paginas mas dificiles.
- Cabe en cualquier GPU de consumo, aunque no se aprovecha; el caso natural es CPU.
- Velocidad publicada: 2,37 s por pagina en libros persas y 3,43 s por pagina en el conjunto de impresos persas; el calculo de `page_flags` cuesta unos 7 ms por pagina.
- Opciones de despliegue: `onnxruntime` con Python (`infer.py`, clase `OnnxLineReader`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ONNX de OCR.
- Throughput estimado: no disponible; solo se proporciona latencia por pagina. El fichero `requirements.txt` y la CLI del autor cubren el despliegue basico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | CER mediano rel. en impresos persas (n=75 p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Persian v1 | Aprox. 18 M | Anchura de linea hasta 2048 px | 22,39 % | Apache-2.0 | ONNX en Hugging Face (loay/pg-ocr-persian-v1) |
| OCRia-nano-1.5.2 | No disponible | No disponible | 23,77 % | No disponible | Motor CPU comparado por el autor |
| kraken-ppocrv6-medium | No disponible | No disponible | 41,77 % | No disponible | Motor CPU comparado por el autor |
| Tesseract-5.5.0 | No disponible | No disponible | 51,24 % | No disponible | Motor CPU de codigo abierto |
| PaddleOCR PP-OCRv5 (ONNX CPU) | No disponible | No disponible | 59,28 % | No disponible | Motor CPU de codigo abierto |

La comparativa se limita a los motores evaluados por el autor en su propio banco persa; no hay datos de otros conjuntos independientes. En libros persas el modelo obtiene un 2,30 % de CER mediano y un 15,7 % de WER, con 2,37 s por pagina en CPU.

## Limitaciones y advertencias

- Orientado a impresos y escaneos de archivo: no esta disenado para escritura manuscrita libre ni para caligrafia.
- En paginas severamente degradadas (tinta perdida, textura compleja) un VLM de 1B-5B parametros en GPU puede superarle gracias al contexto semantico; el propio autor recomienda el enrutado selectivo.
- El modelo solo cubre persa/farsi; no hay soporte multilingue en esta variante (existe una variante separada `loay/pg-ocr-multilingual-v1`).
- El CER en el conjunto de impresos persas sube al 22,39 % mediano y al 40,43 % estricto en ZWNJ, muy por encima del 2,30 % de libros; el rendimiento depende fuertemente del tipo de documento.
- El rendimiento en paginas manuscritas o con tablas complejas depende del runtime compartido y, en ultima instancia, de un VLM externo.
- Riesgo de alucinacion bajo en terminos de contenido (es un modelo CTC de transcripcion), pero puede producir confusiones en caracteres persas visualmente proximos y en la reconstruccion del ZWNJ; se recomienda revisar el CER estricto en el dominio propio.
- Licencia Apache-2.0, permisiva para uso comercial con atribucion y con la obligacion de conservar el aviso de licencia; al ser un proyecto personal independiente, no hay soporte ni garantias documentadas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-26, por lo que no existe validacion comunitaria independiente.
- No se documentan sesgos etnicos, dialectales o de dominio de entrenamiento; la ausencia de informacion sobre el dataset impide evaluar posibles sesgos de composicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-persian-v1
- Runtime compartido PG-OCR: https://huggingface.co/loay/pg-ocr-shared-v1
- Variante multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion completa de modelos OCR del autor: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
