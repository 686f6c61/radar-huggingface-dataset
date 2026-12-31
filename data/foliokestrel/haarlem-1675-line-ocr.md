# foliokestrel/haarlem-1675-line-ocr

## Resumen

Haarlem 1675 line OCR es un modelo de reconocimiento optico de caracteres (OCR) especializado en lineas de texto historico recortadas de escaneos del periodico neerlandes *Oprechte Haerlemsche courant* de 1675. Lo desarrolla el autor foliokestrel y se distribuye desde Hugging Face con el identificador `foliokestrel/haarlem-1675-line-ocr`. Resuelve la transcripcion de tipografia impresa del siglo XVII preservando la ortografia historica, las mayusculas y la puntuacion, y normalizando la s larga y las ligaduras habituales para facilitar la busqueda.

El modelo deriva de `foliokestrel/folio-dutch-newspaper-ocr` mediante cuantizacion, con un total de 1.315.513 parametros, y se publica en formato ONNX (ademas de safetensors), pensado para ejecutarse en CPU sin conexion a red a traves de ONNX Runtime. Su ventana de entrada es una imagen de una linea horizontal recortada y su salida es texto.

Es relevante ahora porque aborda un cuello de botella concreto en humanidades digitales y archivistica: transcribir prensa historica neerlandesa a bajo coste y de forma reproducible, con utilidades asociadas como extension de cajas ALTO cortas, busqueda visual de palabras y hojas de revision offline. El repositorio ocupa aproximadamente 0.1 GB y el lector por defecto pesa 5,34 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (OCR de lineas imagen-a-texto en ONNX Runtime; arquitectura interna no detallada) |
| Parametros totales | 1.315.513 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada: imagen de una linea horizontal; no se especifica ventana de tokens) |
| Tipos de cuantizacion | Version cuantizada int8 para CPU (`cpu-int8`); el modelo base declarado es una cuantizacion de `folio-dutch-newspaper-ocr` |
| Idiomas soportados | Neerlandes (`nl`) historicamente impreso |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, atencion o codificador visual). Se sabe que es un modelo de imagen-a-texto que toma una linea horizontal recortada de un escaneo y produce una transcripcion de texto. Se publica en ONNX y safetensors, con una variante compacta `cpu-int8` de descarga reducida y ejecucion en CPU mediante ONNX Runtime sin conexion.

El modelo deriva de `foliokestrel/folio-dutch-newspaper-ocr` y se ha ajustado o evaluado sobre el dataset `foliokestrel/haarlem-1675-newspaper-ocr`, con 4.757 lineas retenidas de 1675. Se documenta un error medio de caracteres del 10,49% en esas 14 ediciones retenidas. La extension automatica de cajas ALTO cortas reduce ese error al 9,24% en el mismo conjunto (143 cajas modificadas de 4.757). La model card no indica numero de tokens de entrenamiento, composicion del dataset, ni si se uso RLHF o DPO.

## Capacidades

- Transcripcion de lineas horizontales recortadas de escaneos de prensa historica neerlandesa (1675).
- Preservacion de ortografia historica, mayusculas y puntuacion.
- Normalizacion de la s larga y ligaduras comunes para hacer el texto buscable.
- Procesamiento por lotes de multiples lineas en orden de lectura en un solo proceso.
- Lectura de paginas completas con cajas ALTO XML existentes, generando un registro JSON por linea con ID, rectangulo, texto de archivo y prediccion.
- Extension de lineas (flag `--extend-short-lines`) para recuperar texto que queda fuera de una caja corta, devolviendo ambas cajas.
- Omision de rectangulos rotados o invalidos, informando de su estado.
- Ejecucion offline en CPU, con variante int8 mas ligera.
- Busqueda visual de palabras para recuperar terminos que el OCR no detecto (por ejemplo, localizar *Vennip* en el numero del 31 de mayo de 1672, con posicion 5 frente a 141 de la busqueda textual aproximada).
- Hojas de revision offline para comparar recortes impresos con ambas lecturas de CPU y exportar las lineas revisadas.

## Casos de uso

- Digitalizacion masiva de prensa neerlandesa del siglo XVII: se procesan paginas con sus cajas ALTO para obtener transcripciones buscables de forma local y sin coste de GPU. Es adecuado porque el modelo corre en CPU y maneja lotes de lineas.
- Creacion de corpus de investigacion en humanidades digitales: la preservacion de ortografia historica y la normalizacion de la s larga y ligaduras permiten construir indices de busqueda fiables sobre el texto original.
- Revision de cajas ALTO defectuosas: la opcion de extension corrige rectangulos que cortan palabras (el ejemplo de *Armee* en una linea de febrero), reduciendo errores editoriales en cadenas de digitalizacion.
- Flujos de transcripcion asistida con verificacion humana: las hojas de revision offline comparan el recorte impreso con dos lecturas de CPU; en 957 lineas revisadas de 4.757 se encontraron 177 de las 610 lineas con al menos un 20% de error de caracteres.
- Recuperacion de terminos perdidos por el OCR: los scripts de busqueda visual localizan palabras concretas en el escaneo y en sus cajas ALTO, utiles para archiveros que buscan nombres propios o toponimos mal transcritos.
- Automatizacion de pipelines de bibliotecas y archivos: el ejemplo con la primera pagina del numero del 8 de febrero de 1674 produce 152 registros JSONL a partir de imagen JPEG 2000 y ALTO XML, integrable en procesos sin conexion.
- Evaluacion comparativa de lectores OCR historicos: permite medir en las propias lineas el error frente al lector general de neerlandes o al lector de 1677-1683, que reduce el error medio del 10,49% al 8,52% en las mismas 14 ediciones retenidas.

## Benchmarks y rendimiento

Datos publicados en la informacion disponible (error medio de caracteres en las 14 ediciones retenidas de 1675, 4.757 lineas):

| Metrica / configuracion | Resultado |
|---|---|
| Error medio de caracteres (lector Haarlem 1675) | 10,49% |
| Error medio con extension de cajas cortas (`--extend-short-lines`) | 9,24% |
| Cajas modificadas por extension en 4.757 lineas | 143 |
| Lineas con mas errores de caracteres tras extension | 4 |
| Cajas cortas extendidas en 354 numeros posteriores (124.022 lineas) | Reduccion de ediciones en 275 numeros; aumento en 27 |
| Lector Haarlem 1677-1683 sobre las mismas 14 ediciones | 8,52% de error medio de caracteres |
| Revision manual de 957 lineas retenidas | 177 de las 610 lineas con >=20% de error de caracteres detectadas |
| Busqueda visual de *Vennip* (31-05-1672, 319 lineas) | Posicion 5; busqueda textual aproximada: posicion 141 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo OCR. Los timings de CPU se remiten a la documentacion de `evaluation/cpu-int8/README.md`, sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en CPU: requisito principal del modelo; el lector por defecto se ejecuta con ONNX Runtime sin GPU.
- Descarga y huella en disco: repositorio completo de aproximadamente 0,1 GB; el lector CPU por defecto y el ejemplo suman 5,34 MB de archivos; existe variante `cpu-int8` de descarga reducida.
- VRAM estimada: no disponible; no se documenta ejecucion en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con consumer GPU: no aplica segun la documentacion (orientado a CPU).
- Opciones de despliegue: ONNX Runtime en local con Python; scripts `read_line.py` (lineas recortadas) y `read_alto.py` (paginas con cajas ALTO); hojas de revision y scripts de busqueda visual offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; la model card remite a una evaluacion de tiempos de CPU.
- Dependencias: `requirements.txt` del repositorio; la entrada JPEG 2000 requiere Pillow con soporte OpenJPEG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haarlem 1675 line OCR | 1.315.513 | Imagen de linea horizontal; cajas ALTO | 10,49% CER en 14 ediciones retenidas de 1675 (9,24% con extension) | CC-BY-SA-4.0 | Hugging Face, ONNX y safetensors, lector CPU |
| Haarlem 1677-1683 line OCR | No disponible | Imagen de linea horizontal | 8,52% CER en las mismas 14 ediciones de 1675 | No disponible en la informacion | Hugging Face (`foliokestrel/haarlem-1677-1683-line-ocr`) |
| Lector general de neerlandes (`folio-dutch-newspaper-ocr`) | No disponible | Imagen de linea horizontal | Menos errores en cinco titulos de periodico distintos frente a ambos lectores de Haarlem | No disponible en la informacion | Hugging Face (`foliokestrel/folio-dutch-newspaper-ocr`) |

La comparacion con otros modelos OCR genericos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de transcripcion incorrecta: el modelo presenta un 10,49% de error medio de caracteres en el conjunto retenido; para nombres, numeros o citas conviene verificar contra el escaneo.
- La model card recomienda comprobar cualquier dato sensible directamente en la imagen del escaneo.
- Ambito restringido: especializado en el *Oprechte Haerlemsche courant* de 1675; sobre cinco titulos de otros periodicos, el lector general de neerlandes obtiene menos errores que ambos lectores de Haarlem.
- La extension de cajas cortas puede introducir errores: en 27 de 354 numeros posteriores aumento el numero de ediciones de caracteres, y en un ejemplo de enero de 1677 la caja ampliada capturo la linea siguiente.
- Rectangulos rotados o invalidos se omiten; su estado se informa en la salida, pero las lineas correspondientes no se transcriben.
- Soporte linguo restringido al neerlandes historico; no hay soporte declarado de otros idiomas.
- Licencia CC-BY-SA-4.0: uso comercial permitido con atribucion y compartir-igual; los derivados deben distribuirse bajo la misma licencia. Existen archivos adicionales `LICENSE-CODE`, `NOTICE.md`, `INITIALIZER-NOTICE.md` y `DUTCH-INITIALIZER-NOTICE.md` que deben revisarse por separado.
- La model card no detalla sesgos del modelo ni composicion del dataset de entrenamiento mas alla del nombre del dataset.
- No se documentan requisitos ni rendimiento en GPU; cualquier despliegue distinto de CPU carece de cifras disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Dataset: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Lector posterior (1677-1683): https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr
- Comparacion de los tres modelos: https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr/blob/main/evaluation/scope/README.md
- Lector compacto ONNX int8: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/cpu-int8/README.md
- Evaluacion CPU int8: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/cpu-int8/README.md
- Evaluacion de anchura de linea: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/line-width/README.md
- Revision de extensiones en numeros posteriores: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/short-lines-later/README.md
- Ejemplo de extension peor (enero 1677): https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/resolve/main/evaluation/short-lines-later/worse.html?download=true
- Hoja de revision (proofreading): https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/proofreading/README.md
- Busqueda de palabras: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/word-search/README.md
- Hoja de revision de *Vennip*: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/resolve/main/evaluation/word-search/vennip-review.html?download=true
- Busqueda interactiva de *Vennip*: https://foliokestrel-folio-find.static.hf.space/word-search/haarlem-1672/index.html?q=Vennip
- Resultado de octubre de 1675 para *versch*: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html#q=versch&month=1675-10&body=1&haarlem=1&line=010927556%2F1%2FP1_TL00140
- Demostracion de linea de febrero: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?reader=haarlem&example=1675
- Registro de ejemplo: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/example.json
- Resolver de la Biblioteca Nacional de los Paises Bajos (ejemplo de imagen y ALTO): https://resolver.kb.nl/resolve?urn=ddd:010927313:mpeg21:p001:image y https://resolver.kb.nl/resolve?urn=ddd:010927313:mpeg21:p001:alto
