# byrizki/rten-models

## Resumen

RustO Pre-trained OCR Models es una coleccion de modelos de vision por computador especializados en OCR (deteccion de texto, reconocimiento de texto y analisis de documentos) empaquetados en formatos MNN, RTen y ONNX. El repositorio lo publica el usuario byrizki bajo licencia MIT y esta disenado para alimentar RustO! (`rusto-rs`), un motor de inferencia en Rust con soporte para Rust, Python, Node.js, WebAssembly, Android, iOS, React Native, C# .NET, Go y Flutter.

El paquete no es un unico modelo de lenguaje, sino un catalogo de decenas de redes neuronales pequenas (desde 187 KB hasta 31 MB por asset) que cubren deteccion de lineas de texto, reconocimiento en multiples alfabetos (latino, CJK, arabe, cirilico), clasificacion de orientacion, dewarping 3D de documentos, analisis de layout y reconocimiento de formulas matematicas con salida LaTeX. La propuesta de valor es la inferencia OCR de alta velocidad sin dependencias nativas, con pesos accesibles por URL directa con CORS habilitado.

El repositorio pesa 3,1 GB e incluye tres familias de modelos OCR: Indra OCR (DataLab), PP-OCRv6 (tiny, small, medium y variantes FP16/INT8), PP-OCRv5 (mobile y server) y PP-OCRv4 (mobile y server), ademas de modulos auxiliares y reconocedores multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision para OCR (deteccion, reconocimiento, clasificacion y layout); arquitectura concreta no disponible |
| Parametros totales | No disponible (cada asset individual pesa entre 187 KB y 31 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16 (solo PP-OCRv6 Tiny) e INT8 (PP-OCRv6 Tiny, Small y Medium) |
| Idiomas soportados | Multiples alfabetos: latino, CJK (chino, japones, coreano), arabe, persa, urdu, cirilico y "world languages" extendidos; lista completa no disponible |
| Licencia | MIT para el codigo de integracion; los pesos de Indra OCR usan una licencia OpenRAIL-M modificada de DataLab; PP-OCR usa Apache 2.0 por defecto |
| Formato de pesos | MNN (`.mnn`), RTen (`.rten`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de cada red (capas, backbone, resolucion de entrada) ni sobre los datos de entrenamiento, numero de tokens o procesos de ajuste. La model card se centra en el empaquetado y la distribucion de los pesos, no en la metodologia de entrenamiento.

Lo que si se documenta es la organizacion funcional del catalogo. Indra OCR incluye modulos separados para deteccion (`det`, 381-396 KB), reconocimiento base (`rec`, 4,9 MB), reconocimiento CJK (`rec_cjk`, 9,8 MB), reconocimiento RTL (`rec_rtl`, 4,6 MB), reconocimiento de idiomas extendidos (`rec_world`, 5,4 MB), ordenacion de lectura neuronal (`order`, 2,9 MB), clasificador de orientacion de pagina (`orient`, 364-370 KB), clasificador de sistema de escritura (`script`, 188-191 KB) y un pipeline de formulas matematicas con encoder (`math_enc`, 9,5 MB), decoder de inicializacion (`math_dec_init`, 1,3 MB) y decoder autorregresivo por pasos (`math_dec_step`, 7,6-8,1 MB). Los modulos auxiliares incluyen clasificador de direccion de linea de texto (`cls`, 519-605 KB), detector de orientacion de pagina (`orient`, 6,5 MB), dewarping 3D de documentos (`uvdoc`, 31 MB) y analisis de layout con modelos CDLA (10 clases) y PubLayNet (5 clases).

La innovacion tecnica destacable es el empaquetado triple (MNN, RTen, ONNX) con motores en Rust puro (`rusto-nn` para MNN y `rusto-rten` para RTen), lo que permite ejecutar OCR sin toolchain de C y con soporte WASM.

## Capacidades

- Deteccion de texto en imagenes de documentos y escenas.
- Reconocimiento de texto en multiples alfabetos: latino, CJK, arabe/persa/urdu, cirilico y idiomas extendidos.
- Clasificacion de orientacion de pagina y de direccion de lineas de texto (180 grados).
- Ordenacion neuronal de lectura y separacion de columnas.
- Dewarping 3D de documentos para corregir curvaturas y perspectivas.
- Analisis de layout documental con dos esquemas: CDLA (10 clases) y PubLayNet (5 clases).
- Deteccion y reconocimiento de formulas matematicas con salida en LaTeX.
- Clasificacion de sistema de escritura para enrutar al reconocedor adecuado.
- Ejecucion multiplataforma: Rust, Python, Node.js, WebAssembly, Android, iOS, React Native, C# .NET, Go y Flutter.
- Acceso directo a pesos por URL con cabeceras CORS habilitadas.
- No dispone de tool calling, function calling, modo thinking ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Digitalizacion de archivos historicos: combinando `modules/uvdoc` para corregir deformaciones con `indraocr/order` para reconstruir el orden de lectura, se puede procesar documentacion escaneada con encuadernacion curvada y obtener texto ordenado por columnas.
- Extraccion de texto de facturas y formularios: el pipeline de deteccion (`det`) mas reconocimiento (`rec`) y analisis de layout (`layout_cdla` o `layout_publaynet`) permite segmentar regiones y extraer campos estructurados en aplicaciones de contabilidad.
- OCR embebido en aplicaciones moviles: los modelos PP-OCRv6 Tiny en formato MNN o RTen caben en Android e iOS y permiten escanear documentos sin conexion a red, con pesos de 384 KB (deteccion) y 4,9 MB (reconocimiento).
- Reconocimiento de formulas matematicas en articulos cientificos: el pipeline `mathcls` + `math_enc` + `math_dec_init` + `math_dec_step` convierte imagenes de ecuaciones en LaTeX, util para digitalizar papers y apuntes.
- Procesamiento OCR en el navegador via WebAssembly: los pesos RTen (`.rten`) estan pensados para entornos WASM sin toolchain de C, lo que permite ofrecer OCR cliente-side en aplicaciones web sin enviar imagenes al servidor.
- Reconocimiento multilingue en pipelines de moderacion o indexacion: los reconocedores `rec_cjk`, `rec_rtl` y `rec_world` junto con el clasificador `script` permiten enrutar automaticamente cada region de texto al alfabeto correcto.
- Digitalizacion de documentos arabes o cirilicos: los assets de `multilingual/` (por ejemplo `ppocrv5_rec_arabic` con su diccionario) cubren idiomas que los modelos PP-OCR base no manejan.
- Clasificacion previa en lotes de escaneos: `modules/orient` y `modules/cls` detectan paginas giradas o lineas invertidas antes de pasar el OCR, reduciendo errores de reconocimiento en lotes heterogeneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; los assets individuales son muy pequenos (entre 187 KB y 31 MB), por lo que el modelo mas grande (`modules/uvdoc`, 31 MB) requiere del orden de decenas de MB de memoria en inferencia.
- GPU recomendadas: no disponible; por el tamano de los modelos, la inferencia es viable en CPU y en GPUs consumer de gama baja.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna puede ejecutar estos modelos; no se especifican modelos concretos.
- Opciones de despliegue: motores propios `rusto-nn` (MNN) y `rusto-rten` (RTen), ONNX Runtime para los `.onnx`, y tract para inspeccion en Rust. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|
| RustO Pre-trained OCR Models (este repo) | Catalogo OCR multi-formato (Indra, PP-OCRv4/v5/v6) | MNN, RTen, ONNX | MIT (integracion); OpenRAIL-M modificada en Indra; Apache 2.0 en PP-OCR | Hugging Face, acceso directo por URL |
| PaddleOCR (modelos oficiales PP-OCR) | OCR deteccion + reconocimiento | Paddle, ONNX (via exportacion) | Apache 2.0 | GitHub y PaddlePaddle |
| Datalab Indra OCR | OCR multi-script + layout | Pesos originales de DataLab | OpenRAIL-M modificada | Hugging Face (`datalab-to/indra-ocr`) |
| Tesseract | OCR clasico | Modelos propios (`.traineddata`) | Apache 2.0 | GitHub |

La diferencia principal de este repositorio frente a PaddleOCR o Tesseract es el empaquetado en tres formatos con motores en Rust puro y soporte WASM, orientado a despliegue multiplataforma sin dependencias nativas. Frente a Indra OCR original, anade los formatos MNN y RTen y los modulos auxiliares de dewarping y layout.

## Limitaciones y advertencias

- Los pesos de Indra OCR estan sujetos a una licencia OpenRAIL-M modificada de DataLab: uso gratuito para investigacion, uso personal y startups u organizaciones con menos de 20 millones de dolares de financiacion o ingresos, con clausula de no competencia frente a la API de Datalab. Para uso comercial permisivo, la model card recomienda usar `ppocrv6-tiny/` en FP32 (Apache 2.0).
- La licencia MIT del repositorio cubre el codigo de integracion de RustO!, no necesariamente todos los pesos empaquetados.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser modelos discriminativos de vision, el riesgo principal es el error de reconocimiento (caracteres mal transcritos) en imagenes de baja calidad.
- No se proporciona informacion sobre rendimiento por idioma ni cobertura exacta de alfabetos en los reconocedores "world languages".
- No hay benchmarks publicados en la informacion disponible, por lo que la calidad comparativa frente a PaddleOCR oficial o Tesseract no puede verificarse con datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-11-02) es posterior a la fecha actual en algunos contextos; conviene verificar la vigencia real del repositorio antes de adoptarlo en produccion.
- El contenido de la model card se corta en la seccion de reconocedores multilingues, por lo que la lista completa de idiomas y assets puede ser mayor que la mostrada.
- No se especifican requisitos de version de los motores `rusto-nn` y `rusto-rten` ni compatibilidad con versiones concretas de ONNX Runtime o tract.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byrizki/rten-models
- Repositorio RustO!: https://github.com/byrizki/rusto-rs
- Indra OCR (DataLab) en Hugging Face: https://huggingface.co/datalab-to/indra-ocr
- Licencia de Indra OCR: https://huggingface.co/datalab-to/indra-ocr/blob/main/LICENSE
- Acceso directo a pesos (patron documentado): https://huggingface.co/byrizki/rusto-models/resolve/main/<folder>/<filename>
