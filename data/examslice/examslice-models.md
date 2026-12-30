# examslice/examslice-models

## Resumen

ExamSlice Models es un conjunto de artefactos ONNX en precisión FP16 publicados por el proyecto ExamSlice para trocear preguntas en examenes en el navegador, sin enviar documentos a servidores externos. El repositorio no contiene un unico modelo de lenguaje, sino una cadena de componentes especializados: deteccion de diseño de pagina, deteccion y reconocimiento de texto (OCR), correccion de distorsion de pagina y un agrupador propio de grafo de diseño 2D.

Los tres bloques principales son PP-DocLayout-Plus-L (62,44 MB), PP-OCRv5 (detector de 42,13 MB y reconocedor de 40,39 MB) y el agrupador de ExamSlice (3,35 MB), mas un vocabulario de caracteres y un corrector de perspectiva opcional (UVDoc, 15,38 MB). Todos los artefactos son derivados Apache-2.0 de PP-DocLayout-Plus-L, PP-OCRv5 y UVDoc, los cuales provienen de PaddleOCR/PaddleX y han sido convertidos a ONNX con pesos en FP16.

Su relevancia radica en que cubre una cadena completa de fragmentacion de examenes desde el modelo de Vision Transformer de diseño, pasando por OCR y un Transformer de disposicion grafica, ejecutada integramente en GPU del navegador mediante WebGPU o en CPU mediante WASM. El tamaño total de los artefactos es de 163,78 MB, lo que hace viable su carga bajo demanda sin requisitos de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de modelos: PP-DocLayout-Plus-L, PP-OCRv5 (detector y reconocedor), UVDoc, y un 2D Layout-Graph Transformer propio (examslice_grouper) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (ONNX, pesos en FP16; no se indican otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con vocabulario y diccionario en JSON y TXT) |

## Arquitectura y entrenamiento

El conjunto esta compuesto por cinco artefactos principales y dos auxiliares incompatibles en la practica: `pp_doclayout_plus_l_fp16.onnx` analiza el diseño de la pagina; `pp_ocr_v5_det_fp16.onnx` localiza bloques de texto; `pp_ocr_v5_rec_fp16.onnx` reconoce caracteres; `examslice_grouper_fp16.onnx` agrupa elementos en la disposicion 2D mediante un transformer de grafo de disposicion ligero (3,35 MB); y `uvdoc_fp16.onnx` aplica correccion de perspectiva opcional. Como soporte se incluyen `pp_ocr_v5_dict.txt` (diccionario de caracteres) y `grouper_vocab.json` (vocabulario del grupper). El manifiesto `manifest.json` v0.1.0 gestiona los ficheros, sus hashes SHA-256 y su caracter obligatorio u opcional.

Los modelos de layout, OCR y dewarp derivan de puntos de control Apache-2.0 de PaddleOCR/PaddleX (`PP-DocLayout-Plus-L`, `PP-OCRv5`, `UVDoc`), convertidos a ONNX con precision FP16 o solo pesos en FP16 para optimizar el rendimiento en WebGPU/WASM. El grupper propio de ExamSlice es un transformer de disposicion grafica 2D que, segun la model card, mantiene una paridad numerica casi sin perdida con las imagenes reales. No se detalla numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Deteccion de diseño de pagina (layout detection) con PP-DocLayout-Plus-L.
- OCR completo: deteccion de regiones de texto con PP-OCRv5 Detector y reconocimiento con PP-OCRv5 Recognizer.
- Agrupacion de fragmentos de texto en preguntas y opciones mediante un transformer de grafo de disposicion 2D.
- Correccion de perspectiva y deformacion de pagina (opcional) con UVDoc.
- Ejecucion integramente en el navegador: WebGPU o WASM sin GPU dedicada.
- No hay informacion sobre tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el diccionario de caracteres PP-OCRv5 esta incluido pero no se especifican idiomas.
- Capacidad especial: procesado local con lista de artefactos gestionada por `manifest.json` (version 0.1.0), con distincion explicita entre ficheros obligatorios y opcionales.

## Casos de uso

- Correccion de examenes en el navegador: el docente sube un PDF de examen y el modelo segmenta preguntas y opciones directamente en su equipo, sin enviar el documento a un servidor externo. Es adecuado porque toda la cadena (layout, OCR, agrupador) se ejecuta localmente en WebGPU/WASM.
- Escaneo de examenes en movil con WebGPU: la detectccion de layout y el OCR permiten digitalizar un examen fotografio desde un dispositivo con navegador compatible. UVDoc corrige la perspectiva de la foto y el grupper devuelve las preguntas como bloques estructurales.
- Anonimizacion y transferencia de documentos academicos: al no salir el contenido del navegador, el modelo reduce la exposicion de datos personales; la salida es solo texto y coordenadas, sin retener la imagen.
- Reconstruccion de tablas y opciones de respuesta: el agrupador de grafo 2D permite separar las opciones (a, b, c, d) de los enunciados y asociarlas a su pregunta original, algo que un OCR lineal no resuelve por si solo.
- Extraccion de datos para analisis pedagógico: el resultado estructurado (preguntas, opciones y numeracion) alimenta un sistema de estadisticas de examenes o de analisis de errores en una aplicacion web sin infraestructura propia.
- Prototipado rapido de herramientas de examen en un navegador: el repo y `manifest.json` permiten cargar los artefactos bajo demanda desde CDN o un paquete local, lo que facilita escribir un MVP sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño total de artefactos es de 163,78 MB (FP16 ONNX), pero no se indica la memoria residente en GPU ni la latencia.
- GPU recomendadas: no disponible. La model card cita ejecucion en navegador con WebGPU; no se nombran modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, presumiblemente, al tratarse de ONNX FP16 orientados a WebGPU/WASM ejecutados en el navegador. No se especifican modelos concretos.
- Opciones de despliegue: carga en navegador via WebGPU o WASM; compatible con herramientas que ejecutan ONNX en el navegador (no se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta cadena). Los checkpoints originales son de PaddleOCR/PaddleX, por lo que tambien podria servir Paddle en servidor, aunque no se detalla.
- Latencia y throughput: no disponibles; no se aportan tiempos por imagen ni por pagina.

## Comparativa con modelos similares

| Modelo | Artefactos | Contexto | Licencia | Despliegue | Observaciones |
|---|---|---|---|---|---|
| ExamSlice Models | 5 modelos ONNX FP16 + 2 vocabularios | no disponible | Apache-2.0 | ONNX/WebGPU/WASM en navegador | Cadena completa de OCR, layout y agrupacion de examenes |
| PaddleOCR / PaddleX (upstream) | PP-DocLayout-Plus-L, PP-OCRv5, UVDoc | no disponible | Apache-2.0 | Paddle / ONNX / WebGPU (mediante conversion) | Origen de los pesos; no incluye el agrupador propio de ExamSlice |
| Tesseract OCR | Modelo LSTM | no disponible | Apache-2.0 | Binario/ WASM (via tesseract.js) | OCR sin cadena de layout de preguntas; no incluye correccion de perspectiva |
| PaddleOCR 3.x standalone | PP-OCRv5 | no disponible | Apache-2.0 | Paddle, ONNX | Mismos checkpoints que ExamSlice, pero sin el agrupador y sin el manifiesto de carga |

## Limitaciones y advertencias

- No hay datos de idiomas, benchmarks ni numero de parametros; no se puede estimar la calidad del reconocimiento mas alla de la licencia Apache-2.0.
- El grupper (`examslice_grouper_fp16.onnx`) es un componente propio del proyecto ExamSlice y no existen datos publicos de su entrenamiento ni de su robustez fuera de examenes academicos.
- El despliegue en navegador exige soporte WebGPU o WASM en el navegador del usuario; los equipos sin GPU pueden tener latencias altas, aunque no se publican medidas.
- Los modelos heredan los sesgos de los checkpoints PaddleOCR/PaddleX; no se documentan sesgos especificos.
- Riesgo de alucinacion en OCR: textos dañados o bajo contraste pueden producir caracteres erroneos; no hay garantia de exactitud.
- Todo el contenido es Apache-2.0, lo que permite uso comercial; la unica obligacion es la atribucion correspondiente a PaddleOCR/PaddleX y a ExamSlice. No se indican clausulas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/examslice/examslice-models
- Repositorio del proyecto: https://github.com/examslice/examslice
- PaddleOCR (origen de PP-OCRv5, PP-DocLayout-Plus-L y UVDoc): no se proporciona enlace especifico en la informacion disponible.
- PaddleX: no se proporciona enlace especifico en la informacion disponible.
