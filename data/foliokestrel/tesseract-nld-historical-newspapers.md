# foliokestrel/tesseract-nld-historical-newspapers

## Resumen

`tesseract-nld-historical-newspapers` es un modelo de reconocimiento óptico de caracteres (OCR) para Tesseract 5, especializado en escaneos de periódicos neerlandeses históricos. Lo desarrolla el usuario foliokestrel (Folio Kestrel) y se distribuye como un fichero de idioma de Tesseract (`folio_nld_news.traineddata`) de 8,9 MB que se ejecuta íntegramente en CPU, sin necesidad de GPU. El problema que resuelve es concreto: el modelo holandés estándar de `tessdata_best` comete numerosos errores sobre tipografías antiguas, columnas densas y artefactos de digitalización, y este modelo afina el reconocimiento sobre ese dominio.

La relevancia práctica está en la digitalización de archivos de prensa: bibliotecas, hemerotecas y proyectos de humanidades digitales necesitan convertir escaneos en texto buscable con la menor tasa de error posible. El modelo se entrenó sobre el dataset `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`, derivado del archivo de prensa de la Koninklijke Bibliotheek (KB), y se evalúa sobre títulos mantenidos fuera del entrenamiento.

No es un modelo neuronal de lenguaje sino un motor LSTM de Tesseract, por lo que sus "parámetros" y "contexto" no aplican en el sentido habitual de un transformer. La ficha adapta las especificaciones a esa naturaleza técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR LSTM de Tesseract 5 (modelo de idioma `.traineddata`) |
| Parametros totales | no disponible (fichero de 8,90 MB; variante entera de 6,07 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas, parrafos o paginas completas segun `--psm`) |
| Tipos de cuantizacion | variante entera (integer) de 6,07 MB y variante expanded; no hay cuantizacion tipo GGUF |
| Idiomas soportados | neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.traineddata` (Tesseract), con `pdf.ttf` y configuraciones `txt`, `pdf`, `tsv`, `hocr` |
| Tamano del repo | 0,4 GB (incluye ejemplos, evaluacion y perfiles) |
| Version de motor probada | Tesseract 4.1.1 y 5.5.1 |
| Modos de segmentacion (`--psm`) | 7 (linea), 6 (parrafo recortado), 3 (pagina completa) |

## Arquitectura y entrenamiento

El modelo es un fichero de idioma de Tesseract basado en redes LSTM para reconocimiento de líneas de texto, no un transformer. Folio Kestrel partió del modelo holandés upstream de Tesseract y lo continuó entrenando ("continued the upstream Dutch flo..." según la model card) sobre líneas OCR extraídas de periódicos neerlandeses históricos del archivo de la KB. El dataset de entrenamiento es `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`.

La evaluación se organiza en tres particiones con títulos de catálogo normalizados distintos: entrenamiento, validación (cuatro títulos) y confirmación (tres títulos). El conjunto de validación incluye 550 líneas sueltas y 73 párrafos; el de confirmación, 200 líneas sueltas y 103 párrafos. Se ofrecen tres perfiles de modelo: el original (8,90 MB), el expanded (menor error) y el integer (6,07 MB, 1,24× más rápido en un hilo de CPU). El script de descarga `download_model.py` resuelve una revisión única del Hub y verifica cada fichero contra digests SHA-256 de un manifiesto.

## Capacidades

- Reconocimiento de texto impreso en neerlandés histórico sobre imágenes de periódicos (líneas, párrafos y páginas completas).
- Salida en cuatro formatos: texto plano (`txt`), PDF buscable (`pdf`), hOCR (`hocr`) y TSV (`tsv`).
- Generación de PDF con capa de texto preservando el escaneo original, integrable con OCRmyPDF.
- Segmentación automática de disposición con `--psm 3` para páginas completas (lectura en columnas múltiples requiere revisión).
- Ejecución en CPU sin GPU, con variante entera optimizada para velocidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de imagen a texto.

## Casos de uso

- Digitalización de hemerotecas: convertir escaneos de periódicos neerlandeses en texto buscable con `--psm 3` sobre páginas completas, revisando el orden de lectura en escaneos multicolumna.
- Creación de PDF buscable en archivos: usar OCRmyPDF con `folio_nld_news` para añadir una capa de texto a PDF escaneados sin alterar la imagen original, como demuestra el ejemplo de dos páginas incluido.
- Extracción de líneas para pipelines de investigación: con `--psm 7` sobre recortes de línea, alimentar corpus lingüísticos o estudios históricos con texto alineado mediante TSV.
- Indexación de prensa histórica para motores de búsqueda: la reducción de diferencias de caracteres (de 5.311 a 2.869 en párrafos nativos de confirmación) mejora la recuperación de términos en búsquedas sobre el archivo.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU y ocupar 8,9 MB, permite desplegar OCR masivo en máquinas modestas o contenedores ligeros.
- Anotación y auditoría de transcripciones: la salida hOCR y TSV con coordenadas de origen (véase `example/source.json`) facilita comparar lecturas y auditar discrepancias contra la transcripción de referencia.
- Digitalización acelerada: la variante integer (6,07 MB, 1,24× más rápida) sirve para primeras pasadas de gran volumen con un ligero aumento de error (4.789 frente a 4.649 en pasajes de escaneo completo).

## Benchmarks y rendimiento

Diferencias de caracteres (inserciones, eliminaciones y sustituciones) frente a la transcripción del archivo; menor es mejor. Porcentaje = distancia total dividida por caracteres de referencia.

| Panel e entrada | Elementos | Holandes estandar | Holandes adaptado |
|---|---:|---:|---:|
| Validacion · Lineas sueltas | 550 | 1.714 (13,0%) | 1.024 (7,7%) |
| Validacion · Parrafos con lineas fijas | 73 | 3.473 (13,2%) | 1.653 (6,3%) |
| Validacion · Parrafos nativos | 73 | 1.435 (5,4%) | 800 (3,0%) |
| Confirmacion · Lineas sueltas | 200 | 1.727 (28,7%) | 679 (11,3%) |
| Confirmacion · Parrafos con lineas fijas | 103 | 9.277 (24,5%) | 4.368 (11,5%) |
| Confirmacion · Parrafos nativos | 103 | 5.311 (14,0%) | 2.869 (7,6%) |

En los 103 párrafos nativos de confirmación, 102 mejoraron, 1 empató y 0 empeoraron. Excluyendo un párrafo cuya transcripción se repite en varias regiones, la comparación queda en 4.646 frente a 2.205 diferencias sobre los 102 restantes. Sobre escaneos completos como entrada, 103 pasajes marcados dieron 6.867 diferencias con el modelo estándar y 4.649 con el adaptado. En cinco escaneos de la KB de cuatro títulos adicionales, el modelo estándar cometió 11.501 errores de carácter en 130 pasajes marcados frente a 9.762 del adaptado.

Comparativa de perfiles (pasajes recortados de confirmación): el modelo expanded logra 2.500 errores de carácter frente a 2.869 del original; en escaneos completos, 4.322 frente a 4.649. El integer sube a 4.789 en escaneos completos.

## Requisitos de hardware

- VRAM: no requiere GPU; se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el fichero de idioma ocupa 8,90 MB (6,07 MB en variante integer); el repo completo son 0,4 GB por los ejemplos y datos de evaluación.
- Despliegue: Tesseract 4.1.1 o 5.5.1 con `--tessdata-dir`; integrable con OCRmyPDF; script de instalación `download_model.py` (Python 3.10+, biblioteca estándar).
- Latencia y throughput: la variante integer corre 1,24× más rápido que la original en un hilo de CPU sobre los escaneos cronometrados de confirmación; no se publican cifras absolutas de latencia o páginas por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| tesseract-nld-historical-newspapers | OCR LSTM Tesseract | 8,90 MB (6,07 MB integer) | nl (historico) | Apache 2.0 | Afinado sobre prensa KB; reduce diferencias de caracteres frente al estandar |
| tessdata_best holandes estandar | OCR LSTM Tesseract | no disponible | nl (general) | Apache 2.0 | Referencia base; 5.311 diferencias en parrafos nativos de confirmacion frente a 2.869 |
| Modelo expanded (mismo repo) | OCR LSTM Tesseract | mayor que el original | nl (historico) | Apache 2.0 | Menor error: 2.500 frente a 2.869 en pasajes recortados |
| OCR neuronal generativo (p. ej. TrOCR) | Transformer vision-encoder-decoder | cientos de millones de parametros (no disponible en esta ficha) | multilingue (no disponible) | variable | Requiere GPU para throughput alto; no comparable directamente en esta ficha |

No se dispone de datos de benchmarks de alternativas neuronales en la información proporcionada; la comparación se limita al ecosistema Tesseract documentado por el autor.

## Limitaciones y advertencias

- Solo cubre neerlandés; no se ha evaluado para otros idiomas ni para documentos modernos.
- La escritura manuscrita no está evaluada.
- El orden de lectura en escaneos multicolumna con `--psm 3` requiere revisión manual.
- La evaluación mide reconocimiento dentro de regiones marcadas, no la calidad global de la página completa.
- Riesgo de error en tipografías muy degradadas o artefactos de digitalización no representados en el corpus de entrenamiento.
- Un párrafo de referencia se repite en varias regiones de su página, lo que infla ligeramente las métricas de confirmación (el autor lo documenta y ofrece el cálculo corregido).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del corpus de la KB subyacente si se redistribuyen datos derivados.
- No es un modelo generativo: no produce resúmenes ni respuestas; únicamente transcribe imagen a texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
- Dataset de entrenamiento: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Resultados de evaluacion: `evaluation/summary.json` (en el repo)
- Perfil expanded: `profiles/expanded/README.md` (en el repo)
- Perfil integer: `profiles/integer/README.md` (en el repo)
- Perfil expanded-integer: `profiles/expanded-integer/README.md` (en el repo)
- Script de descarga: `download_model.py` (en el repo)
- Manifiesto del modelo: `config.json` (en el repo)
- Compatibilidad entre versiones de motor: `compatibility/README.md` (en el repo)
- Ejemplo con OCRmyPDF: `examples/ocrmypdf/README.md` (en el repo)
- Comparacion en escaneos completos: `evaluation/whole-pages/README.md` (en el repo)
- Titulos adicionales y auditoria: `evaluation/additional-titles/README.md` (en el repo)
- Script de recalculo: `evaluation/rescore.py` (en el repo)
- Salidas emparejadas: `evaluation/paired-readings.jsonl.gz` (en el repo)
