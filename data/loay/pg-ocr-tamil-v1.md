# loay/pg-ocr-tamil-v1

## Resumen

PG-OCR Tamil v1 es un modelo de reconocimiento optico de caracteres (OCR) para tamil, desarrollado por loay como parte del proyecto PG-OCR (Pretty Good OCR). Resuelve la digitalizacion de libros impresos, escaneos de archivo y documentos estructurados en tamil mediante inferencia exclusiva en CPU con ONNX Runtime, sin necesidad de GPU ni de PyTorch.

El modelo tiene aproximadamente 18 millones de parametros en un archivo INT8 de 21,52 MB (o 34,22 MB en FP16), con una salida de hasta 297 clases de caracteres y anchura dinamica de hasta 2048 px (H=80). Se combina con el runtime compartido loay/pg-ocr-shared-v1 para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas HTML y formulas LaTeX, ademas de emitir indicadores de calidad de pagina (page_flags) para derivar paginas dificiles a un VLM.

Su relevancia actual radica en el rendimiento reportado: 0,85 % de CER mediano en 80 paginas tamil, a 0,83 s/pagina en CPU pura, siendo casi el doble de rapido y entre 1,5 y 2,8 veces mas preciso que las lineas base abiertas de CPU probadas. Requiere la dependencia loay/pg-ocr-shared-v1 para la salida estructurada de pagina completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red CTC sobre ONNX Runtime (modelo de lectura de lineas) |
| Parametros totales | Aproximadamente 18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Anchura dinamica de imagen hasta 2048 px (H=80) |
| Tipos de cuantizacion | INT8 (recomendado) y FP16 |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_int8.onnx, model_fp16.onnx) |

## Arquitectura y entrenamiento

PG-OCR Tamil v1 es un modelo de reconocimiento de lineas basado en CTC (Connectionist Temporal Classification) exportado a ONNX Runtime para inferencia en CPU. La model card no detalla la arquitectura interna (tipo de backbone ni composicion de capas), solo indica la configuracion de decodificacion y la salida: 297 clases, altura de entrada de 80 px y anchura dinamica hasta 2048 px. Los archivos incluidos son model_int8.onnx, model_fp16.onnx, vocab.json (297 clases de caracteres) y config.json.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. El modelo se complementa con loay/pg-ocr-shared-v1, que aporta deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas HTML, formulas LaTeX y un router CPU-a-VLM (page_flags) que emite los avisos no_text, is_handwritten y hard_page_recommend_vlm en aproximadamente 7 ms por pagina.

## Capacidades

- Reconocimiento de texto impreso en tamil a nivel de linea y de pagina completa.
- Salida estructurada de pagina: Markdown, tablas HTML y formulas LaTeX mediante el runtime compartido.
- Deteccion y segmentacion de layout y reconstruccion del orden de lectura (via loay/pg-ocr-shared-v1).
- Indicadores de calidad de pagina (page_flags) para enrutar paginas manuscritas o dificiles a un VLM.
- Ejecucion en CPU pura con ONNX Runtime, sin CUDA ni PyTorch.
- Decodificacion CTC con altura fija de 80 px y anchura dinamica hasta 2048 px.
- Soporte de salida JSON estructurada con page_flags y latencias.
- No dispone de capacidades de vision general, razonamiento, generacion conversacional, tool calling ni agentes.

## Casos de uso

- Digitalizacion de libros impresos en tamil: procesar paginas escaneadas a 0,83 s/pagina en CPU, con 0,85 % de CER mediano, para construir corpus de texto a partir de fondos editoriales sin GPU.
- Archivo y bibliotecas digitales: procesar lotes de escaneos historicos utilizando el router page_flags para omitir paginas en blanco (no_text) y derivar las manuscriptas (is_handwritten) a un VLM.
- Extraccion de tablas de documentos estructurados: obtener tablas HTML y Markdown mediante el runtime compartido, util en informes y actas impresas en tamil.
- Digitalizacion de formulas y contenido tecnico: convertir formulas en LaTeX para libros y apuntes impresos, gracias a la salida LaTeX del runtime compartido.
- Pipeline de OCR en entorno sin GPU: desplegar en servidores CPU o portatiles con onnxruntime, evito dependencias de PyTorch y CUDA.
- Automatizacion de documentos de oficina: salida JSON estructurada para integrar el texto reconocido en flujos de indice o busqueda documental.
- Enrutado selectivo a VLM en produccion: procesar localmente el 90-95 % de paginas en CPU y escalar solo las paginas marcadas hard_page_recommend_vlm a un modelo de vision-lenguaje mayor.

## Benchmarks y rendimiento

| Benchmark | Modelo / Motor | CER relativo mediano ↓ | CER relativo micro/medio ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Tamil (n=80p) | PG-OCR Tamil v1 (INT8, CPU) | 0,85 % | 4,76 % | 5,27 % | 13,1 % WER · 0,83 s/pg |
| Tamil (n=80p) | OCRia-nano-1.5.2 (CPU) | 1,48 % | 7,10 % | 7,74 % | 16,7 % WER · 1,55 s/pg |
| Tamil (n=80p) | Tesseract-5.5.0 (CPU) | 1,38 % | 10,29 % | 11,38 % | 27,7 % WER · 1,02 s/pg |
| Tamil (n=80p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 4,77 % | 13,38 % | 14,67 % | 44,3 % WER · 3,68 s/pg |

## Requisitos de hardware

- VRAM: 0 GB; el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: ninguna; no requiere GPU. Alternativa compatible: cualquier CPU con soporte de ONNX Runtime.
- Cabe en cualquier CPU de consumo; el archivo INT8 ocupa 21,52 MB y el FP16 34,22 MB.
- Opciones de despliegue: onnxruntime (libreria principal), CLI infer.py, API Python (OnnxLineReader) y runtime compartido loay/pg-ocr-shared-v1.
- Latencia y throughput reportados: 0,83 s/pagina (INT8 en CPU) y aproximadamente 7 ms/pagina para el router page_flags.
- No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / anchura | Licencia | Estado | Rendimiento tamil (CER mediano) |
|---|---|---|---|---|---|
| PG-OCR Tamil v1 | Aprox. 18 M | 2048 px | Apache-2.0 | Disponible en HF | 0,85 % |
| OCRia-nano-1.5.2 | No disponible | No disponible | No disponible | No disponible | 1,48 % (CPU) |
| Tesseract-5.5.0 | No disponible (tradicional) | No disponible | No disponible | No disponible | 1,38 % (CPU) |
| PaddleOCR PP-OCRv5 (ONNX CPU) | No disponible | No disponible | No disponible | No disponible | 4,77 % |

## Limitaciones y advertencias

- Enfocado a texto impreso y escaneos de archivo; no esta pensado para escritura cursiva libre.
- Las paginas manuscritas, revistas ornamentadas o texto muy danado deben enrutarse a un VLM mediante page_flags (is_handwritten, hard_page_recommend_vlm).
- Los VLM de GPU de 1B-5B pueden superar a los modelos CTC puros en CPU en paginas severamente degradadas donde el contexto semantico resuelve tinta ausente.
- Riesgo de alucinacion en OCR: el modelo puede generar caracteres incorrectos en lineas borrosas; el CER reportado no es cero.
- Solo soporta tamil (ta); no reconoce otros idiomas.
- La salida estructurada de pagina completa depende del runtime compartido loay/pg-ocr-shared-v1.
- Licencia Apache-2.0 apta para uso comercial; no se indican restricciones adicionales.
- Audiencia limitada: 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad.
- No hay datos publicados sobre sesgos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/loay/pg-ocr-tamil-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion completa OCR: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
