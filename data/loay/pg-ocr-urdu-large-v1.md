# loay/pg-ocr-urdu-large-v1

## Resumen
PG-OCR Urdu Large v1 es un modelo de reconocimiento optico de caracteres (OCR) para urdu en escritura nastaliq, desarrollado por el usuario loay como parte de la coleccion Pretty Good OCR (PG-OCR) v1. Su objetivo es transcribir libros impresos densos, periodicos y escaneos de archivo en urdu con alta fidelidad, ejecutandose integramente en CPU mediante ONNX Runtime, sin necesidad de GPU ni PyTorch.

El modelo se distribuye como ONNX en cuantizacion INT8 (51,25 MB) y FP16 (88,88 MB), con vocabulario de 493 clases y una resolucion vertical de H=96 y 10 capas en el codificador. Se acompana de un paquete de runtime compartido (`loay/pg-ocr-shared-v1`) que aporta deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas en HTML y formulas LaTeX.

Su relevancia actual reside en combinar una precision alta en un idioma y una tipografia poco cubiertos (urdu nastaliq, escritura de derecha a izquierda con ligaduras apiladas) con una huella de 51 MB y ejecucion sin GPU, lo que lo hace adecuado para digitalizacion masiva en archivo y entornos con hardware limitado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de 10 capas con decodificacion CTC para OCR linea a linea (ONNX Runtime) |
| Parametros totales | Aproximadamente 47M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de imagen con ancho dinamico de hasta 3072 px y altura fija H=96 |
| Tipos de cuantizacion | INT8 (por defecto) y FP16 |
| Idiomas soportados | Urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), `vocab.json` y `config.json` |

## Arquitectura y entrenamiento
PG-OCR Urdu Large v1 es un modelo de reconocimiento de texto orientado a lineas, con un codificador convolucional/transformer de 10 capas que procesa imagenes de altura fija H=96 y ancho variable hasta 3072 px. La salida se genera mediante decodificacion CTC sobre un vocabulario de 493 clases de caracteres urdu, lo que permite transcribir texto sin segmentacion previa a nivel de caracter. La resolucion vertical ampliada respecto a su hermano menor (H=80) busca resolver mejor las ligaduras apiladas y los grupos de puntos densos del nastaliq impreso.

El modelo se integra con `pg-ocr-shared-v1` para el procesamiento de pagina completa: deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura (RTL), extraccion de tablas HTML y formulas LaTeX. Ademas, expone un router CPU-to-VLM basado en `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) con una latencia aproximada de 7 ms por pagina, que permite derivar a un VLM solo las paginas mas dificiles. No se dispone de informacion sobre el volumen de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Reconocimiento de texto impreso en urdu con escritura nastaliq y lectura de derecha a izquierda.
- Procesamiento de paginas completas con salida estructurada en Markdown.
- Extraccion de tablas a HTML y de formulas matematicas a LaTeX mediante el runtime compartido `pg-ocr-shared-v1`.
- Deteccion de lineas, segmentacion de layout y reconstruccion del orden de lectura en RTL.
- Inferencia exclusivamente en CPU con ONNX Runtime, sin dependencia de PyTorch, CUDA ni GPU.
- Router integrado de calidad de pagina (`page_flags`) para saltar paginas en blanco o derivar paginas manuscritas o complejas a un VLM.
- Modo linea individual y modo pagina completa; salida en JSON con `page_flags` y metricas de latencia.
- Ancho de imagen dinamico hasta 3072 px, adecuado para escaneos de alta resolucion.

## Casos de uso
- Digitalizacion de archivo de libros y periodicos en urdu: el modelo convierte escaneos de pagina completa en Markdown con texto, tablas HTML y formulas LaTeX usando el runtime compartido, lo que permite procesar fondos documentales historicamente marginados por falta de OCR fiable en nastaliq.
- Procesamiento en servidores sin GPU: al ejecutarse en ONNX Runtime con 51 MB en INT8, se puede desplegar en CPU en contenedores o maquinas modestas, con un coste aproximado de 3,81 s por pagina.
- Pipelines de OCR con derivacion selectiva a VLM: el router `page_flags` identifica paginas manuscritas o muy degradadas en unos 7 ms y las envia a un VLM, mientras el resto (~90-95 %) se resuelve localmente en CPU.
- Extraccion de datos de documentos administrativos y formularios impresos en urdu: la segmentacion de layout y la extraccion de tablas HTML facilitan la conversion de informes y registros a formatos estructurados consumibles por bases de datos.
- Digitalizacion de articulos cientificos o tecnicos en urdu con formulas: la salida LaTeX permite conservar ecuaciones durante la conversion a Markdown o LaTeX.
- Integracion en herramientas de busqueda documental: la transcripcion linea a linea con CER mediano del 1,21 % genera texto indexable para motores de busqueda o sistemas RAG sobre corpus en urdu.
- Procesamiento por lotes en entornos de investigacion: la ausencia de dependencias de PyTorch y la licencia Apache-2.0 permiten reproducir experimentos y comparar resultados con Tesseract u otros motores en CPU.

## Benchmarks y rendimiento
| Benchmark | Modelo / motor | CER relativo mediano ↓ | CER relativo micro / medio ↓ | CER estricto ↓ | Notas / velocidad |
|---|---|---:|---:|---:|---|
| Urdu (n=160p) | PG-OCR Urdu Large v1 (H=96 INT8, CPU) | 1,21 % | 1,74 % | 2,20 % | 5,64 % WER; 3,81 s/pagina |
| Urdu (n=160p) | PG-OCR Urdu v1 (H=80 INT8, CPU) | 1,47 % | 1,87 % | 2,29 % | 5,90 % WER; 1,89 s/pagina |
| Urdu (n=160p) | OCRia-nano-1.5.2 (CPU) | 16,55 % | 9,41 % | 9,91 % | 26,87 % WER; 2,05 s/pagina |
| Urdu (n=160p) | Tesseract-5.5.0 (CPU) | 39,67 % | 25,47 % | 26,08 % | 45,70 % WER; 2,40 s/pagina |

## Requisitos de hardware
- Inferencia exclusivamente en CPU; no requiere GPU ni CUDA. El modelo INT8 ocupa 51,25 MB y el FP16 88,88 MB en disco.
- Cualquier CPU moderna es suficiente; la latencia reportada es de 3,81 s por pagina en modo page con INT8, y de 1,89 s por pagina para la variante H=80.
- El router `page_flags` anade aproximadamente 7 ms por pagina.
- No se especifican modelos de GPU recomendados porque el modelo esta disenado para ejecutarse sin GPU; si se quiere acelerar, habria que recurrir a variantes o motores no documentados en la informacion disponible.
- Opciones de despliegue: ONNX Runtime con el script `infer.py` y la API Python `OnnxLineReader`, ademas del runtime compartido `loay/pg-ocr-shared-v1` para procesamiento de pagina completa. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- El ancho de imagen dinamico llega hasta 3072 px con altura fija H=96, lo que condiciona el coste de memoria y tiempo por pagina.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Rendimiento (CER mediano en urdu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Urdu Large v1 | ~47M | Imagen H=96, ancho hasta 3072 px | 1,21 % | Apache-2.0 | Hugging Face (ONNX) |
| PG-OCR Urdu v1 | No disponible (tamano de repo 21,6 MB) | Imagen H=80 | 1,47 % | No disponible en la informacion | Hugging Face (ONNX) |
| OCRia-nano-1.5.2 | No disponible | No disponible | 16,55 % | No disponible | No disponible |
| Tesseract-5.5.0 | No aplica (motor clasico) | Imagen | 39,67 % | No disponible | Disponible como software libre |

## Limitaciones y advertencias
- Orientado a texto impreso y escaneos de archivo; no esta disenado para escritura manuscrita cursiva.
- En paginas gravemente degradadas, los VLM con GPU de 1B a 5B parametros pueden superarle al aprovechar contexto semantico para reconstruir tinta ausente.
- Solo soporta urdu; no cubre otros idiomas ni escrituras, pese a la existencia de un modelo multilingue separado en la coleccion PG-OCR.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa personal sin garantias de mantenimiento ni soporte.
- El modelo depende del runtime compartido `loay/pg-ocr-shared-v1` para funcionalidades de pagina completa (layout, tablas, formulas); su uso aislado se limita a reconocimiento de lineas.
- No se han documentado sesgos especificos ni tasas de alucinacion; al ser un modelo CTC de OCR, los errores se manifiestan como sustituciones, omisiones o inserciones de caracteres, no como texto inventado semanticamente.
- Los datos de benchmarks proceden de la model card del autor y no se ha detallado la composicion del conjunto de evaluacion (n=160 paginas).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-urdu-large-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
- Modelo hermano de menor tamano: https://huggingface.co/loay/pg-ocr-urdu-v1
