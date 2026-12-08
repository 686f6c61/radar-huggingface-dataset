# BUT-FIT/metakat-chapter-toc-yolo

## Resumen

MetaKat Chapter Table of Contents YOLO es un modelo de deteccion de objetos desarrollado por el grupo BUT-FIT (Brno University of Technology, Faculty of Information Technology) dentro del proyecto MetaKat. Su funcion concreta es localizar los campos que componen las entradas de una tabla de contenidos escaneada: titulos de capitulo, encabezados de nivel inferior, subtitulos, referencias de pagina y numeros de parte. El modelo devuelve cajas delimitadoras con clase e indice de confianza, que posteriormente se combinan con OCR para reconstruir las entradas.

No se trata de un modelo generativo ni de un LLM, sino de un detector YOLO especializado. Concretamente es un fine-tuning de Ultralytics `yolo11l.pt` (variante large de la familia YOLO11) entrenado con Ultralytics 8.4.15. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato de pesos PyTorch (`.pt`), cargable mediante la libreria `ultralytics`.

Su relevancia radica en la digitalizacion de indices y tablas de contenidos en corpus bibliograficos escaneados: un paso previo necesario para la extraccion estructurada de metadatos y la navegacion de documentos historicos. La ficha se elabora a partir de la informacion publicada en Hugging Face, que es limitada en cuanto a metricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa), checkpoint base `yolo11l.pt` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo detecta regiones; el idioma lo determina el OCR posterior) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), revision `v2.0.1` |
| Tarea | Deteccion de objetos (`object-detection`) |
| Libreria | Ultralytics 8.4.15 |
| Numero de clases | 9 (5 soportadas con ejemplos positivos, 4 sin soporte) |
| Tamano del repositorio | ~0,1 GB |
| Resolucion de inferencia | 640 px (`imgsz=640`), umbral de confianza 0,25 en el ejemplo |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11 en su variante large, fine-tuneado desde los pesos `yolo11l.pt` de Ultralytics. YOLO11 es una arquitectura de deteccion de una sola etapa con backbone convolucional y cabezas de prediccion ancladas a multiples escalas, disenada para inferencia en tiempo real. La salida son cajas delimitadoras, identificadores de clase y puntuaciones de confianza.

El entrenamiento se realizo con Ultralytics 8.4.15 y la receta conserva los hiperparametros registrados en el checkpoint, sustituyendo las rutas locales del dataset y de salida por argumentos de linea de comandos. El repositorio incluye un fichero `training.yaml` para reproducir el proceso con un dataset YOLO de deteccion que use los identificadores de clase del modelo. No se especifican en la model card el numero de imagenes de entrenamiento, la composicion del dataset ni si hubo etapas de aumento de datos mas alla de las por defecto de Ultralytics.

Las nueve clases definidas son: `PartNumber`, `Level1Title`, `PageNumber`, `Subtitle`, `Level2Title`, `DestinationTitle`, `Section`, `Author` y `ReviewedWorkAuthor`. Segun el autor, solo las cinco primeras cuentan con ejemplos positivos en las etiquetas de entrenamiento archivadas; las cuatro restantes estan definidas pero no soportadas por el checkpoint.

## Capacidades

- Deteccion de campos en tablas de contenidos escaneadas: numeros de parte, titulos de nivel 1 y nivel 2, subtitulos, referencias de pagina y titulos de destino impresos en el cuerpo del documento.
- Salida de cajas delimitadoras con clase e indice de confianza, apta para pipelines que combinen deteccion y OCR.
- Integracion con la implementacion de inferencia de MetaKat (`engine_yolo_alto.py`), que usa las detecciones junto con OCR para agrupar campos en entradas completas.
- No realiza OCR ni lectura de texto por si mismo: requiere un motor OCR externo para interpretar el contenido de las regiones detectadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias; su comportamiento linguistico depende del OCR aguas abajo.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.

## Casos de uso

- Digitalizacion de indices de libros escaneados: el modelo localiza titulos, subtitulos y numeros de pagina en cada pagina del indice; combinado con OCR, permite reconstruir la estructura jerarquica del documento y generar metadatos navegables.
- Enriquecimiento de catalogos bibliotecarios: a partir de PDFs escaneados, se extraen las entradas de la tabla de contenidos para poblar campos de capitulo y seccion en sistemas de gestion bibliotecaria.
- Procesamiento de corpus historicos: en proyectos de humanidades digitales con colecciones de epoca, el detector aisla las regiones del indice para su posterior transcripcion y analisis, reduciendo el ruido de OCR sobre el cuerpo del texto.
- Extraccion de estructura para motores de busqueda documental: las cajas detectadas alimentan un pipeline que segmenta el documento por capitulos y habilita busqueda por seccion.
- Preprocesado en pipelines de conversion a formatos estructurados (por ejemplo, EPUB o TEI): las detecciones identifican los elementos del indice que luego se mapean a la jerarquia del formato de salida.
- Control de calidad en digitalizacion masiva: el modelo puede ejecutarse sobre lotes de imagenes para verificar que las paginas de indice contienen los campos esperados y detectar paginas mal escaneadas o rotadas antes del OCR.
- Automatizacion de la indexacion en repositorios institucionales: integrado en un servicio por lotes que procesa documentos recien subidos y genera un indice preliminar para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (variante large de YOLO11, repositorio de ~0,1 GB) cabe holgadamente en GPUs de consumo, aunque no se publican cifras exactas.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un detector YOLO11 large, es habitual su ejecucion en GPUs de consumo tipo RTX 3060/4060 en adelante, pero esta afirmacion no la confirma el autor.
- Cabe en GPU de consumo: si, segun el tamano del checkpoint, aunque sin cifras oficiales de VRAM.
- Opciones de despliegue: Ultralytics 8.4.15 (libreria oficial) con `huggingface_hub` para descargar los pesos; el ejemplo de la model card usa `model.predict("page.jpg", imgsz=640, conf=0.25)`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de deteccion especifica de campos en tablas de contenidos. Como referencia generica, el checkpoint base `yolo11l.pt` de Ultralytics es el punto de partida del fine-tuning, pero no se dispone de datos de rendimiento comparativo entre ambos ni con otros detectores.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-chapter-toc-yolo | Deteccion de campos de tabla de contenidos | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| Ultralytics yolo11l.pt (base) | Deteccion de objetos generica (COCO) | no disponible | no aplica | AGPL-3.0 | Ultralytics |
| Otros detectores de documentos | no disponible | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cinco de las nueve clases estan soportadas con ejemplos positivos (`PartNumber`, `Level1Title`, `PageNumber`, `Subtitle`, `Level2Title`); `Section`, `Author` y `ReviewedWorkAuthor` no estan soportadas por el checkpoint, y `DestinationTitle` figura como soportada pero conviene validarla en datos propios.
- El modelo no lee texto: cualquier aplicacion real exige un motor OCR externo y un paso de agrupacion geometrica de campos en entradas.
- No se documentan sesgos, tasas de alucinacion (no aplica al no ser generativo) ni limitaciones de idioma; el rendimiento linguistico depende enteramente del OCR.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios de red puede requerir la publicacion del codigo modificado; para uso comercial cerrado conviene revisar la compatibilidad con la politica de la organizacion.
- No se publican metricas de precision, recall ni mAP, ni el volumen o composicion del dataset de entrenamiento, lo que dificulta estimar su robustez en dominios distintos al de entrenamiento.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validacion externa conocida.
- La fecha de creacion indicada (diciembre de 2026) es posterior a la fecha habitual de referencia; conviene verificar la vigencia del repositorio antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-chapter-toc-yolo
- Implementacion de inferencia MetaKat (`engine_yolo_alto.py`): https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/chapter/engines/core/chapter_extraction/engine_yolo_alto.py
- Ultralytics (version 8.4.15): https://github.com/ultralytics/ultralytics/tree/v8.4.15
- Licencia AGPL-3.0 del modelo: https://huggingface.co/BUT-FIT/metakat-chapter-toc-yolo/blob/main/LICENSE
