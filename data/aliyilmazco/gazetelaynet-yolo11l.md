# aliyilmazco/GazeteLayNet-yolo11l

## Resumen

GazeteLayNet-YOLO11l es un detector de layout de página (detección de objetos) basado en YOLO11l de Ultralytics y ajustado por aliyilmazco sobre el conjunto de datos GazeteLayNet. Su tarea es localizar los elementos estructurales de las páginas de la *Resmî Gazete* (Boletín Oficial de Turquía) publicadas entre 1921 y 2026: cabeceras, titulares, texto en columna, tablas, firmas, índices y figuras.

El modelo destaca por cubrir documentos históricos en escritura otomana (código de idioma `ota`) junto con tipografías multi-columna antiguas y páginas PDF contemporáneas, un rango que la mayoría de los analizadores de layout modernos no contempla. En las 124 páginas naturales de test de GazeteLayNet alcanza un macro AP50 de 0.866 frente al 0.454 del mejor de los diecisiete modelos existentes evaluados (ninguno entrenado con este dataset).

Es relevante porque demuestra que un detector YOLO especializado y ligero (repo de 0.1 GB, inferencia de ~3 segundos por página sin GPU) puede superar a parsers de documentos de propósito general como Docling, PP-DocLayout o DocLayout-YOLO en un dominio histórica y lingüísticamente difícil, habilitando pipelines de digitalización y OCR a gran escala sobre archivos periodísticos turcos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11l (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion por imagen) |
| Tipos de cuantizacion | no disponible (pesos `.pt` en precision de entrenamiento) |
| Idiomas soportados | Turco (`tr`) y turco otomano (`ota`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning del modelo base Ultralytics/YOLO11 en su variante `l` (large), una red neuronal convolucional/transformer de detección de objetos de una sola etapa con cabecera de predicción anclada y NMS posterior. El entrenamiento parte de los pesos de YOLO11 y se ajusta sobre el dataset `aliyilmazco/GazeteLayNet`, compuesto por páginas escaneadas del Boletín Oficial turco de 1921 a 2026 con anotaciones de layout en nueve clases.

El modelo se evalúa con `imgsz=1280` y produce hasta 300 detecciones con umbrales de confianza configurables (0.35 por defecto en `predict.py`, con IoU de 0.7). No hay información disponible sobre el número exacto de tokens/imágenes de entrenamiento, composición del dataset ni uso de técnicas como RLHF/DPO (no aplica a un detector). Una innovación práctica destacable es la convención de anotación: un único *bounding box* por borde de página para cabeceras y pies, frente a la anotación línea a línea de los modelos de layout generalistas.

## Capacidades

- Detección de layout de página en imágenes de documentos escaneados.
- Clasificación en nueve clases: `kunye` (cabecera/masthead), `ust_alt_bilgi` (cabecera/pie de página), `bolum_basligi` (título de sección), `belge_basligi` (título de documento), `metin` (texto), `tablo` (tabla), `imza` (firma), `fihrist` (índice) y `sekil` (figura/mapa/sello).
- Manejo de documentos históricos en escritura otomana y tipografía multi-columna antigua, además de PDFs modernos.
- Inferencia sobre imágenes en escala de grises de ~2200 píxeles de lado largo.
- Salida estructurada (cajas, clases, confidencias) exportable a JSON y visualización anotada (`--json`, `--draw`).
- No incluye capacidades de generación de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Digitalización de archivos del Boletín Oficial turco: segmentar cada página en regiones para alimentar un pipeline de OCR que aplique un modelo de reconocimiento distinto a texto, tablas y figuras, aprovechando el alto recall en cabeceras y pies (0.933).
- Procesamiento masivo de páginas históricas en escritura otomana (1921-1928): el modelo obtiene AP50 0.899 en este periodo, lo que permite ordenar y clasificar regiones antes de aplicar reconocimiento de escritura otomana.
- Extracción de tablas y esquemas de documentos legales/gazeta: la clase `tablo` alcanza 0.786 de AP50, útil para redirigir regiones tabulares a extractores específicos (OpenTable, Camelot o modelos de table-structure-recognition).
- Detección de titulares y secciones para construcción de índices navegables: las clases de heading se combinan en 0.835 de AP50, suficiente para generar estructura jerárquica del periódico extraído.
- Segmentación de figuras, mapas y sellos: clase `sekil` con 1.000 de AP50 (aunque sobre muy pocas cajas), útil para separar imágenes de las zonas de texto y aplicar OCR exclusivamente a lo relevante.
- Reconstrucción de actas y documentos oficiales en PDF: con inferencia de ~3 s por página sin GPU se puede desplegar en servidores modestos para digitalización bajo demanda.
- Validación y anonimización de documentos: la detección de firmas (`imza`) permite localizar y enmascarar bloques de firma antes de publicar copias digitales.

## Benchmarks y rendimiento

Resultados del modelo, macro AP50 sobre 124 páginas naturales de test (promedio de cinco clases compartidas):

| Modelo | Macro AP50 | Intervalo 95% | Sin figuras | Pixel F1 |
|---|---|---|---|---|
| GazeteLayNet-YOLO11l (este modelo) | 0.866 | 0.810–0.910 | 0.833 | 0.863 |
| Docling Heron-101 | 0.454 | 0.337–0.525 | 0.359 | 0.688 |
| PP-DocLayoutV4 | 0.449 | 0.291–0.496 | 0.311 | 0.667 |
| PP-DocLayoutV2 | 0.446 | 0.288–0.500 | 0.308 | 0.656 |
| OvisOCR3 | 0.445 | 0.285–0.486 | 0.306 | 0.700 |
| Docling Heron | 0.441 | 0.321–0.522 | 0.343 | 0.701 |
| LADaS YOLO11l | 0.439 | 0.275–0.486 | 0.299 | 0.617 |
| PP-DocLayoutV3 | 0.433 | 0.272–0.484 | 0.291 | 0.638 |
| PP-DocLayout_plus-L | 0.403 | 0.228–0.461 | 0.254 | 0.610 |
| DocLayout-YOLO | 0.394 | 0.262–0.473 | 0.284 | 0.653 |
| YOLO11m (DocLayNet) | 0.373 | 0.254–0.473 | 0.299 | 0.594 |
| dots.mocr | 0.328 | 0.261–0.426 | 0.310 | 0.712 |
| Infinity-Parser3 | 0.284 | 0.200–0.413 | 0.229 | 0.654 |
| MinerU2.5-Pro | 0.268 | 0.226–0.344 | 0.306 | 0.703 |
| Surya 2.5 | 0.227 | 0.164–0.409 | 0.241 | 0.706 |
| YOLO11s (Turkish official) | 0.172 | 0.090–0.294 | 0.102 | 0.427 |
| YOLO11m (Turkish synthetic) | 0.170 | 0.135–0.279 | 0.167 | 0.454 |
| YOLO26n (DocLayNet) | 0.158 | 0.087–0.324 | 0.134 | 0.367 |

Desglose por clase (macro AP50): heading 0.835, text 0.777, table 0.786, figure 1.000, header/footer 0.933. Por periodo: 1921-1928 0.899, ~1928-1950 0.785, ~1950-1979 0.886, ~1979-2000 0.777, 2000-2026 0.895. A IoU 0.7: 0.764. En páginas enriquecidas (31): 0.676 (0.845 sin figuras). Comparación caja a caja sin fusionar (9 clases): 0.902 (0.871–0.932).

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; para YOLO11l a `imgsz=1280` en FP16 cabe holgadamente en GPUs de 8–10 GB (estimación orientativa, no publicada en la model card).
- GPU recomendadas: GPU de gama media (RTX 3060/4070/4090) suficiente; A100/H100 no necesarias para inferencia puntual.
- Cabe en GPU consumer: presumiblemente en cualquier GPU NVIDIA con >=8 GB (RTX 3060 en adelante).
- CPU: ~3 segundos por página sin GPU (dato del autor).
- Opciones de despliegue: Ultralytics Python API, script `predict.py` incluido en el repositorio. No consta soporte oficial para vLLM/TGI (no aplica). ONNX/TensorRT no documentado en la model card.
- Latencia y throughput: no se publica throughput en páginas por segundo con GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Task | Contexto/Layout | Rendimiento (macro AP50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GazeteLayNet-YOLO11l | YOLO11l | Detector de layout especializado | No aplica | 0.866 (dataset propio) | AGPL-3.0 | HF (`aliyilmazco/GazeteLayNet-yolo11l`) |
| Docling Heron-101 | Modelo de layout/parser | Parsing de documentos general | No aplica | 0.454 | No disponible | Hershey/Docling |
| DocLayout-YOLO | YOLO | Detector de layout | No aplica | 0.394 | No disponible | HF |
| PP-DocLayoutV4 | Detector especializado | Layout de documentos | No aplica | 0.449 | No disponible | PaddlePaddle |

NOTA: las cifras de los competidores son las publicadas por el autor de este modelo en la model card, evaluadas sobre el dataset GazeteLayNet. No son comparables a métricas de sus papers originales.

## Limitaciones y advertencias

- Las métricas están calculadas sobre GazeteLayNet y la convención de anotación del autor; el rendimiento puede bajar en páginas con formatos distintos.
- La clase `sekil` solo tiene dos cajas en el test set, por lo que su 1.000 de AP50 carece de robustez estadística.
- La métrica caja a caja sin fusionar no es directamente comparable con el macro AP50 de la tabla principal.
- En páginas enriquecidas (31 de test), el macro AP50 baja a 0.676.
- Las clases de heading son las más difíciles (0.741 y 0.763).
- La licencia AGPL-3.0 es copyleft: cualquier uso en producción de software de red obliga a liberar el código bajo AGPL; para uso comercial cerrado habría que consultar licencia comercial de Ultralytics.
- El modelo está entrenado esencialmente para la *Resmî Gazete* turca; no se garantiza rendimiento en otros periódicos ni en otros idiomas.
- No hay información publicada sobre sesgos; al ser un modelo de visión sin generación, el riesgo de alucinación es inexistente, pero puede fallar en detección de cajas cuando la tipografía o la calidad del escaneo se aleja del dominio.
- El repositorio es un proyecto independiente y no es un producto oficial de la gazeta ni del Estado turco.
- No se han publicado datos de entrenamiento suficientes para reproducir el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aliyilmazco/GazeteLayNet-yolo11l
- Dataset: https://huggingface.co/datasets/aliyilmazco/GazeteLayNet
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
