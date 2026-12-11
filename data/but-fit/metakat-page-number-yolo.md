# BUT-FIT/metakat-page-number-yolo

## Resumen

MetaKat Page Number YOLO es un detector de objetos basado en YOLO26m, desarrollado por el grupo BUT-FIT, especializado en localizar números de página en documentos escaneados. El modelo devuelve cajas delimitadoras alrededor de los números de página detectados; la lectura de los numerales dentro de esas cajas requiere un paso posterior de OCR. Fue entrenado principalmente con documentos checos, aunque la detección se centra en numerales árabes y romanos, lo que lo hace aplicable a material impreso de distintas tradiciones tipográficas.

El modelo forma parte del proyecto MetaKat, una infraestructura de digitalización y análisis documental, y se distribuye como un checkpoint de Ultralytics (`last.pt`) afinado desde `yolo26m.pt` con Ultralytics 8.4.210. Resuelve un problema concreto dentro de los pipelines de digitalización: separar la tarea de localización del número de página de la tarea de reconocimiento de caracteres, de modo que el OCR se aplique solo a regiones relevantes y no a la página completa.

Es relevante para proyectos de preservación digital, bibliotecas y archivos que procesan grandes volúmenes de material escaneado, incluyendo libros, revistas, periódicos y manuscritos históricos. El checkpoint se publica bajo licencia AGPL-3.0 y su repositorio ocupa 0.0 GB según los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (detector de objetos de la familia YOLO, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado principalmente con documentos checos; detecta numerales árabes y romanos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`last.pt`, checkpoint de Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26m, la variante media de la familia YOLO26 de Ultralytics, adaptada a la detección de una única clase: `page-number`. Se afinó desde el checkpoint preentrenado `yolo26m.pt` utilizando Ultralytics 8.4.210 y Albumentations 2.0.8, con un recetario de 50 épocas a resolución de 1280 píxeles e incrementos de datos orientados a documentos escaneados. El checkpoint publicado corresponde al `last.pt` de la última época.

El conjunto de entrenamiento se centró en documentos checos e incluye libros, revistas y periódicos, así como material histórico impreso. En manuscritos históricos el modelo fue entrenado para detectar números de página manuscritos cuando están presentes, mientras que en documentos impresos modernos se entrenó para suprimir los números manuscritos. La configuración de entrenamiento se distribuye como `training.yaml` y requiere un dataset YOLO de detección con particiones de entrenamiento y validación y la clase `0: page-number`.

## Capacidades

- Detección de cajas delimitadoras de números de página en documentos escaneados, con salida de una única clase (`page-number`, ID 0).
- Reconocimiento de números de página en numerales árabes y romanos.
- Manejo de páginas con alta densidad de números, como índices y tablas de contenido, donde el número de página aparece junto a muchas referencias.
- Detección de números de página manuscritos en manuscritos históricos, incluyendo numeración añadida posteriormente.
- Supresión de números de página manuscritos en documentos impresos modernos.
- Intento de ignorar las marcas de signatura (letras o números impresos para el ensamblaje de pliegos por el encuadernador).
- Integración con el pipeline de inferencia de MetaKat mediante Ultralytics y `huggingface_hub`.
- No realiza OCR: la lectura de los numerales dentro de las cajas requiere un motor de OCR externo.

## Casos de uso

- Digitalización masiva en bibliotecas y archivos: el modelo localiza el número de página en cada imagen escaneada para que un OCR posterior lea solo esa región, reduciendo coste computacional y errores de reconocimiento en el resto de la página.
- Extracción de metadatos de paginación: en pipelines de preservación digital, las cajas detectadas permiten asociar cada imagen con su número de página y construir índices navegables de libros y revistas.
- Procesamiento de tablas de contenido e índices: el modelo está entrenado para manejar páginas con muchos números de referencia, lo que facilita la segmentación de entradas en índices impresos.
- Digitalización de material histórico: la detección de numeración romana y de números manuscritos añadidos permite procesar manuscritos y libros antiguos cuya paginación no sigue el formato moderno.
- Alineación de lotes de escaneo: al detectar el número de página en cada imagen, un sistema de gestión documental puede verificar el orden de las páginas y detectar faltantes o duplicados en un lote.
- Preprocesado para OCR selectivo: al limitar la región de OCR a la caja del número de página, se reduce el ruido y se acelera el reconocimiento en documentos con tipografía densa o degradada.
- Investigación en humanidades digitales: la localización sistemática de números de página permite analizar la estructura de ediciones históricas y comparar paginaciones entre ejemplares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un YOLO de tamaño medio (variante m) con inferencia a 1280 píxeles, se espera un consumo moderado, pero no se aportan cifras.
- GPU recomendadas: no disponible. Por la familia del modelo, es razonable esperar buen funcionamiento en GPU de consumo y profesionales, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: Ultralytics 8.4.210 con `huggingface_hub` para la descarga de pesos; el modelo se carga con `YOLO(weights)` y se ejecuta con `model.predict("page.jpg", imgsz=1280, conf=0.25)`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia de categoría, cabría comparar con otras variantes de la familia YOLO26 de Ultralytics (n, s, l, x) y con detectores genéricos de documentos, pero no se aportan cifras que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaKat Page Number YOLO | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO26 | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | GitHub / Ultralytics |
| Detectores genéricos de documentos | no disponible | no aplica | no disponible | variable | variable |

## Limitaciones y advertencias

- El modelo solo localiza números de página; no lee los numerales. Requiere un OCR posterior para obtener el valor textual.
- Puede confundir marcas de signatura con números de página cuando su apariencia es similar.
- En material impreso histórico, los numerales romanos en encabezados de capítulo pueden confundirse con números de página romanos al evaluar una página aislada.
- El entrenamiento se centró en documentos checos; el rendimiento en otras tradiciones tipográficas o idiomas no está documentado.
- No se publican métricas de precisión, recall o mAP, lo que dificulta evaluar su fiabilidad en producción.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red puede requerir la publicación del código derivado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No se documentan sesgos específicos más allá de las confusiones tipográficas descritas.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-page-number-yolo
- Implementación de inferencia de MetaKat: https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/page_number/engines/core/page_number_core_engine_yolo.py
- Ultralytics (repositorio): https://github.com/ultralytics/ultralytics/tree/v8.4.210
- Configuración de entrenamiento: `training.yaml` (distribuido en el repositorio del modelo)
- Licencia AGPL-3.0: `LICENSE` (en el repositorio del modelo)
