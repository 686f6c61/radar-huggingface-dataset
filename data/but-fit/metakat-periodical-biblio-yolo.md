# BUT-FIT/metakat-periodical-biblio-yolo

## Resumen

MetaKat Periodical Bibliographic Fields YOLO es un modelo de deteccion de objetos desarrollado por el grupo BUT-FIT (Brno University of Technology, Faculty of Information Technology) dentro del proyecto MetaKat. Su funcion es localizar campos bibliograficos en paginas escaneadas de publicaciones periodicas, como portadas y cabeceras de revista: titulo de la publicacion, numero y fecha de fasciculo, numero y fecha de volumen, editorial, editor, lugar de publicacion y otros campos normalizados segun el esquema bibliografico MARC.

El modelo no realiza OCR: devuelve cajas delimitadoras, identificadores de clase y puntuaciones de confianza que despues se pasan a un motor OCR para leer el contenido de cada region. Se trata, por tanto, de un componente de un pipeline de extraccion documental, no de un modelo generativo.

Tecnicamente es un detector YOLO11 de escala grande (`yolo11l`), afinado desde el checkpoint oficial de Ultralytics con la version 8.4.14 de la libreria. El repositorio ocupa 0,2 GB y se distribuye bajo licencia AGPL-3.0. La informacion publica disponible es limitada: no se detallan volumenes de entrenamiento, metricas de validacion ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), escala `l` (large), deteccion de objetos |
| Parametros totales | no disponible (checkpoint `yolo11l.pt` afinado; el numero exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pt` en precision original; no se documentan variantes GGUF/ONNX/INT8) |
| Idiomas soportados | no disponible (el modelo detecta regiones, no texto; el idioma depende del OCR posterior) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Entrada | imagen, `imgsz=640` en el ejemplo de inferencia |
| Clases de salida | 22 clases (19 soportadas con ejemplos positivos, 3 no soportadas) |
| Version del checkpoint | `v4.0.1` |
| Libreria requerida | `ultralytics==8.4.14` |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11 de escala grande, la arquitectura de deteccion de una etapa de Ultralytics, que combina un backbone convolucional con un cuello de agregacion multiescala y una cabeza de prediccion densa (cajas, clases y objectness). Se parte del checkpoint preentrenado `yolo11l.pt` y se afina con un dataset de deteccion propio del proyecto MetaKat, usando exactamente la receta registrada en el checkpoint (hiperparametros de entrenamiento conservados) y sustituyendo unicamente las rutas de dataset y de salida por argumentos de linea de comandos.

El conjunto de clases sigue un esquema bibliografico de 22 campos, de los cuales 19 tienen ejemplos positivos en entrenamiento (Title, Subtitle, PlaceTerm, Author, DateIssued, Publisher, SeriesName, SeriesNumber, ManufacturePublisher, ManufacturePlaceTerm, PartNumber, PartName, Editor, PeriodicalIssuePartNumber, PeriodicalIssueDateIssued, PeriodicalVolumePartNumber, PeriodicalVolumeDateIssued, PeriodicalEditor) y 3 no los tienen (Edition, Translator, Illustrator, Photographer). No se publica el numero de imagenes, la composicion del dataset ni si hubo aumento de datos mas alla de los valores por defecto de Ultralytics.

## Capacidades

- Deteccion de regiones bibliograficas en paginas escaneadas de publicaciones periodicas (portadas, cabeceras, portadillas).
- Localizacion de 19 campos bibliograficos distintos con caja delimitadora, clase y confianza.
- Salida compatible con pipelines OCR posteriores: el modelo indica donde mirar, no lee el texto.
- Deteccion especifica de campos de publicacion seriada (numero de fasciculo, fecha de fasciculo, numero de volumen, fecha de volumen, editor de la publicacion).
- Inferencia por imagen individual mediante la API `YOLO.predict` de Ultralytics.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente vision por computador.
- No se documentan capacidades multilingues propias; la cobertura linguistica depende del OCR y del dataset de entrenamiento, no declarado.

## Casos de uso

- Digitalizacion de fondos de hemeroteca: procesar lotes de portadas escaneadas para recortar automaticamente titulo, fecha y numero de fasciculo antes de pasarlos a OCR, reduciendo el area a reconocer y mejorando la precision del pipeline.
- Extraccion de metadatos MARC en bibliotecas: alimentar un motor de catalogacion (como el del propio proyecto MetaKat) con las coordenadas de cada campo para generar registros bibliograficos normalizados.
- Enriquecimiento de repositorios digitales: detectar la cabecera de cada numero de una revista para asociar titulo, volumen y fecha a los objetos digitales ya almacenados.
- Control de calidad de escaneos: verificar que una pagina contiene los campos esperados (por ejemplo, que una portada incluye titulo y fecha) y marcar paginas anomalas para revision manual.
- Segmentacion previa a OCR en pipelines de bajo coste: al limitar el OCR a las regiones detectadas se reduce el coste computacional y se evita leer ruido de fondo, margenes o publicidad.
- Investigacion en humanidades digitales: extraer series temporales de publicaciones periodicas (fechas, numeros, editores) de forma automatizada para estudios de historia de la prensa.
- Preprocesado en sistemas de gestion documental: clasificar y trocear paginas de revistas dentro de un flujo ETL documental antes de la indexacion en buscadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de validacion (mAP, precision, recall), ni tamano del conjunto de prueba, ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: un YOLO11 large a 640 px ocupa tipicamente entre 1 y 2 GB en FP32/FP16, aunque el dato exacto no se publica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060/4060 en adelante son suficientes. Para procesamiento por lotes a gran escala, A100 o H100 no aportan ventaja significativa frente a GPU de consumo por el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: Ultralytics (Python, CLI `yolo`), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics (no se documentan artefactos preexportados en el repositorio). No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Tarea | Arquitectura | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-periodical-biblio-yolo | Deteccion de campos bibliograficos en publicaciones periodicas | YOLO11-l afinado | 22 (19 soportadas) | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11-l (`yolo11l.pt`) | Deteccion de objetos generica (COCO) | YOLO11-l | 80 | AGPL-3.0 | Ultralytics / Hugging Face |
| Detectores de layout documental genericos (p. ej. PubLayNet, DocLayNet) | Deteccion de regiones de pagina (texto, figura, tabla) | Diversas (Faster R-CNN, YOLO, DETR) | 5-11 clases de layout | Variable | Hugging Face, GitHub |
| Modelos OCR de deteccion de texto (p. ej. DBNet) | Deteccion de lineas de texto | Segmentacion | 1 (texto) | Variable | GitHub, Hugging Face |

La diferencia clave frente a los detectores de layout genericos es la granularidad: este modelo distingue campos bibliograficos concretos (numero de fasciculo, fecha de volumen, editor de la publicacion) en lugar de regiones estructurales amplias.

## Limitaciones y advertencias

- Solo detecta regiones; no lee texto. Cualquier extraccion de contenido requiere un OCR posterior y un postprocesado que asocie cada caja a su clase.
- Tres clases del esquema (Edition, Translator, Illustrator, Photographer) no tienen ejemplos positivos en entrenamiento y no deben usarse en produccion.
- No se publican metricas de validacion, tamano del dataset ni composicion, lo que impide estimar el rendimiento real fuera del dominio de entrenamiento.
- El modelo esta especializado en publicaciones periodicas; su rendimiento en otros tipos de documento (libros, actas, carteles) es desconocido.
- Riesgo de falsos positivos y de cajas solapadas en maquetaciones densas o con tipografia decorativa, habitual en portadas antiguas.
- La licencia AGPL-3.0 impone obligaciones fuertes: el uso en un servicio en red puede obligar a liberar el codigo del servicio que lo integra. Para uso comercial cerrado habria que negociar una licencia alternativa con Ultralytics o con los autores.
- No se documenta sesgo por idioma o region geografica, pero al no declararse la composicion del dataset no puede descartarse un sesgo hacia las publicaciones representadas en entrenamiento.
- El checkpoint depende de `ultralytics==8.4.14`; versiones muy distintas de la libreria pueden no cargarlo correctamente.
- No se ofrece informacion sobre cuantizacion ni exportaciones listas para produccion; habria que generarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-periodical-biblio-yolo
- Implementacion de inferencia en MetaKat (motor YOLO para publicaciones periodicas): https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/biblio/engines/core/biblio_core_engine_yolo_periodical.py
- Repositorio de Ultralytics (version 8.4.14): https://github.com/ultralytics/ultralytics/tree/v8.4.14
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
