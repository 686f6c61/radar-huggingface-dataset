# loay/pg-ocr-urdu-large-v1

## Resumen

PG-OCR Urdu Large v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en urdu en escritura nastaliq, desarrollado por el usuario loay como parte de su proyecto personal Pretty Good OCR (PG-OCR). Resuelve un problema concreto: la digitalización masiva de libros, prensa y escaneos de archivo en urdu con tipografía nastaliq densa, un caso que los OCR genéricos como Tesseract degradan notablemente (CER superior al 25 %).

La propuesta técnica es inusual: un modelo CTC de ~47 millones de parámetros exportado a ONNX que se ejecuta íntegramente en CPU con `onnxruntime`, sin PyTorch, CUDA ni GPU. Usa una resolución vertical de H=96 y un codificador de 10 capas para separar ligaduras apiladas y grupos de puntos del nastaliq clásico, con anchura dinámica hasta 3072 px.

Su relevancia actual es práctica: consigue 1,21 % de CER mediano y 5,64 % de WER en CPU a 3,81 s por página, y se acompaña de un enrutador de página a VLM (`page_flags`) que detecta páginas manuscritas o difíciles para escalar solo ese 5-10 % a un modelo mayor. Licencia Apache-2.0 y repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR CTC (codificador de 10 capas, resolución vertical H=96, anchura dinámica hasta 3072 px, 493 clases) |
| Parametros totales | ~47 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo imagen-a-texto; ventana de anchura hasta 3072 px) |
| Tipos de cuantizacion | ONNX INT8 (recomendado) y ONNX FP16 |
| Idiomas soportados | Urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC puro para líneas de texto, con un codificador convolucional/transformer de 10 capas y una cabeza CTC de 493 clases (vocabulario de caracteres en `vocab.json`). La decisión de diseño más destacable es la resolución vertical H=96, frente a los H=80 de la variante pequeña (`loay/pg-ocr-urdu-v1`), que aumenta la capacidad para resolver las ligaduras apiladas y los clusters de puntos del nastaliq. La anchura es dinámica hasta 3072 px, lo que permite procesar líneas y páginas de alta resolución sin recortes agresivos.

La inferencia se ejecuta en `onnxruntime` sobre CPU, sin dependencias de PyTorch ni de CUDA. El modelo se integra con `loay/pg-ocr-shared-v1`, un runtime compartido que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX, además de un enrutador de calidad de página que emite las marcas `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en torno a 7 ms por página. No se han publicado en la información disponible datos sobre el volumen de tokens, la composición del dataset de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto impreso en urdu con escritura nastaliq (rtl) sobre libros densos, prensa y escaneos de archivo.
- OCR de alta resolución con H=96 y anchura dinámica de hasta 3072 px.
- Inferencia en CPU exclusivamente, con `onnxruntime` y sin PyTorch ni GPU.
- Salida de línea individual (`--mode line`) y de página completa (`--mode page`) en Markdown, con tablas HTML y fórmulas LaTeX cuando se combina con el runtime compartido.
- Salida estructurada en JSON, con `page_flags` y latencias por página (`--output-json`).
- Enrutado CPU-a-VLM: clasificación rápida de páginas en blanco, manuscritas o especialmente difíciles para derivarlas a un modelo VLM.
- API de Python (`OnnxLineReader`) con control del número de hilos (`num_threads`).
- No incluye generación de texto libre, razonamiento, tool calling, agentes ni capacidades multimodales más allá de la lectura de imagen.

## Casos de uso

- Digitalización de fondo editorial urdu: convertir libros impresos en nastaliq a Markdown con tablas y fórmulas, aprovechando el CER mediano del 1,21 % y el WER del 5,64 % en CPU.
- Archivos y hemerotecas: procesar lotes de escaneos históricos en servidores sin GPU, donde el coste por página a 3,81 s y la ausencia de CUDA simplifican el despliegue.
- Pipelines híbridos CPU-VLM: usar `page_flags` para resolver localmente el 90-95 % de las páginas y enviar solo las marcadas como `is_handwritten` o `hard_page_recommend_vlm` a un VLM mayor, reduciendo el coste de inferencia.
- Extracción de tablas en documentos administrativos en urdu: combinar la lectura de líneas con la extracción de tablas HTML del runtime compartido para volcar datos estructurados a JSON.
- Digitalización de prensa con layout complejo: la segmentación de layout y la reconstrucción del orden de lectura del runtime compartido permiten recuperar columnas y titulares en orden correcto.
- Procesamiento en el borde o en entornos aislados: el tamaño de 51,25 MB en INT8 y la dependencia única de `onnxruntime` permiten empaquetar el OCR en contenedores ligeros o máquinas sin acelerador.
- Indexación y búsqueda documental: volcar el texto reconocido a un motor de búsqueda con el modo JSON para conservar metadatos de página y latencias.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de 160 páginas en urdu, inferencia en CPU con ONNX:

| Benchmark | Modelo / motor | CER rel. mediano ↓ | CER rel. micro/media ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Urdu (n=160p) | PG-OCR Urdu Large v1 (H=96 INT8, CPU) | 1,21 % | 1,74 % | 2,20 % | 5,64 % WER · 3,81 s/página |
| Urdu (n=160p) | PG-OCR Urdu v1 (H=80 INT8, CPU) | 1,47 % | 1,87 % | 2,29 % | 5,90 % WER · 1,89 s/página |
| Urdu (n=160p) | OCRia-nano-1.5.2 (CPU) | 16,55 % | 9,41 % | 9,91 % | 26,87 % WER · 2,05 s/página |
| Urdu (n=160p) | Tesseract-5.5.0 (CPU) | 39,67 % | 25,47 % | 26,08 % | 45,70 % WER · 2,40 s/página |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- Memoria: el artefacto INT8 ocupa 51,25 MB y el FP16 88,88 MB; el repositorio completo mide 0,1 GB.
- GPU recomendadas: ninguna; el modelo no requiere GPU ni CUDA. Cualquier CPU moderna con `onnxruntime` es suficiente y el número de hilos se ajusta con `num_threads`.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y servidores sin acelerador.
- Opciones de despliegue: `onnxruntime` en Python (API `OnnxLineReader` o CLI `infer.py`), integrado con el runtime compartido `loay/pg-ocr-shared-v1` descargable mediante `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Rendimiento: 3,81 s por página en CPU con la variante Large H=96 INT8; el enrutador `page_flags` añade aproximadamente 7 ms por página.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | CER rel. mediano (urdu) | Motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PG-OCR Urdu Large v1 | ~47 M | H=96, anchura hasta 3072 px | 1,21 % | ONNX CPU | Apache-2.0 | Hugging Face (`loay/pg-ocr-urdu-large-v1`) |
| PG-OCR Urdu v1 | No disponible (~21,6 MB de artefacto) | H=80 | 1,47 % | ONNX CPU | No disponible en la información | Hugging Face (`loay/pg-ocr-urdu-v1`) |
| OCRia-nano-1.5.2 | No disponible | No disponible | 16,55 % | CPU | No disponible en la información | No disponible en la información |
| Tesseract-5.5.0 | No aplica (motor clásico) | No disponible | 39,67 % | CPU | No disponible en la información | Proyecto Tesseract |

Frente a Tesseract y OCRia-nano, la ventaja en precisión sobre nastaliq es de un orden de magnitud en CER mediano, a costa de un tiempo por página algo mayor (3,81 s frente a 2,05-2,40 s). Frente a la variante pequeña PG-OCR Urdu v1, la Large gana en precisión pero duplica el tiempo por página.

## Limitaciones y advertencias

- Alcance restringido a impresión y archivo: no está pensado para escritura manuscrita cursiva libre, que debe derivarse a un VLM mediante `is_handwritten`.
- Los VLM en GPU de 1-5 mil millones de parámetros pueden superar a este modelo CTC en páginas gravemente degradadas donde el contexto semántico ayuda a reconstruir tinta ausente.
- Solo soporta urdu; no hay cobertura multilingüe en esta variante (existe un modelo multilingüe separado, `loay/pg-ocr-multilingual-v1`).
- Riesgo de error en tipografía nastaliq muy densa o en escaneos con ruido, aunque el CER publicado es bajo; conviene validar en el corpus propio antes de producción.
- Es un proyecto personal independiente sin proceso de mantenimiento garantizado; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y aviso de licencia; no se documentan restricciones adicionales.
- La salida de página completa depende del runtime compartido `loay/pg-ocr-shared-v1`; sin él, el modelo solo ofrece lectura de líneas.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni evaluación fuera del conjunto de 160 páginas citado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-urdu-large-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Variante pequeña: https://huggingface.co/loay/pg-ocr-urdu-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
