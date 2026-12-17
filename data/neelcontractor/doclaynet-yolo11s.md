# NeelContractor/doclaynet-yolo11s

## Resumen

DocLayNet layout detector (y11s_fast) es un modelo de deteccion de objetos basado en Ultralytics YOLO11 en su variante small, ajustado (fine-tuned) sobre el conjunto de datos DocLayNet v1.2 para la deteccion de maquetacion (layout) de paginas de documentos. Lo publica el usuario NeelContractor en Hugging Face bajo licencia AGPL-3.0 y esta pensado para integrarse en pipelines de analisis de PDF que necesitan localizar y clasificar los bloques estructurales de una pagina.

El modelo detecta 11 clases de elementos de maquetacion: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title. Su relevancia practica radica en que ofrece un detector ligero (el repositorio ocupa 0,1 GB) con un rendimiento reportado de mAP50-95 de 0,649 y mAP50 de 0,824 en el subconjunto de test de DocLayNet, lo que lo hace util para tareas de extraccion de estructura documental en entornos con recursos limitados.

No es un modelo de lenguaje: se trata de un detector visual de un solo dominio (documentos), por lo que sus capacidades se limitan a la localizacion y clasificacion de regiones en imagenes de paginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 small (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se menciona exportacion ONNX en las etiquetas) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (segun etiquetas del repositorio) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en variante small de Ultralytics, un detector de objetos de una etapa con backbone y cabeza de deteccion. Se ha ajustado a partir de los pesos preentrenados `yolo11s.pt` mediante el script `pdf_parser/train.py` sobre DocLayNet v1.2 convertido al formato YOLO. El conjunto DocLayNet v1.2 pertenece al proyecto docling-project y contiene anotaciones de maquetacion de paginas de documentos en 11 clases.

No se dispone de informacion sobre el numero de tokens (no aplica), la composicion detallada del dataset, hiperparametros de entrenamiento, aumentos de datos ni si se aplicaron tecnicas de regularizacion o destilacion. La unica innovacion tecnica destacable documentada es el ajuste especifico sobre DocLayNet para las 11 clases de layout y la disponibilidad de pesos en formato ONNX para despliegue.

## Capacidades

- Deteccion de objetos de maquetacion documental en imagenes de paginas (PNG, JPEG o paginas rasterizadas de PDF).
- Clasificacion en 11 clases: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.
- Localizacion con cajas delimitadoras (bounding boxes) y puntuaciones de confianza por deteccion.
- Inferencia mediante la libreria Ultralytics (`YOLO.predict`), con parametros como `imgsz` y `conf`.
- Exportacion a ONNX para despliegue en entornos sin PyTorch o con aceleracion por runtime ONNX.
- Integracion con el pipeline `pdf_parser` del autor para el procesamiento de PDF completos.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Extraccion de estructura de PDF academicos y tecnicos: el modelo localiza secciones, titulos, tablas y figuras en cada pagina, lo que permite reconstruir el orden de lectura y segmentar el documento antes de aplicar OCR o extraccion de texto.
- Digitalizacion de facturas y formularios: la deteccion de clases como Table, Text y Page-header facilita identificar regiones clave donde buscar importes, fechas y datos de cabecera.
- Procesamiento de articulos cientificos: la deteccion de Formula, Caption y Picture permite separar ecuaciones y figuras del cuerpo de texto para su posterior transcripcion o indexacion.
- Construccion de pipelines RAG sobre documentos: al segmentar paginas en bloques estructurales, se puede alimentar cada bloque a un modelo de lenguaje para generar embeddings mas limpios y con contexto estructural.
- Analisis de documentos legales y administrativos: la identificacion de Page-header, Page-footer y Section-header ayuda a detectar encabezados repetidos, numeracion de paginas y divisiones de secciones.
- Preprocesado para OCR selectivo: al detectar solo las regiones de Text, List-item o Table, se puede aplicar OCR unicamente a esas zonas y reducir coste computacional frente a procesar la pagina completa.
- Clasificacion y enrutado de paginas en flujos documentales: la distribucion de clases detectadas por pagina (por ejemplo, predominio de Table o Picture) puede usarse como senal para enrutar el documento a un procesador especializado.

## Benchmarks y rendimiento

Resultados reportados por el autor en el subconjunto de test de DocLayNet:

| Metrica | Valor |
|---|---|
| mAP50-95 | 0,649 |
| mAP50 | 0,824 |

Desglose por clase (mAP50-95):

| Clase | mAP50-95 |
|---|---|
| Caption | 0,588 |
| Footnote | 0,539 |
| Formula | 0,575 |
| List-item | 0,706 |
| Page-footer | 0,621 |
| Page-header | 0,661 |
| Picture | 0,566 |
| Section-header | 0,646 |
| Table | 0,766 |
| Text | 0,798 |
| Title | 0,669 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la variante small de YOLO11, el modelo es ligero y cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM es suficiente para inferencia; tambien puede ejecutarse en CPU con latencia mayor.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (pesos ONNX), y el pipeline `pdf_parser` del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeelContractor/doclaynet-yolo11s | YOLO11 small fine-tuned | 11 (DocLayNet) | imagen, `imgsz` configurable (ej. 1024) | AGPL-3.0 | Hugging Face |
| DocLayNet layout models (referencia del dataset) | Detectores de layout | 11 (DocLayNet) | imagen | variable | docling-project |
| YOLO11s base (Ultralytics) | Detector generico COCO | 80 (COCO) | imagen | AGPL-3.0 | Ultralytics |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; para uso comercial propietario puede requerir licencia alternativa de Ultralytics o cumplimiento estricto de la AGPL.
- Modelo de dominio especifico: entrenado solo sobre DocLayNet v1.2; su rendimiento puede degradarse en documentos con maquetaciones atipicas, idiomas no representados en el dataset o resoluciones muy distintas.
- Riesgo de falsos positivos y negativos en clases con menor mAP (Footnote 0,539, Picture 0,566, Formula 0,575), lo que puede afectar a pipelines que dependan de esas clases.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier extraccion de contenido requiere OCR o un modelo adicional.
- No se documentan sesgos especificos, pero al derivar de DocLayNet hereda la distribucion del dataset (predominantemente documentos cientificos y tecnicos en ingles).
- No se han publicado datos de latencia, throughput ni requisitos de VRAM verificados; las estimaciones de hardware son orientativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/NeelContractor/doclaynet-yolo11s
- Dataset DocLayNet v1.2 (docling-project): https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Ultralytics YOLO11 (documentacion): https://docs.ultralytics.com/models/yolo11/
- DocLayNet (paper y recurso original de IBM): https://github.com/DS4SD/DocLayNet
