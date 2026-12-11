# FootnotesExtractor/footnotes-extractor-models

## Resumen

FootnotesExtractor models es un conjunto de pesos publicados por el proyecto FootnotesExtractor, un sistema interactivo de código abierto desarrollado por investigadores del National Information Processing Institute (Polonia), la Humboldt-Universität zu Berlin y la West Pomeranian University of Technology. Su función no es la generación de texto, sino la extracción y el análisis de referencias bibliográficas contenidas en las notas al pie de libros y artículos académicos. El repositorio agrupa varios modelos que se ejecutan en cadena: un detector de objetos YOLO para localizar las zonas de notas al pie en la página, y varios modelos de clasificación de tokens (XLM-R, HerBERT, DistilBERT y mBERT) para identificar referencias y etiquetar sus componentes.

El sistema resuelve un problema concreto de la digitalización académica: convertir notas al pie en referencias bibliográficas estructuradas y verificables. Para ello combina detección visual (YOLO11-n o YOLOv8-s a 640 px) con etiquetado secuencial BIO en tres etapas: detección de referencias, etiquetado de 17 componentes (autor, título, año, ibidem, etc.) y separación de nombres propios. El repositorio ocupa 11,5 GB e incluye variantes estándar, una segunda basada en HerBERT y dos conjuntos reducidos (small y medium) pensados para entornos con menos VRAM y disco.

Es relevante por su enfoque práctico y verificable: no es un modelo generativo, sino un pipeline determinista orientado a la revisión humana, con visor interactivo para corregir errores. Su licencia AGPL-3.0 y la presencia de obras de entrenamiento con licencias no comerciales condicionan su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: detector de objetos YOLO (YOLO11-n / YOLOv8-s) + clasificadores de tokens transformer (XLM-R large/base, HerBERT large/base, DistilBERT multilingual, mBERT) |
| Parametros totales | No disponible (repositorio de 11,5 GB con múltiples modelos; no se desglosa por modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y .pt; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible explícitamente; los modelos base son multilingües (XLM-R, mBERT, DistilBERT multilingual) y HerBERT está orientado al polaco |
| Licencia | AGPL-3.0 (modelos OCR en `ocr/` bajo Apache-2.0) |
| Formato de pesos | safetensors (modelos NER con tokenizer y `label_map.json`) y `.pt` (detectores YOLO) |

## Arquitectura y entrenamiento

El sistema es una cadena de cuatro etapas. La primera usa un detector YOLO11-n (o YOLOv8-s en la variante medium) a 640 px con una única clase, `footnote`, para localizar las áreas de notas al pie en la página. Las etapas 2 a 4 son modelos de clasificación de tokens con etiquetado BIO: XLM-R large detecta las referencias (`Reference`), XLM-R large etiqueta 17 componentes (`Author`, `BookTitle`, `PublicationYear`, `Ibidem`, entre otros) y XLM-R base separa nombres (`FirstName`, `LastName`). Existe una segunda variante que sustituye los modelos de componentes y nombres por HerBERT large y HerBERT base, y dos conjuntos reducidos que usan DistilBERT multilingual (small) y mBERT (medium) para el análisis, con detectores YOLO11-n y YOLOv8-s respectivamente.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un pipeline de etiquetado). Los modelos se entrenaron sobre notas al pie de libros académicos de acceso abierto. El OCR de páginas escaneadas se realiza con Surya en el conjunto estándar (cuyos pesos no forman parte del repositorio) o con modelos PP-OCRv6 en los conjuntos small y medium. La resolución de ibidem y op. cit., la segmentación de notas y la lectura del texto las realiza la propia aplicación, no los modelos.

## Capacidades

- Detección visual de áreas de notas al pie en páginas de libros y artículos académicos.
- Extracción de referencias bibliográficas a partir del texto de las notas.
- Etiquetado de 17 componentes de una referencia: autor, título del libro, año de publicación, ibidem, entre otros.
- Separación de nombres propios en nombre y apellido.
- Procesamiento multilingüe gracias a los modelos base (XLM-R, mBERT, DistilBERT multilingual); variante específica para polaco con HerBERT.
- Integración en un flujo interactivo con visor para revisión y corrección humana.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step; no es un modelo generativo.
- No dispone de modo thinking, visión general ni audio; la visión se limita a la detección de regiones de nota al pie.

## Casos de uso

- Digitalización de bibliotecas académicas: el pipeline localiza notas al pie en páginas escaneadas y extrae referencias estructuradas, lo que permite construir índices bibliográficos a partir de fondos digitalizados sin transcripción manual.
- Extracción de citas en proyectos de humanidades digitales: los modelos etiquetan autor, título y año, facilitando el análisis de redes de citación en corpus de libros de acceso abierto.
- Revisión asistida de bibliografías: el visor interactivo permite a un documentalista validar y corregir las referencias extraídas, usando el modelo como primer filtro para reducir el trabajo manual.
- Enriquecimiento de repositorios institucionales: integración en pipelines de ingestión para detectar y normalizar referencias en PDF de artículos y monografías antes de su publicación.
- Investigación bibliométrica: extracción masiva de referencias en notas al pie para estudiar prácticas de citación en disciplinas concretas, con la ventaja de que el etiquetado es determinista y auditable.
- Despliegue en entornos con recursos limitados: las variantes small (DistilBERT + PP-OCR small) y medium (mBERT + PP-OCR medium) permiten ejecutar el sistema en estaciones de trabajo sin GPU de gama alta.
- Procesamiento de corpus en polaco: la variante HerBERT está orientada específicamente a notas al pie en publicaciones polacas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 11,5 GB en disco, pero la inferencia se ejecuta modelo a modelo, por lo que la VRAM necesaria es muy inferior al tamaño total.
- El conjunto estándar combina YOLO11-n (modelo pequeño) con XLM-R large, que es el componente más exigente en memoria; una GPU con 8-16 GB de VRAM debería ser suficiente para inferencia, aunque el dato no está confirmado en la documentación.
- Las variantes small (DistilBERT) y medium (mBERT) reducen requisitos y están pensadas para menos VRAM y disco; pueden ejecutarse en GPU consumer de gama media o incluso en CPU con latencia mayor.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de los componentes, una RTX 3060/4060 o superior sería adecuada para las variantes reducidas, y una RTX 4090 o A100 para procesar lotes grandes con el conjunto estándar.
- Opciones de despliegue: la aplicación oficial se instala con `setup_models.py` y ejecuta los modelos mediante Hugging Face Transformers y Ultralytics; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FootnotesExtractor models | Pipeline de extracción de referencias en notas al pie | YOLO + XLM-R / HerBERT / DistilBERT / mBERT | No disponible | AGPL-3.0 | Hugging Face y GitHub |
| GROBID | Extracción de referencias y estructura de PDF científicos | CRF y deep learning | No aplica | Apache-2.0 | GitHub |
| CERMINE | Extracción de metadatos y referencias de PDF | SVM y heurísticas | No aplica | Apache-2.0 | GitHub |
| RefExtract (CERN) | Extracción de referencias bibliográficas | Heurísticas y reglas | No aplica | GPL | GitHub |

La comparación es orientativa: GROBID, CERMINE y RefExtract se centran en la bibliografía final de artículos científicos, mientras que FootnotesExtractor está especializado en notas al pie de libros académicos, un caso menos cubierto por las herramientas existentes. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Los modelos se entrenaron con notas al pie de libros académicos de acceso abierto; la escritura manual, las notas marginales y los escaneos muy degradados pueden dar resultados pobres.
- El propio autor advierte de que los modelos cometen errores; el visor interactivo existe precisamente para que un revisor compruebe y corrija la salida.
- Algunas obras usadas en el entrenamiento tienen licencias no comerciales (-NC), por lo que el uso comercial requeriría reentrenar sin esos libros.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes si el sistema se ofrece como servicio en red.
- Los modelos OCR de `ocr/` están bajo Apache-2.0, no AGPL; conviene revisar `ocr/NOTICE.md` y `ocr/LICENSE` antes de redistribuir.
- No son modelos generativos: no deben emplearse para tareas de texto, razonamiento o código.
- No se documentan sesgos específicos, pero al estar entrenados sobre un corpus académico concreto pueden presentar sesgos de dominio y de idioma.
- El conjunto estándar depende de Surya OCR para páginas escaneadas, cuyos pesos no se incluyen en el repositorio y deben obtenerse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/FootnotesExtractor/footnotes-extractor-models
- Repositorio GitHub: https://github.com/FootnotesExtractor/FootnotesExtractor
- Página del proyecto: https://footnotesextractor.github.io/FootnotesExtractor/
- Modelo base XLM-R large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base XLM-R base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Modelo base HerBERT large: https://huggingface.co/allegro/herbert-large-cased
- Modelo base HerBERT base: https://huggingface.co/allegro/herbert-base-cased
- Modelo base DistilBERT multilingual: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Modelo base mBERT: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
