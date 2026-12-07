# foliokestrel/folio-dutch-book-ocr

## Resumen

Folio Dutch Book OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la transcripción de texto impreso horizontal de libros holandeses antiguos. Lo desarrolla el autor independiente foliokestrel y se distribuye como un checkpoint ONNX de tan solo 1.315.513 parámetros, pensado para ejecutarse en CPU sin necesidad de GPU. Deriva del modelo foliokestrel/folio-dutch-newspaper-ocr mediante un proceso de ajuste fino sobre líneas y párrafos de libros históricos neerlandeses.

El modelo resuelve un problema concreto: la digitalización fiable de impresos neerlandeses tempranos, preservando mayúsculas, puntuación y ortografía histórica, y expandiendo la s larga y las ligaduras tipográficas habituales. Incluye un comando de párrafo que detecta líneas y devuelve tanto la lectura como las cajas delimitadoras de cada línea, lo que facilita su integración en flujos de corrección y exportación.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable en local (incluso en el navegador) frente a motores OCR genéricos como Tesseract, con un rendimiento superior en los paneles de libros neerlandeses antiguos evaluados por el autor, y con herramientas asociadas para calibrar, corregir y adaptar el lector a un volumen concreto mediante entrenamiento en CPU con pocas líneas corregidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint ONNX de OCR, derivado de foliokestrel/folio-dutch-newspaper-ocr) |
| Parametros totales | 1.315.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto por regiones de linea/parrafo) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint ONNX para CPU) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (model.onnx), safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que se trata de un checkpoint ONNX orientado a OCR de imagen a texto, derivado por ajuste fino del modelo base foliokestrel/folio-dutch-newspaper-ocr. El numero de parametros (1.315.513) confirma que es un modelo muy compacto, coherente con un lector de lineas de texto mas que con un modelo generativo de proposito general.

El entrenamiento se apoya en los conjuntos de datos foliokestrel/kb-impact-dutch-book-ocr y foliokestrel/kb-impact-dutch-newspaper-ocr-lines. La model card documenta procesos de calibracion y adaptacion: con 32 lineas corregidas del libro de 1630, los errores de caracter se redujeron de 1.527 a 1.104 en 24 paginas separadas; en el volumen de 1791, de 366 a 280 (si se cuentan los guiones equivalentes por igual, la mejora se reduce a seis ediciones). Tambien se documenta una comparacion contra Tesseract en 46 lineas verificadas de la edicion de Multatuli de 1879, donde Tesseract cometio 56 ediciones de caracter y Folio 77, aunque Folio tuvo menos ediciones en ambos paneles de libros neerlandeses anteriores.

## Capacidades

- Transcripcion de texto impreso horizontal a partir de una region de imagen proporcionada (linea recortada o parrafo).
- Preservacion de mayusculas, puntuacion y ortografia historica.
- Expansion de la s larga y de ligaduras tipograficas comunes.
- Deteccion de lineas en el modo parrafo, devolviendo la lectura y las cajas delimitadoras de cada linea.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Funcionamiento offline tras la instalacion del paquete Python y el runtime.
- Procesamiento por lotes con reanudacion desde el ultimo fotograma completado tras una interrupcion.
- Soporte de imagenes en escala de grises de 16 bits sin signo y preservacion del orden de fotogramas TIFF.
- Exportacion de resultados a PAGE XML y PDF con capa de busqueda.
- Herramienta opcional de alineacion de palabras para resaltados de busqueda sobre palabras impresas concretas.
- Adaptacion a un volumen concreto mediante entrenamiento en CPU con lineas corregidas.

## Casos de uso

- Digitalizacion de libros neerlandeses antiguos: el modelo transcribe lineas y parrafos de impresos historicos preservando la ortografia original, lo que permite generar ediciones digitales fieles al original sin normalizar el texto.
- Creacion de PDF con capa de busqueda: a partir de las lecturas y las cajas de linea, el flujo asociado exporta PDF en los que el texto transcrito queda alineado con la imagen del escaneo, habilitando busqueda y copia sobre documentos historicos.
- Exportacion a PAGE XML para proyectos de humanidades digitales: el modelo devuelve cajas de linea que se pueden volcar a PAGE XML, formato estandar en bibliotecas digitales y proyectos de transcripcion academica.
- Correccion y revisión asistida: la herramienta de comparacion de lectores permite contrastar la salida de Folio con Tesseract sobre paginas ya transcritas, mostrando el escaneo junto a ambas lecturas para decidir cual usar como referencia.
- Adaptacion a un volumen concreto: con el kit de calibracion en CPU y unas 32 lineas corregidas, el modelo se reajusta para reducir errores de caracter en un libro especifico, util para colecciones con tipografia particular.
- Generacion de ebooks reflowables: el flujo de edicion de lectura permite convertir una seleccion de hojas en un EPUB reflowable en el que cada transcripcion enlaza con su escaneo.
- Lectura en el navegador: el lector de libros neerlandes permite seleccionar una linea impresa y transcribirla en el propio dispositivo, util para investigadores que revisan escaneos sin instalar software.
- Verificacion de cifras en documentos historicos: el flujo de revision de numeros compara dos lecturas OCR con el escaneo; en cuatro hojas de la constitucion, revisar 23 de 104 lineas expuso 13 de los 14 errores de digitos de Folio.

## Benchmarks y rendimiento

Los datos disponibles en la model card no constituyen una tabla de benchmarks estandar (MMLU, HumanEval, etc.), sino comparaciones de edicion de caracteres sobre corpus historicos concretos:

| Evaluacion | Lineas | Tesseract (ediciones de caracter) | Folio (ediciones de caracter) |
|---|---|---|---|
| Edicion de Multatuli, 1879 | 46 verificadas | 56 | 77 |
| Libro de 1630 (antes de adaptacion) | 24 paginas | no disponible | 1.527 |
| Libro de 1630 (tras 32 lineas corregidas) | 24 paginas | no disponible | 1.104 |
| Volumen de 1791 (antes de adaptacion) | no disponible | no disponible | 366 |
| Volumen de 1791 (tras adaptacion) | no disponible | no disponible | 280 |
| Revision de numeros, constitucion | 23 de 104 revisadas | no disponible | 13 de 14 errores de digitos expuestos |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el checkpoint ONNX esta disenado para ejecutarse en CPU.
- GPU recomendadas: no necesarias; el modelo funciona en CPU. No se documentan requisitos de GPU.
- Cabe en GPU consumer: si, aunque no es su modo de despliegue previsto; el checkpoint es de 0.3 GB de repositorio y 1.315.513 parametros.
- Opciones de despliegue: ONNX Runtime (runtime incluido en el wheel de Python), ejecucion en navegador mediante el lector web, paquete Python folio-dutch-book-ocr (comandos line y paragraph), y script read_book.py con el checkpoint ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| foliokestrel/folio-dutch-book-ocr | 1.315.513 | no disponible | nl | cc-by-sa-4.0 | ONNX, safetensors | Especializado en libros neerlandeses antiguos; ejecucion en CPU |
| foliokestrel/folio-dutch-newspaper-ocr | no disponible | no disponible | nl | no disponible | no disponible | Modelo base del que deriva; orientado a prensa neerlandesa |
| Tesseract (motor OCR generico) | no aplica | no aplica | multilingue | Apache 2.0 | no aplica | Referencia de comparacion en la model card; en la edicion de 1879 cometio 56 ediciones frente a 77 de Folio, pero Folio gano en paneles de libros anteriores |

No se dispone de datos suficientes para comparar con otros modelos OCR especializados en libros historicos neerlandeses.

## Limitaciones y advertencias

- El modelo solo soporta neerlandes (nl); no esta pensado para otros idiomas.
- Esta especializado en texto impreso horizontal; las paginas con multiples columnas o notas marginales requieren localizar cada region de texto por separado.
- En la comparacion de la edicion de Multatuli de 1879, Folio cometio mas ediciones de caracter que Tesseract (77 frente a 56), aunque tuvo menos ediciones en los paneles de libros neerlandeses anteriores; el rendimiento depende del corpus.
- La revision de numeros muestra que los errores de digitos son frecuentes: revisar 23 de 104 lineas expuso 13 de los 14 errores de digitos de Folio, por lo que las cifras deben verificarse contra el escaneo antes de citarlas.
- La licencia cc-by-sa-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial y la redistribucion.
- El modelo es muy compacto (1.315.513 parametros), lo que limita su capacidad frente a modelos generativos de mayor tamano en casos fuera de su dominio.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo de transcripcion, el riesgo principal es la lectura erronea de caracteres, no la invencion de contenido.
- La adaptacion a un volumen concreto requiere lineas corregidas y entrenamiento en CPU; la mejora puede reducirse al contar variantes equivalentes (por ejemplo, guiones).
- No se dispone de informacion sobre latencia, throughput ni limites de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-book-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Dataset de libros: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-book-ocr
- Dataset de lineas de prensa: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Lector de libros neerlandes en navegador: https://foliokestrel-folio-find.static.hf.space/books-nl/index.html
- Editor de tres paginas: https://foliokestrel-folio-find.static.hf.space/books-nl/pdf-lines/index.html
- Hoja de correccion de la constitucion (72 lineas): https://huggingface.co/foliokestrel/folio-dutch-book-ocr/resolve/main/proofreading/paired-readers/constitution-panel.html?download=true
- Kit de calibracion en CPU: https://huggingface.co/foliokestrel/folio-dutch-book-ocr/resolve/main/calibration/book-calibration.zip
- Guia de entrenamiento: calibration/GUIDE.md (en el repositorio)
- Documentacion de Python: python/README.md (en el repositorio)
- Documentacion de lotes: python/batch/README.md (en el repositorio)
- Ejemplo de lineas de Folio Fold: examples/folio-fold-lines/README.md (en el repositorio)
- Lecturas de ejemplo: examples/readings.json (en el repositorio)
- Comparacion de lectores: calibration/compare-readers/README.md (en el repositorio)
- Escaneos y puntuaciones de Multatuli 1879: evaluation/multatuli-1879/README.md (en el repositorio)
- Mesa de correccion: calibration/correction-desk/README.md (en el repositorio)
- Revision de numeros: calibration/number-review/README.md (en el repositorio)
- Exportacion PAGE XML: proofreading/pdf-lines/page-xml/README.md (en el repositorio)
- PDF con capa de busqueda: proofreading/pdf-lines/searchable/README.md (en el repositorio)
- Resaltados por posicion de palabra: proofreading/pdf-lines/searchable/word-placement/README.md (en el repositorio)
- Edicion de lectura y EPUB: proofreading/reading-edition/README.md (en el repositorio)
