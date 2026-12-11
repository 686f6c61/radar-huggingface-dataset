# BUT-FIT/metakat-periodical-biblio-yolo

## Resumen

MetaKat Periodical Bibliographic Fields YOLO es un detector de objetos basado en la familia YOLO, desarrollado por el grupo BUT-FIT (Brno University of Technology, Faculty of Information Technology) en el contexto del proyecto MetaKat. Su funcion es localizar campos bibliograficos en paginas escaneadas de publicaciones periodicas, como portadas y cabeceras, devolviendo cajas delimitadoras, identificadores de clase y puntuaciones de confianza. El modelo no lee el texto: para extraer el contenido de las regiones detectadas se necesita un paso posterior de OCR.

El modelo se distribuye como un checkpoint de Ultralytics (formato `best.pt`) afinado a partir de `yolo26m.pt` con un tamano de entrada de 1280 pixeles. Cubre 22 clases correspondientes a campos bibliograficos normalizados (titulo, subtitulo, lugar de publicacion, fecha, editor, numero y volumen de fasciculo, entre otros), aunque no todas las clases tienen soporte efectivo: algunas carecen de ejemplos de entrenamiento y otras cuentan con muy pocas anotaciones.

Es relevante ahora porque automatiza una fase tipicamente manual en la digitalizacion de fondos periodicos historicos: la identificacion de metadatos bibliograficos sobre la propia imagen de la pagina, lo que permite alimentar pipelines de catalogacion y de OCR selectivo con coordenadas fiables. La licencia AGPL-3.0 condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics), deteccion de objetos; checkpoint afinado desde `yolo26m.pt` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (detector visual independiente del idioma del texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint de Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO de la familia Ultralytics, en concreto un fine-tuning de `yolo26m.pt` (variante de tamano medio). El entrenamiento se realizo con Ultralytics 8.4.210 a `imgsz=1280`, una resolucion alta adecuada para localizar campos de texto pequenos en escaneos de paginas. El repositorio incluye un fichero `training.yaml` que conserva la receta del checkpoint original, sustituyendo las rutas locales del dataset y de salida por argumentos de linea de comandos; el usuario debe aportar un YAML de dataset de deteccion YOLO con los IDs de clase documentados.

El modelo define 22 clases de campos bibliograficos. Segun la model card, el soporte de cada clase refleja si tuvo ejemplos positivos de entrenamiento: las clases Title, Subtitle, PlaceTerm, Author, DateIssued, Publisher, ManufacturePublisher, ManufacturePlaceTerm, PeriodicalIssuePartNumber, PeriodicalIssueDateIssued, PeriodicalVolumePartNumber, PeriodicalVolumeDateIssued y PeriodicalEditor estan soportadas; SeriesName, SeriesNumber, PartNumber, PartName y Editor tienen soporte limitado (entre 1 y 7 anotaciones); y Edition, Translator, Illustrator y Photographer no tienen soporte. No se documentan el numero de imagenes de entrenamiento, la composicion del dataset ni tecnicas de aumento de datos mas alla de los valores por defecto de Ultralytics.

## Capacidades

- Deteccion de campos bibliograficos en paginas escaneadas de publicaciones periodicas: devuelve cajas delimitadoras, IDs de clase y confianza.
- Localizacion de titulo, subtitulo, lugar de publicacion, autor, fecha, editor, impresor y lugar de impresion.
- Localizacion de campos especificos de publicaciones periodicas: numero de fasciculo, fecha del fasciculo, numero de volumen, fecha del volumen y editor de la publicacion.
- Deteccion con umbral de confianza configurable (`conf`) y resolucion de inferencia configurable (`imgsz`, por defecto en el ejemplo 1280).
- Integracion con pipelines de OCR: el modelo aporta las coordenadas y un componente externo lee el texto de cada region.
- No incluye reconocimiento de texto, tool calling, razonamiento multi-paso ni capacidades de lenguaje; es exclusivamente un detector visual.

## Casos de uso

- Digitalizacion de fondos de hemeroteca: detectar sobre cada pagina escaneada las regiones de titulo, fecha y numero de fasciculo para generar metadatos estructurados antes de la catalogacion manual.
- OCR selectivo: usar las cajas devueltas para recortar unicamente las regiones con campos bibliograficos y enviarlas al motor de OCR, reduciendo coste y ruido frente a leer la pagina completa.
- Enriquecimiento de registros catalograficos: extraer editor, lugar de publicacion y fecha de portadas y cabeceras para completar registros MARC o Dublin Core de forma semiautomatica.
- Control de calidad de escaneos: verificar que una pagina digitalizada contiene los campos esperados (titulo, fecha, numero) y marcar como incompletas las que no los presentan.
- Segmentacion de colecciones por volumen y fasciculo: localizar los campos PeriodicalVolumePartNumber y PeriodicalIssuePartNumber para agrupar paginas en unidades bibliograficas coherentes.
- Investigacion en humanidades digitales: extraer de forma masiva datos de publicacion (impresor, lugar de impresion, editor) para estudios de historia de la edicion y de la prensa periodica.
- Preprocesado en pipelines de vision documental: servir como etapa de deteccion dentro de un sistema mayor (como la implementacion de MetaKat) que combine deteccion, OCR y postprocesado de campos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Al ser un YOLO de tamano medio con entrada de 1280 px, la inferencia es ligera en comparacion con modelos de lenguaje; una GPU consumer reciente deberia ser suficiente, pero no se documentan cifras concretas.
- GPU recomendadas: no disponible. Para entrenamiento a 1280 px conviene una GPU con memoria amplia (gama A100, H100 o RTX 4090), aunque no se especifica.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio (0,2 GB) y la familia del modelo; no se confirma con datos oficiales.
- Opciones de despliegue: Ultralytics 8.4.210 (Python), con descarga del checkpoint via `huggingface_hub`. No se documentan exportaciones a otros formatos (ONNX, TensorRT, etc.).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-periodical-biblio-yolo | YOLO (fine-tune de `yolo26m.pt`) | 22 campos bibliograficos | 1280 px | AGPL-3.0 | Hugging Face |
| YOLO generico de Ultralytics | Detector de objetos COCO | 80 clases COCO | configurable | AGPL-3.0 | Ultralytics |
| Detectores de layout documental (p. ej. familias tipo LayoutLM/DiT) | Deteccion de regiones de pagina | regiones genericas (texto, titulo, tabla) | variable | variable | variable |

La comparacion cuantitativa con alternativas no esta disponible: no se han publicado metricas (mAP u otras) en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable frente a otros detectores.

## Limitaciones y advertencias

- El modelo solo localiza regiones; no lee su contenido. Requiere un motor de OCR externo para obtener el texto.
- Varias clases no tienen soporte: Edition, Translator, Illustrator y Photographer no se detectan. SeriesName, SeriesNumber, PartNumber, PartName y Editor tienen soporte limitado (entre 1 y 7 anotaciones), por lo que su fiabilidad es baja.
- No se documentan el volumen ni la composicion del dataset de entrenamiento, lo que dificulta estimar la robustez frente a dominios distintos (idiomas, tipografias, calidades de escaneo).
- Riesgo de falsos positivos y negativos en paginas con maquetacion atipica, ruido de escaneo o campos solapados; el umbral `conf` debe calibrarse por caso.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre obras derivadas y sobre el uso en servicios en red; debe revisarse antes de un uso comercial o en productos propietarios.
- No se especifican idiomas soportados; al ser un detector visual, la dependencia del idioma recae en el OCR posterior y en la distribucion del entrenamiento, no documentada.
- No se documentan variantes cuantizadas ni exportaciones a formatos de despliegue (ONNX, TensorRT), lo que limita opciones de optimizacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BUT-FIT/metakat-periodical-biblio-yolo
- Implementacion de inferencia MetaKat (referencia de uso con OCR): https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/biblio/engines/core/biblio_core_engine_yolo_periodical.py
- Ultralytics 8.4.210: https://github.com/ultralytics/ultralytics/tree/v8.4.210
