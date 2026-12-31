# foliokestrel/folio-swedish-newspaper-ocr

## Resumen

Folio Swedish Newspaper OCR es un modelo especializado de reconocimiento óptico de caracteres (OCR) para líneas de periódicos suecos del siglo XIX, desarrollado por el usuario foliokestrel. Se trata de un modelo de imagen a texto muy compacto, con 1.312.303 parámetros, entrenado para transcribir texto impreso en tipografía fraktur y antigua, preservando la ortografía diplomática del original, incluyendo la ese larga (ſ), acentos y puntuación.

El modelo surge como una adaptación del modelo base foliokestrel/folio-finnish-newspaper-ocr al sueco, entrenado sobre los datasets Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance. Su propuesta principal es ofrecer transcripción de alta fidelidad en CPU, sin necesidad de GPU, lo que lo hace adecuado para digitalización masiva de archivos históricos.

Es relevante ahora porque la digitalización de prensa histórica en Suecia (fondos de la Kungliga biblioteket) requiere transcripciones precisas que preserven la grafía original; el modelo incluye herramientas de búsqueda, corrección y exportación a PAGE XML y PDF con búsqueda, distribuidas como paquetes Python y lectores offline en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de imagen a texto, 1.31 M parametros) |
| Parametros totales | 1.312.303 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | sueco (sv) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion). Los metadatos indican que es un modelo de imagen a texto con 1.312.303 parametros, derivado del modelo foliokestrel/folio-finnish-newspaper-ocr mediante un proceso de adaptacion (el tag base_model incluye la referencia quantized del modelo finlandes).

El entrenamiento se realizo sobre dos conjuntos de datos: Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance. El modelo esta disenado para transcribir lineas de periodicos del siglo XIX en tipografia fraktur, preservando la ortografia diplomatica (ese larga ſ, acentos y puntuacion). Tambien lee rectangulos verificados en 101 escaneos originales de periodicos de la Kungliga biblioteket. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de lineas de periodicos historicos suecos del siglo XIX.
- Transcripcion con ortografia diplomatica: preserva la ese larga (ſ), acentos y puntuacion original.
- Lectura de tipografia fraktur y de impresion antigua sueca.
- Procesamiento de lineas y paginas completas: deteccion de rectangulos de linea y transcripcion por linea.
- Salida en texto plano, JSONL (un registro por pagina con coordenadas de linea) y PAGE XML.
- Exportacion de resultados corregidos a PDF con busqueda.
- Funcionamiento en CPU, sin requerir GPU.
- Incluye herramientas de busqueda, correccion (proofreading) y comparacion con Tesseract.
- Lector offline en navegador (ZIP de 6.1 MB) y paquete Python instalable.
- Soporte de imagenes JPEG, PNG, TIFF multipagina y paginas PDF seleccionadas.
- Carga de coordenadas ALTO XML para integracion con flujos existentes.

## Casos de uso

- Digitalizacion de fondos de prensa historica: el modelo transcribe lineas de periodicos suecos del siglo XIX en CPU, lo que permite procesar grandes volumenes de escaneos de la Kungliga biblioteket sin infraestructura GPU.
- Creacion de archivos buscables: a partir de escaneos JPEG, PNG o TIFF, el modelo genera JSONL con coordenadas de linea que se pueden convertir en PDF con busqueda y PAGE XML para repositorios digitales.
- Investigacion filologica y linguistica: la preservacion de la ese larga (ſ), acentos y puntuacion diplomatica permite estudiar la ortografia historica del sueco sin normalizacion previa.
- Correccion asistida (proofreading): el kit offline exporta el texto, las coordenadas y la fuente de cada linea, permitiendo revisar y corregir las lecturas frente al escaneo original y comparar con Tesseract.
- Busqueda de palabras en periodicos historicos: la herramienta de busqueda integrada (word finder) permite localizar terminos concretos (por ejemplo, anuncios de piano de 1894) en los escaneos procesados.
- Integracion en pipelines de archivo: el paquete Python (folio-swedish-ocr) permite ejecutar la transcripcion por linea o por pagina en scripts automatizados sobre lotes de imagenes o TIFF multipagina.
- Lectura sin instalacion: el lector offline en navegador permite a usuarios no tecnicos transcribir lineas y separar columnas en escaneos propios sin instalar Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona ejemplos cualitativos de transcripcion (por ejemplo, la linea de prueba que produce `n fuliſtändigt inredd byggnad, innehål=` y un caso de error en el que el modelo lee «Wellingtons Öcger» donde la transcripcion de referencia dice «Wellingtons Seger»), pero no se proporcionan metricas cuantitativas como CER o WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU con 1.31 M parametros.
- GPU recomendadas: no requiere GPU; la model card indica explicitamente su uso en CPU (probado en x86-64 Linux con Python 3.10 a 3.14).
- Compatibilidad con GPU de consumo: irrelevante, al estar orientado a CPU.
- Opciones de despliegue: paquete Python (folio-swedish-ocr, wheel), lector offline en navegador (ZIP de 6.1 MB), kit offline de CPU (17.24 MB) con Pillow y NumPy, y pesos en ONNX y safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Folio Swedish Newspaper OCR | 1.312.303 | no disponible | sueco (sv) | cc-by-sa-4.0 | OCR de lineas de periodicos historicos, ejecucion en CPU |
| Tesseract | no disponible | no disponible | multilingue | Apache 2.0 (segun conocimiento general; no verificado en esta busqueda) | OCR generalista; la model card lo usa como referencia de comparacion |
| foliokestrel/folio-finnish-newspaper-ocr | no disponible | no disponible | finlandes | no disponible | Modelo base del que deriva este modelo |
| Modelos OCR multilingues genericos | no disponible | no disponible | multilingue | no disponible | No se dispone de datos especificos en la informacion proporcionada |

La informacion proporcionada no incluye datos de rendimiento comparativo entre estos modelos, por lo que la comparativa se limita a caracteristicas disponibles (parametros, idiomas, licencia y disponibilidad).

## Limitaciones y advertencias

- Riesgo de error en caracteres concretos: la model card documenta al menos un error de lectura («Wellingtons Öcger» frente a «Wellingtons Seger»), lo que indica que la transcripcion no es perfecta y requiere revision en contextos criticos.
- Sesgo de dominio: el modelo esta entrenado especificamente para prensa sueca del siglo XIX en fraktur; su rendimiento fuera de ese dominio (otras epocas, idiomas o tipografias) no esta documentado.
- Limitacion de idioma: solo soporta sueco (sv).
- Riesgo de alucinacion: no se documenta explicitamente; al tratarse de OCR, los errores se manifiestan como sustituciones de caracteres o palabras, no como generacion libre.
- Licencia cc-by-sa-4.0: permite uso comercial con atribucion y con obligacion de compartir las obras derivadas bajo la misma licencia; puede ser restrictiva para productos propietarios que no quieran liberar sus adaptaciones.
- Requiere verificacion humana en producción: los flujos de proofreading y comparacion con Tesseract incluidos sugieren que el modelo se plantea como herramienta asistida, no como sustituto de una revision final.
- Disponibilidad de benchmarks: no hay metricas cuantitativas publicadas (CER, WER), lo que dificulta estimar su tasa de error antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Dataset de procedencia: https://huggingface.co/datasets/foliokestrel/swedish-fraktur-line-provenance
- Dataset de paginas OCR: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr
- Dataset Riksarkivet/swedish_fraktur: no disponible como enlace directo en la informacion (referenciado como dataset:Riksarkivet/swedish_fraktur)
- Lector de palabras en navegador (ejemplo en ingles): https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/index.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Ejemplo en sueco: https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/sv.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Lector offline numerado (pagina 1881): https://foliokestrel-swedish-newspaper-lines.static.hf.space/select.html?example=columns
- Descarga del lector offline (ZIP, 6.1 MB): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/main/browser/swedish-line-reader.zip?download=true
- Guia del lector offline: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/browser/README.md
- Escaneo de ejemplo (Dagligt Allehanda, 20 febrero 1823): https://huggingface.co/spaces/foliokestrel/swedish-newspaper-lines/resolve/04ae4818d271326b7e4e8a1bfba7559b161bc3a0/data/scans/bib13506739_18230220_144030_42_0002.jpg
- Lector del programa de concierto (1823): https://foliokestrel-swedish-newspaper-lines.static.hf.space/dagligt-1823/index.html?q=Wellingtons
- Transcripcion de referencia: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/49b75d24ae401993465f98c891c91df01bcc2bbe/page-crops/pdf/reviewed/issue/notices/notices.json
- Ejemplo trabajado de proofreading (ZIP): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/3a6d4795ad1bc60aff3d20bfddda7bec4285bdf4/python/scan-reader/dagligt-1823-saved-ocr.zip?download=true
- Guia de proofreading: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/3a6d4795ad1bc60aff3d20bfddda7bec4285bdf4/python/scan-reader/README.md#build-a-reader-from-saved-ocr
- Guia de imagenes de linea, TIFF multipagina y JSON: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/README.md
- Guia para crear lectores desde escaneos: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/scan-reader/README.md
- Descarga del lector 1823 (ZIP): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/4aff443d95862dc442dfe2517c0efbe5e95e7b78/python/scan-reader/dagligt-allehanda-reader.zip?download=true
- Guia del kit de releccion selectiva: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr/blob/5ac887c3125d90d98f552aea02e20541240b6308/evaluation/selective-rereading/direct/README.md
- Pagina corregida de 1884: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr/blob/5ac887c3125d90d98f552aea02e20541240b6308/evaluation/selective-rereading/page-project/pdf/README.md
- Proofreading de dos paginas de 1823 en navegador: https://foliokestrel-swedish-newspaper-lines.static.hf.space/pdf-review/practice/index.html
