# foliokestrel/folio-newspaper-line-detector

## Resumen

Folio Newspaper Line Detector es un modelo de deteccion de objetos especializado en localizar lineas de texto horizontal en paginas de periodicos historicos escaneados. Lo desarrolla el usuario foliokestrel y se distribuye en formato ONNX con un peso de tan solo 2,03 MB, lo que permite ejecutarlo en CPU sin GPU. El modelo resuelve un problema concreto dentro de los pipelines de digitalizacion: separar el contenido textual de una pagina de periodico (columnas, anuncios, ilustraciones) para alimentar despues un motor de OCR, como el modelo complementario folio-newspaper-fraktur del mismo autor.

Su relevancia radica en la evaluacion comparativa publicada frente a la segmentacion automatica de Tesseract en paneles de validacion de bibliotecas nacionales de Austria, Francia y Finlandia. En el panel austriaco, el detector alcanzo un F1 del 83,78% frente al 71,40% de Tesseract, mientras que en el panel frances Tesseract fue superior (80,62% frente a 60,34%). El modelo ofrece seleccion automatica de anchura de trabajo (1.536 o 3.072 pixeles) para adaptarse a variaciones en el tamano de impresion entre escaneos.

Con 507.875 parametros y soporte para salida en formato PAGE XML, se posiciona como una pieza ligera y desplegable en local dentro de flujos de trabajo de OCR-D para periodicos historicos, sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos (no se especifica la familia concreta; pesos en ONNX y safetensors) |
| Parametros totales | 507.875 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye un unico modelo ONNX de 2,03 MB) |
| Idiomas soportados | No disponible (el modelo detecta lineas, no texto; se ha evaluado con periodicos en aleman, frances, finlandes y sueco) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del detector (familia de red, backbone, cabeza de deteccion). Se trata de un modelo de deteccion de objetos orientado a layout documental, con pesos exportados a ONNX para inferencia en CPU. El repositorio incluye los modulos `detect_lines.py` y `geometry.py`, que gestionan el preprocesado de la imagen, la inferencia y la conversion de las predicciones a rectangulos en coordenadas de la imagen original.

Respecto a los datos de entrenamiento, la model card indica que las paginas austriacas de validacion son disjuntas del entrenamiento por checksum de imagen fuente, aunque doce de las trece pertenecen a numeros de periodico representados en el entrenamiento. No se especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un detector de objetos). La innovacion tecnica destacable es la seleccion automatica de anchura de trabajo: el detector estima la altura tipica de los componentes de tinta y elige 1.536 o 3.072 pixeles por pagina, lo que mejora el F1 en colecciones mixtas (74,48% frente a 58,90% y 70,35% con anchuras fijas en 118 escaneos franceses).

## Capacidades

- Deteccion de lineas de texto horizontal en imagenes escaneadas de periodicos (TIFF, PNG, JPEG).
- Devolucion de rectangulos `[left, top, right, bottom]` en coordenadas de la imagen original, con bordes derecho e inferior exclusivos.
- Generacion de PAGE XML con identificadores de linea y poligonos para proofreading o para alimentar un motor de OCR.
- Exportacion por lotes de paginas PDF escaneadas y fotogramas TIFF, generando PNG en escala de grises y PAGE XML editable con registro del fichero fuente y numero de pagina.
- Seleccion automatica de anchura de trabajo (`--width auto`) para colecciones con tamano de impresion variable.
- Ejecucion en CPU, sin GPU, con inferencia offline tras la descarga.
- Integracion con el modelo de OCR folio-newspaper-fraktur del mismo autor para transcripcion linea a linea.
- No resuelve fronteras de articulos ni orden de lectura en columnas adyacentes.

## Casos de uso

- Digitalizacion masiva de hemerotecas: el detector procesa lotes de paginas PDF o TIFF y genera PAGE XML con las lineas de texto, que despues se pasan a un motor de OCR para producir transcripciones buscables. Es adecuado por su bajo coste computacional en CPU y su salida estandarizada.
- Preprocesado para OCR de prensa historica en aleman fracturado: combinado con folio-newspaper-fraktur, el detector aisla cada linea y el OCR la transcribe; el ejemplo incluido produce 278 cajas de linea, todas procesadas correctamente por el comando de OCR.
- Correccion y proofreading en proyectos de humanidades digitales: el PAGE XML generado permite a revisores validar y ajustar las cajas de linea sobre la imagen original antes de la transcripcion definitiva.
- Investigacion en colecciones multinacionales: la seleccion automatica de anchura permite aplicar un unico flujo a escaneos de distintas bibliotecas nacionales (evaluado en paneles de Austria, Francia y Finlandia) sin ajuste manual por coleccion.
- Extraccion de estructura en anuncios y columnas: el modelo detecta lineas en zonas de anuncios y columnas multiples, util para analisis de layout y segmentacion de contenido publicitario en prensa antigua.
- Pipeline OCR-D: el exportador por lotes y la salida PAGE XML encajan en el estandar OCR-D, lo que facilita la integracion en flujos de trabajo de digitalizacion ya existentes en bibliotecas.
- Prototipado y pruebas locales: al pesar 2,03 MB y ejecutarse en CPU, permite experimentar con deteccion de lineas en un portatil sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card con anchura por defecto (1.536 pixeles). Un acierto requiere al menos un 50% de interseccion sobre union (IoU) entre la caja predicha y la linea de referencia.

| Panel de validacion | Paginas | Lineas de referencia | Precision Folio | Recall Folio | F1 Folio | F1 Tesseract |
|---|---:|---:|---:|---:|---:|---:|
| Austria | 13 | 4.810 | 83,21% | 84,37% | 83,78% | 71,40% |
| Francia | 8 | 5.481 | 56,38% | 64,90% | 60,34% | 80,62% |
| Finlandia, finlandes | 8 | 2.631 | 86,87% | 94,03% | 90,31% | 89,47% |
| Finlandia, sueco | 5 | 1.364 | 65,83% | 85,04% | 74,22% | 62,16% |

Con seleccion automatica de anchura en 118 escaneos franceses: 56.839 de 62.994 lineas (90,23% recall, 63,42% precision, 74,48% F1), frente a 58,90% y 70,35% de F1 con anchuras fijas y 75,63% de F1 de Tesseract.

Con anchura 3.072 en ocho paginas francesas: 5.298 de 5.481 lineas de referencia, frente a 3.557 con anchura por defecto. En 156 regiones multilinea de periodicos suecos, la anchura mayor redujo el error de caracter del 20,65% al 6,72% con el mismo reconocedor sueco. El coste fue aproximadamente tres veces mayor en el benchmark de deteccion en CPU.

Las entradas cortas siguen siendo dificiles: en las paginas austriacas, el detector acerto 595 de 1.235 entradas de uno a ocho caracteres, frente a 36 de Tesseract.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no necesarias. El modelo esta pensado para inferencia en CPU.
- Cabe en cualquier equipo consumer: el peso ONNX es de 2,03 MB y el repositorio ocupa 0,0 GB.
- Opciones de despliegue: ONNX Runtime mediante el script `detect_lines.py` incluido; Python 3.10 o superior; descarga con `huggingface_hub`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no se publican cifras absolutas; la model card indica que la anchura de 3.072 pixeles tarda aproximadamente tres veces mas que la de 1.536 en el benchmark de deteccion en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 Austria | F1 Francia | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Folio Newspaper Line Detector | Detector de lineas | 507.875 | No aplica | 83,78% | 60,34% | CC-BY-4.0 | Hugging Face (ONNX) |
| Tesseract (segmentacion automatica) | Motor OCR con layout | No disponible | No aplica | 71,40% | 80,62% | Apache 2.0 | Ampliamente disponible |
| folio-newspaper-fraktur | OCR de linea | No disponible | No aplica | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

Tesseract se incluye como referencia porque la model card lo usa como linea base de segmentacion de layout. No se dispone de datos de otros detectores de layout documental comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual por coleccion: en el panel frances el F1 (60,34%) queda por debajo de Tesseract (80,62%); la anchura por defecto no es optima para todos los escaneos.
- Entradas cortas: solo acierta 595 de 1.235 lineas de uno a ocho caracteres en el panel austriaco, por lo que los titulares breves y fragmentos pueden perderse.
- Falsos positivos en ilustraciones y bordes: algunas cajas caen sobre ilustraciones o fragmentos en el margen del escaneo.
- No resuelve fronteras de articulos ni orden de lectura en columnas adyacentes; esa tarea queda fuera del alcance del modelo.
- La anchura de 3.072 pixeles mejoro el recall en frances pero redujo precision y recall en los dos paneles de la biblioteca finlandesa, por lo que no es una opcion universal.
- El modelo detecta lineas, no transcribe texto; requiere un motor de OCR posterior para obtener contenido legible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se indican restricciones adicionales, pero conviene revisar el fichero NOTICE.md del repositorio por derechos sobre las imagenes de ejemplo.
- No se documentan sesgos especificos ni riesgos de alucinacion (no genera texto), pero la calidad depende de la resolucion y el estado del escaneo de entrada.
- El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-newspaper-line-detector
- Modelo de OCR complementario: https://huggingface.co/foliokestrel/folio-newspaper-fraktur
- Evaluacion de anchura automatica: https://huggingface.co/foliokestrel/folio-newspaper-line-detector/blob/main/evaluation/automatic-width/README.md
- Evaluacion de anchura de trabajo: https://huggingface.co/foliokestrel/folio-newspaper-line-detector/blob/main/evaluation/working-width/README.md
- Evaluacion general y comandos de reproduccion: https://huggingface.co/foliokestrel/folio-newspaper-line-detector/blob/main/evaluation/README.md
- Exportacion por lotes y OCR-D: https://huggingface.co/foliokestrel/folio-newspaper-line-detector/blob/main/evaluation/page-batch/README.md
- Comprobacion del flujo de trabajo: https://huggingface.co/foliokestrel/folio-newspaper-line-detector/blob/main/evaluation/page-workflow.json
- Fuente y derechos de las imagenes: https://huggingface.co/foliokestrel/folio-newspaper-line-detector/blob/main/NOTICE.md
