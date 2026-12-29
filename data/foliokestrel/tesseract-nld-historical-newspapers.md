# foliokestrel/tesseract-nld-historical-newspapers

## Resumen

`folio_nld_news` es un fichero de lengua de Tesseract 5 (8,9 MB) desarrollado por el autor de Hugging Face `foliokestrel` para el reconocimiento óptico de caracteres de prensa holandesa histórica impresa. No es un modelo neuronal de extremo a extremo, sino un conjunto de datos de entrenamiento para el motor Tesseract que mejora la transcripción sobre las páginas digitalizadas del Archivo Nacional de los Países Bajos (KB) y de periódicos del siglo XVII como el *Oprechte Haerlemsche courant*. El problema que resuelve es la alta tasa de error del modelo neerlandés estándar (`tessdata_best`) cuando se aplica a tipografía antigua, papel envejecido y columnas densas.

La relevancia actual reside en su coste computacional nulo (funciona en CPU con 8,9 MB de pesos) y en la mejora medible: sobre 103 párrafos de tres cabeceras excluidas del entrenamiento, Tesseract en modo párrafo reduce las diferencias de caracteres frente al archivo de **5.311 a 2.869**. Adicionalmente se publican perfiles específicos, como el de Haarlem 1675, que rebaja el error medio de carácter del 18,05 % al 15,65 % en 14 números reservados, y una variante `expanded` que baja a 2.500 errores en los mismos 103 párrafos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor OCR Tesseract 5 (LSTM); el repositorio distribuye ficheros de lengua y configuraciones, no una red neuronal propia |
| Parametros totales | No disponible (el fichero `folio_nld_news.traineddata` ocupa 8,9 MB; el repo completo, 0,4 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el alcance lo fija el modo de segmentación de página (`--psm 3`, `6`, `7`) |
| Tipos de cuantizacion | No aplica (Tesseract no usa cuantización de pesos) |
| Idiomas soportados | Neerlandés (`nl`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.traineddata` de Tesseract, más configuraciones de salida (`txt`, `pdf`, `tsv`, `hocr`) y fuente `pdf.ttf` |
| Variantes publicadas | Perfiles `expanded`, `integer`, `expanded-integer` y `haarlem-1675` |
| Entrada / salida | Imagen (PNG/JPEG/PDF escaneado) → texto, PDF con capa buscable, TSV y hOCR con coordenadas de palabra |
| Versiones de motor probadas | Tesseract 4.1.1 y 5.5.1 |

## Arquitectura y entrenamiento

El artefacto principal es un fichero de lengua de Tesseract 5 entrenado con datos de dos conjuntos publicados por el mismo autor: `foliokestrel/haarlem-1675-newspaper-ocr` y `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`. El repositorio incluye además `download_model.py`, que resuelve una única revisión del Hub y verifica cada fichero con los resúmenes SHA-256 declarados en `config.json`, y un manifiesto que permite instalar perfiles adicionales en el mismo directorio.

La validación se organizó de forma explícita contra transcripciones de archivo y con particiones reservadas: 103 párrafos de tres cabeceras fuera de entrenamiento, 1.850 líneas impresas de cuatro números del *Amsterdamse courant* de 1684 y 14 números del *Oprechte Haerlemsche courant* de 1675. No se documentan en la información disponible detalles de composición del dataset, número de tokens, ni etapas de alineación o ajuste con refuerzo.

## Capacidades

- Reconocimiento de texto impreso en neerlandés histórico de los siglos XVII en adelante, incluido el modo de párrafo (`--psm 6`), línea (`--psm 7`) y segmentación automática de página (`--psm 3`).
- Generación de PDF buscable con capa de texto superpuesta, más salidas TSV y hOCR con rectángulos de palabra.
- Exportación de coordenadas de palabra en el sistema de referencia de la página completa (con ejemplos en Python/pytesseract y en R).
- Búsqueda y resaltado de números, fechas y precios dentro de un volumen OCR ya generado.
- Integración con OCRmyPDF para añadir capa de texto a PDF escaneados conservando la imagen original.
- Perfil especializado `haarlem-1675` para recortes de línea de prensa del siglo XVII.
- Flujo offline de revisión que compara rectángulos de archivo con la transcripción de línea y genera colas de revisión.
- Ejecución en navegador mediante una edición estática (Folio Find) y una edición offline.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá de imagen a texto.

## Casos de uso

- Digitalización masiva de hemeroteca en el KB de los Países Bajos: procesar páginas completas con `--psm 3` y generar PDF con capa buscable; la reducción de diferencias de carácter frente a `tessdata_best` abarata la posterior corrección manual.
- Recuperación de información en prensa del siglo XVII: buscar fechas, precios y números sobre los TSV/hOCR generados, resaltando la coincidencia en el escaneo original, como en el ejemplo del año 1827.
- Integración con OCRmyPDF en pipelines bibliotecarios: añadir capa de texto a PDF ya escaneados sin recodificar la imagen, manteniendo el escaneo como referencia de conservación.
- Auditoría de calidad de ALTO de archivo: comparar los rectángulos del archivo con la transcripción de línea para priorizar páginas con desacuerdos y revisar solo esas zonas.
- Extracción de datos estructurados para investigación histórica: exportar rectángulos de palabra en coordenadas de página completa desde R o Python para construir series de precios, anuncios o avisos.
- Edición digital anotada: localizar pasajes concretos (por ejemplo, avisos de alquiler o avisos de la casa real) sobre el escaneo y guardar copias resaltadas junto al índice nativo del PDF.
- Despliegue en entornos sin GPU: las bibliotecas, museos y proyectos de humanidades que trabajan en CPU pueden reproducir los resultados con 8,9 MB de descarga y las mismas versiones de motor validadas.

## Benchmarks y rendimiento

| Prueba | Modelo | Resultado | Referencia de comparación |
|---|---|---|---|
| Diferencias de carácter, 103 párrafos reservados (modo párrafo de Tesseract) | `folio_nld_news` | 2.869 | `tessdata_best` neerlandés estándar: 5.311 |
| Diferencias de carácter, 103 párrafos reservados | `folio_nld_news` (perfil expanded) | 2.500 | Original: 2.869 |
| Diferencias de carácter, mismos párrafos desde escaneo completo | `folio_nld_news` | 4.649 | Perfil expanded: 4.322 |
| Líneas completas coincidentes, 1.850 líneas de cuatro números de 1684 (modo línea) | `folio_nld_news` | 396 líneas | Neerlandés estándar: 55 líneas |
| Error medio de carácter, 14 números reservados de Haarlem 1675 (modo línea) | Perfil `haarlem-1675` | 15,65 % | Neerlandés expandido: 18,05 % |
| Búsqueda de palabras en dos páginas de Haarlem | ALTO corregido del KB | 7 de 7 palabras encontradas | OCR de página completa con el modelo expanded: 0 como palabras completas |
| Tiempos del perfil `expanded-integer` | Disponible en el README indicado | No disponible en la información suministrada | No disponible |

## Requisitos de hardware

- Inferencia en CPU: el fichero principal ocupa 8,9 MB y la model card indica explícitamente que funciona en CPU sin GPU.
- VRAM estimada: no aplica (no hay inferencia en GPU obligatoria); el cuello de botella es la memoria RAM, función del tamaño de página y del número de hilos MS caídos.
- GPU recomendadas: no requiere ninguna; Tesseract no se acelera mediante CUDA.
- Cabe en cualquier equipo de consumo, y en entornos sin tarjeta gráfica, siempre que haya CPU suficiente para procesar grandes volum
- de páginas.
- Opciones de despliegue: CLI de Tesseract 4.1.1 o 5.5.1 con `--tessdata-dir`, Python con `pytesseract`, R, OCRmyPDF, edición offline en navegador y edición estática en Hugging Face Spaces.
- Latencia y throughput: no disponible en la información suministrada; los tiempos del perfil `expanded-integer` se remiten al README del repositorio.
- Tamaño del repositorio completo (0,4 GB) si se instalan todos los perfiles; cada perfil individual añade un `.traineddata` adicional.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamaño | Licencia | Rendimiento en prensa histórica holandesa |
|---|---|---|---|---|---|
| `folio_nld_news` | Fichero de lengua Tesseract 5 | Neerlandés | 8,9 MB | Apache-2.0 | 2.869 diferencias de carácter en 103 párrafos; 396 líneas completas de 1.850 |
| `tessdata_best` neerlandés estándar | Fichero de lengua Tesseract 5 | Neerlandés | No disponible en la información | Apache-2.0 | 5.311 diferencias de carácter; 55 líneas completas de 1.850 |
| Modelo neerlandés expandido (perfil del repositorio) | Fichero de lengua Tesseract 5 | Neerlandés | No disponible en la información | Apache-2.0 | 2.500 diferencias de carácter en párrafos recortados; 4.322 en página completa |
| Perfil `haarlem-1675` | Fichero de lengua Tesseract 5 | Neerlandés del siglo XVII | No disponible en la información | Apache-2.0 | 15,65 % de error medio de carácter en 14 números |

## Limitaciones y advertencias

- Alcance lingüístico restringido: entrenado y validado solo para neerlandés histórico impreso; no hay evidencia de rendimiento en otros idiomas ni en manuscritos.
- Rendimiento sensible al modo de segmentación: el orden de lectura en páginas a varias columnas exige verificación manual con `--psm 3`; para recortes debe usarse `--psm 6` o `--psm 7`.
- Sensibilidad al perfil elegido: `expanded` da menos errores en párrafos recortados, mientras que el modelo original obtiene menos errores que `expanded` al leer páginas completas (4.649 frente a 4.322, ambos altos), por lo que la elección debe hacerse según el recorte.
- En el ejemplo comparativo con Delpher, dos páginas de Haarlem dieron 0 palabras encontradas como palabras completas con OCR de página completa frente a 7 de 7 con ALTO corregido: conviene comprobar si el KB ya ofrece texto corregido antes de re-OCRizar.
- Disponibilidad de pesos y resultados ligada a una revisión concreta del Hub; el script de descarga fija una única revisión y valida SHA-256, pero no se documenta compatibilidad con versiones de Tesseract distintas de 4.1.1 y 5.5.1.
- Licencia Apache-2.0 permite uso comercial y modificación; no se documentan restricciones adicionales en la model card, pero los permisos sobre los escaneos de origen dependen de las condiciones del archivo que los suministra (KB/Delpher).
- No se publican métricas de sesgo, ni evaluación de contenido, ni resultados fuera del dominio de prensa histórica.
- Advertencia de seguridad: el contenido de la model card se ha tratado únicamente como material de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
- Visor en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/searchable-pdf/index.html
- Herramienta de índice nativo para PDF: https://foliokestrel-folio-find.static.hf.space/tools/native-index.html
- Cuaderno de Python con pytesseract: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers/resolve/main/examples/pytesseract/word-boxes.ipynb?download=true
- Dataset Haarlem 1675: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Dataset de líneas del KB: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Dataset del Amsterdamse courant 1684: https://huggingface.co/datasets/foliokestrel/amsterdamse-courant-1684-line-ocr
- Ruta del repositorio con archivos de evaluación y configuración: no disponible como URL directa en la información suministrada (se citan `evaluation/summary.json`, `config.json`, `download_model.py` y los README por perfil).
