# foliokestrel/folio-dutch-newspaper-ocr

## Resumen

Folio Dutch Newspaper OCR es un modelo especializado en reconocimiento optico de caracteres (OCR) para transcribir lineas y parrafos de periodicos historicos neerlandeses impresos entre los siglos XVII y XIX. Lo desarrolla el autor independiente foliokestrel y se distribuye bajo licencia CC-BY-SA-4.0. El modelo parte de un modelo base sueco de la misma familia (folio-swedish-newspaper-ocr) y se ha ajustado sobre un corpus de lineas OCR de periodicos neerlandeses (dataset kb-impact-dutch-newspaper-ocr-lines).

Con 1.315.513 parametros, es un modelo muy compacto disenado para ejecutarse en CPU, incluso en el navegador mediante ONNX Runtime y WebAssembly. Resuelve un problema concreto: la digitalizacion de prensa historica neerlandesa preservando la ortografia de la epoca, las mayusculas, la puntuacion y expandiendo la s larga y ligaduras tipograficas habituales en la imprenta antigua.

Su relevancia actual radica en la combinacion de tamano minimo, despliegue offline (wheel de Python, WebAssembly en navegador, integracion con OCR-D) y un enfoque dual de lectura visual y lectura asistida por un modelo de lenguaje historico opcional, lo que facilita la correccion y la busqueda sobre corpus digitalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo OCR de imagen a texto; el modelo base es de tipo recurrente/CNN segun la familia Folio, no confirmado en la informacion) |
| Parametros totales | 1.315.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa recortes de linea o parrafo, no secuencias de texto largas) |
| Tipos de cuantizacion | INT8 (variante recurrente de 2,23 MB); pesos principales en safetensors y ONNX |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de imagen a texto para OCR, distribuido en formato ONNX y safetensors y ejecutable con ONNX Runtime. El modelo deriva del modelo base foliokestrel/folio-swedish-newspaper-ocr mediante ajuste fino sobre el dataset foliokestrel/kb-impact-dutch-newspaper-ocr-lines, compuesto por lineas de periodicos neerlandeses historicos. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo OCR de este tamano).

Como innovaciones destacables, el autor ofrece una variante recurrente cuantizada a INT8 de 2,23 MB que reduce el tiempo de CPU en un solo hilo de 2,59 a 1,95 segundos sobre 200 lineas reservadas, a costa de un incremento minimo de errores (de 321 a 324 ediciones de caracter). Tambien se documenta un modo de lectura asistida por un modelo de lenguaje historico opcional que produce una segunda lectura junto a la visual, y una integracion con el ecosistema OCR-D mediante el procesador `ocrd-folio-dutch-newspaper-recognize`.

## Capacidades

- Transcripcion OCR de lineas y parrafos de periodicos historicos neerlandeses (siglos XVII a XIX).
- Preservacion de ortografia historica, mayusculas y puntuacion cuando se reconocen.
- Expansion de la s larga y de ligaduras tipograficas comunes.
- Acepta imagenes en escala de grises y en color.
- Lectura visual y lectura asistida por lenguaje (opcional, con modelo de lenguaje historico).
- Deteccion de lineas en neerlandes incluida en el paquete de Python.
- Procesamiento de paginas completas mediante regiones de texto en PAGE XML.
- Ejecucion en CPU, en navegador (WebAssembly/ONNX Runtime) y offline.
- Integracion con OCR-D en espacios de trabajo METS con poligonos de linea PAGE.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision general fuera del OCR.

## Casos de uso

- Digitalizacion de hemerotecas historicas: transcribir lineas y parrafos de escaneos de periodicos neerlandeses de los siglos XVII-XIX preservando la grafia original, adecuado por su entrenamiento especifico en ese dominio.
- Busqueda y concordancias sobre corpus historicos: el flujo documentado permite buscar una palabra en 28 numeros del siglo XVII desde el navegador y descargar la concordancia para trabajo offline.
- Correccion y revision editorial: la hoja de revision descargable y el flujo con editor PAGE XML permiten comparar cada borrador con su escaneo y elegir entre dos lecturas OCR.
- Integracion en pipelines de digitalizacion con OCR-D: el procesador `ocrd-folio-dutch-newspaper-recognize` escribe el OCR visual en un nuevo grupo de ficheros dentro de un workspace METS, preservando texto de linea existente y anotaciones.
- Despliegue en navegador sin servidor: el lector de lineas en WebAssembly permite a investigadores transcribir recortes localmente, sin enviar imagenes a la nube.
- Procesamiento offline en equipos modestos: la variante INT8 de 2,23 MB corre en CPU de un solo hilo en torno a 2 segundos por linea, util para lotes en portatiles sin GPU.
- Generacion de PDFs buscables: combinado con el fichero de idioma Tesseract nativo del mismo autor para exportacion directa a PDF con capa de texto.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 200 lineas reservadas, modelo principal | 321 ediciones de caracter |
| 200 lineas reservadas, variante recurrente INT8 | 324 ediciones de caracter |
| Tiempo CPU monohilo por linea (principal) | 2,59 s |
| Tiempo CPU monohilo por linea (INT8) | 1,95 s |
| 78 lineas de 91 paginas de libros impresos (1630-1796) | 10,24% CER (191 ediciones) |
| 112 parrafos de las mismas paginas | 4,90% CER (2.381 ediciones) |
| Tesseract neerlandes, mismas lineas | 328 ediciones |
| Tesseract neerlandes, mismos parrafos | 3.139 ediciones |
| Deteccion de lineas, 5 escaneos KB | 28 de 37 lineas de archivo localizadas |
| Recortes amplios, 37 lineas de 4 titulos | errores reducidos de 229 a 185 con el lector de margen amplio |

## Requisitos de hardware

- Inferencia en CPU: el modelo principal funciona sin GPU; la variante INT8 de 2,23 MB esta pensada para CPU de un solo hilo.
- VRAM estimada: no disponible; el modelo esta disenado para ejecucion en CPU y no requiere GPU.
- GPU recomendadas: no aplica; cualquier GPU compatible con ONNX Runtime serviria, pero no es el objetivo del modelo.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,5 GB y los pesos principales son de 1,3 millones de parametros.
- Opciones de despliegue: ONNX Runtime (Python, WebAssembly en navegador), wheel de Python `folio_dutch_newspaper_ocr-0.2.0`, OCR-D, y fichero de idioma Tesseract complementario para PDF buscable.
- Latencia: aproximadamente 1,95-2,59 segundos por linea en CPU monohilo; tiempos similares entre grafos en la comparacion WebAssembly de Chromium.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-dutch-newspaper-ocr | 1.315.513 | linea y parrafo | 10,24% CER en lineas de libros historicos; mejor que Tesseract en el mismo conjunto | CC-BY-SA-4.0 | Hugging Face, wheel Python, navegador, OCR-D |
| Tesseract (nld historico) | no disponible | pagina completa | 328 ediciones frente a 191 del modelo Folio en 78 lineas | Apache 2.0 (Tesseract base) | ampliamente disponible |
| folio-swedish-newspaper-ocr (modelo base) | no disponible | linea y parrafo | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo soporta neerlandes; no es multilingue.
- Entrenado especificamente en periodicos historicos; su rendimiento en prensa moderna o en otros generos puede degradarse.
- Los margenes verticales amplios en el recorte aumentan los errores de caracter en los cinco titulos evaluados; conviene seleccionar recortes ajustados a la linea.
- La deteccion automatica de lineas puede omitir o fusionar filas; el autor documenta flujos para redibujar contornos o indicar el numero de filas visibles.
- Solo un parrafo coincidio con la referencia completa del archivo en la prueba sobre libros impresos, lo que indica que la transcripcion requiere revision humana en contextos academicos.
- Riesgo de errores en ortografia historica, ligaduras y caracteres tipograficos poco frecuentes.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- No se han documentado sesgos sociales especificos; el riesgo principal es de exactitud OCR, no de contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Lector de lineas en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html
- Ejemplo de seleccion ajustada (1643 Leipzig): https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?example=1643
- Busqueda y concordancias: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/concordance/index.html
- Comparacion de cajas de linea: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/line-boxes/index.html
- Fichero de idioma Tesseract neerlandes historico: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
- Modelo base sueco: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Dataset de lineas OCR: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
