# HeOCR/heocr-scan-table-detector

## Resumen

heocr-scan-table-detector es una red neuronal pequena (257.585 bytes en formato ONNX con cuantizacion estatica int8) desarrollada por HeOCR que detecta tablas en paginas escaneadas o fotografiadas. Se integra por defecto en la herramienta OCR heocr desde la version 0.4.16 y resuelve un problema concreto: localizar tablas con marco abierto o con solo algunas de sus lineas, casos en los que la busqueda de rejillas de heocr no encuentra nada o solo detecta celdas internas.

El modelo tiene dos cabezas: una cabeza de cajas que recibe la pagina en escala de grises redimensionada a 384 x 512 pixeles y devuelve una caja y una puntuacion por cada tabla fisica; y una cabeza de enlace que puntua si una tabla al pie de una pagina continua en la cabecera de la siguiente, permitiendo unir ambas partes o deshacer una union incorrecta. El modelo no contiene texto ni lee letras: el OCR de heocr se encarga de leer las celdas.

Entrenado desde cero (sin modelo base) con datos generados sinteticamente en hebreo y un conjunto privado de fotografias y escaneos, se distribuye bajo licencia Apache-2.0 y esta pensado para ejecutarse localmente dentro del pipeline de heocr sin descargas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena con dos cabezas (deteccion de cajas y enlace entre paginas); arquitectura interna no detallada |
| Parametros totales | No disponible (tamano del fichero ONNX: 257.585 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen de 384 x 512 pixeles en la cabeza de cajas) |
| Tipos de cuantizacion | int8 (cuantizacion estatica ONNX) |
| Idiomas soportados | No disponible como modelo de lenguaje; los datos de entrenamiento usan texto hebreo inventado |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`heocr-scan-table-detector-v1.3.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal entrenada desde cero sin modelo base, con dos cabezas diferenciadas. La cabeza de cajas recibe la pagina en tinta gris escalada a 384 x 512 pixeles y produce una caja y una puntuacion por cada tabla fisica. La cabeza de enlace recibe 68 medidas de dos fragmentos de tabla en paginas consecutivas (lineas, bordes de columna, interlineado, tinta, numeros de item que abren las filas y similitud de las primeras filas) y devuelve un logit que indica si el segundo fragmento continua el primero. heocr une cuando el logit es mayor o igual que 4,40 y deshace una union por reglas cuando es menor o igual que -12.

Los datos de entrenamiento de la cabeza de cajas incluyen 1.100 paginas de tabla generadas por HeOCR con texto hebreo inventado, fuentes de licencia abierta y escaneo simulado (CC0), mas 320 paginas derivadas de ellas, con las paginas de 165 documentos adicionales reservadas como conjunto de validacion; 2.400 paginas sin tablas generadas con texto inventado y fuentes David Libre, Heebo y Noto Sans Hebrew (prosa a una y dos columnas, listas, poesia, elementos de pagina y formularios sin tablas); y 182 fotografias y escaneos de tablas impresas de un conjunto privado, usados solo para entrenamiento y no distribuidos. La cabeza de enlace se entreno con pares de fragmentos de tabla de 605 documentos generados y 120 paginas de prosa inventada, con umbral fijado sobre 165 documentos y 32 paginas de prosa adicionales, y 330 documentos mas reservados. La version 1.3 mantiene la cabeza de cajas de la 1.2 (nunca publicada) y anade la cabeza de enlace.

## Capacidades

- Deteccion de tablas en paginas escaneadas o fotografiadas, incluidas tablas con marco abierto o con solo algunas lineas.
- Devuelve una caja y una puntuacion por cada tabla fisica detectada.
- Puntuacion de continuidad entre tablas situadas al pie de una pagina y en la cabecera de la siguiente (cabeza de enlace).
- Soporte para unir fragmentos de tabla entre paginas consecutivas y para deshacer uniones por reglas erroneas.
- No lee texto: el reconocimiento de las celdas lo realiza el OCR de heocr.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision general.

## Casos de uso

- Digitalizacion de documentos escaneados con tablas sin marco cerrado: el modelo localiza la tabla aunque la busqueda de rejillas de heocr falle, y heocr reconstruye filas y columnas a partir de las palabras OCR.
- Procesamiento de libros y revistas con tablas que ocupan varias paginas: la cabeza de enlace permite unir el fragmento final de una pagina con el inicial de la siguiente cuando las reglas de heocr no detectan continuidad.
- Correccion de uniones erroneas entre tablas de paginas consecutivas: con un logit menor o igual que -12 el modelo permite deshacer una union hecha por reglas.
- Extraccion de tablas de formularios y documentos administrativos escaneados: al no depender de lineas completas, funciona con formularios donde solo aparecen algunas lineas.
- Integracion en pipelines OCR locales: el modelo se distribuye dentro del paquete heocr (fichero `heocr/models_data/scan_tables.onnx`) y no requiere descargas adicionales.
- Procesamiento de documentos en hebreo: el entrenamiento con texto hebreo generado y fuentes de licencia abierta lo orienta a paginas con ese sistema de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 257.585 bytes en int8 y la entrada es una imagen de 384 x 512 pixeles.
- GPU recomendadas: no se especifican; por el tamano del modelo es viable en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: ONNX Runtime dentro de heocr (`heocr/pdf/scantables.py` y `heocr/pdf/scanlinks.py`); no se mencionan otros servidores de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No lee texto ni contiene caracteres: depende del OCR de heocr para extraer el contenido de las celdas.
- El entrenamiento se basa mayoritariamente en datos sinteticos con texto hebreo inventado; el comportamiento con otros idiomas o alfabetos no esta documentado.
- El conjunto de fotografias y escaneos reales es privado (182 paginas) y no se distribuye, por lo que no es posible reproducir completamente el entrenamiento.
- El umbral de la cabeza de enlace (union con logit mayor o igual que 4,40; deshacer union con logit menor o igual que -12) esta fijado para el uso dentro de heocr y puede no ser adecuado fuera de ese pipeline.
- No se han publicado benchmarks ni metricas de precision o recall en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el aviso NOTICE debe conservarse con las atribuciones de datos y herramientas (PyTorch, NumPy, ONNX y ONNX Runtime).
- Si falta el fichero del modelo, heocr marca la pagina como `scan_tables_unavailable` y no realiza deteccion.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-scan-table-detector
- Repositorio de heocr: https://github.com/HeOCR/heocr
