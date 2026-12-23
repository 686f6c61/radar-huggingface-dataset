# foliokestrel/haarlem-1675-line-ocr

## Resumen

`haarlem-1675-line-ocr` es un modelo de OCR especializado en líneas de texto de prensa histórica neerlandesa, desarrollado por el usuario `foliokestrel` como adaptación del modelo base `folio-dutch-newspaper-ocr`. Su tarea concreta es transcribir recortes horizontales de línea procedentes de escaneos del periódico *Oprechte Haerlemsche courant* de 1675, preservando la ortografía histórica, mayúsculas y puntuación, y normalizando la s larga y ligaduras comunes para facilitar la búsqueda.

Se distribuye en formato ONNX (con una variante compacta `cpu-int8`) y está pensado para ejecutarse íntegramente en CPU sin conexión, lo que lo hace adecuado para digitalización masiva de archivos históricos en entornos sin GPU. El repositorio ocupa aproximadamente 0,1 GB e incluye scripts de inferencia (`read_line.py`, `read_alto.py`), ejemplos y material de evaluación.

El modelo tiene alrededor de 1,3 millones de parámetros (1.315.513 según los metadatos del Hub), lo que indica una arquitectura muy ligera orientada a un dominio estrecho: la lectura de líneas de un único periódico histórico. Su relevancia radica en que combina precisión específica de dominio con un coste computacional mínimo y despliegue offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de imagen a texto; pesos ONNX y safetensors) |
| Parametros totales | 1.315.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de línea recortada) |
| Tipos de cuantizacion | int8 (variante `cpu-int8` publicada) |
| Idiomas soportados | nl (neerlandés histórico) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer de visión, un encoder-decoder o un modelo híbrido). Se sabe que es un modelo de imagen a texto (`image-to-text`) derivado del modelo base `folio-dutch-newspaper-ocr`, y que se ha ajustado sobre el dataset `foliokestrel/haarlem-1675-newspaper-ocr`, compuesto por pares de recortes de línea y transcripciones de referencia del periódico *Oprechte Haerlemsche courant* de 1675.

El entrenamiento se ha evaluado sobre 4.757 líneas elegidas de 14 números del periódico, retenidos por número (held-out by issue), con 293.187 caracteres de referencia. Los metadatos indican un proceso de cuantización a int8 para la variante compacta de CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, que en un modelo de OCR de este tamaño resultan poco probables.

## Capacidades

- Transcripción de líneas horizontales recortadas de escaneos de prensa histórica neerlandesa.
- Preservación de ortografía histórica, mayúsculas y puntuación.
- Normalización de la s larga y de ligaduras comunes para búsqueda.
- Procesamiento de páginas completas con cajas ALTO XML existentes (`read_alto.py`), generando un registro JSON por línea.
- Extensión de cajas de línea cortas (`--extend-short-lines`) estimando el borde derecho a partir de líneas vecinas.
- Ejecución offline en CPU mediante ONNX Runtime.
- Búsqueda visual de palabras que el OCR no ha recuperado, incluyendo búsqueda de palabra completa y de palabras divididas entre líneas.
- Búsqueda de citas de tres palabras y comparación entre el lector general neerlandés y la adaptación de Haarlem.
- No dispone de soporte de tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización masiva de archivos de prensa histórica: el modelo procesa lotes de recortes de línea en un único proceso, lo que permite transcribir miles de líneas de un periódico del siglo XVII sin GPU y con un consumo de disco mínimo (0,1 GB de repositorio).
- Revisión de páginas con ALTO XML existente: `read_alto.py` acepta una imagen de página y su ALTO XML asociado y devuelve un JSON por línea con ID original, rectángulo, texto de archivo y nueva predicción, integrándose en flujos de digitalización que ya dispongan de cajas de línea.
- Corrección de cajas de línea mal segmentadas: la opción `--extend-short-lines` estima el borde derecho a partir de líneas vecinas; en las 4.757 líneas retenidas de 1675 cambió 143 cajas y redujo el error medio por número del 10,49 % al 9,24 %.
- Búsqueda de palabras perdidas por el OCR: los scripts de búsqueda visual localizan una grafía conocida combinando la imagen y las cajas ALTO; en el ejemplo de *Vennip* (número del 31 de mayo de 1672) la búsqueda visual situó la línea fuente en la posición 5 de 319, frente a la posición 141 de la búsqueda por palabra más cercana sobre el texto OCR.
- Búsqueda de palabras divididas entre líneas: el modelo permite buscar el final de una palabra en una línea y su continuación en la siguiente, como en el ejemplo *och-* / *tend*.
- Búsqueda de citas de tres palabras en una misma línea impresa: la búsqueda offline consulta tanto el lector general neerlandés como la adaptación de Haarlem y devuelve el enlace al escaneo, el rectángulo de línea y ambas lecturas.
- Revisión de pruebas en hoja offline: el modelo incluye una hoja de corrección que compara los recortes impresos con ambas lecturas de CPU y permite editar y exportar las líneas revisadas; en la evaluación, revisar 957 de las 4.757 líneas retenidas encontró 177 de las 610 líneas con al menos un 20 % de error de carácter.
- Atención a investigadores de humanidades digitales: la normalización de s larga y ligaduras permite indexar y buscar en corpus históricos sin preprocesado manual adicional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Líneas de evaluación (held-out por número) | 4.757 |
| Números del periódico en evaluación | 14 |
| Caracteres de referencia | 293.187 |
| Error medio por número (línea base) | 10,49 % |
| Error medio por número con `--extend-short-lines` | 9,24 % |
| Cajas modificadas por extensión de línea | 143 de 4.757 |
| Líneas con al menos 20 % de error de carácter | 610 |
| Líneas con al menos 20 % de error detectadas en revisión de 957 líneas | 177 |

La model card indica que ambos modelos (el general y la adaptación de Haarlem) leen las mismas 4.757 líneas y que cada número recibe el mismo peso en el error medio por número; el texto de la model card se corta antes de completar la comparación numérica entre ambos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la variante CPU; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta despliegue en GPU.
- Cabe en cualquier CPU de consumo: el repositorio completo ocupa 0,1 GB y la descarga por defecto del lector CPU con ejemplo son 5,34 MB de ficheros del repositorio.
- Opciones de despliegue: ONNX Runtime (scripts `read_line.py` y `read_alto.py` incluidos); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card enlaza una comparativa de tiempos de CPU en `evaluation/cpu-int8/README.md`, pero los valores concretos no aparecen en la información proporcionada.
- Requisito adicional: la entrada JPEG 2000 requiere Pillow con soporte OpenJPEG.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `haarlem-1675-line-ocr` | 1.315.513 | no disponible | Error medio por número del 9,24 % con extensión de línea (4.757 líneas, 14 números) | cc-by-sa-4.0 | Hugging Face, ONNX |
| `folio-dutch-newspaper-ocr` (modelo base) | no disponible | no disponible | Mismo conjunto de evaluación; comparación numérica no disponible en el texto extraído | no disponible | Hugging Face |
| Variante `cpu-int8` de este modelo | no disponible | no disponible | Evaluación y tiempos de CPU en `evaluation/cpu-int8/README.md` | cc-by-sa-4.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de OCR histórico neerlandés en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo está ajustado a líneas de un único periódico de 1675; su rendimiento fuera de ese corpus no está documentado.
- Riesgo de error en nombres, números y citas: la propia model card advierte de que, cuando el trabajo dependa de un nombre, número o cita, debe comprobarse contra el escaneo.
- Tasa de error no trivial: el 9,24 % de error medio por número implica que una parte significativa de las líneas contiene errores de carácter; 610 de 4.757 líneas retenidas tienen al menos un 20 % de error de carácter.
- Limitación de idioma: solo neerlandés (`nl`); no se documenta soporte para otras lenguas ni para neerlandés moderno.
- Restricción de licencia: cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial y para productos derivados.
- Cajas ALTO inválidas o rotadas: `read_alto.py` omite rectángulos rotados o inválidos y devuelve su estado en la salida, por lo que esas líneas no se transcriben.
- Dependencia de OpenJPEG para JPEG 2000: sin Pillow con soporte OpenJPEG, las páginas JP2 no se pueden procesar.
- Sin soporte de GPU documentado: el despliegue está orientado a CPU; no se ofrecen tiempos de inferencia en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Dataset de entrenamiento: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Ejemplo de búsqueda de octubre de 1675: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html#q=versch&month=1675-10&body=1&haarlem=1&line=010927556%2F1%2FP1_TL00140
- Lector de línea en el navegador (ejemplo de febrero): https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?reader=haarlem&example=1675
- Búsqueda visual de ejemplo (Vennip, 1672): https://foliokestrel-folio-find.static.hf.space/word-search/haarlem-1672/index.html?q=Vennip
- Hoja de revisión de cinco líneas: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/resolve/main/evaluation/word-search/vennip-review.html?download=true
- Lector compacto ONNX en CPU: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/cpu-int8/README.md
- Evaluación del lector int8 en CPU: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/cpu-int8/README.md
- Evaluación de extensión de línea: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/line-width/README.md
- Hoja de corrección offline: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/proofreading/README.md
- Búsqueda visual de palabras: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/word-search/README.md
- Búsqueda de palabra completa: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/whole-word/README.md
- Búsqueda de palabras divididas entre líneas: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/split-word-search/README.md
- Búsqueda de citas: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/quotation-search/README.md
- Pasajes devueltos en búsqueda de citas: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/evaluation/quotation-search/returned-passages/README.md
- Ejemplo de registro: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/main/example.json
