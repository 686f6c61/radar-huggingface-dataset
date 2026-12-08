# BUT-FIT/metakat-monograph-biblio-yolo

## Resumen

MetaKat Monograph Bibliographic Fields YOLO es un detector de objetos basado en YOLO11-L, desarrollado por el grupo BUT-FIT, especializado en localizar campos bibliográficos en páginas escaneadas de libros antiguos y modernos, como portadas y colofones. El modelo devuelve cajas delimitadoras, identificadores de clase y puntuaciones de confianza para 22 posibles campos bibliográficos (título, autor, editorial, lugar, fecha, edición, volumen, traductor, ilustrador, entre otros), aunque solo 17 de esas clases cuentan con anotaciones positivas de entrenamiento.

La relevancia del modelo radica en su aplicación dentro del ecosistema MetaKat, un proyecto de catalogación automatizada de monografías que combina detección de regiones con OCR posterior para extraer metadatos bibliográficos estructurados. El detector no lee el contenido de las regiones detectadas: esa tarea queda delegada a un motor OCR externo, tal y como se describe en la implementación de referencia del proyecto.

El checkpoint se distribuye como `best.pt` (formato nativo de Ultralytics) con un tamaño de repositorio de 0,2 GB, y se ha publicado con la licencia AGPL-3.0. Es un modelo de nicho, orientado a bibliotecas digitales, archivos y proyectos de humanidades digitales, más que a aplicaciones generales de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-L (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuye el checkpoint `best.pt` sin variantes GGUF, ONNX ni TensorRT documentadas) |
| Idiomas soportados | no disponible (el modelo detecta regiones, no texto; el idioma depende del OCR posterior) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11-L afinado (fine-tuned) a partir del checkpoint oficial `yolo11l.pt` de Ultralytics, utilizando la versión 8.4.14 de la librería. La receta de entrenamiento conserva los hiperparámetros registrados en el checkpoint original, sustituyendo únicamente las rutas locales del conjunto de datos y de salida por argumentos de línea de comandos. El autor publica un fichero `training.yaml` para reproducir el ajuste con un dataset YAML de detección YOLO que use los identificadores de clase documentados.

El conjunto de entrenamiento no se describe en detalle en la model card: no se especifica el número de imágenes, la procedencia de los escaneos ni la composición por épocas o idiomas. Sí se indica que la clase 16 (Photographer) cuenta con una única anotación de entrenamiento, lo que explica su limitación, y que las clases 17 a 21 (relacionadas con publicaciones periódicas) no tienen ejemplos positivos y por tanto no son utilizables en la práctica. No se documenta el uso de RLHF, DPO ni técnicas de aumentación específicas más allá de las propias del pipeline de Ultralytics.

## Capacidades

- Detección de regiones bibliográficas en imágenes de páginas escaneadas (portadas, portadillas y colofones).
- Localización de 17 campos con soporte efectivo: título, subtítulo, lugar de publicación, autor, fecha, editorial, serie, número de serie, impresor, lugar de impresión, edición, traductor, número de parte, nombre de parte, editor, ilustrador y fotógrafo (este último con una sola anotación).
- Salida estándar de detección de objetos: cajas delimitadoras, identificadores de clase y puntuaciones de confianza.
- Integración con OCR externo: el modelo no lee texto, solo delimita regiones; el contenido se extrae en un paso posterior.
- Inferencia mediante la API de Ultralytics (`YOLO(...).predict(...)`) con parámetros de tamaño de imagen (`imgsz`) y umbral de confianza (`conf`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking: es exclusivamente un detector de objetos de dominio específico.
- Capacidades multilingües no documentadas; al operar sobre regiones visuales, la cobertura lingüística depende del OCR y del corpus de entrenamiento, no declarado.

## Casos de uso

- Catalogación automatizada en bibliotecas digitales: el detector localiza título, autor, editorial y fecha en portadas escaneadas, y un OCR posterior extrae el texto para poblar registros MARC o Dublin Core. Es adecuado por su especialización en la maquetación típica de portadas de monografías.
- Digitalización de fondos antiguos: en colofones y portadillas de impresos antiguos, el modelo identifica lugar de impresión, impresor y fecha, campos que suelen requerir transcripción manual y que aquí se pueden preanotar para revisión humana.
- Enriquecimiento de repositorios institucionales: procesamiento por lotes de PDF e imágenes de tesis y monografías para extraer metadatos de serie, edición y traductor, reduciendo el trabajo de metadatado manual.
- Control de calidad de metadatos existentes: comparar los campos detectados en la imagen con los registros catalográficos ya existentes para detectar discrepancias en autor, editorial o año.
- Extracción de información en proyectos de humanidades digitales: generación de corpus estructurados de datos bibliográficos a partir de colecciones de imágenes, con las cajas como base para el OCR y la posterior normalización.
- Preanotación para anotadores humanos: usar las detecciones como propuesta inicial en herramientas de etiquetado, acelerando la creación de nuevos conjuntos de datos bibliográficos anotados.
- Integración en pipelines documentales con OCR: dentro de MetaKat, el detector alimenta el motor `biblio_core_engine_yolo_monograph.py`, que combina las cajas con OCR para producir campos estructurados listos para ingestión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; al tratarse de un YOLO11-L, la inferencia en FP32 a 640 píxeles suele requerir del orden de 2 a 4 GB de VRAM, aunque esta cifra es una estimación orientativa y no un dato publicado por el autor.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo, una GPU consumer de gama media-alta (RTX 3060, RTX 4070, RTX 4090) es suficiente para inferencia; para entrenamiento o procesamiento por lotes a gran escala se recomendarían A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: la vía documentada es Ultralytics 8.4.14 con `huggingface_hub` para descargar `best.pt`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| BUT-FIT/metakat-monograph-biblio-yolo | YOLO11-L afinado para campos bibliográficos | 22 (17 con soporte) | AGPL-3.0 | Hugging Face, `best.pt` |
| Ultralytics YOLO11-L (base) | Detector general COCO | 80 clases genéricas | AGPL-3.0 | Ultralytics |
| Detectores de layout documental (p. ej. PubLayNet / DocLayNet) | Detección de regiones de página (texto, título, tabla, figura) | 5-11 clases de layout | Variable según modelo | Hugging Face y repositorios académicos |

La comparación con detectores de layout documental es la más pertinente: mientras que esos modelos segmentan la estructura de la página (bloques de texto, figuras, tablas), este checkpoint está especializado en campos bibliográficos concretos dentro de portadas y colofones, lo que lo hace complementario y no directamente sustituible. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede requerir la publicación del código fuente derivado; para uso comercial propietario conviene revisar con asesoría legal o contactar con el autor para licencias alternativas.
- Las clases 17 a 21 (publicaciones periódicas) no tienen ejemplos positivos de entrenamiento y no deben usarse en producción.
- La clase 16 (Photographer) cuenta con una única anotación, por lo que su fiabilidad es muy baja.
- El modelo solo localiza regiones: no extrae texto. Cualquier uso real requiere un motor OCR adicional, cuyo rendimiento condiciona el resultado final.
- No se documenta el corpus de entrenamiento (número de imágenes, idiomas, épocas, tipografías), lo que impide evaluar su robustez fuera del dominio previsto.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y detecciones espurias en maquetaciones atípicas o imágenes de baja calidad.
- No hay métricas publicadas (mAP, precisión, recall) que permitan validar el rendimiento antes de desplegarlo.
- El repositorio no tiene descargas ni interacciones registradas, lo que sugiere poca validación externa por parte de la comunidad.
- No se documentan sesgos específicos, aunque al ser un modelo entrenado sobre un corpus no descrito podría tener un sesgo hacia determinadas tradiciones tipográficas o editoriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-monograph-biblio-yolo
- Implementación de inferencia en MetaKat (motor YOLO para monografías): https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/biblio/engines/core/biblio_core_engine_yolo_monograph.py
- Ultralytics (versión 8.4.14): https://github.com/ultralytics/ultralytics/tree/v8.4.14
- Fichero `training.yaml` del repositorio: https://huggingface.co/BUT-FIT/metakat-monograph-biblio-yolo/blob/main/training.yaml
- Licencia AGPL-3.0: https://huggingface.co/BUT-FIT/metakat-monograph-biblio-yolo/blob/main/LICENSE
