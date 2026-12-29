# loay/pg-ocr-cjk-v1

## Resumen

PG-OCR CJK v1 es un modelo especializado en OCR de documentos en chino, japones y coreano desarrollado por el usuario loay dentro de la familia PG-OCR (Pretty Good OCR). Su proposito es realizar reconocimiento de texto sobre paginas impresas y archivisticas tanto en disposicion horizontal como vertical (tategaki), con una arquitectura CTC de aproximadamente 50 millones de parametros y un vocabulario unificado de 7.500 clases.

El modelo se distribuye unicamente en formato ONNX y esta disenado para ejecutarse en CPU sin PyTorch ni GPU, con una version INT8 de 54,18 MB y una version FP16 de 95,24 MB. Se complementa con el runtime `loay/pg-ocr-shared-v1`, que aporta deteccion de lineas, segmentacion de layout, orden de lectura, extraccion de tablas en HTML y formulas LaTeX.

Su relevancia actual radica en que cubre un nicho poco atendido: OCR de alta calidad para texto CJK con soporte nativo de escritura vertical, en un paquete ligero y desplegable en entornos sin acelerador grafico. Ademas, incorpora un router de calidad de pagina (`page_flags`) que permite derivar paginas manuscritas o complejas a un VLM, y una deteccion automatica de orientacion horizontal/vertical con un 98 % de precision en japones segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (modelo de secuencia a secuencia por conexionismo temporal) sobre ONNX, con deteccion dual de orientacion horizontal/vertical en postprocesado |
| Parametros totales | Aproximadamente 50 M (modelo INT8 de 54,18 MB; FP16 de 95,24 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto textual; anchura dinamica de imagen de entrada hasta 2048 px con H=80 |
| Tipos de cuantizacion | INT8 (recomendada) y FP16 |
| Idiomas soportados | Chino (simplificado y tradicional), japones (kanji, hiragana y katakana) y coreano (hangul y hangul-hanja mixto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`) |
| Vocabulario | 7.500 clases unificadas CJK |
| Libreria de inferencia | onnxruntime |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura combina un encoder convolucional con una cabeza de decodificacion CTC sobre un vocabulario unificado de 7.500 clases que cubre caracteres chinos simplificados y tradicionales, kanji, hiragana, katakana y hangul. El modelo opera con altura fija de 80 px y anchura dinamica de hasta 2048 px, lo que permite procesar lineas de texto de longitud variable sin redimensionado agresivo.

El componente diferencial es el postprocesado `cjk_postproc.py`, que implementa una deteccion en dos pasadas: una basada en la geometria de lineas y otra en un desempate de orientacion mediante CTC. Cuando el sistema identifica una pagina vertical (tategaki), rotacion de 90 grados en sentido antihorario para decodificar las columnas y las ordena de derecha a izquierda. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El modelo se acompana de un router integrado de calidad de pagina (`page_flags`) que emite indicadores como `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en unos 7 ms por pagina, permitiendo descartar paginas en blanco o derivar contenido manuscrito y de alta complejidad a un VLM.

## Capacidades

- Reconocimiento de texto (OCR) en chino simplificado, chino tradicional, japones y coreano, incluyendo textos mixtos hangul-hanja.
- Deteccion automatica de orientacion horizontal y vertical (tategaki), con decodificacion de columnas en orden de derecha a izquierda.
- Integracion con el runtime compartido `pg-ocr-shared-v1` para deteccion de lineas, segmentacion de layout, reconstruccion del orden de lectura, extraccion de tablas a HTML y transcripcion de formulas matematicas a LaTeX.
- Router de calidad de pagina basado en flags ligeros (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`).
- Ejecucion pura en CPU mediante onnxruntime, sin dependencia de PyTorch, CUDA ni GPU.
- Inferencia con cuantizacion INT8 o FP16 segun el balance precision/velocidad requerido.

## Casos de uso

- Digitalizacion de archivos historicos en japones: el modelo detecta automaticamente paginas verticales (tategaki), rota las columnas 90 grados y las ordena de derecha a izquierda, lo que permite digitalizar libros y documentos archivisticos sin preprocesado manual de orientacion.
- Procesamiento de documentos chinos en produccion: con una cer mediana relativa del 22,35 % en chino segun los benchmarks del autor y 6,4 s por pagina en CPU, encaja en pipelines de digitalizacion masiva donde no hay GPU disponible.
- Extraccion de tablas de informes coreanos: combinado con `pg-ocr-shared-v1` produce HTML estructurado, adecuado para ingestas en bases de datos o sistemas de gestion documental.
- OCR de formularios y publicaciones mixtas hanja-hangul en coreano: el vocabulario unificado de 7.500 clases gestiona la mezcla de alfabetos sin cambiar de modelo.
- Triaje previo en pipelines con VLM: los flags `page_flags` (unos 7 ms por pagina) permiten descartar paginas en blanco y enrutar paginas manuscritas o complejas a un modelo de vision-lenguaje, reduciendo coste computacional.
- Despliegue en entornos sin GPU (edge, contenedores ligeros, portatiles): el modelo INT8 de 54,18 MB funciona con onnxruntime en CPU estandar, apto para aplicaciones de escritorio o servicios en infraestructura modesta.
- Extraccion de contenido de articulos cientificos en japonais o chino con formulas: la integracion con `pg-ocr-shared-v1` permite obtener texto estructurado y formulas en LaTeX.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en OmniDocBench (chino simplificado, 765 paginas, split v1.6_full_zh):

| Metrica | Valor |
|---|---|
| Overall (ZH-simp) | 65,87 |
| Text Edit Distance | 0,1702 |
| Formula CDM | 49,88 |
| Table TEDS | 64,75 |
| Table TEDS-S | 76,78 |
| Reading Order Edit | 0,2699 |

Resultados declarados en DocAtlas-Bench (test_cjk: ZH / KO / JA):

| Metrica | Valor |
|---|---|
| Overall (CJK) | 57,06 |
| Text Edit Distance | 0,12 |
| Reading Order Edit | 0,09 |
| Table TEDS | 26,11 |

Comparativa de CER relativa mediana declarada por el autor (inferencia CPU):

| Benchmark | Modelo | CER mediana rel. | CER estricta | Notas |
|---|---|---|---|---|
| Chino (n=97p) | PG-OCR CJK v1 (INT8, auto-orient) | 22,35 % | Vertical 15,65 % | 93,8 % precision de orientacion, 6,4 s/pagina |
| Chino (n=97p) | OCRia-nano-1.5.2 (CPU) | 24,66 % | Vertical 99,78 % | Solo horizontal |
| Chino (n=97p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 39,19 % | Vertical 89,77 % | 11,0 s/pagina |
| Chino (n=97p) | Tesseract 5.5.0 (CPU) | 64,78 % | Vertical 80,04 % | 3,6 s/pagina |
| Japones (n=100p) | PG-OCR CJK v1 (INT8, auto-orient) | 9,53 % | Vertical 3,75 % / 10,91 % | 98,0 % precision de orientacion |
| Japones (n=100p) | Tesseract 5.5.0 (CPU) | 47,25 % | Vertical 48,87 % | 2,7 s/pagina |
| Japones (n=100p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 82,77 % | Vertical 86,87 % | 4,6 s/pagina |
| Japones (n=100p) | OCRia-nano-1.5.2 (CPU) | 96,33 % | Vertical 97,65 % | 2,7 s/pagina |
| Coreano (n=80p) | PG-OCR CJK v1 (INT8, auto-orient) | 11,38 % | Horizontal 4,77 % / 5,50 % | Vertical 38,43 % |
| Coreano (n=80p) | Tesseract 5.5.0 (CPU) | 84,91 % | Horizontal 25,43 % | Vertical 90,14 % |
| Coreano (n=80p) | OCRia-nano-1.5.2 (CPU) | 98,83 % | Horizontal 22,90 % | Vertical 9 (dato truncado en la model card) |

Nota: el autor indica que estos resultados son declarados por el creador del modelo y no han sido verificados de forma independiente.

## Requisitos de hardware

- Inferencia unicamente en CPU mediante onnxruntime; no requiere GPU ni CUDA.
- VRAM estimada: no aplica, el modelo no hace uso de aceleracion grafica.
- Memoria y almacenamiento: el peso INT8 ocupa 54,18 MB y el FP16 95,24 MB; el repositorio completo suma 0,2 GB.
- Throughput orientativo segun los benchmarks del autor: 6,4 s por pagina en chino, y entre 2,7 y 4,6 s por pagina para los modelos comparados en japones y coreano. El router `page_flags` consume unos 7 ms por pagina.
- Opciones de despliegue: onnxruntime como libreria principal; el paquete incluye `cjk_postproc.py` para el postprocesado de orientacion. No se documentan otras opciones de servidor (vLLM, TGI, Ollama, llama.cpp) por tratarse de un modelo OCR y no de un modelo de lenguaje.
- Cabe en cualquier CPU moderna de un portatil o servidor sin acelerador; no se especifican minimos de nucleos o RAM.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Contexto / entrada | CER mediana rel. (zh/ja/ko, declarada por el autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PG-OCR CJK v1 | ~50 M, 54,18 MB INT8 | zh, ja, ko | Imagen hasta 2048 px de ancho, H=80 | 22,35 % / 9,53 % / 11,38 % | Apache-2.0 | ONNX en Hugging Face |
| PaddleOCR PP-OCRv5 | No disponible | Multiple (no disponible en detalle) | No disponible | 39,19 % / 82,77 % / no disponible | No disponible | ONNX CPU |
| Tesseract 5.5.0 | No disponible | Multiple CJK | No disponible | 64,78 % / 47,25 % / 84,91 % | No disponible | Binario CPU |
| OCRia-nano-1.5.2 | No disponible | CJK (horizontal) | No disponible | 24,66 % / 96,33 % / 98,83 % | No disponible | CPU |

Nota: los valores de CER comparativos proceden de la model card del autor y no estan verificados de forma independiente. Los datos de parametros, contexto y licencia de los modelos de la comparativa no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos antes de tomar decisiones de produccion sobre ellos.
- La precision de orientacion vertical es de 98 % en japones, pero el CER estricto en vertical para coreano es de 38,43 %, muy superior al horizontal (4,77 % / 5,50 %), lo que limita su fiabilidad en paginas coreanas verticales.
- La extraccion de tablas en DocAtlas-Bench (Table TEDS 26,11) y en OmniDocBench para formulas (Formula CDM 49,88) indica un rendimiento claramente inferior en estructura que en texto plano.
- El modelo procesa imagenes de lineas de texto con altura fija de 80 px; el rendimiento con imagenes de baja calidad, fotografias torcidas o manuscritos no esta documentado.
- Existe un router explicito para derivar paginas manuscritas o complejas a un VLM (`hard_page_recommend_vlm`), lo que implica que el modelo no esta pensado para esos casos.
- No se documentan sesgos linguisticos especificos, pero al cubrir tres idiomas con un vocabulario unificado de 7.500 clases la cobertura de caracteres poco frecuentes o variantes raras puede ser limitada.
- No se dispone de informacion sobre el dataset de entrenamiento, su composicion o su procedencia, lo que dificulta evaluar posibles sesgos o dominio de aplicacion.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin restricciones relevantes, pero no hay informacion adicional sobre terminos de la familia PG-OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-cjk-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingue: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Dataset DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
