# foliokestrel/folio-swedish-newspaper-ocr

## Resumen

Folio Swedish Newspaper OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para prensa histórica sueca del siglo XIX. Lo desarrolla el usuario foliokestrel y se distribuye bajo licencia CC BY-SA 4.0. El modelo resuelve un problema muy concreto: transcribir líneas de periódicos suecos impresos en tipografía fraktur, preservando la ortografía diplomática original, incluyendo la s larga (ſ), acentos y puntuación histórica. Es relevante porque los motores OCR genéricos rinden mal sobre este tipo de material y los modelos especializados de mayor tamaño no caben en entornos de CPU o WebAssembly.

La arquitectura es una red neuronal de tipo image-to-text con solo 1.312.303 parámetros, lo que la sitúa en la categoría de modelos ultraligeros. Se distribuye en formato ONNX y safetensors, con un paquete Python que incluye lectura de páginas completas, coordenadas ALTO y exportación a PDF con texto buscable. El repositorio ocupa 0,4 GB e incluye además un modelo compacto de 1,33 MB para inferencia en CPU y WebAssembly.

El modelo se apoya en el modelo base foliokestrel/folio-finnish-newspaper-ocr y se ha afinado sobre los conjuntos de datos Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance. Su orientación práctica es clara: digitalización de fondos de la Kungliga biblioteket y otros archivos de prensa, con herramientas de revisión y corrección integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal image-to-text (OCR de líneas), formato ONNX y safetensors |
| Parametros totales | 1.312.303 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una línea de imagen por inferencia) |
| Tipos de cuantizacion | FP32 (lector de página) y modelo compacto de 1,33 MB para CPU/WASM; no se detallan otros formatos |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un lector de líneas de imagen a texto, no un transformer de lenguaje. Procesa un recorte de línea de periódico y emite la transcripción correspondiente. Con 1,31 millones de parámetros, está diseñado para ejecutarse en CPU y en WebAssembly, lo que permite desplegarlo en navegador y en entornos sin GPU. El paquete incluye un lector de página completa en FP32 que detecta líneas, las transcribe y exporta coordenadas ALTO.

El entrenamiento se apoya en el modelo base foliokestrel/folio-finnish-newspaper-ocr y en los conjuntos Riksarkivet/swedish_fraktur y foliokestrel/swedish-fraktur-line-provenance. La model card menciona evaluación sobre 2.888 recortes de línea de siete títulos de periódico no vistos durante el entrenamiento. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas. Como innovaciones prácticas destacan la opción de enderezar líneas inclinadas (`--straighten`), que redujo el CER del 4,91% al 3,01% en rectángulos tempranos registrados, y un lector opcional `page-crops` que bajó el error del 5,54% al 4,91% en recortes directos de escaneos.

## Capacidades

- Transcripción de líneas de prensa histórica sueca en tipografía fraktur, preservando la s larga (ſ), acentos y puntuación original.
- Lectura de páginas completas mediante detección de líneas y exportación con coordenadas ALTO.
- Enderezado de líneas inclinadas para mejorar la precisión en recortes torcidos.
- Procesamiento por lotes de varios archivos o fotogramas TIFF de forma concurrente.
- Exportación de texto, coordenadas y fuente OCR para revisión y corrección en editor PAGE.
- Generación de PDF buscable a partir de escaneos JPEG, PNG, TIFF multipágina o páginas PDF seleccionadas.
- Comparación de dos lecturas OCR contra el recorte original para tareas de corrección.
- Inferencia en CPU y WebAssembly, incluida una variante compacta de 1,33 MB.
- Reconocimiento de polígonos de línea en espacios de trabajo OCR-D.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen a texto.

## Casos de uso

- Digitalización de fondos de prensa histórica: el modelo transcribe líneas de periódicos suecos del siglo XIX preservando la ortografía diplomática, lo que permite crear archivos consultables de colecciones como las de la Kungliga biblioteket sin depender de OCR genérico.
- Creación de PDF buscables a partir de escaneos: el kit offline de 17,24 MB detecta líneas, exporta texto y coordenadas y permite corregir en un editor PAGE antes de generar el PDF final, adecuado para bibliotecas y archivos.
- Revisión y corrección de OCR existente: la herramienta `compare` compara dos lecturas contra el recorte y muestra qué palabras falló cada configuración, útil en flujos de control de calidad de proyectos de digitalización.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU y con un modelo de 1,31 M de parámetros, permite transcribir grandes volúmenes de recortes de línea en infraestructura convencional.
- Lectura en navegador para investigación: la variante compacta de 1,33 MB y WebAssembly permite desplegar visores de periódicos históricos que transcriben bajo demanda sin backend pesado.
- Investigación lingüística sobre sueco histórico: la preservación de la s larga y la puntuación original facilita estudios de ortografía y tipografía del siglo XIX sobre corpus transcritos.
- Evaluación de detectores de orientación de línea: el modelo se acompaña de un banco de 1.304 recortes históricos con medios giros para puntuar detectores de líneas invertidas antes de usarlos en producción.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Folio Swedish | Swedish Fraktur Kraken |
|---|---|---|---|
| 2.888 recortes de linea, 7 titulos no vistos | CER | 4,33% (7.185 ediciones en 165.877 caracteres) | 8,88% (14.729 ediciones) |
| Rango de CER por titulo (7 titulos) | CER | 1,63% – 15,53% | no disponible |
| 624 lineas de periodicos posteriores, modelo compacto 1,33 MB | CER | 9,63% | no disponible |
| 7 titulos originales, modelo compacto 1,33 MB | CER | 4,35% | no disponible |
| 7 titulos originales, modelo 5,26 MB | CER | 4,33% | no disponible |
| Rectangulos tempranos registrados, con enderezado | CER | 3,01% (frente a 4,91% sin enderezar) | no disponible |
| Muestra posterior, con enderezado | CER | 8,97% (frente a 8,85% sin enderezar) | no disponible |
| Recortes directos de escaneos, lector page-crops | CER | 4,91% (frente a 5,54% sin page-crops) | no disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU.
- GPU recomendadas: no aplica; no se documentan requisitos de GPU.
- Cabe en cualquier CPU moderna; la variante compacta de 1,33 MB funciona también en WebAssembly dentro del navegador.
- Opciones de despliegue: paquete Python `folio-swedish-ocr` (wheel oficial), ONNX Runtime, WebAssembly, integración con espacios de trabajo OCR-D.
- Latencia y throughput: la model card remite a `python/line-workers/README.md` para tiempos medidos en CPU por lotes, pero no se incluyen cifras concretas en la información disponible.
- Tamaño del repositorio: 0,4 GB; el kit offline de lectura de páginas ocupa 17,24 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (2.888 recortes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Swedish Newspaper OCR | 1.312.303 | no disponible | 4,33% | CC BY-SA 4.0 | Hugging Face, ONNX, safetensors |
| Swedish Fraktur Kraken | no disponible | no disponible | 8,88% | no disponible | no disponible |
| Tesseract (referencia en la model card) | no disponible | no disponible | no disponible | Apache 2.0 (habitual) | ampliamente disponible |

La model card cita a Tesseract como comparación cualitativa en el ejemplo del anuncio de piano, pero no ofrece cifras de CER para ese motor en el conjunto de evaluación. No se dispone de datos de otros lectores de prensa sueca en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta sueco; no está entrenado para otros idiomas ni para texto moderno.
- Está especializado en prensa histórica en fraktur; su rendimiento fuera de ese dominio (manuscritos, libros impresos en otras tipografías) no está documentado y probablemente sea peor.
- El CER varía mucho entre títulos (1,63% a 15,53%), por lo que algunos periódicos requerirán revisión humana intensiva.
- El enderezado de líneas mejora los rectángulos tempranos registrados pero empeora ligeramente la muestra posterior (8,85% a 8,97%), así que no debe aplicarse de forma indiscriminada.
- La variante compacta de 1,33 MB tiene un CER notablemente mayor en líneas posteriores (9,63%), por lo que conviene reservarla para navegador o entornos con restricciones extremas.
- Riesgo de alucinación de caracteres: como todo OCR, puede producir transcripciones plausibles pero incorrectas, especialmente en líneas dañadas o con tinta irregular; se recomienda revisión contra el escaneo.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de los textos transcritos.
- No se documentan sesgos lingüísticos específicos más allá de la limitación al sueco histórico.
- No hay datos publicados sobre latencia o throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-finnish-newspaper-ocr
- Dataset Riksarkivet/swedish_fraktur: https://huggingface.co/datasets/Riksarkivet/swedish_fraktur
- Dataset foliokestrel/swedish-fraktur-line-provenance: https://huggingface.co/datasets/foliokestrel/swedish-fraktur-line-provenance
- Páginas de periódico OCR buscables: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-page-ocr
- Benchmark de orientación de línea: https://huggingface.co/datasets/foliokestrel/swedish-newspaper-line-orientation
- Visor de ejemplo (Nya Dagligt Allehanda, 1894): https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/index.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Visor en sueco del mismo ejemplo: https://foliokestrel-swedish-newspaper-word-finder.static.hf.space/sv.html#q=Flyglar&reader=folio&page=bib19227462_18940417_147640_87_0004&line=848&source=folio&word=25
- Lector de ejemplo de 1823 (Dagligt Allehanda): https://foliokestrel-swedish-newspaper-lines.static.hf.space/dagligt-1823/index.html?q=Wellingtons
- Guía para crear un lector a partir de escaneos: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/blob/main/python/scan-reader/README.md
- Descarga del ejemplo de 1823: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/resolve/4aff443d95862dc442dfe2517c0efbe5e95e7b78/python/scan-reader/dagligt-allehanda-reader.zip?download=true
- Ejemplo de lotes y tiempos en CPU: python/line-workers/README.md (dentro del repositorio)
- Revisión de PDF en navegador (práctica 1823): https://foliokestrel-swedish-newspaper-lines.static.hf.space/pdf-review/practice/index.html
- Resultados de evaluación por título y página: evaluation/results.json (dentro del repositorio)
- Modelo compacto para CPU/WASM: compact/README.md (dentro del repositorio)
- Evaluación del enderezado de líneas: page-crops/evaluation/line-straightening/README.md (dentro del repositorio)
- Espacio de trabajo OCR-D: ocrd/README.md (dentro del repositorio)
