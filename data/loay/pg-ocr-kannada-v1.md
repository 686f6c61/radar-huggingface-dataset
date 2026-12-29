# loay/pg-ocr-kannada-v1

## Resumen

PG-OCR Kannada v1 es un modelo de OCR en linea (imagen-a-texto) desarrollado por el usuario loay dentro de la coleccion Pretty Good OCR (PG-OCR) v1. Resuelve la digitalizacion de libros impresos, escaneos de archivo y tablas estructuradas en cannares (idioma kn) sobre CPU pura, sin PyTorch ni GPU, mediante ONNX Runtime. El modelo cuenta con aproximadamente 18 millones de parametros, una salida de 330 clases y una anchura dinamica de hasta 2048 px con altura fija de 80 px.

Se distribuye en dos precisiones (INT8 de 21,53 MB y FP16 de 34,24 MB) junto a un modelo de lenguaje de caracteres de 6-gramas (charlm6.npz, 2,5 MB) para rescoring CTC. Su relevancia actual radica en que combina un coste de inferencia muy bajo en CPU con una precision competitiva frente a Tesseract y OCRia-nano en cannares, incluyendo la decodificacion de ligaduras ottakshara y la extraccion de tablas con un 74,2% de TEDS medio. Ademas, incorpora un enrutador CPU-a-VLM basado en page_flags que permite derivar paginas manuscritas o complejas a un VLM mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para reconocimiento de lineas (image-to-text); detalles internos no disponibles |
| Parametros totales | ~18 M (segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; anchura dinamica de hasta 2048 px (H=80) |
| Tipos de cuantizacion | INT8 (model_int8.onnx, 21,53 MB) y FP16 (model_fp16.onnx, 34,24 MB) |
| Idiomas soportados | Kannada (kn) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime); vocabulario en vocab.json; charlm6.npz para rescoring |

## Arquitectura y entrenamiento

PG-OCR Kannada v1 es un modelo de reconocimiento de texto por lineas basado en CTC (Connectionist Temporal Classification), con una salida de 330 clases y una altura de entrada fija de 80 px y anchura dinamica hasta 2048 px. El modelo opera en dos modos segun la model card: modo linea (crop de linea) y modo pagina, en el que se apoya en el runtime compartido loay/pg-ocr-shared-v1 para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas HTML y formulas LaTeX.

El entrenamiento no esta documentado en la informacion disponible: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacada es el uso de un char LM de 6-gramas (charlm6.npz, 2,5 MB) para rescoring de haz CTC opcional, y un enrutador CPU-a-VLM que emite flags de calidad de pagina (no_text, is_handwritten, hard_page_recommend_vlm) en aproximadamente 7 ms por pagina.

## Capacidades

- Reconocimiento de texto impreso y de archivo en cannares (kn), incluidas ligaduras ottakshara.
- Generacion de salida estructurada: Markdown en modo pagina, JSON opcional con page_flags y latencia.
- Extraccion de tablas a HTML mediante el runtime compartido pg-ocr-shared-v1 (100% de recall, 74,2% TEDS medio).
- Reconstruccion de layout, segmentacion y orden de lectura (delegado al runtime compartido).
- Reconocimiento de formulas matematicas a LaTeX (via runtime compartido).
- Enrutador CPU-a-VLM para derivar paginas manuscritas o extremadamente complejas (is_handwritten, hard_page_recommend_vlm).
- Inferencia pura en CPU con onnxruntime, sin dependencia de PyTorch, CUDA ni GPU.
- Rescoring opcional con modelo de caracteres de 6-gramas para decodificacion CTC por haz.

## Casos de uso

- Digitalizacion de libros impresos en cannares: el modelo procesa lineas y paginas enteras en modo page, produciendo Markdown y tablas HTML con precision de ~3,58% de CER mediano (INT8 + CharLM6), lo que lo hace adecuado para bibliotecas y corpus academicos.
- Archivo y preservacion documental: al ejecutarse en CPU con JS/ONNX sin GPU, se puede desplegar en granjas de servidores de bajo coste para escanear lotes historicos de forma continua.
- Extraccion de tablas de informes y formularios: con el runtime pg-ocr-shared-v1 se obtienen tablas en HTML y un 74,2% de TEDS medio, util para migrar documentos impresos a bases de datos estructuradas.
- Enrutamiento selectivo a VLM: el campo page_flags permite descartar paginas en blanco (~no_text) y escalar solo el 5-10% mas dificil (manuscrito o danado) a un VLM mayor, optimizando costes de GPU.
- Pipeline hibrido de OCR de bajo coste en produccion: el modelo actua como primera fase en CPU y, solo cuando page_flags recomienda VLM, se delega a un modelo mayor en GPU, manteniendo una latencia y un coste trazeables.
- Investigacion en OCR de idiomas de la India: al ser un repositorio ONNX ligero con licencia Apache-2.0 y benchmarks publicados, sirve como linea base comparable frente a Tesseract y OCRia-nano en evaluaciones academicas.
- Digitalizacion de colecciones con formulas: el runtime compartido reconoce formulas matematicas a LaTeX, lo que permite procesar textos tecnicos y libros universitarios en cannares.

## Benchmarks y rendimiento

Resultados publicados en la model card (CPU pura, conjunto Kannada n=80p):

| Benchmark | Modelo / motor | CER mediano rel. ↓ | CER micro/medio rel. ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Kannada (n=80p) | PG-OCR Kannada v1 (INT8 + CharLM6, CPU) | 3,58% | 7,93% | 8,18% | 23,5% WER; 74,2% TEDS (100% rec) |
| Kannada (n=80p) | OCRia-nano-1.5.2 (CPU) | 8,85% | 19,28% | 20,09% | 41,1% WER; 78,9% TEDS |
| Kannada (n=80p) | Tesseract-5.5.0 (CPU) | 5,29% | 25,05% | 24,86% | 49,4% WER; 0,0% TEDS |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 MB; el modelo esta disenado para ejecucion 100% en CPU con onnxruntime.
- GPU recomendadas: no aplica; no requiere GPU ni CUDA.
- Cabe en consumer GPU: no aplica; no necesita GPU, funciona en CPU estandar.
- RAM estimada: del orden de decenas de MB para los pesos ONNX (21,53 MB INT8, 34,24 MB FP16) mas overhead de onnxruntime; no disponible el dato exacto.
- Opciones de despliegue: onnxruntime (libreria Python, CLI infer.py), con runtime compartido loay/pg-ocr-shared-v1 descargable via huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: enrutador de flags de pagina en ~7 ms/pagina (INT8, CPU); no se publican cifras detalladas de latencia de reconocimiento de linea/pagina ni throughput global.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento Kannada (CER mediano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PG-OCR Kannada v1 | OCR CTC ONNX (CPU) | ~18 M | H=80, W hasta 2048 px | 3,58% | Apache-2.0 | Hugging Face (loay) |
| OCRia-nano-1.5.2 | OCR CPU | no disponible | no disponible | 8,85% | no disponible | no disponible |
| Tesseract-5.5.0 | OCR clasico CPU | no disponible | no disponible | 5,29% | no disponible | proyecto open source |

PG-OCR Kannada v1 obtiene el menor CER mediano de los tres y es el unico con extraccion de tablas (74,2% TEDS, 100% recall), mientras que Tesseract obtiene 0,0% TEDS. OCRia-nano obtiene 78,9% TEDS pero un CER notablemente peor.

## Limitaciones y advertencias

- Enfoque en impresos y archivo: no esta pensado para escritura manuscrita cursiva libre.
- Riesgo de alucinacion: al ser un modelo CTC con rescoring por LM de caracteres, puede producir sustituciones plausibles en texto muy degradado; se recomienda validar en documentos criticos.
- Idiomas: solo soporta kannada (kn); no cubre otros idiomas de la India.
- Contexto y layout: la deteccion de layout, orden de lectura, tablas y formulas depende del runtime compartido pg-ocr-shared-v1, no unicamente del modelo.
- Paginas muy danadas: los VLM GPU de 1B-5B pueden superarlo en paginas severamente degradadas donde el contexto semantico profundo resuelve tinta ausente.
- Licencia: Apache-2.0 permite uso comercial; aun asi, es un proyecto personal independiente sin garantias.
- Caveats en produccion: descargas bajas (47) y 0 likes en el momento de la ficha; conviene fijar versiones y validar en dominio propio.
- Enrutador CPU-a-VLM: requiere integracion externa del runtime y configuracion del endpoint VLM; los flags (~7 ms/pagina) no eliminan la necesidad de revisar manualmente paginas marcadas.

## Enlaces

- Hugging Face: https://huggingface.co/loay/pg-ocr-kannada-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
