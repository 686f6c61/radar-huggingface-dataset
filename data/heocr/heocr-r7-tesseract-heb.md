# HeOCR/heocr-r7-tesseract-heb

## Resumen

HeOCR R7 Tesseract Hebrew es un modelo de reconocimiento óptico de caracteres (OCR) para hebreo impreso moderno, distribuido como archivo `traineddata` de Tesseract. Lo desarrolla HeOCR y se publica bajo licencia Apache 2.0. El modelo parte del modelo `heb` de `tessdata_best` y lo afina sobre 95.151 líneas reales escaneadas procedentes de 30 libros de dominio público, con etiquetas derivadas de las transcripciones de Project Ben-Yehuda, no de salidas OCR previas.

El problema que resuelve es la transcripción fiable de libros y publicaciones periódicas en hebreo cuadrado, sin niqqud, en lugar del modelo estándar `heb` de Tesseract. No es un modelo neuronal generalista ni un VLM: su salida es texto, y el análisis de maquetación de la página lo sigue haciendo Tesseract.

Es relevante ahora porque amplía el conjunto de entrenamiento respecto a HeOCR R6: alrededor de siete veces más líneas y seis veces más libros. Sin embargo, el autor indica explícitamente que todavía no se ha medido su rendimiento en un conjunto de test reservado, y que R7 no sustituye a R6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento de líneas con LSTM y CTC; la maquetación de página la realiza Tesseract |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `traineddata` de Tesseract 4/5, solo motor LSTM (`--oem 1`); fichero `heocr_r7.traineddata`, 3.628.595 bytes |

## Arquitectura y entrenamiento

R7 es un modelo de reconocimiento de líneas de Tesseract basado en LSTM con decodificación CTC. No incluye el motor legacy de Tesseract, por lo que debe ejecutarse con `--oem 1`. El modelo se entrenó y se probó con Tesseract 5.5.3. La segmentación de páginas y la detección de regiones las hace Tesseract; R7 solo reconoce las líneas que se le entregan.

El entrenamiento se realizó afinando el modelo `heb.traineddata` de `tessdata_best` (commit `e12c65a`, licencia Apache 2.0) sobre 95.151 imágenes de líneas reales procedentes de 30 libros: 19.820 líneas de 7 escaneos de la National Library of Israel (NLI) y 75.331 líneas de 23 escaneos de bibliotecas universitarias de Internet Archive. Cada registro se limita a 6.100 líneas, de modo que ningún libro supera el 6,4 % del total; las obras completas de Smolenskin, en tres volúmenes de Internet Archive, suman el 18,6 %. Las etiquetas provienen de la transcripción de Project Ben-Yehuda de la misma edición, nunca de salida OCR. La receta y el modelo base son los mismos que en HeOCR R6, pero R7 no continúa desde R6.

La selección del checkpoint se hizo entre 89 checkpoints guardados de dos brazos de entrenamiento, eligiendo el de menor tasa de error por línea en 7.113 líneas de tres libros separados del entrenamiento. Antes de la publicación también se comparó con Tesseract estándar y con R6 en 38 páginas reales de desarrollo (`E2d4c`). Esos conjuntos se usaron para elegir y comparar el modelo, por lo que no se presentan como métrica de rendimiento definitiva.

## Capacidades

- OCR de páginas impresas en hebreo cuadrado de libros y publicaciones periódicas, incluyendo tipografías de libros del siglo XIX y principios del XX.
- Reconocimiento de líneas individuales en imágenes ya segmentadas por otro segmentador.
- Salida en orden lógico de lectura cuando se usa el modo de segmentación de página 3.
- Integración con otros modelos de idioma de Tesseract mediante la sintaxis `-l heocr_r7+eng`, aunque esa combinación no se ha evaluado.
- Generación de formatos de salida de Tesseract (`txt`, `tsv`, `hocr`, `pdf`, `alto`) si el directorio de datos incluye la carpeta `configs`.
- No soporta escritura manual, niqqud, cantilación, escritura rashi ni otros alfabetos hebreos no cuadrados.
- No incorpora razonamiento, tool calling, agentes, visión general ni capacidades multilingües más allá del hebreo.

## Casos de uso

- Digitalización de libros impresos en hebreo: procesar páginas escaneadas con `tesseract page.png out -l heocr_r7 --tessdata-dir DIR --psm 3` para obtener texto en orden de lectura, sustituyendo al modelo `heb` estándar en colecciones de libros de los siglos XIX y XX.
- Reconocimiento de líneas ya segmentadas: si otro segmentador (por ejemplo, uno basado en kraken, aunque R7 no está vinculado a ese pipeline) extrae recortes de línea, usar `--psm 13` para transcribir cada recorte sin depender del análisis de maquetación de Tesseract.
- Línea base de investigación en OCR hebreo: comparar R7 con R6 en los mismos escaneos reales, ya que ambos modelos difieren solo en las líneas de entrenamiento, para estudiar el efecto de ampliar el corpus de libros.
- Construcción de corpus de dominio público: convertir escaneos de la NLI y de Internet Archive con transcripción Ben-Yehuda en texto alineado para tareas de entrenamiento o evaluación de otros sistemas, validando siempre la salida por la ausencia de métrica reservada.
- Evaluación comparativa de editores y bibliotecas: ejecutar Tesseract con R7 sobre muestras de sus propios fondos hebreos para decidir si conviene cambiar el modelo `heb` en sus flujos de digitalización, teniendo en cuenta que el autor recomienda supervisar la salida.
- Transcripción de publicaciones periódicas históricas: aplicar el modelo a páginas de revistas con tipografía antigua, comprobando manualmente los resultados en los documentos que no sean principalmente hebreo, ya que no se entrenó con texto latino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que todavía no hay puntuación en un conjunto de test reservado y que la precisión solo se reportará tras una ejecución registrada. Las comparaciones con Tesseract estándar y R6 en 38 páginas de desarrollo se usaron para seleccionar el modelo y no se presentan como rendimiento.

## Requisitos de hardware

- Tamaño del fichero: 3.628.595 bytes (aproximadamente 3,6 MB). El espacio en disco es mínimo.
- VRAM: no requiere GPU. Tesseract 5.5.3 con reconocimiento LSTM por líneas puede ejecutarse en CPU.
- GPU recomendadas: no aplica. Funciona en cualquier máquina capaz de ejecutar Tesseract 4 o 5.
- Cabe en cualquier equipo de consumo e incluso en entornos con poca memoria.
- Opciones de despliegue: binario de Tesseract 4 o 5 (probado con 5.5.3), con el fichero `heocr_r7.traineddata` en un directorio indicado por `--tessdata-dir` o en el directorio de datos de la instalación. No se describen integraciones con vLLM, llama.cpp, Ollama o TGI porque no aplican a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR R7 Tesseract Hebrew | LSTM CTC en `traineddata` de Tesseract, entrenado con 95.151 líneas | Hebreo impreso sin niqqud | no aplica (reconocimiento de líneas) | Apache 2.0 | Hugging Face, repositorio del autor |
| Tesseract `heb` de `tessdata_best` | LSTM CTC en `traineddata` de Tesseract, base de R7 | Hebreo | no aplica | Apache 2.0 | Repositorio de Tesseract |
| HeOCR R6 | LSTM CTC en `traineddata` de Tesseract, misma receta y base, menos líneas | Hebreo impreso | no aplica | Apache 2.0 | Zenodo (DOI 10.5281/zenodo.24109988) |
| HeOCR R4d, A1 y R3h | Otros modelos de la pipeline kraken de HeOCR | Hebreo | no aplica | no disponible en esta ficha | no disponible en esta ficha |

R7 y R6 comparten receta y base, pero R7 se entrenó con unas siete veces más líneas y seis veces más libros. El autor no demuestra que R7 sea mejor que R6 y deja R6 vigente.

## Limitaciones y advertencias

- Precisión sin medir en un conjunto de test reservado: no debe usarse en transcripción no supervisada sin revisiones humanas.
- Solo texto impreso en hebreo cuadrado; queda fuera la escritura manual.
- Sin niqqud ni cantilación: las etiquetas de entrenamiento no los contienen y los libros con vocalización completa se excluyeron; el comportamiento ante texto vocalizado no se ha medido.
- Sin escritura rashi ni otras escrituras hebreas no cuadradas ni manos medievales o históricas.
- Sin texto latino en las líneas de entrenamiento: no debe aplicarse a documentos que no sean principalmente hebreo sin verificación.
- No se recomienda `--psm 7` en recortes de línea: con `heb` estándar y con R6 devolvió texto vacío en recortes con una franja de la línea vecina; R7 tiene el mismo reconocedor y no se probó de forma separada.
- `--tessdata-dir` sustituye el directorio de datos de Tesseract; si se necesitan formatos distintos de texto plano hay que enlazar o copiar la carpeta `configs`.
- Combinaciones como `-l heocr_r7+eng` funcionan pero no han sido evaluadas.
- Sesgos concretos no documentados en la información disponible; la distribución de libros limita la cobertura a las ediciones de NLI e Internet Archive usadas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-r7-tesseract-heb
- Repositorio de código HeOCR: https://github.com/HeOCR/heocr-engine
- Modelo base `tessdata_best` (commit `e12c65a`): https://github.com/tesseract-ocr/tessdata_best/tree/e12c65a915945e4c28e237a9b52bc4a8f39a0cec
- Repositorio `tessdata_best`: https://github.com/tesseract-ocr/tessdata_best
- Repositorio de Tesseract: https://github.com/tesseract-ocr/tesseract
- HeOCR R6 en Zenodo: https://doi.org/10.5281/zenodo.24109988
- Manifiesto IIIF de ejemplo (NLI, Anna Karenina en hebreo): https://iiif.nli.org.il/IIIFv21/990017640460205171/manifest
- Manifiesto IIIF de ejemplo (NLI, Berashadsky): https://iiif.nli.org.il/IIIFv21/990020308000205171/manifest
