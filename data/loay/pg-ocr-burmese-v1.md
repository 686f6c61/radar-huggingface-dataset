# loay/pg-ocr-burmese-v1

## Resumen

PG-OCR Burmese (Myanmar) v1 es un modelo de reconocimiento óptico de caracteres (OCR) para escritura birmana/myanmar publicado por el usuario `loay` como parte de la familia Pretty Good OCR (PG-OCR). Se distribuye en formato ONNX y está diseñado para ejecutarse íntegramente en CPU mediante `onnxruntime`, sin necesidad de GPU, CUDA ni PyTorch. El objetivo declarado es la digitalización de libros impresos y documentos de archivo en birmano.

El modelo sigue una arquitectura CTC image-to-text con unos 18 millones de parámetros y un vocabulario de 302 clases de caracteres, con anchura dinámica de entrada de hasta 2048 px y altura fija de 80 px. El archivo recomendado pesa 21,52 MB en cuantización INT8 y procesa páginas completas en 2,33 s por página en CPU puro.

Su relevancia actual radica en que cubre un nicho poco atendido (OCR de birmano de calidad utilizable en hardware modesto) y en que se acompaña de un runtime compartido (`loay/pg-ocr-shared-v1`) que añade detección de líneas, segmentación de layout, reconstrucción de orden de lectura, extracción de tablas en HTML y un enrutador ligero CPU-a-VLM que marca páginas manuscritas o difíciles para derivarlas a un modelo de visión-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR image-to-text basada en CTC (lector de lineas/pagina, entrada RGB con H=80 y anchura dinamica hasta 2048 px) |
| Parametros totales | ~18 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision a texto; sin ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,52 MB) y FP16 (`model_fp16.onnx`, 34,22 MB) |
| Idiomas soportados | birmano/myanmar (`my`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), acompanado de `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC de imagen a texto orientado a lineas y paginas completas, con salida limitada a un vocabulario de 302 clases que cubre caracteres, mediudiales apiladas, kinzi y glifos circulares del birmano. Se ejecuta sobre ONNX Runtime con soporte de hilos configurable (`num_threads`) y sin dependencias de aprendizaje profundo pesado. El repositorio ocupa aproximadamente 0,1 GB.

No se especifica en la informacion disponible ni el numero de tokens o imagenes de entrenamiento, ni la composicion del dataset, ni si hubo etapas de ajuste supervisado con datos especificos de archivo. Tampoco se detalla la arquitectura interna de red (tipos de capas, backbone convolucional o atencion). Lo unico documentado es la configuracion de inferencia pura en `config.json`, el tamaño aproximado de parametros y la precision de los dos pesos distribuidos.

Como innovacion practica, el sistema incluido en el runtime compartido emite `page_flags` (banderas de calidad de pagina: `no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por pagina, lo que permite enrutar selectivamente entre OCR local en CPU y un VLM mayor.

## Capacidades

- Reconocimiento de texto impreso en escritura birmana/myanmar con salida en Unicode limpio (302 clases, resuelve mediales apiladas, kinzi y glifos circulares).
- Modo linea (`--mode line`) para recortes de una sola linea y modo pagina (`--mode page`) para paginas completas.
- Salida estructurada en Markdown, con extraccion de tablas a HTML y formulas matematicas en LaTeX (segun la model card, gracias al runtime `pg-ocr-shared-v1`).
- Salida JSON opcional con `--output-json`, que incluye `page_flags` y latencias.
- Enrutador de calidad de pagina integrado (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) para derivar paginas complejas a un VLM.
- Ejecucion en CPU sin GPU y sin PyTorch, mediante `onnxruntime`.
- API de Python sencilla (`OnnxLineReader`) y CLI (`infer.py`).
- NO soporta de forma declarada tlpo tool calling ni comportamiento de agentes, al no ser un modelo generativo conversacional.

## Casos de uso

- Digitalizacion de libros impresos en birmano: el modelo procesa paginas completas en 2,33 s en CPU y con un CER mediano del 4,08 %, adecuado para lotes de escaneo masivo en servidores sin GPU.
- Archivo de documentos historicos birmanos: el enrutador de `page_flags` permite detectar de antemano paginas en blanco o manuscritas y derivar solo esas a un VLM, manteniendo el coste de computo bajo.
- Extraccion de tablas de documentos administrativos: con el runtime compartido se obtiene salida HTML de tablas directamente en el flujo de OCR de pagina.
- OCR dentro de un entorno sin GPU: por su huella de 21,52 MB en INT8 y dependencias ligeras, puede integrarse en equipos de escritorio o contenedores CPU-only.
- Pipeline de digitalizacion con enrutamiento adaptativo: combinar el modelo local para el 90-95 % de paginas y un VLM para las dificiles, controlado por las banderas de calida
- Extraccion de lineas individuales para tareas de indexacion: el modo `line` habilita procesar recortes de titulares o campos concretos sin ejecutar la pagina completa.
- Preservacion de documentos con calculo reproducible: por distribuir pesos ONNX fijos y licencia Apache-2.0, es adecuado para proyectos de archivo a largo plazo que requieren trazabilidad del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card para el conjunto birmano/myanmar con `n=87` paginas en CPU puro:

| Benchmark | Motor | CER rel. mediano | CER rel. micro/medio | CER estricto | Notas |
|---|---|---|---|---|---|
| Birmano/myanmar (`n=87p`) | PG-OCR Burmese v1 (INT8, CPU) | 4,08 % | 6,95 % | 7,03 % | WER 34,7 %; 2,33 s/pg |
| Birmano/myanmar (`n=87p`) | OCRia-nano-1.5.2 (CPU) | 13,07 % | 13,85 % | 14,04 % | WER 75,1 %; 3,32 s/pg |
| Birmano/myanmar (`n=87p`) | Tesseract 5.5.0 (CPU) | 26,82 % | 30,88 % | 31,96 % | WER 129,7 %; 2,99 s/pg |

Según la model card, el modelo obtiene un CER 2 veces menor que OCRia-nano-1.5.2 y 4,4 veces menor que Tesseract en este conjunto.

## Requisitos de hardware

- VRAM: 0 GB; el modelo está pensado para ejecución en CPU.
- CPU: se recomienda al menos 2-4 hilos (`num_threads` configurable) para acercarse a los 2,33 s por pagina publicados.
- GPU: no aplica para el flujo basico; la model card indica que VLMs de 1B-5B en GPU todavía pueden superar a modelos CTC CPU en paginas gravemente degradadas.
- Almacenamiento: ~0,1 GB para el repositorio completo; `model_int8.onnx` 21,52 MB y `model_fp16.onnx` 34,22 MB.
- Opciones de despliegue: `onnxruntime` en Python, CLI `infer.py`, y el runtime compartido `loay/pg-ocr-shared-v1` para layout, lectura de orden, tablas y formulas.
- Latencia/throughput: 2,33 s por pagina (INT8, CPU) segun los benchmarks; `page_flags` en ~7 ms por pagina.
- Compatible con cualquier ordenador de sobremesa o portatil; no requiere CUDA ni PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER mediano (BP, n=87) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Burmese v1 (INT8, CPU) | ~18 M | Pagina con altitude dinamica hasta 2048 px, 302 clases | 4,08 % | Apache-2.0 | Hugging Face (`loay/pg-ocr-burmese-v1`) |
| OCRia-nano-1.5.2 (CPU) | no disponible | no disponible | 13,07 % | no disponible | citado en la model card |
| Tesseract 5.5.0 (CPU) | no disponible | no disponible | 26,82 % | Apache-2.0 (Tesseract) | proyecto open source ampliamente disponible |

## Limitaciones y advertencias

- Enfocado a texto impreso y documentos de archivo: no está pensado para escritura manuscrita libre en cursiva.
- Paginas manuscritas, revistas ornamentadas o texto muy deteriorado pueden benefic iar de un VLM mayor; la model card recomienda usar `page_flags` (`is_handwritten`, `hard_page_recommend_vlm`) para derivar ese 5-10 % de paginas mas dificiles.
- Solo cubre birmano/myanmar (`my`); no se documenta soporte multilingue en este modelo concreto (existe una variante separada `loay/pg-ocr-multilingual-v1`, pero no se aportan datos de la misma aquí).
- No contiene un decoder generativo ni mecanismo de contexto semantico; la calidad en paginas degradadas depende de la senal visual, no de conocimiento linguistio profundo.
- No se publican datos de sesgo ni evaluacion en dominios distintos al archivo impreso.
- No se documentan restricciones especificas de licencia: Apache-2.0 permite uso commercial e comercialización con atribucion y terminos de la licencia.
- Riesgo de errores en caracteres apilados o marcas diacriticas en necesitas de alta resolucion, aunque la model card declara el uso de salida Unicode limpia y 2x menor CER que el competidor.
- El uso de modos pagina, tablas y formulas depende del runtime compartido `pg-ocr-shared-v1`; sin el, las capacidades se limitan al reconocimiento CTC de lineas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-burmese-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion completa de OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
