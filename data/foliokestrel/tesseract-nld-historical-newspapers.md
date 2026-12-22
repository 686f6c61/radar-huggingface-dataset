# foliokestrel/tesseract-nld-historical-newspapers

## Resumen

`tesseract-nld-historical-newspapers` es un modelo de reconocimiento óptico de caracteres (OCR) para Tesseract 5 especializado en prensa histórica neerlandesa. Lo publica el usuario `foliokestrel` en Hugging Face bajo licencia Apache 2.0, con un archivo de idioma principal (`folio_nld_news.traineddata`) de 8,9 MB que se ejecuta íntegramente en CPU. El repositorio completo ocupa 0,4 GB e incluye perfiles alternativos, configuraciones de salida (txt, pdf, hocr, tsv), fuentes PDF y cuadernos de ejemplo.

El problema que resuelve es la degradación de la precisión de Tesseract sobre tipografías de periódicos antiguos, con tipos de plomo, columnas densas y papel envejecido. Sobre 103 párrafos de tres cabeceras excluidas del entrenamiento, el modelo reduce las diferencias de caracteres frente a la transcripción de archivo de 5.311 a 2.869 en comparación con el `tessdata_best` neerlandés estándar, es decir, una reducción de aproximadamente el 46 %. Existe además un perfil específico para el *Oprechte Haerlemsche courant* de 1675 que baja el error de caracteres medio del 18,05 % al 15,65 % en 14 números retenidos.

Su relevancia actual radica en que permite digitalizar y hacer buscables colecciones de prensa histórica en neerlandés sin GPU y con herramientas de código abierto ampliamente desplegadas (Tesseract, OCRmyPDF, pytesseract), integrándose en flujos de archivo y biblioteca digital.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OCR basado en Tesseract 5 (red LSTM de Tesseract, archivo `.traineddata`); no es un transformer |
| Parámetros totales | No disponible (el archivo de idioma principal pesa 8,90 MB; el perfil entero 6,07 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesa imágenes de línea, párrafo o página completa) |
| Tipos de cuantización | No aplica; variantes de modelo: original (8,90 MB), entero (6,07 MB), expandido, expandido-entero y perfil Haarlem 1675 |
| Idiomas soportados | Neerlandés (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.traineddata` de Tesseract; configuraciones txt, pdf, hocr y tsv; fuente PDF `pdf.ttf`; manifiesto `config.json` con digests SHA-256 |

## Arquitectura y entrenamiento

El modelo es un archivo de idioma de Tesseract 5, no una red neuronal de gran escala. Tesseract emplea reconocimiento de líneas basado en LSTM junto con un motor de segmentación de página y de análisis de disposición; el `.traineddata` aporta los pesos del reconocedor y los datos de caracteres y diccionario para el idioma. El repositorio ofrece varios perfiles del mismo modelo con compromisos distintos entre tamaño, velocidad y precisión: el original de 8,90 MB, el entero de 6,07 MB (1,24× más rápido en un hilo de CPU), el expandido (menor número de errores) y el perfil específico para el *Oprechte Haerlemsche courant* de 1675.

Los datos de entrenamiento y ajuste provienen de dos conjuntos publicados por el mismo autor: `foliokestrel/haarlem-1675-newspaper-ocr` y `foliokestrel/kb-impact-dutch-newspaper-ocr-lines`. La evaluación se realizó sobre 103 párrafos de tres cabeceras retenidas y sobre 14 números del periódico de Haarlem de 1675. No se detalla en la información disponible el número total de tokens, líneas o páginas de entrenamiento, ni si hubo etapas de ajuste fino con datos sintéticos o aumentados. La innovación práctica es la especialización por perfil y la inclusión de un flujo completo de verificación (manifiesto con SHA-256, script de descarga que resuelve una revisión única del Hub, y herramientas para revisar rectángulos de palabra frente a transcripciones corregidas de Delpher).

## Capacidades

- Reconocimiento de texto impreso en neerlandés sobre escaneos de prensa histórica, con modos de segmentación configurables (`--psm 7` para línea, `--psm 6` para párrafo recortado, `--psm 3` para página completa con disposición automática).
- Generación de salidas en texto plano, PDF buscable, hOCR y TSV con coordenadas de palabra.
- Extracción de coordenadas de palabra y localización de términos en la página original, con ejemplos en Python (pytesseract) y R.
- Integración con OCRmyPDF para añadir capa de texto buscable a PDF escaneados preservando la imagen original.
- Perfil especializado para el *Oprechte Haerlemsche courant* de 1675 orientado a líneas recortadas.
- Ejecución en CPU sin GPU, con tiempos medidos en un hilo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de imagen a texto.

## Casos de uso

- Digitalización de hemerotecas: procesar lotes de escaneos de periódicos neerlandeses con Tesseract y generar PDF buscables con capa de texto, aprovechando que el modelo corre en CPU y reduce las diferencias de caracteres frente al modelo estándar.
- Búsqueda de fechas, precios y cifras en volúmenes OCR existentes: el flujo documentado permite localizar un número (por ejemplo, el año `1827`) y resaltarlo sobre la imagen original, útil para verificación de datos históricos.
- Integración en pipelines de archivo con OCRmyPDF: añadir texto buscable a PDF ya escaneados sin perder la imagen, manteniendo la trazabilidad del original.
- Revisión de calidad de transcripciones corregidas: la herramienta offline de revisión compara los rectángulos de palabra del archivo (ALTO de Delpher) con la transcripción de línea y genera una cola de revisión con tiras de imagen marcadas.
- Extracción de coordenadas para investigación: exportar un data frame de rectángulos de palabra en coordenadas de página completa desde R o Python, para análisis de disposición, extracción de entidades o alineación con otras fuentes.
- Procesamiento de prensa del siglo XVII: usar el perfil Haarlem 1675 sobre recortes de línea del *Oprechte Haerlemsche courant* para reducir el error de caracteres medio del 18,05 % al 15,65 %.
- Digitalización en entornos sin GPU: bibliotecas y archivos con infraestructura limitada pueden ejecutar el modelo en CPU con el archivo de 6,07 MB si prima la velocidad (1,24× más rápido) sobre la precisión.

## Benchmarks y rendimiento

| Evaluación | Referencia | Resultado |
|---|---|---|
| Diferencias de caracteres en 103 párrafos (modo párrafo de Tesseract) | `tessdata_best` neerlandés estándar: 5.311 | Modelo original: 2.869 |
| Diferencias de caracteres en 103 párrafos recortados | Modelo original: 2.869 | Modelo expandido: 2.500 |
| Diferencias de caracteres en 103 párrafos leídos desde página completa | Modelo original: 4.649 | Modelo expandido: 4.322 |
| Errores de caracteres en párrafos desde página completa (modelo entero) | Modelo original: 4.649 | Modelo entero: 4.789 |
| Error de caracteres medio en 14 números del *Oprechte Haerlemsche courant* de 1675 | Modelo neerlandés expandido: 18,05 % | Perfil Haarlem 1675: 15,65 % |
| Velocidad en un hilo de CPU (escaneos cronometrados) | Modelo original de 8,90 MB: 1,00× | Modelo entero de 6,07 MB: 1,24× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo: el archivo principal pesa 8,90 MB y el entero 6,07 MB; el repositorio completo ocupa 0,4 GB.
- Despliegue: Tesseract 4.1.1 y 5.5.1 (los cuatro formatos de salida fueron probados en ambas versiones), OCRmyPDF, pytesseract (Python 3.10+ con biblioteca estándar para el script de descarga) y R para el ejemplo de localización de palabras.
- Latencia y throughput: el modelo entero corre 1,24× más rápido que el original en un hilo de CPU; no se publican tiempos absolutos por página en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idioma | Licencia | Precisión relativa |
|---|---|---|---|---|---|
| `tesseract-nld-historical-newspapers` (original) | Archivo de idioma Tesseract 5 | 8,90 MB | Neerlandés | Apache 2.0 | 2.869 diferencias de caracteres en 103 párrafos |
| `tessdata_best` neerlandés estándar | Archivo de idioma Tesseract | No disponible | Neerlandés | Apache 2.0 | 5.311 diferencias de caracteres en la misma evaluación |
| Perfil expandido del mismo repositorio | Archivo de idioma Tesseract 5 | No disponible | Neerlandés | Apache 2.0 | 2.500 diferencias en párrafos recortados; 4.322 en página completa |
| Perfil entero del mismo repositorio | Archivo de idioma Tesseract 5 | 6,07 MB | Neerlandés | Apache 2.0 | 4.789 errores en página completa; 1,24× más rápido |

No se dispone de datos comparativos con otros motores OCR (Kraken, Transkribus, TrOCR) en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre neerlandés; no hay soporte multilingüe.
- La precisión depende del perfil elegido: el original, el entero, el expandido y el de Haarlem 1675 tienen compromisos distintos y no son intercambiables sin reevaluar.
- El orden de lectura en páginas de varias columnas requiere comprobación manual con `--psm 3`.
- Los resultados de precisión se midieron sobre 103 párrafos de tres cabeceras y 14 números de 1675; la generalización a otras publicaciones, épocas o calidades de escaneo no está documentada.
- En dos páginas de Haarlem, el ALTO corregido de la KB encontró las siete palabras de prueba (una partida por salto de línea), mientras que el OCR de página completa con el modelo expandido no encontró ninguna como palabra completa; conviene comprobar si el archivo ya ofrece texto corregido antes de re-OCR.
- Riesgo de alucinación de caracteres en tipografías degradadas, manchas o papel envejecido; el propio autor recomienda revisar la salida.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los conjuntos de datos de entrenamiento (`haarlem-1675-newspaper-ocr`, `kb-impact-dutch-newspaper-ocr-lines`) no se detallan en la información disponible y deben verificarse por separado.
- El script de descarga resuelve una única revisión del Hub y verifica digests SHA-256; conviene fijar la revisión en producción para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
- Lector en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/searchable-pdf/index.html
- Herramienta de índice nativo: https://foliokestrel-folio-find.static.hf.space/tools/native-index.html
- Cuaderno de ejemplo con pytesseract: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers/resolve/main/examples/pytesseract/word-boxes.ipynb?download=true
- Conjunto de datos Haarlem 1675: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Conjunto de datos KB IMPACT: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Rutas internas del repositorio citadas en la model card: `evaluation/summary.json`, `profiles/haarlem-1675/README.md`, `profiles/expanded/README.md`, `profiles/integer/README.md`, `profiles/expanded-integer/README.md`, `browser/README.md`, `volume/search/README.md`, `examples/r/README.md`, `examples/ocrmypdf/README.md`, `examples/delpher/README.md`, `examples/delpher/review/README.md`, `compatibility/README.md`, `download_model.py`, `config.json`, `example/paragraph.pdf`, `example/source.json`
