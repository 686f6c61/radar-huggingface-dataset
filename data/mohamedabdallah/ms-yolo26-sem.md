# MohamedAbdallah/MS-Yolo26-Sem

## Resumen

MS-YOLO26-Sem es una adaptación del detector-segmentador YOLO26s-Sem a cinco canales multiespectrales (`[R, G, B, RE, NIR]`) para segmentación semántica de cultivos y malas hierbas en imágenes capturadas por drones (UAV). Lo desarrollan Mohamed Abdallah Salem y Ahmed Harb Rabia, y acompaña al artículo publicado en MDPI *AI* (2026, vol. 7, nº 12, artículo 537). El problema que resuelve es la necesidad de separar cultivo, mala hierba y fondo en escenas agrícolas de alta resolución, donde el canal rojo-borde (RE) y el infrarrojo cercano (NIR) aportan información espectral que el RGB no captura.

Técnicamente se trata de un modelo de segmentación semántica de 6,50 M de parámetros, construido extendiendo el stem de 3 canales de un YOLO26s-Sem preentrenado en Cityscapes (19 clases) a 5 canales mediante inicialización `transfer_avg` y otras 9 alternativas. El repositorio incluye además implementaciones estandarizadas de DeepLabV3+ (ResNet-50, OS=16, ASPP) y SegFormer-B0 bajo un protocolo común de entrenamiento (`AdamW` + `CE + Dice`), junto con particiones oficiales y temporales del dataset WeedsGalore y un evaluador de métricas reproducible.

Su relevancia radica en que ofrece un protocolo experimental completo y verificable (cinco semillas emparejadas, separación mínima test-train de 2,58 m, 0 % de solapamiento de huella, validación externa zero-shot en Maize2024) y compara explícitamente el efecto de añadir los canales RE y NIR frente a RGB puro: de 0,6718 a 0,6918 de Target mIoU con un coste de latencia de solo 0,14 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-Sem adaptado a 5 canales (stem multiespectral), más DeepLabV3+ (ResNet-50) y SegFormer-B0 en el mismo repositorio |
| Parametros totales | 6,50 M (YOLO26s-Sem); 3,72 M (SegFormer-B0); 40,35 M (DeepLabV3+) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada nativa 600 × 600 px, con zero-padding a 608 × 608 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | MIT para el código; el dataset WeedsGalore se rige por su propia licencia |
| Formato de pesos | checkpoints `.pt` (PyTorch); pesos preentrenados de referencia `yolo26s-sem.pt` (Ultralytics, Cityscapes, 19 clases) |

## Arquitectura y entrenamiento

La arquitectura base es YOLO26s-Sem, un modelo de segmentación semántica de la familia YOLO26 con 6,50 M de parámetros. La innovación principal es la adaptación del stem convolucional de 3 canales RGB a 5 canales `[R, G, B, RE, NIR]`: el modo `transfer_avg` promedia los pesos del stem original y los replica para los dos canales espectrales nuevos, y se comparan otras 9 estrategias de inicialización. El repositorio incluye también dos arquitecturas de referencia bajo el mismo protocolo: DeepLabV3+ con backbone ResNet-50 (OS=16, ASPP) y SegFormer-B0 (`nvidia/mit-b0`), entrenadas con `AdamW` y pérdida combinada de entropía cruzada más Dice.

El entrenamiento se realiza sobre el dataset WeedsGalore con dos particiones: la oficial (104 entrenamiento / 26 validación / 26 test, sin solapamiento de huella y con separación mínima test-train de 2,58 m) y una temporal con fechas retenidas (96 entrenamiento en mayo, 48 validación el 6 de junio, 12 test el 15 de junio). Se evalúa además de forma zero-shot en el campo externo Maize2024 (Zenodo 22275502). No se especifican en la información disponible el número total de tokens o imágenes de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF/DPO (no aplicable en un modelo de visión).

## Capacidades

- Segmentación semántica de tres clases: fondo (0), cultivo (1) y mala hierba (2).
- Procesamiento de entrada multiespectral de 5 bandas `[R, G, B, RE, NIR]` y también de 3 bandas RGB.
- Evaluación con matriz de confusión de 3 clases: Crop IoU, Weed IoU, Background IoU y Target mIoU (media de Crop y Weed IoU).
- Medición de latencia de inferencia por imagen individual (end-to-end).
- Validación externa zero-shot en un campo distinto (Maize2024).
- Reproducibilidad con cinco semillas emparejadas y verificación de integridad del checkpoint preentrenado mediante SHA-256.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Mapeo de cultivo y mala hierba en agricultura de precisión: el modelo segmenta píxel a píxel cada tile de 600 × 600 px en tres clases, permitiendo generar mapas de infestación por parcela a partir de vuelos UAV con cámara multiespectral.
- Agricultura de precisión con pulverización dirigida: la máscara de la clase "Weed" (IoU de 0,6942 en MS5) puede alimentar sistemas de aplicación variable de herbicida, reduciendo el volumen aplicado al limitarlo a las zonas detectadas.
- Monitorización temporal de parcelas: la partición temporal con fechas retenidas (mayo, junio) demuestra que el modelo generaliza a fechas no vistas, lo que permite usarlo en campañas de seguimiento estacional con vuelos periódicos.
- Detección de malas hierbas en maíz: la validación zero-shot en Maize2024 indica que el modelo puede transferirse a un campo externo sin reentrenamiento, útil para evaluar su robustez antes de desplegarlo en una nueva explotación.
- Despliegue en borde (edge) sobre el propio dron: con 6,50 M de parámetros y 3,74 ms de latencia end-to-end por tile en MS5, el modelo es viable para inferencia en tiempo casi real a bordo de plataformas UAV con GPU embebida.
- Investigación comparativa de arquitecturas de segmentación: el repositorio incluye DeepLabV3+ y SegFormer-B0 con el mismo protocolo, lo que permite reproducir comparativas controladas de arquitectura y de número de bandas espectrales.
- Auditoría de protocolos de evaluación: el evaluador de métricas y las particiones oficiales y temporales sirven como referencia para validar que otros modelos de segmentación agrícola se evalúan sin fuga de datos entre train y test.

## Benchmarks y rendimiento

Resultados del benchmark espacial oficial de WeedsGalore (N = 5 semillas emparejadas):

| Configuracion | Entrada | Parametros | Target mIoU (media ± SD) | Crop IoU | Weed IoU | Latencia E2E (ms) |
|---|---|---:|---:|---:|---:|---:|
| YOLO26s-Sem | RGB (3 canales) | 6,50 M | 0,6718 ± 0,0104 | 0,6719 ± 0,0101 | 0,6717 ± 0,0122 | 3,60 |
| YOLO26s-Sem | MS5 (5 canales) | 6,50 M | 0,6918 ± 0,0132 | 0,6895 ± 0,0188 | 0,6942 ± 0,0082 | 3,74 |
| SegFormer-B0 | MS5 (5 canales) | 3,72 M | 0,7088 ± 0,0054 | 0,6896 ± 0,0135 | 0,7280 ± 0,0038 | 5,25 |
| DeepLabV3+ | MS5 (5 canales) | 40,35 M | 0,7546 ± 0,0041 | 0,7561 ± 0,0063 | 0,7531 ± 0,0029 | 8,29 |

Lectura de los datos: añadir los canales RE y NIR mejora el Target mIoU de YOLO26s-Sem en 2,0 puntos (0,6718 → 0,6918) con un incremento de latencia de 0,14 ms. DeepLabV3+ obtiene el mejor mIoU (0,7546) pero con 6,2 veces más parámetros y 2,2 veces más latencia. SegFormer-B0 logra 0,7088 con solo 3,72 M de parámetros. No se han publicado en la información disponible resultados de benchmarks estándar de visión como MMLU, HumanEval o GSM8K (no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,50 M de parámetros en FP32 el peso del modelo ocupa aproximadamente 26 MB, por lo que la huella de memoria está dominada por las activaciones de los tiles de 608 × 608 px.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo es apto para GPUs de consumo (RTX 3060, RTX 4090) y para GPUs de centro de datos (A100, H100).
- Cabe en GPU de consumo: sí, con 6,50 M de parámetros (YOLO26s-Sem) y 3,72 M (SegFormer-B0); DeepLabV3+ con 40,35 M también cabe holgadamente.
- Opciones de despliegue: el repositorio proporciona scripts PyTorch (`scripts/train.py`, `scripts/evaluate.py`, `scripts/infer.py`), con entorno conda (`environment.yml`) o `pip` (`requirements.txt`). No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: latencia end-to-end por tile de 3,60 ms (YOLO26s-Sem RGB), 3,74 ms (YOLO26s-Sem MS5), 5,25 ms (SegFormer-B0 MS5) y 8,29 ms (DeepLabV3+ MS5). El throughput no se reporta en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Target mIoU (WeedsGalore) | Latencia E2E (ms) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| MS-YOLO26-Sem (YOLO26s-Sem MS5) | 6,50 M | 5 canales | 0,6918 ± 0,0132 | 3,74 | MIT (código) | Hugging Face / repositorio del artículo |
| YOLO26s-Sem RGB | 6,50 M | 3 canales | 0,6718 ± 0,0104 | 3,60 | MIT (código) | Hugging Face / repositorio del artículo |
| SegFormer-B0 (MS5) | 3,72 M | 5 canales | 0,7088 ± 0,0054 | 5,25 | MIT (código) | Incluido en el mismo repositorio |
| DeepLabV3+ ResNet-50 (MS5) | 40,35 M | 5 canales | 0,7546 ± 0,0041 | 8,29 | MIT (código) | Incluido en el mismo repositorio |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en segmentación semántica de tres clases (fondo, cultivo, mala hierba) sobre imágenes UAV multiespectrales; no es un modelo de propósito general.
- Los resultados se han obtenido en un único dataset principal (WeedsGalore) con 156 tiles en total (104/26/26), un tamaño de muestra pequeño que limita la generalización estadística.
- La validación externa se limita a una evaluación zero-shot en Maize2024; no se reportan métricas detalladas de esa evaluación en la información disponible.
- El rendimiento de MS-YOLO26-Sem (0,6918 Target mIoU) es inferior al de DeepLabV3+ (0,7546) y SegFormer-B0 (0,7088) en el mismo protocolo, por lo que la elección de YOLO26 se justifica por latencia, no por precisión.
- La licencia del código es MIT, pero el dataset WeedsGalore tiene su propia licencia que debe verificarse antes de uso comercial; la licencia del modelo en la ficha de Hugging Face figura como "no disponible".
- El repositorio exige un checkpoint preentrenado externo (`yolo26s-sem.pt` de Ultralytics, Cityscapes, 19 clases) con SHA-256 esperado `bc3e2152329831303de83e1af91d4b57d547e8794de8bb6edb1f2a622d1d5435`; sin ese fichero el benchmark se detiene y no hay entrenamiento desde cero.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica a un modelo de segmentación), pero sí existe riesgo de confusión entre cultivo y mala hierba en etapas tempranas de crecimiento o con solapamiento de dosel, no cuantificado en la información disponible.
- La entrada nativa es de 600 × 600 px con zero-padding a 608 × 608; el padding se excluye en validación y test, pero debe gestionarse correctamente en despliegues propios para no sesgar las métricas.
- El repositorio no incluye pesos entrenados publicados en la información disponible: solo código, protocolos y scripts de entrenamiento e inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/MohamedAbdallah/MS-Yolo26-Sem
- Artículo MDPI AI: https://www.mdpi.com/2673-2688/7/12/537
- DOI del artículo: https://doi.org/10.3390/ai7120537
- Dataset externo Maize2024 (Zenodo): https://zenodo.org/records/22275502
- Backbone SegFormer-B0: https://huggingface.co/nvidia/mit-b0
