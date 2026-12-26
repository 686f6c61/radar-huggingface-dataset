# loay/pg-ocr-thai-v1

## Resumen

PG-OCR Thai v1 es un modelo de reconocimiento optico de caracteres (OCR) para tailandes desarrollado por el usuario loay dentro de la familia Pretty Good OCR (PG-OCR). Resuelve la digitalizacion de documentos impresos, escaneos de archivo y paginas con tablas en tailandes, incluyendo texto sin espacios entre palabras y diacriticos apilados (vocales y marcas tonales), un caso problematico para los OCR convencionales.

Su rasgo diferencial es que se distribuye exclusivamente en ONNX Runtime para ejecucion pura en CPU, sin PyTorch ni GPU. El modelo INT8 ocupa 21,48 MB y ronda los 18 millones de parametros, con una entrada de altura fija de 80 px y anchura dinamica de hasta 2048 px sobre un vocabulario de 197 clases. Se complementa con el runtime compartido `loay/pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas en HTML y formulas en LaTeX.

Es relevante ahora porque propone un flujo hibrido CPU-VLM: las banderas `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) se emiten en unos 7 ms por pagina y permiten procesar localmente la mayoria del corpus y escalar solo el 5-10% de paginas mas dificiles a un VLM mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR CTC de lineas (red neuronal convolucional/recorrente no detallada en la model card) sobre ONNX Runtime |
| Parametros totales | ~18M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen: altura 80 px, anchura dinamica hasta 2048 px) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,48 MB) y FP16 (`model_fp16.onnx`, 34,14 MB) |
| Idiomas soportados | Tailandes (`th`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), mas `vocab.json`, `config.json` y `charlm6.npz` |

## Arquitectura y entrenamiento

PG-OCR Thai v1 es un lector de lineas con decodificacion CTC que clasifica sobre 197 clases de caracteres, disenado para resolver de forma limpia vocales y marcas tonales tailandesas apiladas en varias capas, asi como prosa continua sin separacion explicita de palabras. La inferencia se ejecuta con `onnxruntime` en CPU a traves de la clase `OnnxLineReader`, que recibe la imagen, el vocabulario y el numero de hilos. El modelo de lineas se combina con `loay/pg-ocr-shared-v1` para el pipeline de pagina completa: deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, tablas HTML y formulas LaTeX.

Incluye `charlm6.npz` (2,49 MB), un modelo de lenguaje de caracteres de 6-gramas para reescorado opcional de haces CTC. Tambien emite banderas de calidad de pagina (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por pagina, pensadas para enrutado automatico entre CPU y VLM. La model card no detalla el conjunto de datos de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento de texto impreso en tailandes, incluidos diacriticos multinivel y prosa sin espacios.
- OCR de linea individual en modo `line` y de pagina completa en modo `page`.
- Salida estructurada de pagina en Markdown con tablas HTML y formulas LaTeX, en colaboracion con `pg-ocr-shared-v1`.
- Extraccion de tablas con reconstruccion HTML.
- Salida JSON estructurada con banderas de pagina y latencias (`--output-json`).
- Enrutado CPU-a-VLM mediante `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`).
- Reescorado opcional de secuencias CTC con un modelo de 6-gramas de caracteres.
- Ejecucion en CPU pura sin PyTorch, CUDA ni frameworks de aprendizaje profundo.
- Sin soporte de tool calling, agentes ni otras modalidades (solo imagen a texto).

## Casos de uso

- Digitalizacion de archivo y bibliotecas: procesar escaneos de libros y documentos impresos en tailandes en una maquina sin GPU, con salida en Markdown y deteccion automatica de paginas en blanco o no textuales mediante `no_text`.
- Extraccion de tablas de informes y formularios: usar el modo `page` junto a `pg-ocr-shared-v1` para reconstruir tablas en HTML (68,5% de TEDS mediano) y alimentar pipelines de extraccion de datos.
- Digitalizacion de documentos oficiales con alto porcentaje de texto impreso a bajo coste: ejecucion local en CPU con latencia de 3,13 s por pagina y modelo INT8 de 21,48 MB, sin necesidad de infraestructura GPU.
- Enrutado hibrido de paginas en pipelines de corpus mixtos: emitir `is_handwritten` y `hard_page_recommend_vlm` en ~7 ms por pagina para derivar solo el 5-10% de paginas mas dificiles a un VLM mayor y procesar el resto en CPU.
- Conversion de formularios y facturas tailandesas a texto estructurado: combinar la salida JSON estructurada con el OCR de lineas para alimentar sistemas de contabilidad o gestion documental.
- Investigacion y prototipado de OCR en entornos sin GPU: instalacion ligera con `uv pip install` y API de Python (`OnnxLineReader`) para experimentar con reescorado CTC mediante `charlm6.npz`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto tailandes de 110 paginas, medidos en CPU:

| Benchmark (th, n=110p) | Modelo / motor | CER rel. mediano ↓ | CER rel. micro/media ↓ | CER estricto ↓ | Notas |
|---|---|---|---|---|---|
| PG-OCR Thai v1 (INT8 + CharLM6, CPU) | loay | 10,02% | 12,31% | 13,77% | TEDS 59,3% medio / 68,5% mediano; 3,13 s/pagina |
| PG-OCR Multilingual v1 (INT8, CPU) | loay | 6,28% | 11,86% | 13,18% | Opcion universal |
| OCRia-nano-1.5.2 (CPU) | tercero | 8,38% | 17,11% | 17,91% | TEDS 46,4%; 5,47 s/pagina |
| PaddleOCR PP-OCRv5 (ONNX CPU) | tercero | 7,86% | 19,73% | 20,49% | TEDS 0,0%; 6,78 s/pagina |
| Tesseract-5.5.0 (CPU) | tercero | 19,38% | 25,13% | 28,04% | TEDS 0,0%; 4,47 s/pagina |

## Requisitos de hardware

- Inferencia pura en CPU: el modelo INT8 ocupa 21,48 MB y el FP16 34,14 MB; no requiere GPU ni CUDA, aunque se puede ejecutar con `onnxruntime` sobre GPU si se desea.
- Cabe en cualquier CPU moderna: la model card no especifica requisitos minimos de RAM, mas alla de la memoria del proceso y del modelo.
- Recomendaciones de GPU: no procede; el diseno es CPU-first y la model card no incluye cifras de GPU.
- Opciones de despliegue: `onnxruntime` (libreria oficial del repo), inferencia por linea con `OnnxLineReader` y pipeline de pagina completa en `loay/pg-ocr-shared-v1`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,13 s por pagina en el benchmark (INT8 + CharLM6 en CPU), con ~7 ms por pagina para las banderas de calidad.

## Comparativa con modelos similares

| Modelo | Enfoque | CER rel. micro/media (th) | TEDS mediano | Velocidad (CPU) | Licencia |
|---|---|---|---|---|---|
| PG-OCR Thai v1 | OCR CTC especializado en tailandes, INT8 + CharLM6 | 12,31% | 68,5% | 3,13 s/pagina | Apache-2.0 |
| PG-OCR Multilingual v1 | OCR CTC multilingue, INT8 | 11,86% | No disponible en la informacion | No disponible | No disponible en la informacion |
| OCRia-nano-1.5.2 | OCR CPU | 17,11% | 46,4% | 5,47 s/pagina | No disponible en la informacion |
| PaddleOCR PP-OCRv5 (ONNX CPU) | OCR multi-modelo CPU | 19,73% | 0,0% | 6,78 s/pagina | No disponible en la informacion |
| Tesseract-5.5.0 | OCR clasico CPU | 25,13% | 0,0% | 4,47 s/pagina | No disponible en la informacion |

## Limitaciones y advertencias

- Orientado a texto impreso y archivistico: no esta pensado para escritura manuscrita libre o cursiva.
- En paginas severamente degradadas o muy complejas, los VLM de 1B-5B en GPU pueden superar a los modelos CTC de CPU, segun la propia model card.
- Ha de complementarse con `loay/pg-ocr-shared-v1` para obtener layout, orden de lectura, tablas y formulas; el modelo por si solo lee lineas.
- Cobertura de idioma limitada a tailandes (`th`).
- Riesgo de alucinacion y errores en texto impreso danado no cuantificado en la model card; las metricas publicadas provienen de un conjunto de 110 paginas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes auxiliares (`charlm6.npz` y el runtime compartido).

## Enlaces

- Hugging Face: https://huggingface.co/loay/pg-ocr-thai-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion completa de OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
