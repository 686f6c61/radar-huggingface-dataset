# HeOCR/heocr-reader-modern

## Resumen

heocr-reader-modern v1.1 es un modelo OCR especializado en el reconocimiento de una unica linea de texto impreso en hebreo moderno, incluyendo numeros, puntuacion y fragmentos en ingles. Lo desarrolla HeOCR y se distribuye como un archivo ONNX de 16,9 MB con 8,4 millones de parametros almacenados en 16 bits. Su funcion dentro del proyecto heocr es leer las lineas que Tesseract previamente ha localizado en la pagina, devolviendo los caracteres en el orden en que aparecen de izquierda a derecha para que la libreria los reordene segun la direccion de lectura del hebreo.

El modelo combina capas convolucionales con un encoder transformer de 6 capas y una cabeza CTC, y se entreno desde cero en diciembre de 2026 con 14 millones de muestras derivadas de 594.255 lineas. La version 1.1 corrige una fuga de datos de la version 1.0, que se habia entrenado con 500 de las 1.087 imagenes del benchmark de Rivok Labs; la nueva version excluye por completo esas imagenes y sus textos, aunque conserva un vinculo indirecto porque las lecturas de v1.0 ayudaron a limpiar etiquetas de dos grupos de datos de entrenamiento.

Es relevante porque demuestra un enfoque hibrido pragmatico para OCR en hebreo: un modelo pequeno, ejecutable en CPU con ONNX Runtime, que solo sustituye la salida de Tesseract cuando su confianza supera un umbral de 0,932 almacenado en los metadatos del archivo. Esto reduce el coste computacional frente a modelos de vision-lenguaje grandes y mantiene una ruta de respaldo cuando el modelo no esta seguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones + encoder transformer de 6 capas con salida CTC |
| Parametros totales | 8,4 millones (almacenados en 16 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de una linea de imagen, ancho variable) |
| Tipos de cuantizacion | Pesos en 16 bits dentro del archivo ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | Hebreo moderno (he), con numeros, puntuacion y fragmentos en ingles |
| Licencia | Apache 2.0 (pesos); las lineas de entrenamiento conservan sus propias licencias |
| Formato de pesos | ONNX (`heocr-reader-modern-v1.1.onnx`, 16.933.302 bytes) |

## Arquitectura y entrenamiento

La red combina capas convolucionales con un encoder transformer de 6 capas y una cabeza de salida CTC. La entrada es una imagen en escala de grises de una linea de impresion, de 48 pixeles de alto y ancho arbitrario, con valores de pixel normalizados como `1 - pixel/255`. La salida son caracteres en el orden fisico de la pagina, de izquierda a derecha; heocr se encarga de colocarlos en el orden de lectura. El alfabeto y el umbral de confianza (0,932) se guardan en los metadatos del archivo ONNX bajo las claves `heocr.crnn.alphabet` y `heocr.crnn.min_confidence`.

El entrenamiento se realizo desde cero en diciembre de 2026 con 14 millones de muestras generadas a partir de 594.255 lineas. La composicion incluye 333.672 lineas de documentos inventados por el generador de HeOCR con apariencia de fotos de movil, 123.858 lineas de tablas estadisticas impresas y escaneadas (Oficina Central de Estadistica, Instituto Nacional de Seguros y Banco de Israel), 93.378 pares de lineas de impresion hebrea de dominio publico bajo CC BY-SA 4.0, 26.903 lineas de actas plenarias de la Knesset y boletines oficiales, 6.125 lineas de 109 documentos publicos de organismos, universidades y ONG, 4.422 hojas impresas propias fotografiadas y escaneadas, 4.417 formularios y cartas inventados, y 1.480 lineas de 17 paginas impresas de documentos publicos. Parte de estas lineas no tienen licencia abierta y se usaron solo para entrenamiento bajo el uso legitimo israeli (seccion 19 de la Ley de Derechos de Autor de 2007); un sitio con 100 lineas (0,02%) permite unicamente uso no comercial.

Se realizo una comprobacion de memorizacion sobre 9.416 lineas de entrenamiento con un fragmento de la imagen recortado o tapado, contando palabras escritas que ya no estaban en la imagen. Los resultados fueron 3 palabras en 4.581 lineas de tablas estadisticas, 1 en 2.987 lineas de documentos publicos y 0 en 958 lineas de documentos de oficina y 890 lineas de paginas publicas impresas. Las cuatro palabras se revisaron y se juzgaron errores de lectura por caracteres cortados en el borde, no texto memorizado.

## Capacidades

- Reconocimiento de una linea de texto impreso en hebreo moderno, con numeros, puntuacion y fragmentos en ingles.
- Entrada en escala de grises de 48 pixeles de alto y ancho arbitrario, en modo linea unica o por lotes.
- Salida CTC de caracteres en orden fisico de izquierda a derecha, que heocr reordena para la lectura en hebreo.
- Gestion de confianza mediante el umbral `heocr.crnn.min_confidence` (0,932): por debajo de ese valor, heocr conserva el texto de Tesseract para esa linea.
- Ejecucion en CPU con ONNX Runtime, sin requisito de GPU.
- Integracion como componente por defecto de heocr desde la version 0.4.25 para escaneos ordinarios.
- No dispone de tool calling, modo de razonamiento, vision general ni capacidades de audio; es un modelo especifico de OCR de linea.

## Casos de uso

- Digitalizacion de escaneos de documentos modernos: el modelo lee cada linea localizada por Tesseract en cartas, formularios, tablas e informes, y solo sustituye la salida cuando supera el umbral de confianza, lo que permite procesar lotes en CPU sin GPU.
- Extraccion de texto de boletines oficiales y actas parlamentarias: al estar entrenado con lineas de la Knesset y boletines oficiales, es adecuado para convertir estos documentos en texto plano para busqueda y archivo.
- Procesamiento de tablas estadisticas escaneadas: el entrenamiento con tablas de la Oficina Central de Estadistica, el Instituto Nacional de Seguros y el Banco de Israel lo hace util para extraer cifras de tablas impresas, aunque conviene revisar los numeros marcados por heocr cuando discrepan de Tesseract.
- Pipeline OCR hibrido en servidor sin GPU: al ejecutarse con ONNX Runtime en un procesador ordinario, encaja en despliegues donde Tesseract localiza lineas y este modelo las relee para mejorar la precision sin coste de GPU.
- Revision asistida de formularios y notificaciones: el modelo lee lineas de formularios y avisos inventados o reales, y heocr senala las lineas donde el modelo y Tesseract difieren para que un revisor humano compruebe solo esas.
- Integracion en la libreria heocr: desde la version 0.4.25 el modelo se descarga como parte del paquete y se activa por defecto para escaneos ordinarios, por lo que cualquier flujo que use heocr se beneficia sin configuracion adicional.
- Procesamiento de documentos publicos de organismos y universidades: el entrenamiento incluye 109 documentos publicos de organismos, educacion superior y ONG, lo que cubre un dominio frecuente en archivos administrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no existe un resultado held-out para este archivo por si solo, y que HeOCR solo publica cifras de paginas que no participaron en entrenamiento ni en la seleccion de modelo, y para sistemas completos en lugar de archivos individuales. Esas cifras estan en la pagina de benchmarks de HeOCR.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo ONNX ocupa 16,9 MB y los 8,4 millones de parametros en 16 bits caben en memoria de CPU sin problema.
- GPU recomendadas: no aplica; el modelo esta pensado para ejecutarse en un procesador ordinario con ONNX Runtime.
- Cabe en cualquier consumer GPU y en CPU; no se documentan requisitos minimos de RAM, pero el tamano del modelo es inferior a 20 MB.
- Opciones de despliegue: ONNX Runtime (unica libreria documentada), integrado en la libreria heocr desde la version 0.4.25; descarga manual con `heocr --download-model heocr_lines_modern` en instalaciones desde GitHub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de comparativas publicadas frente a alternativas. Como referencia estructural, se puede comparar con Tesseract, que actua como localizador de lineas y respaldo en el pipeline de heocr, y con modelos OCR de linea basados en CRNN o transformer; sin embargo, no hay cifras en la informacion proporcionada para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heocr-reader-modern v1.1 | 8,4 millones (16 bits) | No disponible (linea de ancho variable) | Apache 2.0 | ONNX en Hugging Face, incluido en heocr >= 0.4.25 |
| Tesseract | No disponible | No aplica | Apache 2.0 | Ampliamente disponible; usado como localizador y respaldo en heocr |
| Alternativas OCR de linea para hebreo | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No esta disenado para fotos, impresion antigua, impresion con puntas como uso principal ni escritura manuscrita.
- En escaneos tenues y copias malas confunde letras de aspecto similar: ח, ה y ת; ו y י; ב y כ.
- Puede leer mal un numero y mostrar alta confianza; en copias pobres puede leer la coma de un importe como punto. heocr marca los numeros en los que este modelo y Tesseract discrepan, pero conviene comprobar el resto contra la pagina cuando importen.
- La comprobacion de memorizacion es una muestra y no puede demostrar que el modelo nunca repita texto de entrenamiento.
- Parte de las lineas de entrenamiento no tienen licencia abierta y se usaron solo para entrenamiento bajo uso legitimo israeli; un sitio con 100 lineas (0,02%) permite unicamente uso no comercial. Los pesos son Apache 2.0, pero las lineas de entrenamiento conservan sus licencias.
- El modelo solo cubre hebreo moderno con numeros, puntuacion y fragmentos en ingles; no soporta otros idiomas.
- No hay resultados held-out publicados para este archivo concreto, por lo que la evaluacion debe hacerse en el sistema completo de heocr.
- El umbral de confianza de 0,932 es fijo en los metadatos; por debajo de el, heocr recurre a Tesseract, lo que puede limitar la mejora en documentos con calidad baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-modern
- Repositorio de heocr: https://github.com/HeOCR/heocr
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Pagina de issues para solicitudes de exclusion: https://github.com/HeOCR/heocr/issues
