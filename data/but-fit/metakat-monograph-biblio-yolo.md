# BUT-FIT/metakat-monograph-biblio-yolo

## Resumen

MetaKat Monograph Bibliographic Fields YOLO es un detector de objetos especializado en localizar campos bibliograficos sobre imagenes de paginas de libros escaneados, como portadas y colofones. Lo desarrolla el grupo BUT-FIT (Brno University of Technology, Faculty of Information Technology) en el marco del proyecto MetaKat, orientado a la catalogacion automatizada de fondos bibliograficos. El modelo no transcribe texto: devuelve cajas delimitadoras, identificadores de clase y puntuaciones de confianza que despues deben pasarse a un motor OCR para leer el contenido de cada region.

Tecnicamente es un checkpoint de la familia YOLO afinado desde `yolo26m.pt` de Ultralytics, entrenado a resolucion de entrada de 1280 pixeles con Ultralytics 8.4.210. El repositorio ocupa aproximadamente 0,2 GB y se distribuye en formato de pesos PyTorch (`.pt`) bajo licencia AGPL-3.0. Su interes actual radica en que cubre 22 clases alineadas con campos bibliograficos normalizados (titulo, autor, editorial, lugar, fecha, edicion, volumen, etc.), lo que lo hace directamente utilizable en pipelines de digitalizacion y metadatacion de colecciones.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector visual de un solo dominio, por lo que sus capacidades, requisitos de hardware y benchmarks deben interpretarse en el contexto de la deteccion de objetos sobre documentos historicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics), detector de objetos de una etapa; checkpoint base `yolo26m.pt` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje; la cobertura linguistica depende del OCR posterior) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, archivo `best.pt`, revision `v5.0.0`) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO de la familia Ultralytics, afinado a partir de `yolo26m.pt` con `imgsz=1280` y Ultralytics 8.4.210. La receta de entrenamiento conserva los hiperparametros registrados en el checkpoint y sustituye las rutas locales de dataset y salida por argumentos de linea de comandos, de modo que el entrenamiento es reproducible con `yolo detect train cfg=training.yaml data=/path/to/dataset.yaml`. El conjunto de datos debe ser un YAML de deteccion YOLO con los identificadores de clase documentados.

La cabeza de deteccion predice 22 clases correspondientes a campos bibliograficos. Segun la model card, la cobertura de clases es desigual: 16 clases cuentan con ejemplos positivos de entrenamiento (de `Title` a `Illustrator`), la clase `Photographer` es limitada (solo 2 anotaciones) y cinco clases de publicaciones periodicas (`PeriodicalIssuePartNumber`, `PeriodicalIssueDateIssued`, `PeriodicalVolumePartNumber`, `PeriodicalVolumeDateIssued`, `PeriodicalEditor`) no tienen soporte por ausencia de ejemplos positivos. No se detalla el numero de imagenes, la composicion del dataset ni si se aplicaron tecnicas de aumento mas alla de las estandar de Ultralytics.

## Capacidades

- Deteccion de campos bibliograficos sobre paginas escaneadas: devuelve cajas, clase y confianza para titulo, subtitulo, lugar, autor, fecha, editorial, serie, numero de serie, impresor, lugar de impresion, edicion, traductor, numero y nombre de parte, editor, ilustrador y fotografo.
- Localizacion espacial de regiones de interes para su posterior recorte y envio a OCR; no realiza lectura ni transcripcion de texto por si mismo.
- Funcionamiento sobre imagenes de portadas y colofones, incluyendo material historico digitalizado.
- Entrada a resolucion 1280 pixeles con umbral de confianza configurable (ejemplo de la model card con `conf=0.25`).
- Integracion con el motor de inferencia de MetaKat (`biblio_core_engine_yolo_monograph.py`), que combina las detecciones con OCR.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de audio o video.

## Casos de uso

- Catalogacion automatizada en bibliotecas: el detector localiza los campos de la portada y el colofon y el sistema envia cada recorte a un OCR, reduciendo la revision manual en la creacion de registros MARC o Dublin Core.
- Digitalizacion masiva de fondos antiguos: en pipelines por lotes, el modelo segmenta las regiones relevantes de cada imagen para que solo esas zonas pasen por OCR, lo que ahorra coste computacional frente a OCR de pagina completa.
- Extraccion de metadatos para repositorios institucionales: permite poblar campos como `Publisher`, `DateIssued` o `Edition` de forma semiautomatica a partir de las digitalizaciones ya existentes.
- Enriquecimiento de colecciones de publicaciones seriadas: aunque las clases de periodicos no estan soportadas, las clases generales (titulo, editor, lugar, fecha) siguen siendo aplicables a portadas de revistas y boletines.
- Control de calidad de digitalizaciones: las detecciones con baja confianza pueden marcar paginas mal escaneadas, recortadas o con orientacion incorrecta para su reprocesamiento.
- Investigacion en humanidades digitales: permite medir la presencia y distribucion de campos bibliograficos en corpus historicos, por ejemplo para estudiar practicas editoriales por epoca o region.
- Preprocesado para sistemas de extraccion de informacion: las cajas detectadas sirven como entrada estructurada a modelos de reconocimiento de texto o de extraccion de entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, mAP ni comparaciones cuantitativas con otros detectores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por el tamano del repositorio (0,2 GB) y la resolucion de entrada de 1280 pixeles, la inferencia es ligera y cabe holgadamente en GPU de consumo; el requisito dominante es la memoria de activaciones a 1280 px, no el numero de parametros.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia bastar para inferencia a 1280 px; para entrenamiento se recomienda una GPU de 16 GB o superior (RTX 4090, A100, H100) segun el tamano del lote.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de gama media como RTX 3060 en adelante; no se documenta el minimo exacto.
- Opciones de despliegue: Ultralytics 8.4.210 (Python) es la via oficial; tambien son viables exportaciones a ONNX, TensorRT o formatos equivalentes soportados por Ultralytics, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de una comparativa publicada con otros detectores de campos bibliograficos. Como referencia cualitativa de la misma categoria:

| Modelo | Tipo | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| MetaKat Monograph Bibliographic Fields YOLO | YOLO afinado | 22 (16 con soporte pleno) | AGPL-3.0 | Hugging Face |
| YOLO base de Ultralytics (`yolo26m.pt`) | Detector generico | 80 (COCO) | AGPL-3.0 | Ultralytics |
| Detectores de layout documental (p. ej. familias tipo LayoutLMv3, DocLayout-YOLO) | Deteccion de layout | Variable (region de pagina) | Variable | Hugging Face / repos |

La comparacion cuantitativa de precision y recall no esta disponible.

## Limitaciones y advertencias

- El modelo solo localiza regiones; no lee texto. Cualquier extraccion de contenido requiere un OCR externo y su precision depende de la calidad de ese OCR.
- Cinco clases de publicaciones periodicas no tienen soporte por falta de ejemplos positivos, y `Photographer` solo cuenta con 2 anotaciones, por lo que su deteccion es poco fiable.
- No se documentan sesgos, pero al entrenarse sobre un corpus no especificado puede generalizar peor en colecciones con tipografias, idiomas o maquetaciones distintas de las del conjunto de entrenamiento.
- Riesgo de falsos positivos y de cajas mal ajustadas en paginas con maquetacion atipica, ruido de escaneo o baja resolucion.
- La licencia AGPL-3.0 impone obligaciones copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado. Conviene revisar la compatibilidad con el producto antes de integrarlo en produccion.
- No se especifican el tamano del dataset, los idiomas cubiertos ni los criterios de anotacion, lo que dificulta estimar su robustez fuera del dominio de entrenamiento.
- La revision de pesos citada en la model card es `v5.0.0`; conviene fijar esa revision para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-monograph-biblio-yolo
- Implementacion de inferencia MetaKat: https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/biblio/engines/core/biblio_core_engine_yolo_monograph.py
- Ultralytics (version 8.4.210): https://github.com/ultralytics/ultralytics/tree/v8.4.210
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
