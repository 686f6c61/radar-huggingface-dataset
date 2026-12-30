# m92/docling-layout-egret-xlarge-onnx

## Resumen

`m92/docling-layout-egret-xlarge-onnx` es una exportacion a ONNX FP32 del modelo de deteccion de layout documental `docling-project/docling-layout-egret-xlarge`, basado en la arquitectura D-FINE (variante XLarge, 62,5 millones de parametros). El modelo identifica y localiza 17 clases de elementos estructurales en paginas de documentos (titulos, tablas, imagenes, encabezados, pies de pagina, formulas, listas, formularios, etc.) y forma parte del ecosistema Docling para conversion y analisis de documentos.

La aportacion principal de esta ficha es su formato de despliegue: un unico `model.onnx` autocontenido de 239,4 MB (opset 17, precision FP32) que incluye el detector feed-forward completo y el post-procesado focal-loss top-300. Segun la model card, consigue una velocidad 1,92 veces superior a la version PyTorch en CPU (1910,64 ms frente a 3661,60 ms por pagina con batch=1 y 4 hilos) con una paridad de 29/29 detecciones e IoU medio de 0,999998, eliminando por completo la dependencia de PyTorch en produccion.

Es relevante ahora porque permite integrar el analisis de layout de Docling en entornos de inferencia ligeros (ONNX Runtime, sin GPU ni stack de PyTorch) manteniendo los resultados del modelo original. El repositorio tiene 39 descargas y 0 likes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (XLarge), `DFineForObjectDetection` |
| Parametros totales | 62,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 640x640 RGB) |
| Tipos de cuantizacion | FP32 (sin cuantizacion; la model card indica que no se uso calibracion ni cuantizacion) |
| Idiomas soportados | No disponible (modelo de vision independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, `model.onnx` de 239,4 MB, eje de batch dinamico) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia D-FINE en configuracion XLarge (`DFineForObjectDetection`), exportado desde `docling-project/docling-layout-egret-xlarge` en el commit `23857d16596e0106716b3162d132212d733769e7` (SHA-256 de `model.safetensors`: `2549a568dc9adb77...`). Opera sobre imagenes RGB redimensionadas de forma bilineal a 640x640, con `do_rescale: true` (escalado a [0,1] dividiendo entre 255) y `do_normalize: false`, tal como conserva `preprocessor_config.json`.

La exportacion a ONNX integra en un unico grafo el detector feed-forward y el post-procesado focal-loss top-300, con entradas `images` (float32, [batch, 3, 640, 640]) y `orig_target_sizes` (int64, [batch, 2], en orden [ancho, alto]) y salidas `labels`, `boxes` y `scores` (300 consultas por imagen). La model card no detalla los datos de entrenamiento del modelo original (numero de tokens o imagenes, composicion del dataset, uso de RLHF/DPO) ni innovaciones de entrenamiento especificas; unicamente documenta el proceso de exportacion y verificacion de paridad. El articulo asociado en el repositorio es `arxiv:2509.11720`.

## Capacidades

- Deteccion y clasificacion de 17 clases de layout documental: `caption`, `footnote`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title`, `document_index`, `code`, `checkbox_selected`, `checkbox_unselected`, `form`, `key_value_region`.
- Localizacion con cajas delimitadoras `[x1, y1, x2, y2]` en coordenadas de pixeles de la imagen original, no solo clasificacion.
- Hasta 300 detecciones por imagen con puntuaciones de confianza (focal-loss sigmoid, ordenadas de forma descendente).
- Procesamiento por lotes con eje de batch dinamico, verificado para `batch=1` y `batch=4`.
- Inferencia en ONNX Runtime sin PyTorch (`CPUExecutionProvider` y otros proveedores compatibles con ONNX).
- Integracion directa con `OnnxRuntimeObjectDetectionEngine` de Docling.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades multilingues: es exclusivamente un modelo de deteccion de objetos sobre imagenes.

## Casos de uso

- Extraccion de estructura de PDFs en pipelines de ingesta: el modelo identifica titulos, secciones, tablas, imagenes y pies de pagina para que Docling construya un arbol jerarquico del documento antes de pasar a OCR o extraccion de texto.
- Procesamiento masivo de documentos en servidores sin GPU: al ser ONNX FP32 y ejecutarse 1,92 veces mas rapido que PyTorch en CPU, permite rasterizar y analizar paginas a gran escala (por ejemplo, archivado de facturas o expedientes) con menor coste de computo.
- Automatizacion de formularios: las clases `form`, `key_value_region`, `checkbox_selected` y `checkbox_unselected` permiten localizar campos y casillas en documentos escaneados antes de aplicar OCR sobre cada region detectada.
- Conversion de documentos cientificos y tecnicos: la deteccion de `formula`, `table`, `caption` y `footnote` facilita el enrutamiento de cada region hacia el extractor adecuado (LaTeX para formulas, parser de tablas, OCR estandar).
- Despliegue en contenedores ligeros y entornos edge: un unico archivo `model.onnx` de 239,4 MB sin dependencia de PyTorch simplifica la imagen Docker y reduce el consumo de memoria frente al stack completo de torch.
- Enriquecimiento de visores o sistemas de gestion documental (DMS): las cajas y etiquetas devueltas en coordenadas originales permiten superponer la estructura detectada sobre la pagina para revision humana, busqueda por tipo de elemento o indexacion.
- Preprocesado para modelos de lenguaje sobre documentos: segmentar paginas en bloques tipificados ofrece una estructura limpia de entrada a pipelines de RAG o resumen de documentos extensos.

## Benchmarks y rendimiento

La model card publica exclusivamente resultados de paridad y velocidad de la exportacion ONNX frente al modelo original PyTorch, evaluados sobre las primeras paginas de los 29 PDFs de `docling/tests/data/pdf` (directorios `fixtures/` y `sources/`) con CPU de 4 hilos y `ORT_ENABLE_ALL`:

| Metrica | Resultado |
|---|---|
| Coincidencia en numero de detecciones (thr=0,3) | 29/29 |
| Coincidencia en numero de detecciones (thr=0,5) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (thr=0,3) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (thr=0,5) | 29/29 |
| IoU medio (thr=0,3) | 0,999998 |
| Diferencia maxima absoluta de score (thr=0,3) | 2,303e-04 |
| Diferencia maxima de caja (thr=0,3) | 0,0041 px |
| Diferencia maxima absoluta de score (las 300 consultas) | 4,807e-04 |
| Latencia batch=1 (PyTorch -> ONNX) | 3661,6 ms -> 1910,6 ms (1,92x) |
| Latencia batch=4 (PyTorch -> ONNX) | 14350,6 ms -> 7478,7 ms (1,92x) |

Las metricas completas por pagina se recogen en `parity_report.json` del repositorio. No se han publicado resultados de benchmarks academicos (por ejemplo, mAP sobre un dataset publico) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el peso FP32 de `model.onnx` es de 239,4 MB, por lo que la huella de memoria es del orden de cientos de MB mas las activaciones de la entrada 640x640 por imagen del lote.
- GPU recomendadas: la model card solo documenta ejecucion en CPU (`CPUExecutionProvider`); no se han publicado pruebas en GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, previsiblemente, al ser un modelo de 62,5 M de parametros en FP32 de 239,4 MB; no obstante, no hay verificacion publicada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (verificado), integracion con `OnnxRuntimeObjectDetectionEngine` de Docling; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de deteccion).
- Latencia y throughput estimados: 1910,6 ms por imagen con batch=1 y 7478,7 ms con batch=4 en CPU de 4 hilos (ORT_ENABLE_ALL), equivalentes a aproximadamente 0,52 imagenes por segundo en batch=1 y 0,53 imagenes por segundo en batch=4 segun los datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m92/docling-layout-egret-xlarge-onnx` (esta ficha) | 62,5 M | Imagen 640x640 RGB | 1910,6 ms/pagina en CPU, paridad 29/29 con PyTorch | Apache 2.0 | ONNX FP32 en Hugging Face |
| `docling-project/docling-layout-egret-xlarge` (original) | 62,5 M | Imagen 640x640 RGB | 3661,6 ms/pagina en CPU (referencia) | Apache 2.0 (segun repositorio upstream) | PyTorch en Hugging Face |
| Otros detectores de layout de Docling | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de deteccion de layout comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de deteccion de objetos, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La salida incluye hasta 300 consultas; la model card advierte de que en las consultas de cola con score muy bajo pueden producirse intercambios de cajas sin efecto practico, por lo que las comparaciones indice a indice en esa cola no deben interpretarse como errores reales.
- El orden de `orig_target_sizes` es [ancho, alto], distinto del convenido por `post_process_object_detection` de Hugging Face ([alto, ancho]); usarlo al reves produce cajas incorrectas.
- El preprocesado debe respetar `do_rescale: true` y `do_normalize: false`; aplicar una normalizacion adicional alteraria las detecciones.
- Al ser una exportacion FP32 sin cuantizar, el peso ocupa 239,4 MB frente a posibles variantes cuantizadas que no se ofrecen en esta ficha.
- La paridad se verifico sobre solo 29 paginas de PDF de los tests de Docling; no hay evidencia publicada sobre dominios muy distintos (documentos manuscritos, idiomas no latinos, layouts atipicos).
- No se han documentado sesgos especificos del modelo en la model card; al estar entrenado previsiblemente con documentos de dominios concretos, la precision en tipos de documento poco representados no esta garantizada.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero el usuario debe verificar tambien las condiciones del modelo upstream (`docling-project/docling-layout-egret-xlarge`).
- El repositorio tiene un uso muy bajo (39 descargas, 0 likes) y se creo el 26 de diciembre de 2026, por lo que su mantenimiento no esta contrastado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/docling-layout-egret-xlarge-onnx
- Modelo original: https://huggingface.co/docling-project/docling-layout-egret-xlarge
- Articulo asociado: https://arxiv.org/abs/2509.11720
- Documento de paridad: https://huggingface.co/m92/docling-layout-egret-xlarge-onnx/blob/main/parity_report.json
- Archivos de inferencia y exportacion mencionados: `inference_example.py`, `export_layout_onnx.py`, `verify_parity.py`, `requirements.txt` en el repositorio de Hugging Face.
