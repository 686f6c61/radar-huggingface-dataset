# byrizki/rusto-models

## Resumen

RustO Pre-trained OCR Models es una colección de modelos preentrenados de reconocimiento óptico de caracteres (OCR) publicada por el desarrollador byrizki, orientada a su framework de inferencia en Rust puro denominado RustO. No se trata de un modelo único, sino de un catálogo de componentes (detección de texto, reconocimiento, clasificación de orientación, análisis de layout, dewarping de documentos y decodificación de fórmulas matemáticas) empaquetados en tres formatos de pesos: MNN, RTen y ONNX.

El objetivo del proyecto es habilitar inferencia OCR neuronal sin dependencias de C/C++ nativo, de modo que pueda ejecutarse en Rust, Python, Node.js, WebAssembly, Android, iOS, React Native, C# .NET, Go y Flutter. Los modelos se distribuyen con cabeceras CORS habilitadas para acceso directo por URL, lo que facilita su consumo desde aplicaciones web y entornos serverless.

El repositorio ocupa 3,0 GB e incluye variantes de las familias PP-OCRv4, PP-OCRv5 y PP-OCRv6 (en tamaños tiny, small, medium, mobile y server, con cuantizaciones FP16 e INT8), además de un motor propio de layout y multiescritura denominado Indra OCR. La licencia es MIT y la fecha de creación del repositorio es el 2 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de detección y reconocimiento de texto (familia PP-OCR) más módulos auxiliares de layout, orientación, dewarping y decodificación matemática; arquitectura interna no especificada |
| Parametros totales | no disponible (se publican tamaños de fichero por componente, no recuentos de parámetros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión OCR, no de lenguaje) |
| Tipos de cuantizacion | FP32 por defecto, FP16 (`ppocrv6-tiny-fp16`), INT8 (`ppocrv6-tiny-int8`, `ppocrv6-small-int8`, `ppocrv6-medium-int8`) |
| Idiomas soportados | Multilingüe: latino, árabe, cirílico, devanagari (hindi), griego, eslavo oriental, coreano, tamil, CJK (chino, japonés, coreano) y reconocedor RTL (árabe, persa, urdu); lista completa no disponible |
| Licencia | MIT |
| Formato de pesos | MNN (`.mnn`), RTen (`.rten`), ONNX (`.onnx`); diccionarios en `.txt` y metadatos en `.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de las redes. Se trata de un conjunto de modelos de visión por computador para OCR, con componentes separados para detección de regiones de texto y reconocimiento de caracteres, siguiendo el esquema clásico de dos etapas de la familia PP-OCR de PaddleOCR. El catálogo incluye además módulos especializados: clasificador de dirección de línea de texto (180°), detector de orientación de página, dewarping 3D de documentos (`modules/uvdoc`, 31 MB), análisis de layout con dos taxonomías (CDLA de 10 clases y PubLayNet de 5 clases) y un pipeline completo de reconocimiento de fórmulas matemáticas con encoder, decoder inicial, decoder autorregresivo y vocabulario LaTeX.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los modelos PP-OCR proceden presumiblemente del ecosistema PaddleOCR, pero la model card no confirma el proceso de entrenamiento ni las modificaciones aplicadas por el autor. La innovación técnica destacable es el empaquetado multiplataforma sin dependencias nativas, con motores de inferencia propios en Rust puro (`rusto-nn` para MNN y `rusto-rten` para RTen).

## Capacidades

- Detección de regiones de texto en imágenes de documentos y escenas.
- Reconocimiento de texto en múltiples escrituras: latino, árabe, cirílico, devanagari, griego, eslavo oriental, coreano, tamil y CJK.
- Reconocimiento de texto en dirección derecha-a-izquierda (árabe, persa, urdu).
- Clasificación de orientación de página y de dirección de línea de texto (corrección de 180°).
- Dewarping 3D de documentos curvados o fotografiados en perspectiva.
- Análisis de layout documental con dos esquemas de clases (CDLA 10 clases, PubLayNet 5 clases).
- Detección y decodificación de fórmulas matemáticas a LaTeX mediante pipeline encoder-decoder.
- Clasificación de sistema de escritura y ordenación neuronal de lectura y columnas.
- Inferencia multiplataforma: Rust, Python, Node.js, WebAssembly, Android, iOS, React Native, C# .NET, Go y Flutter.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-step; no es un modelo de lenguaje.

## Casos de uso

- Digitalización masiva de documentos escaneados: el pipeline Indra OCR combina detección, reconocimiento, clasificación de orientación y análisis de layout para extraer texto estructurado de facturas, contratos y formularios, con corrección de páginas giradas y documentos curvados.
- Procesamiento de documentos históricos multilingües: los reconocedores específicos por escritura (árabe, cirílico, devanagari, griego, tamil) permiten abordar corpus con mezcla de alfabetos sin cambiar de motor.
- Extracción de fórmulas matemáticas a LaTeX: el pipeline `math_enc`/`math_dec_init`/`math_dec_step` convierte expresiones manuscritas o impresas en código LaTeX editable, útil en plataformas educativas y publicaciones científicas.
- OCR en el navegador mediante WebAssembly: los pesos en formato RTen permiten ejecutar reconocimiento de texto íntegramente en el cliente sin backend, reduciendo costes de servidor y mejorando la privacidad en aplicaciones de escaneo de documentos.
- Aplicaciones móviles offline: las variantes tiny e INT8 (ficheros de detección de 384 KB y reconocimiento de 4,9 MB en Indra OCR) caben en dispositivos Android e iOS y permiten escaneo de recibos o tarjetas de visita sin conexión.
- Análisis de layout para pipelines RAG: los módulos `layout_cdla` y `layout_publaynet` segmentan páginas en bloques (títulos, párrafos, tablas, figuras) antes de la extracción de texto, lo que mejora la calidad de la indexación en sistemas de recuperación documental.
- Procesamiento de documentos en entornos con restricciones de toolchain: al no requerir cadena de compilación C, los formatos MNN y RTen simplifican el despliegue en entornos embebidos, contenedores mínimos o plataformas serverless.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; los componentes individuales son pequeños. El reconocedor base de Indra OCR ocupa 4,9 MB, el de CJK 9,8 MB y el módulo de dewarping 31 MB, por lo que la huella de memoria es reducida incluso en FP32.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño de los modelos, la inferencia en CPU es viable; para lotes grandes se puede emplear cualquier GPU moderna (A100, H100, RTX 4090, RTX 3060) sin requisitos especiales.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos móviles, gracias a las variantes tiny e INT8.
- Opciones de despliegue: motores propios `rusto-nn` (MNN) y `rusto-rten` (RTen), ONNX Runtime, tract, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos OCR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formatos | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RustO Pre-trained OCR Models | Suite OCR (PP-OCRv4/v5/v6 + Indra OCR) | MNN, RTen, ONNX | Multilingüe (latino, árabe, cirílico, CJK, etc.) | MIT | Hugging Face |
| PaddleOCR (original) | Suite OCR | Paddle Inference, ONNX | Multilingüe | Apache 2.0 | GitHub, PaddlePaddle |
| Tesseract | Motor OCR clásico | Propio (traineddata) | Muy amplio | Apache 2.0 | GitHub, paquetes del sistema |
| EasyOCR | Suite OCR basada en PyTorch | PyTorch | Multilingüe | Apache 2.0 | GitHub, PyPI |

La ventaja diferencial de RustO frente a PaddleOCR, Tesseract y EasyOCR es la ausencia de dependencias nativas de C/C++ y la disponibilidad de pesos en MNN y RTen para Rust puro y WebAssembly. No se dispone de datos de precisión comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de precisión, benchmarks ni evaluaciones comparativas; no es posible verificar el rendimiento real frente a PaddleOCR u otras alternativas.
- La model card no documenta el proceso de entrenamiento, la procedencia exacta de los pesos ni las modificaciones aplicadas sobre los modelos PP-OCR originales.
- La lista completa de idiomas soportados no está disponible; la información se limita a las escrituras listadas en el catálogo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.
- Aunque la licencia es MIT, los pesos derivados de PP-OCR podrían estar sujetos a las condiciones de la licencia original de PaddleOCR (Apache 2.0); conviene verificar la cadena de licencias antes de un uso comercial.
- El proyecto depende de un framework propio (RustO) en desarrollo activo; la estabilidad de la API y de los formatos RTen y MNN no está garantizada.
- El OCR puede degradarse con imágenes de baja resolución, ruido, manuscritos complejos o layouts no representados en el conjunto de análisis (CDLA, PubLayNet).
- No es un modelo generativo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; su uso está acotado a tareas de visión y reconocimiento de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byrizki/rusto-models
- Repositorio del framework RustO: https://github.com/byrizki/rusto-rs
- Acceso directo a pesos (CORS habilitado): https://huggingface.co/byrizki/rusto-models/resolve/main/<folder>/<filename>
