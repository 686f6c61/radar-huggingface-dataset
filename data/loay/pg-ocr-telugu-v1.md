# loay/pg-ocr-telugu-v1

## Resumen

PG-OCR Telugu v1 es un modelo de reconocimiento óptico de caracteres (OCR) para telugu, desarrollado por loay como parte del proyecto personal Pretty Good OCR (PG-OCR). Está diseñado para digitalizar libros impresos, escaneos de archivo y documentos estructurados en telugu, ejecutándose íntegramente en CPU mediante ONNX Runtime sin necesidad de PyTorch ni GPU.

El modelo combina un lector de líneas CTC de aproximadamente 18 millones de parámetros (296 clases, entrada de altura fija H=80 y anchura dinámica hasta 2048 px) con un modelo de lenguaje de caracteres de 6-gramas opcional (`charlm6.npz`, 2,5 MB) para remuestreo por haz. Se acompaña del runtime compartido `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX.

Es relevante porque propone una alternativa ligera y de licencia Apache-2.0 para OCR en telugu, un idioma con recursos limitados, con un CER mediano relativo del 2,98 % en su propio benchmark de 80 páginas, frente al 15,52 % de PaddleOCR PP-OCRv5 en CPU, y con un router de calidad de página (`page_flags`) que permite escalar solo las páginas más difíciles a un VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para OCR de líneas (image-to-text), con salida de 296 clases y altura de entrada H=80; se combina con un runtime de layout compartido y un CharLM de 6-gramas opcional |
| Parametros totales | ~18 M (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); anchura de imagen dinámica hasta 2048 px |
| Tipos de cuantizacion | INT8 (dinámica, archivo `model_int8.onnx`) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Telugu (te) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), vocabulario en `vocab.json`, configuración en `config.json`, LM en `charlm6.npz` |

## Arquitectura y entrenamiento

El modelo principal es un lector de líneas basado en CTC que procesa recortes de imagen de altura fija (H=80) y anchura variable hasta 2048 px, produciendo secuencias de 296 clases (caracteres y símbolos del telugu). Se distribuye en dos precisiones: INT8 (21,52 MB, opción recomendada para CPU) y FP16 (34,22 MB, para flujos sensibles a la precisión). La decodificación puede realizarse por greedy o por búsqueda en haz con el modelo de lenguaje de caracteres de 6-gramas (`charlm6.npz`, 2,5 MB).

El pipeline completo se apoya en el runtime compartido `loay/pg-ocr-shared-v1`, que realiza detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas a HTML y conversión de fórmulas matemáticas a LaTeX. Además, el runtime emite `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por página, lo que permite enrutar automáticamente páginas en blanco, manuscritas o especialmente complejas hacia un VLM. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Reconocimiento de texto impreso en telugu, incluidos signos vocálicos y grupos consonánticos subscritos (*ottulu*), que suelen degradar los OCR genéricos.
- OCR de línea individual (`--mode line`) y de página completa (`--mode page`) con salida en Markdown.
- Extracción de tablas a HTML y de fórmulas matemáticas a LaTeX, a través del runtime compartido `loay/pg-ocr-shared-v1`.
- Reconstrucción del orden de lectura en documentos con layout complejo.
- Router de calidad de página (`page_flags`) con marcas `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en ~7 ms/página.
- Rescoreo opcional con CharLM de 6-gramas para reducir errores en la decodificación CTC.
- Ejecución pura en CPU con ONNX Runtime, sin PyTorch, CUDA ni GPU.
- Salida estructurada en JSON con marcas de página y latencia (`--output-json`).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, visión general).

## Casos de uso

- Digitalización de archivos y bibliotecas: procesar lotes de escaneos de libros y documentos en telugu en servidores sin GPU, con salida Markdown y HTML para catálogos y repositorios digitales; el modelo está orientado específicamente a impresos y escaneos de archivo.
- Extracción de tablas en documentos administrativos: usar el runtime compartido para convertir tablas de formularios y registros impresos a HTML estructurado, aprovechando la segmentación de layout y el orden de lectura.
- Procesamiento de publicaciones con fórmulas: convertir expresiones matemáticas impresas a LaTeX mediante el pipeline compartido, útil en textos técnicos y educativos en telugu.
- Enrutado híbrido CPU-VLM: ejecutar `page_flags` para descartar páginas en blanco y enviar solo el 5-10 % de páginas manuscritas o muy degradadas a un VLM, reduciendo coste de GPU en proyectos de digitalización masiva.
- OCR en entornos con recursos limitados: desplegar el modelo INT8 (21,52 MB) en portátiles, servidores pequeños o dispositivos edge sin GPU, con dependencias mínimas de `onnxruntime`.
- Limpieza de corpus para investigación lingüística: generar transcripciones de libros en telugu con rescoreo CharLM6 para construir corpus de texto de calidad aceptable, con CER mediano relativo reportado del 2,98 %.
- Integración en pipelines documentales: usar la API de Python (`OnnxLineReader`) para procesar recortes de línea dentro de flujos existentes de captura y clasificación de documentos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de 80 páginas en telugu, ejecutados en CPU con ONNX:

| Benchmark | Modelo / Motor | CER rel. mediano ↓ | CER rel. micro/media ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Telugu (n=80p) | PG-OCR Telugu v1 (INT8 + CharLM6, CPU) | 2,98 % | 6,03 % | 6,58 % | 26,4 % WER · 2,02 s/pág. |
| Telugu (n=80p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 15,52 % | 16,31 % | 16,71 % | 54,9 % WER · 20,9 s/pág. |
| Telugu (n=80p) | OCRia-nano-1.5.2 (CPU) | 7,25 % | 19,59 % | 20,11 % | 36,2 % WER · 1,01 s/pág. |
| Telugu (n=80p) | Tesseract-5.5.0 (CPU) | 8,65 % | 20,36 % | 21,35 % | 51,3 % WER · 0,90 s/pág. |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es pura en CPU con ONNX Runtime.
- Tamaño en disco/memoria: 21,52 MB para `model_int8.onnx`, 34,22 MB para `model_fp16.onnx`, 2,5 MB para `charlm6.npz` y 3 KB para `vocab.json`; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. Cualquier CPU x86 moderna con `onnxruntime` es suficiente.
- Cabe en GPU de consumo: sí, pero no es necesario; el diseño es explícitamente CPU-first.
- Opciones de despliegue: ONNX Runtime (librería oficial del modelo), con scripts `infer.py` para línea y página; el runtime compartido `loay/pg-ocr-shared-v1` se descarga o referencia mediante `--shared-dir`, la variable de entorno `PG_OCR_SHARED_DIR` o `huggingface_hub`.
- Latencia y throughput: ~2,02 s por página en el benchmark de 80 páginas con INT8 + CharLM6; los `page_flags` se calculan en ~7 ms por página. Para comparación en el mismo benchmark: PaddleOCR PP-OCRv5 tarda 20,9 s/página, OCRia-nano 1,01 s/página y Tesseract 0,90 s/página.

## Comparativa con modelos similares

| Modelo | Idioma | Enfoque | CER rel. mediano (n=80p) | Licencia | Ejecución |
|---|---|---|---|---|---|
| PG-OCR Telugu v1 | Telugu | CTC + CharLM6, ONNX | 2,98 % | Apache-2.0 | CPU (ONNX) |
| PaddleOCR PP-OCRv5 | Multilingüe | Detección + reconocimiento | 15,52 % | No disponible en esta ficha | ONNX CPU |
| OCRia-nano-1.5.2 | No disponible | OCR ligero | 7,25 % | No disponible en esta ficha | CPU |
| Tesseract-5.5.0 | Multilingüe | LSTM clásico | 8,65 % | No disponible en esta ficha | CPU |

Los datos de CER y latencia proceden del benchmark publicado por el autor en la model card; no se dispone de comparativas independientes.

## Limitaciones y advertencias

- Orientado a impresos, escaneos de archivo y documentos estructurados; no está diseñado para escritura manuscrita en cursiva.
- En páginas severamente degradadas, los VLM de 1B-5B en GPU pueden superar a los modelos CTC puros en CPU, ya que el contexto semántico profundo ayuda a resolver tinta ausente.
- Solo soporta telugu (te); no hay capacidades multilingües.
- El router `page_flags` está pensado para derivar manuscritos y páginas complejas a un VLM; no se recomienda usar el modelo aislado para esos casos.
- Los benchmarks publicados proceden del propio autor sobre 80 páginas; no hay evaluación independiente ni de terceros.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el aviso de licencia del repositorio y de los modelos del runtime compartido.
- El proyecto es un trabajo personal independiente, con 50 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento a largo plazo.
- La model card no detalla datos de entrenamiento, sesgos ni riesgo de alucinación; en OCR el error se manifiesta como sustituciones de caracteres (26,4 % WER en el benchmark), no como invención semántica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-telugu-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
