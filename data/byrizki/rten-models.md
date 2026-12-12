# byrizki/rten-models

## Resumen

RTen Models (publicado por el usuario byrizki bajo el identificador `byrizki/rten-models`) es una colección de modelos preentrenados de OCR y análisis de documentos distribuidos en formatos MNN, RTen y ONNX, pensada para su uso con el ecosistema RustO! (crates `rusto-nn`, `rusto-rten` y `rusto-rs`). No se trata de un modelo de lenguaje generativo, sino de un conjunto de redes especializadas en detección de texto, reconocimiento de texto, clasificación de orientación, análisis de layout, dewarping de documentos y reconocimiento de fórmulas matemáticas.

La colección agrupa varios motores: Indra OCR (layout multiescritura con submodelos de detección, reconocimiento base, CJK, RTL y world, clasificadores de script y orientación, y un codificador/decodificador de fórmulas LaTeX), las familias PP-OCRv6 (tiny, small, medium, con variantes FP16 e INT8), PP-OCRv5 (mobile y server) y PP-OCRv4 (mobile y server), además de módulos auxiliares de inteligencia documental y reconocedores multilingües (árabe, cirílico, devanagari, griego, eslavo oriental, coreano, latino y tamil).

Su relevancia radica en la distribución en formatos ligeros y sin dependencias de C para despliegue multiplataforma (Rust nativo, Python, Node.js, WebAssembly, Android, iOS, React Native, C# .NET, Go y Flutter), con pesos que van desde unos cientos de kilobytes hasta decenas de megabytes por módulo. El repositorio completo ocupa 3,0 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales y secuenciales para detección y reconocimiento de texto (modelos OCR preentrenados, no transformer generativo) |
| Parametros totales | no disponible (se indica tamaño de pesos por módulo, no recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 por defecto, FP16 (variante `ppocrv6-tiny-fp16`) e INT8 (variantes `ppocrv6-tiny-int8`, `ppocrv6-small-int8`, `ppocrv6-medium-int8`) |
| Idiomas soportados | Multilingüe: latino, árabe, cirílico, devanagari (hindi), griego, eslavo oriental, coreano, tamil, CJK (chino, japonés, coreano) y RTL (árabe, persa, urdu); lista completa no disponible |
| Licencia | MIT |
| Formato de pesos | MNN (`.mnn`), RTen (`.rten`), ONNX (`.onnx`); diccionarios en `.txt` y metadatos en `.json` |

## Arquitectura y entrenamiento

La colección no documenta una arquitectura única, sino un conjunto de submodelos especializados. Indra OCR incluye un detector (`indraocr/det`, 384 KB), un reconocedor base (`indraocr/rec`, 4,9 MB), un ordenador neuronal de lectura y columnas (`indraocr/order`, 2,9 MB), un clasificador de orientación de página (`indraocr/orient`, 364 KB), reconocedores específicos para CJK (9,8 MB), RTL (4,6 MB) y lenguas del mundo (5,4 MB), un clasificador de sistema de escritura (`indraocr/script`, 188 KB) y un pipeline matemático compuesto por clasificador (`mathcls`, 187 KB), codificador (`math_enc`, 9,5 MB) y decodificador autorregresivo en dos pasos (`math_dec_init`, 1,3 MB; `math_dec_step`, 7,6 MB).

Las familias PP-OCR (v4, v5 y v6) siguen el esquema clásico de detección más reconocimiento con diccionario asociado. Los módulos auxiliares añaden clasificación de dirección de línea (180°), detección de orientación de página, dewarping 3D de documentos (`modules/uvdoc`, 31 MB) y análisis de layout con dos taxonomías: CDLA de 10 clases y PubLayNet de 5 clases (6,9-7,2 MB cada uno). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo por otra parte esperable al no tratarse de un modelo generativo de lenguaje.

La innovación principal es la distribución multiplataforma: los mismos pesos se ofrecen en MNN puro en Rust (predeterminado en nativo), RTen puro en Rust (predeterminado en WebAssembly y entornos sin toolchain de C) y ONNX para inspección o entrenamiento. Todos los pesos son accesibles por URL directa con cabeceras CORS habilitadas desde `https://huggingface.co/byrizki/rusto-models/resolve/main/<folder>/<filename>`.

## Capacidades

- Detección de regiones de texto en imágenes de documentos y escenas.
- Reconocimiento de texto (OCR) en múltiples sistemas de escritura: latino, CJK, árabe, cirílico, devanagari, griego, eslavo oriental, coreano y tamil.
- Clasificación de orientación de página y de dirección de línea de texto (180°).
- Análisis de layout documental con dos esquemas: CDLA (10 clases) y PubLayNet (5 clases).
- Ordenación neuronal de lectura y columnas para reconstruir el flujo de lectura de documentos complejos.
- Dewarping 3D de documentos para corregir curvaturas y perspectivas.
- Detección, codificación y decodificación de fórmulas matemáticas a LaTeX.
- Clasificación de sistema de escritura para enrutar dinámicamente al reconocedor adecuado.
- Inferencia sin dependencias de C en Rust, Python, Node.js, WebAssembly, Android, iOS, React Native, C# .NET, Go y Flutter.
- No dispone de tool calling, razonamiento multi-paso, modo thinking ni capacidades de audio o vídeo.

## Casos de uso

- Digitalización masiva de archivos: combinando `modules/uvdoc` para dewarping, `modules/layout_cdla` para segmentar regiones y `indraocr/det` más `indraocr/rec` para extraer el texto, se puede construir un pipeline completo de conversión de PDFs escaneados a texto estructurado.
- Procesamiento de documentos multilingües: el clasificador `indraocr/script` permite detectar el sistema de escritura de cada región y enrutar al reconocedor correspondiente entre `rec_cjk`, `rec_rtl`, `rec_world` o los reconocedores de `multilingual/`, útil en organismos con fondos documentales heterogéneos.
- Extracción de fórmulas científicas: el pipeline `mathcls` + `math_enc` + `math_dec_init` + `math_dec_step` permite convertir fórmulas manuscritas o impresas a LaTeX, adecuado para digitalizar artículos académicos o apuntes.
- Digitalización de documentos históricos o inclinados: `modules/orient` y `modules/cls` corrigen páginas giradas y líneas invertidas antes del OCR, reduciendo errores en escaneos de archivo.
- Aplicaciones móviles y de escritorio sin backend: los formatos MNN y RTen permiten ejecutar OCR en Android, iOS, Flutter o React Native sin servidor, con pesos de pocos megabytes por módulo (por ejemplo, `ppocrv6-tiny` con detección y reconocimiento ligeros).
- OCR en el navegador con WebAssembly: la variante RTen está pensada explícitamente para WASM, lo que permite procesar imágenes localmente en el cliente sin enviar datos a un servidor, relevante para aplicaciones con requisitos de privacidad.
- Análisis de layout de facturas y formularios: `modules/layout_publaynet` (5 clases) permite identificar bloques de texto, títulos, tablas y figuras para alimentar sistemas de extracción de datos estructurados.
- Reconocimiento de texto en árabe, persa o urdu: `indraocr/rec_rtl` y `multilingual/ppocrv5_rec_arabic` cubren documentos en escrituras de derecha a izquierda, un caso habitualmente mal cubierto por OCR genéricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos, los módulos individuales van de 188 KB a 31 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; al ser modelos ligeros, una RTX 4090, A100 o H100 no son necesarias. Cualquier GPU con soporte para MNN, ONNX Runtime o el backend RTen es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU y en dispositivos móviles.
- Opciones de despliegue: `rusto-nn` (MNN puro en Rust), `rusto-rten` (RTen puro en Rust), ONNX Runtime o tract para los `.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formatos | Licencia | Idiomas | Tamaño de pesos |
|---|---|---|---|---|---|
| RTen Models (esta ficha) | Colección OCR + layout + matemáticas | MNN, RTen, ONNX | MIT | Multilingüe (CJK, RTL, latino, etc.) | 188 KB - 31 MB por módulo |
| PaddleOCR (PP-OCRv4/v5) | OCR detección + reconocimiento | Principalmente Paddle y ONNX | Apache 2.0 | Multilingüe | Decenas de MB por modelo |
| Tesseract | OCR clásico (no neuronal) | Propio | Apache 2.0 | Muy amplio | Variable |
| EasyOCR | OCR neuronal | PyTorch | Apache 2.0 | Multilingüe | Decenas de MB |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La ventaja diferencial de esta colección es la disponibilidad de pesos en MNN y RTen puros de Rust, que facilitan despliegues sin toolchain de C y en WebAssembly.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no admite instrucciones en lenguaje natural; solo procesa imágenes.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia pública de validación por parte de la comunidad.
- La model card no documenta sesgos, tasas de error ni resultados de benchmarks; la calidad real de cada submodelo es desconocida.
- Los reconocedores están especializados por sistema de escritura; usar el reconocedor equivocado para un idioma producirá errores. Es necesario enrutar con `indraocr/script` o conocer de antemano el idioma.
- La lista completa de idiomas soportados no está disponible; la model card solo enumera las familias de reconocedores.
- Los pesos se sirven desde `huggingface.co/byrizki/rusto-models/resolve/main/...`, una ruta distinta del identificador del repositorio (`byrizki/rten-models`), lo que puede provocar confusión o enlaces rotos.
- El tamaño total del repositorio (3,0 GB) obliga a descargar selectivamente los módulos necesarios.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright original.
- Al ser modelos de OCR, pueden fallar con texto manuscrito muy degradado, tipografías exóticas, imágenes de baja resolución o documentos con ruido severo; no se documentan límites concretos.
- No hay información sobre el proceso de entrenamiento ni sobre la procedencia de los datos, lo que dificulta evaluar riesgos de sesgo o de licencias de los datasets subyacentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byrizki/rten-models
- Repositorio RustO!: https://github.com/byrizki/rusto-rs
- Acceso directo a pesos: https://huggingface.co/byrizki/rusto-models/resolve/main/<folder>/<filename>
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
