# loay/pg-ocr-cjk-v1

## Resumen

PG-OCR CJK v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en chino, japones y coreano, publicado por loay como parte del conjunto de modelos PG-OCR (Pretty Good OCR). Su objetivo es ofrecer un OCR unificado para libros impresos, escaneos de archivo y documentos estructurados que funcione exclusivamente sobre CPU, mediante ONNX Runtime y sin dependencias de PyTorch ni GPU.

El modelo emplea una arquitectura CTC de reconocimiento de lineas con una cabeza de clasificacion de 7.500 clases que cubre chino simplificado y tradicional, kanji, hiragana, katakana, hangul y texto mixto hangul-hanja. El checkpoint INT8 ocupa 54,18 MB (con unos 50 millones de parametros) y acepta anchos dinamicos de hasta 2048 px con una altura de entrada fija de 80 px. Se acompania del runtime compartido loay/pg-ocr-shared-v1 para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura y extraccion de tablas HTML y formulas LaTeX.

Su interes practico radica en que resuelve un cuello de botella habitual en digitalizacion de fondos CJK: el soporte de texto vertical japones (tategaki) sin GPU. Incluye deteccion automatica de orientacion horizontal/vertical con una precision declarada del 98 % en japones, y un router ligero de calidad de pagina que emite indicadores como no_text, is_handwritten o hard_page_recommend_vlm en unos 7 ms por pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente con decodificacion CTC (a partir de los ficheros descritos como "LineReader" y vocabulario CTC) |
| Parametros totales | ~50 M (segun la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; anchura de entrada dinamica de hasta 2048 px, altura fija de 80 px |
| Tipos de cuantizacion | INT8 (recomendado, 54,18 MB) y FP16 (95,24 MB) |
| Idiomas soportados | zh (simplificado y tradicional), ja, ko (con hangul-hanja mixto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX; incluye vocab.json (7.500 clases), config.json y cjk_postproc.py |
| Libreria de inferencia | onnxruntime (sin PyTorch ni GPU) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un lector de lineas CTC (Connectionist Temporal Classification) con 7.500 clases de salida, pensado para recibir recortes de linea normalizados a 80 px de altura y anchura variable hasta 2048 px. La model card no detalla la arquitectura interna (profundidad, tipo de capas recurrentes o caracteristicas del extractor) ni la composicion del dataset de entrenamiento, el numero de tokens o si se aplico ajuste con RLHF/DPO. Tampoco se indica el tamano del corpus ni si el entrenamiento es sintetico, impreso o mixto.

La innovacion tecnica destacable no esta tanto en la red como en el pipeline que la rodea. El modulo cjk_postproc.py implementa una doble pasada de deteccion de orientacion: primero analiza la geometria de las lineas y despues resuelve empates mediante la probabilidad CTC, de modo que el sistema decide si la pagina es horizontal o vertical, rota 90 grados en sentido antihorario las columnas verticales y aplica orden de lectura de derecha a izquierda en tategaki. Ademas, el modelo expone un router de calidad de pagina (page_flags) que clasifica paginas en unos 7 ms para derivar manuscritos o paginas complejas a un modelo de vision-lenguaje. El repo pesa 0,2 GB e incluye el runtime compartido pg-ocr-shared-v1 para deteccion de lineas, layout, tablas y formulas.

## Capacidades

- Reconocimiento de texto impreso en chino simplificado, chino tradicional, japones (kanji, hiragana, katakana) y coreano (hangul y hangul-hanja mixto) con un unico vocabulario de 7.500 clases.
- Deteccion automatica de orientacion horizontal frente a vertical (tategaki) y decodificacion de columnas verticales con orden de lectura de derecha a izquierda.
- Salida estructurada de pagina completa cuando se combina con loay/pg-ocr-shared-v1: deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas HTML y formulas LaTeX.
- Router de calidad de pagina en CPU con indicadores no_text, is_handwritten y hard_page_recommend_vlm para filtrar placas en blanco y enrutar paginas dificiles a un VLM.
- Inferencia pura en CPU con ONNX Runtime, sin GPU, CUDA ni PyTorch, con hilos configurables (num_threads).
- No dispone de tool calling, function calling, modo de razonamiento, vision general ni generacion de texto libre: es un modelo de imagen a texto limitado a transcripcion OCR.

## Casos de uso

- Digitalizacion de patrimonio bibliografico japones en tategaki: la deteccion automatica de verticalidad y el orden de lectura derecha-izquierda permiten transcribir libros y revistas antiguas escaneadas sin configurar manualmente la orientacion de cada pagina.
- OCR de archivos historicos chinos con tradicion vertical u horizontal mixta: el modelo unifica chino simplificado y tradicional en un mismo vocabulario y una misma inferencia, evitando mantener modelos separados por variante.
- Procesamiento masivo en servidores sin GPU: con 54 MB de pesos INT8 y ONNX Runtime, se puede desplegar en contenedores CPU baratos o en equipos de escritorio y procesar lotes de escaneos sin aprovisionar aceleradores.
- Extraccion de tablas y layout de documentos de oficina CJK: combinado con pg-ocr-shared-v1, produce HTML de tablas y reconstruye el orden de lectura, lo que sirve para digitalizar informes y formularios hacia bases de datos o buscadores.
- Filtrado previo de corpus escaneados: el router page_flags marca paginas vacias o manuscritas en milisegundos, lo que permite descartar placas en blanco y enviar solo manuscritos o paginas complejas a un VLM mas costoso.
- OCR de formularios mixtos coreanos con hangul y hanja: el vocabulario de 7.500 clases cubre la mezcla habitual en documentos legales y administrativos coreanos.
- Pipelines de RAG sobre PDFs asiaticos: la transcripcion por lineas y la reconstruccion del orden de lectura permiten generar texto limpio para indexacion, manteniendo la coherencia en paginas verticales.
- Digitalizacion de revistas y publicaciones coreanas o japonesas con maquetacion compleja: la combinacion de deteccion de layout y orientacion reduce el trabajo manual de recorte por columna.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluacion pura en CPU con ONNX y miden el error de caracter (CER) relativo; no se incluyen MMLU, HumanEval ni GSM8K porque no es un modelo de lenguaje.

| Benchmark | Motor | CER relativo mediano | CER micro / medio | CER estricto | Notas / velocidad |
|---|---|---:|---:|---:|---|
| Chino (zh, n=97 paginas) | PG-OCR CJK v1 (INT8, orientacion automatica) | 22,35 % | 41,41 % | Vertical 15,65 % | 93,8 % precision de orientacion; 6,4 s/pagina |
| Chino (zh, n=97 paginas) | OCRia-nano-1.5.2 (CPU) | 24,66 % | 39,55 % | Vertical 99,78 % | Solo horizontal |
| Chino (zh, n=97 paginas) | PaddleOCR PP-OCRv5 (ONNX CPU) | 39,19 % | 50,13 % | Vertical 89,77 % | 11,0 s/pagina |
| Chino (zh, n=97 paginas) | Tesseract-5.5.0 (CPU) | 64,78 % | 62,55 % | Vertical 80,04 % | 3,6 s/pagina |
| Japones (ja, n=100 paginas) | PG-OCR CJK v1 (INT8, orientacion automatica) | 9,53 % | 29,80 % | Vertical 3,75 % / 10,91 % | 98,0 % precision de orientacion |
| Japones (ja, n=100 paginas) | Tesseract-5.5.0 (CPU) | 47,25 % | 63,10 % | Vertical 48,87 % | 2,7 s/pagina |
| Japones (ja, n=100 paginas) | PaddleOCR PP-OCRv5 (ONNX CPU) | 82,77 % | 73,15 % | Vertical 86,87 % | 4,6 s/pagina |
| Japones (ja, n=100 paginas) | OCRia-nano-1.5.2 (CPU) | 96,33 % | 79,53 % | Vertical 97,65 % | 2,7 s/pagina |
| Coreano (ko, n=80 paginas) | PG-OCR CJK v1 (INT8, orientacion automatica) | 11,38 % | 15,24 % | Horizontal 4,77 % / 5,50 % | Vertical 38,43 % |
| Coreano (ko, n=80 paginas) | Tesseract-5.5.0 (CPU) | 84,91 % | 44,58 % | Horizontal 25,43 % | Vertical 90,14 % |
| Coreano (ko, n=80 paginas) | OCRia-nano-1.5.2 (CPU) | 98,83 % | 45,40 % | Horizontal 22,90 % | Vertical 98,91 % |

## Requisitos de hardware

- Inferencia exclusivamente en CPU: no requiere GPU, CUDA ni PyTorch. El checkpoint INT8 ocupa 54,18 MB en disco y el FP16 95,24 MB; la huella en memoria es pequena en comparacion con modelos VLM.
- Cualquier CPU x86-64 o ARM moderna es suficiente; se recomienda un minimo de 4 hilos (num_threads=4 segun el ejemplo de la API) para latencias de linea interactivas.
- No aplica VRAM de GPU. En caso de existir GPU no se documenta un backend acelerado en el repositorio.
- Opciones de despliegue: ONNX Runtime directo mediante el script infer.py o la clase OnnxLineReader de pg_ocr.ctc_model, con dependencias instalables via uv pip install -r requirements.txt. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Velocidades publicadas en CPU: 6,4 s/pagina en chino, con 93,8 % de precision de orientacion; 98,0 % de precision de orientacion en japones. El router page_flags se ejecuta en aproximadamente 7 ms/pagina. No se proporcionan, por tanto, cifras de latencia por linea ni de throughput agregado.
- El runtime compartido pg-ocr-shared-v1 se localiza por --shared-dir, la variable PG_OCR_SHARED_DIR, un directorio hermano ../pg-ocr-shared-v1 o descarga automatica con huggingface_hub.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | CER mediano publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR CJK v1 | OCR CTC ONNX, solo CPU, con tategaki | zh (simp./trad.), ja, ko | zh 22,35 %; ja 9,53 %; ko 11,38 % | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| OCRia-nano-1.5.2 | OCR en CPU, solo horizontal | zh, ja, ko segun los benchmarks | zh 24,66 %; ja 96,33 %; ko 98,83 % | No disponible | No disponible |
| PaddleOCR PP-OCRv5 | OCR en ONNX CPU | principalemente zh, con soporte ja parcial | zh 39,19 %; ja 82,77 % | No disponible | Proyecto PaddleOCR |
| Tesseract 5.5.0 | OCR clasico en CPU | multilingue, incluidos zh, ja, ko | zh 64,78 %; ja 47,25 %; ko 84,91 % | Apache-2.0 (proyecto Tesseract) | Ampliamente distribuido |

Las cifras de los tres modelos comparados proceden de la tabla publicada por el autor de PG-OCR CJK v1 y no se han verificado de forma independiente. Destaca que la ventaja de PG-OCR CJK v1 es especialmente marcada en japones y coreano, donde los competidores evaluados obtienen CER mucho mas altos, mientras que en chino la diferencia frente a OCRia-nano es reducida en CER mediano y desfavorable en CER micro/medio (41,41 % frente a 39,55 %).

## Limitaciones y advertencias

- El modelo esta orientado a texto impreso, escaneos de archivo y documentos estructurados; no esta disenado para escritura manuscrita libre ni caligrafia cursiva.
- Los CER publicados no son triviales: en chino el CER micro/medio alcanza el 41,41 % y el estricto vertical el 15,65 %. En coreano, el CER estricto vertical sube hasta el 38,43 %, bastante peor que el horizontal. Los resultados dependen notablemente de la calidad del escaneo y del tipo de pagina.
- La precision de orientacion publicada es del 93,8 % en chino y del 98,0 % en japones; el error restante implica paginas mal orientadas que producen transcripciones incorrectas si no se revisa la salida.
- Los benchmarks se han realizado con un protocolo propio del autor y con conjuntos de 97, 100 y 80 paginas; no constituyen una evaluacion independiente y podrian no generalizar a otros corpus.
- Los indicadores page_flags (no_text, is_handwritten, hard_page_recommend_vlm) son heuristica de enrutamiento: paginas manuscritas, revistas ornamentadas o texto muy danado deberian canalizarse a un VLM, como recomienda el propio autor.
- No se documenta soporte para idiomas fuera de zh, ja y ko, ni mezcla de escritura latina en el vocabulario de 7.500 clases; los documentos con texto latino intersalado pueden sufrir errores.
- La licencia Apache-2.0 permite uso comercial, modificacion y redistribucion, pero obliga a incluir el aviso de copyright y la licencia de las porciones heredadas, y exige marcar los cambios realizados.
- El repositorio presenta 0 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-26, por lo que la validacion por parte de la comunidad es muy limitada.
- La ausencia de datos en la model card sobre el dataset de entrenamiento, arquitectura interna y composicion de los benchmarks limita la evaluacion de sesgos y de robustez en dominios no vistos.
- La dependencia del runtime compartido pg-ocr-shared-v1 es necesaria para la salida de pagina completa, tablas y formulas; instalar solo el modelo de lineas no ofrece esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-cjk-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue de la misma familia: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion completa de modelos de OCR y layout: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
