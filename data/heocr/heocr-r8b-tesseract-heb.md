# HeOCR/heocr-r8b-tesseract-heb

## Resumen

HeOCR R8b es un modelo de reconocimiento optico de caracteres para hebreo impreso en tipografia cuadrada, distribuido como fichero `traineddata` de Tesseract (motor LSTM, versiones 4 y 5). Lo desarrolla HeOCR, un proyecto que publica modelos de OCR hebreo basados en Tesseract, y se obtiene por ajuste fino continuado de HeOCR R7, que a su vez parte del modelo `heb` de `tessdata_best` de Tesseract. El fichero pesa 3.633.477 bytes y no requiere arquitectura de red neuronal de gran tamano: Tesseract se encarga del analisis de maquetacion de pagina y el modelo reconoce lineas de texto.

El problema que resuelve es la lectura de texto hebreo impreso moderno y de libros de los siglos XIX y principios del XX, con un conjunto de caracteres ampliado respecto a R7: anade geresh (׳), gershayim (״) y raya larga (—), que R7 no puede emitir. Es relevante porque sustituye al modelo `heb` estandar de Tesseract en flujos de digitalizacion de boletines oficiales, actas y libros publicos, y porque el mantenimiento del proyecto prioriza evaluacion sobre conjuntos retenidos reales en lugar de metricas de desarrollo.

No obstante, el propio autor indica que el rendimiento **no se ha medido aun sobre un conjunto retenido**: solo se ha comparado con R7 en un conjunto de desarrollo de cuadernillos escaneados de Reshumot (leyes y reglamentos, 1953-2003), donde R8b leyo mejor, y en lineas de seleccion de dos libros excluidos del entrenamiento pero releidos en cada ronda. Esas cifras no se publican como rendimiento. R8b no sustituye a R7: ambos siguen vigentes segun el tipo de escaneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento de lineas con LSTM y CTC dentro de Tesseract 4/5; la maquetacion de pagina la resuelve Tesseract |
| Parametros totales | No disponible (se distribuye como fichero `traineddata` de 3.633.477 bytes, sin desglose de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: el modelo procesa lineas de imagen, no secuencias de texto con ventana de contexto |
| Tipos de cuantizacion | No disponible; el formato `traineddata` de Tesseract LSTM no se distribuye en variantes cuantizadas |
| Idiomas soportados | Hebreo (`he`), unicamente texto impreso en tipografia cuadrada |
| Licencia | Apache-2.0, Copyright (c) 2026 HeOCR maintainers |
| Formato de pesos | Tesseract 4/5 LSTM `traineddata`, solo motor LSTM (`--oem 1`); no incluye motor legacy. Nombre de fichero `heocr_r8b.traineddata`, entrenado como `heb.traineddata` |

Datos adicionales de trazabilidad: sha256 `8cb22dbeb195c3c0ffbe9c66cf956d8c2052d3b1c4a872234a85c975c4526117`; fichero de registro de entrenamiento `r8b_training_run.json` (esquema `heocr_tesseract_training_run.v1`); bloque de codigo en `HeOCR/heocr-engine`. Entrenado y probado con Tesseract 5.5.3.

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas LSTM con funcion de perdida CTC, empaquetado en el formato `traineddata` de Tesseract. La segmentacion de pagina y el orden de lectura los realiza el propio motor de Tesseract con el modo de segmentacion de pagina seleccionado; el modelo solo transcribe la imagen de linea que recibe. Se entreno con Tesseract 5.5.3 y funciono unicamente con el motor LSTM (`--oem 1`). Parte del `heb.traineddata` de `tessdata_best` en el commit `e12c65a` (sha256 `dbaa827aea6bc21215638447f17783a1004987c2d0bf5573d111fee397abdae5`), ajustado primero por HeOCR como R7 y despues como R8b, continuando desde el checkpoint de R7 (DOI 10.5281/zenodo.24126448).

El ajuste fino de R8b se realizo en una pasada sobre 196.275 lineas etiquetadas, con la premisa declarada de que ninguna etiqueta es salida de OCR previo:

- 158.104 lineas reales escaneadas de 45 libros de dominio publico (8 escaneos de la Biblioteca Nacional de Israel con licencia de dominio publico y uso libre, y 37 escaneos de Internet Archive), etiquetadas con la transcripcion de Project Ben-Yehuda de la misma edicion.
- 19.533 lineas renderizadas a partir de 48 cuadernillos nativos digitales de leyes y reglamentos de Israel (Reshumot), etiquetadas con la capa de texto del editor.
- 11 lineas de una pagina revisada de Hebrew Wikisource.
- 18.627 lineas sinteticas.

El conjunto de caracteres incorpora geresh (׳), gershayim (״) y raya larga (—). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; no aplica en este tipo de modelo. El checkpoint se eligio con lineas de seleccion de dos libros apartados del entrenamiento, releidos en cada ronda del proceso, por lo que no se consideran un conjunto retenido y sus cifras no se reportan. Queda pendiente un score retenido formalizado en una ejecucion registrada por HeOCR, que se incorporara a la model card en una nueva version.

## Capacidades

- OCR de paginas de hebreo impreso en tipografia cuadrada, sin puntos vocales (niqqud): impresion moderna como boletines oficiales y tipografia de libros de los siglos XIX y principios del XX.
- Reconocimiento de lineas individuales de hebreo impreso a partir de imagenes ya segmentadas, por ejemplo lineas localizadas por otro segmentador.
- Transcripcion con el juego de caracteres ampliado de R7: anade geresh (׳), gershayim (״) y raya larga (—).
- Modo indicado para paginas completas con `--psm 3` (maquetacion automatica por defecto) y para lineas sueltas con `--psm 13` (linea sin segmentar).
- Combinacion con otros modelos de Tesseract mediante la sintaxis `-l heocr_r8b+eng`, aunque esa combinacion no se ha evaluado.
- No es un modelo de generacion de lenguaje: no dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No cubre escritura manual, niqqud, cantilacion, escritura Rashi u otras variantes no cuadradas del hebreo, ni documentos predominantemente no hebreos (las letras latinas quedan fuera de su conjunto de caracteres).

## Casos de uso

- Digitalizacion de boletines oficiales (Reshumot): el modelo se aplica sobre paginas escaneadas de leyes y reglamentos de 1953-2003 con `-l heocr_r8b --psm 3`, y genera texto en orden logico de lectura; es el escenario que el autor uso para comparar con R7 en desarrollo.
- Reconstruccion de libros de dominio publico con transcripcion de referencia: para ediciones escaneadas que ya cuentan con transcripcion en Project Ben-Yehuda, el modelo resulta util para alinear OCR y transcripcion, comparar ediciones y detectar diferencias de caracteres como maqaf frente a guion.
- Flujos existentes de Tesseract con el modelo `heb`: sustituir `heb.traineddata` por `heocr_r8b.traineddata` sin cambiar de motor ni de dependencias en la pipeline, con lo que se gana la salida de geresh, gershayim y raya larga.
- Reconocimiento de lineas aisladas en pipelines de segmentacion previa: si otra herramienta recorta lineas, se pueden transcribir una a una con `--psm 13`, que es el modo con el que HeOCR lee y puntua imagenes de linea. Debe evitarse `--psm 7` en recortes de linea porque otros modelos de Tesseract devolvian texto vacio cuando el recorte incluia una parte minima de la linea vecina.
- Linea base de investigacion en OCR hebreo sobre escaneos reales y comparacion sistematica con R7 bajo las mismas condiciones de pipeline.
- Extraccion estructurada de paginas: los formatos `tsv`, `hocr`, `pdf` y `alto` de Tesseract siguen disponibles siempre que la carpeta `configs` de la instalacion se copie o enlace en el directorio de tessdata usado.
- Tratamiento de mayoria hebrea con apariciones puntuales de caracteres no hebreos: requiere un segundo modelo, por ejemplo `-l heocr_r8b+eng`, de modo experimental y sin evaluacion publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento no se ha medido sobre un conjunto retenido, que las cifras del conjunto de desarrollo usado para decidir la publicacion no se reportan como rendimiento y que las lineas de seleccion de dos libros leidos en cada ronda no constituyen un conjunto retenido. La unica comparacion cualitativa declarada es que R8b leyo mejor que R7 el conjunto de desarrollo de cuadernillos escaneados de Reshumot, mientras que en lineas de desarrollo pertenecientes a las obras completas de Brainin escaneadas en Internet Archive R8b leyo peor que R7.

| Aspecto | HeOCR R8b | HeOCR R7 |
|---|---|---|
| Score retenido | No disponible | No disponible en la informacion proporcionada |
| Comparacion en conjunto de desarrollo de Reshumot | Mejor lectura que R7 | Peor lectura que R8b |
| Comparacion en escaneo oscuro y con grano (Brainin, Internet Archive) | Peor lectura que R7 | Mejor lectura que R8b |
| Caracteres adicionales | Geresh, gershayim, raya larga | No puede emitir estos caracteres |
| Precisión de maquetado de pagina | No medida para paginas completas | No disponible |

## Requisitos de hardware

- El modelo ocupa 3.633.477 bytes (aproximadamente 3,5 MB) en disco, por lo que la huella de memoria del modelo es minima.
- No requiere GPU: Tesseract es CPU-only, y el cuello de botella es el tiempo de procesamiento por pagina, no la VRAM. No se dispone de cifras publicadas de latencia ni de throughput por pagina.
- Dado que el motor es CPU, cabe en cualquier maquina, incluidos equipos de sobremesa, portatiles y contenedores pequenos; no se requieren GPUs como A100, H100 o RTX 4090.
- Puede ejecutarse por lotes en paralelo a nivel de proceso, dividiendo las paginas entre varios procesos de Tesseract.
- Despliegue mediante el binario `tesseract` 4 o 5 (probado con 5.5.3), colocando `heocr_r8b.traineddata` en un directorio propio o en el directorio tessdata de la instalacion, y usando `--tessdata-dir DIR` si se opta por un directorio separado.
- Para salidas distintas del texto plano hay que copiar o enlazar la carpeta `configs` de la instalacion de Tesseract dentro de `DIR`.
- No es compatible con el motor legacy de Tesseract (`--oem 1` obligatorio).
- El proyecto indica que el modelo se publica de forma independiente, sin enlace con la pipeline kraken de HeOCR (R4d, A1, R3h), por lo que no esta previsto usarlo dentro de esa pipeline.

## Comparativa con modelos similares

| Modelo | Tipo y tamano | Contexto / ambito | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR R8b | Tesseract LSTM, `traineddata` de 3.633.477 bytes | Linea a linea, hebreo impreso en tipografia cuadrada | Sin medicion retenida; mejor que R7 en desarrollo de Reshumot | Apache-2.0 | Hugging Face `HeOCR/heocr-r8b-tesseract-heb` |
| HeOCR R7 | Tesseract LSTM, `traineddata`; checkpoint previo del que parte R8b | Linea a linea, hebreo impreso; sin geresh, gershayim ni raya larga | No publicada en la informacion disponible; mejor que R8b en escaneos oscuros y con grano como Brainin | Se mantiene con su licencia y registro propios; no detallados en la informacion disponible | Zenodo, DOI 10.5281/zenodo.24126448 |
| Tesseract `heb` (tessdata_best) | Tesseract LSTM; modelo base en el commit `e12c65a` | Linea a linea, hebreo | Punto de partida de R7, sin datos de comparacion publicados en la informacion disponible | Apache-2.0 | GitHub `tesseract-ocr/tessdata_best` |

Las cifras de otros modelos OCR hebreo de terceros no aparecen en la informacion disponible, por lo que no se incluye comparacion numerica.

## Limitaciones y advertencias

- Rendimiento no medido: no hay score sobre conjunto retenido, y las metricas de desarrollo no se publican como rendimiento. En produccion hay que validar con datos propios antes de sustituir a R7.
- Escaneos pequenos, oscuros y con grano pueden empeorar respecto a R7, segun el caso de Brainin en Internet Archive; para ese tipo de material R7 sigue siendo una alternativa valida.
- Solo texto impreso: no se entreno con escritura manual y su comportamiento en manuscritos no esta documentado.
- Sin niqqud ni cantilacion: las etiquetas de entrenamiento no contienen puntos vocales y el rendimiento en texto vocalizado no se ha medido.
- Escritura Rashi y otras variantes no cuadradas quedan fuera de alcance: la receta de R8b excluyo el bloque de lineas rabinicas probado en un segundo brazo experimental.
- No es una transcripcion sin supervision: el autor recomienda revisar la salida.
- Documentos no predominantemente hebreos: su conjunto de caracteres no incluye letras latinas, y las lineas de Reshumot que las contenian se excluyeron del entrenamiento. La combinacion `-l heocr_r8b+eng` funciona pero no se ha evaluado.
- Convenciones tipograficas: el modelo escribe el maqaf (U+05BE) donde muchos textos usan guion, y escribe geresh y gershayim donde otros usan apice recto y comilla recta; conviene normalizar la salida si el destino espera esas convenciones.
- Las salidas distintas de texto plano requieren configurar `DIR/configs`, y `--tessdata-dir` sustituye, no amplia, el directorio de datos de Tesseract; el nombre de idioma es el del fichero sin extension (`heocr_r8b`).
- Precision de pagina completa no medida para R8b; las recomendaciones de modo provienen de la forma en que HeOCR valida imagenes de linea (`--psm 13`), no de una medicion de paginas.
- No esta integrado en la pipeline kraken de HeOCR; no se debe asumir compatibilidad con los modelos R4d, A1 o R3h del proyecto.
- Licencia Apache-2.0 con Copyright (c) 2026 HeOCR maintainers: permite uso comercial, pero hay que conservar el LICENSE y el NOTICE del repositorio.
- Sesgos conocidos no documentados en la informacion disponible; el conjunto de entrenamiento esta sesgado hacia hebreo israeli moderno, boletines oficiales y escaneos de bibliotecas publicas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-r8b-tesseract-heb
- HeOCR R7 (modelo base, DOI): https://doi.org/10.5281/zenodo.24126448
- Tesseract (repositorio del motor): https://github.com/tesseract-ocr/tesseract
- tessdata_best, modelo `heb` en el commit `e12c65a`: https://github.com/tesseract-ocr/tessdata_best/tree/e12c65a915945e4c28e237a9b52bc4a8f39a0cec
- Codigo del proyecto HeOCR: https://github.com/HeOCR/heocr-engine
