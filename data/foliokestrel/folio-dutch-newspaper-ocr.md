# foliokestrel/folio-dutch-newspaper-ocr

## Resumen

Folio Dutch Newspaper OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en prensa histórica neerlandesa impresa entre los siglos XVII y XIX. Lo desarrolla el usuario foliokestrel y se distribuye en Hugging Face bajo licencia CC-BY-SA-4.0. El modelo deriva por ajuste fino de `foliokestrel/folio-swedish-newspaper-ocr`, un modelo base de OCR de prensa sueca, y esta especializado en transcribir lineas y parrafos de periodicos holandeses antiguos preservando la ortografia historica, mayusculas y puntuacion, ademas de expandir la s larga y ligaduras tipograficas habituales.

Con 1.315.513 parametros, es un modelo muy ligero pensado para inferencia en CPU mediante ONNX Runtime. Acepta imagenes en escala de grises y color, y se ofrece en dos variantes de lectura: una de recorte estandar y otra de margenes amplios para cuando la seleccion incluye texto vecino. El repositorio incluye un lector de navegador y un lector de escritorio offline que abren TIFF locales y permiten comparar transcripciones.

Su relevancia actual radica en la digitalizacion de archivos historicos neerlandeses: ofrece una alternativa ligera, ejecutable localmente y con resultados medidos frente a OCR de archivo y frente a un modelo especializado en un unico titulo (Haarlem 1675), con tasas de error de caracter documentadas en conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de OCR imagen-a-texto basado en el modelo `folio-swedish-newspaper-ocr`) |
| Parametros totales | 1.315.513 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX, safetensors |

Otros datos del repositorio: tamano de 0,7 GB, pipeline `image-to-text`, 732 descargas y 1 like en el momento de la consulta. Fechas de creacion y actualizacion: 2026-12-01 y 2026-12-22.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion). Se sabe que es un modelo de imagen-a-texto especializado en OCR de lineas y parrafos de prensa historica, derivado del modelo base `foliokestrel/folio-swedish-newspaper-ocr` mediante ajuste fino, y que se exporta a ONNX para ejecucion con ONNX Runtime en CPU. El modelo base figura tambien como cuantizado en los metadatos del Hub.

El conjunto de datos de entrenamiento declarado es `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`. No se especifican el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no disponible). Entre las innovaciones practicas documentadas por el autor destacan: la expansion de la s larga y de ligaduras tipograficas comunes, la preservacion de ortografia historica, mayusculas y puntuacion, y la existencia de variantes de recorte (estandar y margenes amplios) para reducir errores cuando la seleccion incluye texto vecino. El autor reporta que en una comparacion de 200 lineas los margenes verticales amplios aumentaron los errores de caracter en los cinco titulos evaluados, y que en 37 lineas de cuatro titulos adicionales la variante de margenes amplios redujo los errores de recortes amplios de 229 a 185.

## Capacidades

- Transcripcion OCR de lineas y parrafos de periodicos neerlandeses de los siglos XVII a XIX.
- Acepta imagenes en escala de grises y en color.
- Preserva ortografia historica, mayusculas y puntuacion cuando se reconocen.
- Expande la s larga y ligaduras tipograficas comunes.
- Variante de lectura con margenes amplios para selecciones que incluyen texto vecino.
- Lecturas asistidas por lenguaje en las variantes Standard y Wide margins.
- Ejecucion en CPU mediante ONNX Runtime, con lector de navegador y lector de escritorio offline para TIFF locales.
- Edicion y descarga de la transcripcion resultante.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento (no disponible).

## Casos de uso

- Digitalizacion de archivos de prensa historica neerlandesa: el modelo transcribe lineas y parrafos de escaneos de los siglos XVII-XIX ejecutandose en CPU, lo que permite procesar grandes volumenes de imagenes sin GPU y preservando la ortografia original para estudios filologicos.
- Busqueda de citas en corpus historicos: combinado con los lectores de concordancia del autor, permite buscar una palabra o frase en las lecturas OCR de archivo y en lecturas OCR nuevas de una misma pagina, y guardar las lineas encontradas como CSV.
- Comparacion de recortes y control de calidad: el lector offline permite comparar selecciones ajustadas y amplias sobre un mismo escaneo (por ejemplo, el encabezado de Leipzig de 1643 o dos recortes del numero de febrero de 1675 de Haarlem) para elegir los limites de linea que minimizan el error.
- Analisis de un titulo completo: el autor ofrece un indice de 147 numeros de Haarlem de 1675 con 50.187 lineas emparejadas, util para estudios diacronicos de un unico periodico con busqueda por mes y enlace a la pagina original.
- Flujo de trabajo offline en bibliotecas y archivos: el lector de escritorio descarga TIFF locales y aplica los modelos Standard, Wide margins y Haarlem 1675 sin conexion, adecuado para instituciones con restricciones de red o de privacidad.
- Evaluacion de la calidad del OCR de archivo: el modelo sirve para generar una lectura fresca de una pagina de Delpher y compararla con la transcripcion de archivo, detectando discrepancias en encabezados y lineas concretas.
- Integracion en pipelines de humanidades digitales: al exportarse en ONNX y con un tamano de repositorio de 0,7 GB, puede incorporarse a procesos por lotes en servidores sin GPU para alimentar indices de busqueda o corpus anotados.

## Benchmarks y rendimiento

Los datos de evaluacion publicados por el autor en la model card son los siguientes:

| Evaluacion | Resultado del modelo | Referencia comparada |
|---|---|---|
| 200 lineas de cinco titulos adicionales (CER agrupado) | 5,33 % | 6,26 % del lector Haarlem 1675 |
| 14 numeros reservados de Oprechte Haerlemsche courant 1675 (error medio por numero) | 17,76 % | 10,49 % del lector Haarlem 1675 |
| 37 lineas de cuatro titulos adicionales, recortes amplios (errores) | 185 (variante Wide margins) | 229 (recorte amplio estandar) |
| 112 numeros de Haarlem, sustitucion por OCR de archivo cuando la lectura era como mucho la mitad de larga (CER) | 20,11 % | 18,21 % sin sustitucion |
| 200 lineas, efecto de margenes verticales amplios | aumento del error de caracter en los cinco titulos | no disponible |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.315.513 parametros el modelo es muy ligero y esta disenado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; el diseno prioriza CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, por el reducido numero de parametros, aunque no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime en CPU, lector de navegador (pagina estatica de Hugging Face Spaces) y lector de escritorio offline para TIFF locales. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-dutch-newspaper-ocr | 1.315.513 | no disponible | CER 5,33 % en 200 lineas de cinco titulos; 17,76 % en 14 numeros de Haarlem 1675 | CC-BY-SA-4.0 | Hugging Face, ONNX y safetensors |
| folio-swedish-newspaper-ocr (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| haarlem-1675-line-ocr | no disponible | no disponible | CER 6,26 % en 200 lineas de cinco titulos; 10,49 % en 14 numeros de Haarlem 1675 | no disponible | Hugging Face |

El modelo general supera al especializado Haarlem 1675 en el conjunto de 200 lineas de cinco titulos distintos, mientras que el especializado obtiene mejor resultado en los 14 numeros reservados de su propio titulo. No se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado exclusivamente con prensa neerlandesa historica, por lo que su comportamiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: en OCR, el riesgo se manifiesta como lecturas incorrectas de caracteres; el autor advierte que cuando el modelo lee solo unas pocas letras hay que comprobar cuanto de la linea impresa queda dentro del recorte.
- Limitaciones de contexto o idioma: solo soporta neerlandes (nl); no hay datos sobre longitud de contexto ni sobre el maximo de lineas o parrafos procesables.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir igual; para uso comercial conviene revisar las obligaciones de la licencia.
- Caveats para produccion: los margenes verticales amplios aumentaron el error de caracter en los cinco titulos evaluados; sustituir la lectura del modelo por OCR de archivo cuando la lectura era como mucho la mitad de larga empeoro el CER de 18,21 % a 20,11 % en 112 numeros de Haarlem; el rendimiento varia notablemente segun el titulo y la epoca (17,76 % frente a 10,49 % en Haarlem 1675).
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Lector especializado Haarlem 1675: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Resultados por titulo del lector Haarlem: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/cce6d1033521ff374691ef3e02b7017299d8b81a/evaluation/other-titles/README.md
- Lector de lineas en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html
- Ejemplo de encabezado de Leipzig 1643: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?example=1643
- Lector offline (ZIP): https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/main/browser/dutch-newspaper-reader.zip?download=true
- Guia offline: browser/README.md (en el repositorio)
- Instrucciones en neerlandes: browser/nederlands.md (en el repositorio)
- Comparacion de selecciones de linea: evaluation/line-selections/README.md (en el repositorio)
- Comparacion de selecciones con margenes amplios: evaluation/wide-line-selections/README.md (en el repositorio)
- Comparacion de limites de linea: evaluation/line-boundaries/README.md (en el repositorio)
- Busqueda en Haarlem 1675: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html
- Dataset alineado de Haarlem 1675: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Hoja de trabajo de recortes de dos lineas: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/68e9a44ba8fb4df7c1dab65509e0395fc92a693e/examples/delpher-index/offline-print/reference/short-readings/worksheet/jan-03-example.html?download=true
- Comparacion de lecturas cortas: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/blob/68e9a44ba8fb4df7c1dab65509e0395fc92a693e/examples/delpher-index/offline-print/reference/short-readings/README.md
- Lector de concordancias (ZIP): https://huggingface.co/datasets/foliokestrel/delpher-dutch-newspaper-concordance/resolve/d718c342130c79fedc5ea616aa340a1331f5a17c/browser/concordance.zip?download=true
- Numero del 14 de marzo de 1665 (ZIP): https://huggingface.co/datasets/foliokestrel/delpher-dutch-newspaper-concordance/resolve/d718c342130c79fedc5ea616aa340a1331f5a17c/browser/print/010901207.zip?download=true
- Ejemplo de ejecucion del OCR sobre el mismo numero: examples/delpher-index/offline-print/README.md (en el repositorio)
- Busqueda de "Courante uyt Italien": https://foliokestrel-folio-find.static.hf.space/newspapers-nl/concordance/index.html#q=Courante+uyt+Italien&title=Courante+uyt+Italien%2C+Duytslandt%2C+%26c.&fresh=1&near=1&split=0&line=010901207%2F1%2F1%2FP1_TL00001
- Comprobaciones de primeros resultados: ./examples/delpher-index/issue-search/README.md (en el repositorio)
- Busqueda de "De Fransse Armade": https://foliokestrel-folio-find.static.hf.space/newspapers-nl/concordance/index.html#q=de+fransse+armade&title=Oprechte+Haerlemsche+courant&fresh=1&near=0&split=0&ref=1&line=010927550%2F1%2F4%2FP1_TL00004
- Notebook en neerlandes: https://huggingface.co/datasets/foliokestrel/delpher-dutch-newspaper-concordance/blob/9a71906538307eef4d0910b9ddbfa0bd5abf6e2a/examples/citaat-zoeken.ipynb
- Busqueda en dos lecturas de una pagina archivada: ./examples/delpher-index/README.md (en el repositorio)
- Dataset de entrenamiento: foliokestrel/kb-impact-dutch-newspaper-ocr-lines (referenciado en los metadatos)
