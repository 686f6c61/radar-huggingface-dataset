# loay/pg-ocr-hebrew-v1

## Resumen

PG-OCR Hebrew v1 es un modelo de reconocimiento óptico de caracteres (OCR) para hebreo impreso y documentos de archivo, desarrollado por el usuario loay como parte de la familia PG-OCR (Pretty Good OCR). Se distribuye como grafo ONNX de 21,47 MB en INT8 (34,12 MB en FP16) y ejecuta inferencia exclusivamente en CPU mediante `onnxruntime`, sin PyTorch ni GPU. El modelo resuelve la transcripción de líneas de texto hebreo en orden de lectura derecha a izquierda (RTL), incluyendo tablas estadísticas densas y escaneos históricos.

La arquitectura es un reconocedor CTC de unos 18 millones de parámetros que opera sobre recortes de línea normalizados a altura 80 px y anchura dinámica de hasta 2048 px, con un vocabulario de 167 clases. Se complementa con el repositorio `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX, además de un router de calidad de página (`page_flags`) que emite marcas como `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en unos 7 ms por página.

Su relevancia radica en que compite en precisión con motores de OCR clásicos en CPU (Tesseract, OCRia) con menos de la mitad de CER mediano, y permite desplegar pipelines de digitalización de archivos hebreos en hardware modesto, derivando solo las páginas más complejas a un VLM cuando sea necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR con decodificacion CTC (red neuronal sobre recortes de linea, altura 80 px; arquitectura interna no detallada) |
| Parametros totales | ~18 M (segun la model card, correspondiente al grafo INT8 de 167 clases) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (anchura de entrada dinamica hasta 2048 px; sin contexto textual en el sentido de LLM) |
| Tipos de cuantizacion | INT8 (fichero `model_int8.onnx`, 21,47 MB) y FP16 (fichero `model_fp16.onnx`, 34,12 MB) |
| Idiomas soportados | Hebreo (`he`), incluyendo texto RTL |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), con `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de línea basado en CTC que consume crops de línea en RGB con altura fija de 80 px y anchura dinámica de hasta 2048 px, y emite secuencias sobre un vocabulario de 167 clases definido en `vocab.json`. La decodificación es CTC, orientada a texto impreso y tablas estadísticas en hebreo RTL. El paquete se ejecuta con `onnxruntime` en CPU, sin dependencias de PyTorch, CUDA ni frameworks de deep learning pesados.

No se publican en la información disponible el número de tokens o páginas de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (poco aplicables a un modelo CTC de OCR). La model card sí describe el foco de entrenamiento: documentos impresos modernos, escaneos de móvil, impresión histórica y tablas RTL densas. Tampoco se detalla la arquitectura de la red troncal (tipo de convoluciones o atención lineal), por lo que ese dato queda como no disponible.

## Capacidades

- Reconocimiento de texto hebreo impreso en modo línea (`--mode line`) y en página completa (`--mode page`).
- Salida estructurada a Markdown, con tablas HTML y fórmulas LaTeX cuando se usa junto con `loay/pg-ocr-shared-v1`.
- Detección de líneas, segmentación de layout y reconstrucción del orden de lectura (RTL) mediante el runtime compartido.
- Extracción de tablas HTML y reconocimiento de fórmulas matemáticas LaTeX (vía `pg-ocr-shared-v1`).
- Router de calidad de página en CPU (`page_flags`: `no_text`, `is_handwritten`, `hard_page_recommend_vlm`) con latencia de ~7 ms/página, para saltar páginas vacías o derivar páginas complejas a un VLM.
- Salida JSON estructurada con flags de página y latencia (`--output-json`).
- Ejecución 100 % en CPU con `onnxruntime`, sin GPU ni PyTorch.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de visión para OCR, no un LLM.
- Capacidad multilingüe limitada al hebreo en esta variante (existe una variante separada `loay/pg-ocr-multilingual-v1` para uso multilingüe).

## Casos de uso

- Digitalización de archivos hebreos en CPU: procesar lotes de escaneos históricos con `onnxruntime` en servidores sin GPU, obteniendo Markdown y tablas HTML a través de `pg-ocr-shared-v1`, con un coste aproximado de 6,79 s por página en el benchmark de la model card.
- Pipeline híbrido CPU + VLM: usar `page_flags` para detectar páginas manuscritas o dañadas (`is_handwritten`, `hard_page_recommend_vlm`) y escalar solo el 5-10 % de páginas más difíciles a un VLM, reduciendo coste de GPU.
- Extracción de tablas estadísticas RTL: convertir tablas densas en hebreo a HTML estructurado para su posterior carga en bases de datos o hojas de cálculo, aprovechando la integración con el runtime compartido.
- Digitalización de prensa y libros impresos: transcribir páginas de impresión histórica en hebreo en modo página para generar corpus de texto buscable, con un CER mediano del 10,10 % en el benchmark de 115 páginas.
- Indexación y búsqueda documental: generar texto por línea y reconstruir el orden de lectura RTL para alimentar un índice de búsqueda sobre documentos de archivo.
- Filtrado previo de páginas vacías: descartar placas en blanco (`no_text`) en ~7 ms por página antes de lanzar el OCR completo, acelerando el procesamiento de lotes con muchas páginas sin contenido.
- Procesamiento en entornos con recursos limitados: ejecutar OCR hebreo en estaciones de trabajo o portátiles sin GPU gracias al grafo INT8 de 21,47 MB.

## Benchmarks y rendimiento

Resultados publicados en la model card (CPU puro, ONNX, conjunto hebreo de n=115 páginas):

| Benchmark | Modelo / motor | CER relativo mediano ↓ | CER relativo micro/medio ↓ | CER estricto ↓ | Velocidad / notas |
|---|---|---:|---:|---:|---|
| Hebreo (n=115p) | PG-OCR Hebrew v1 (INT8, CPU) | 10,10 % | 21,44 % | 22,87 % | 6,79 s/página |
| Hebreo (n=115p) | PG-OCR Multilingual v1 (INT8, CPU) | 8,82 % | 18,07 % | 19,17 % | Opción universal |
| Hebreo (n=115p) | OCRia-nano-1.5.2 (CPU) | 22,23 % | 29,27 % | 30,60 % | 4,94 s/página |
| Hebreo (n=115p) | Tesseract-5.5.0 (CPU) | 20,99 % | 32,42 % | 33,95 % | 1,33 s/página |
| Hebreo (n=115p) | kraken-ppocrv6-medium (CPU) | 29,92 % | 36,07 % | No disponible | 96,5 s/página |

No se publican resultados de TEDS ni de otros benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no se requiere GPU; el modelo está diseñado para ejecución en CPU con `onnxruntime`.
- Memoria y almacenamiento: los pesos ocupan 21,47 MB (INT8) o 34,12 MB (FP16); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no aplica para inferencia con este artefacto; no se documenta soporte GPU.
- Compatibilidad con GPU de consumo: irrelevante, ya que el modelo funciona en cualquier CPU estándar; para páginas muy degradadas la model card sugiere derivar a VLMs de 1B-5B en GPU.
- Opciones de despliegue: `onnxruntime` en Python, mediante el script `infer.py` (modos `line` y `page`, con `--output-json`) y la clase `OnnxLineReader` del paquete `pg_ocr.ctc_model`; requiere además el runtime compartido `loay/pg-ocr-shared-v1`.
- Latencia y throughput: ~6,79 s por página en el benchmark de 115 páginas con INT8 en CPU; ~7 ms por página para el router `page_flags`. El número de hilos se configura con `num_threads` en `OnnxLineReader`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER mediano (hebreo, n=115p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Hebrew v1 | ~18 M | Línea hasta 2048 px de anchura, altura 80 px | 10,10 % | Apache-2.0 | ONNX, CPU puro |
| PG-OCR Multilingual v1 | No disponible | No disponible | 8,82 % | No disponible en la información | ONNX, CPU puro |
| OCRia-nano-1.5.2 | No disponible | No disponible | 22,23 % | No disponible en la información | CPU |
| Tesseract-5.5.0 | No disponible | No disponible | 20,99 % | No disponible en la información | CPU |
| kraken-ppocrv6-medium | No disponible | No disponible | 29,92 % | No disponible en la información | CPU |

Los datos de parámetros, contexto y licencia de los modelos comparables no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para texto impreso, escaneos de archivo y documentos estructurados; no está pensado para escritura cursiva manuscrita libre.
- En páginas gravemente degradadas, los VLMs de 1B-5B en GPU pueden superar a este modelo CTC en CPU porque resuelven tinta ausente con contexto semántico.
- Riesgo de errores en páginas complejas: la model card recomienda usar `page_flags` para derivar manuscritos, revistas ornamentadas o texto muy dañado a un VLM.
- Soporte lingüístico limitado al hebreo en esta variante; para otros idiomas hay que usar `loay/pg-ocr-multilingual-v1`.
- Requiere el runtime compartido `loay/pg-ocr-shared-v1` para obtener salida de página completa (detección de líneas, layout, tablas HTML y fórmulas LaTeX); el modelo por sí solo realiza reconocimiento de línea.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y avisos correspondientes.
- El proyecto es una iniciativa personal independiente, sin respaldo corporativo documentado; conviene validar el rendimiento en el corpus propio antes de llevarlo a producción.
- No se documentan sesgos específicos ni tasas de alucinación más allá de los errores de reconocimiento medidos por CER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-hebrew-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Variante multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de OCR y layout: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
