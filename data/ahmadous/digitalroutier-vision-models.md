# ahmadous/digitalroutier-vision-models

## Resumen

DigitalRoutier Vision AI es un microservicio de inferencia de visión por computador empaquetado como aplicación Docker (SDK de Spaces) y publicado en Hugging Face bajo el identificador `ahmadous/digitalroutier-vision-models`. No se trata de un modelo único entrenado desde cero, sino de un pipeline que orquesta varios modelos preexistentes y checkpoints propios: detectores YOLO (`senegal_traffic_best.pt`, `senegal_best.pt`, `yolov8s.pt`), un segmentador YOLO11m-seg para baches (`pothole_yolo11m_seg.pt`), OCR mediante EasyOCR y un estimador de profundidad monocular (`Depth-Anything-V2-Metric-Outdoor-Small-hf`). El objetivo declarado es dar soporte al Centro Nacional de Comando DigitalRoutier en Senegal.

El sistema cubre dos verticales: vigilancia de tráfico con reconocimiento automático de matrículas (ANPR) adaptado a placas senegalesas y de la CEDEAO, y auditoría de calzada con segmentación de baches y estimación métrica de profundidad y superficie en metros cuadrados. La relevancia actual reside en su enfoque de adaptación local: clasificación cromática en espacio HSV calibrada para el parque automovilístico senegalés y detección de baches inundados durante la temporada de lluvias (hivernage).

La información publicada es escasa: el repositorio ocupa 0,1 GB, no declara licencia, idiomas ni pipeline en los metadatos, y no incluye resultados de benchmarks. La model card describe únicamente la interfaz HTTP y los componentes utilizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo: detectores YOLO (YOLOv8s y checkpoints propios), segmentación YOLO11m-seg, OCR EasyOCR, profundidad monocular Depth-Anything-V2-Metric-Outdoor-Small |
| Parámetros totales | no disponible (depende de cada componente; no se publica el recuento agregado) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en metadatos; el OCR está orientado a placas senegalesas y CEDEAO |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch `.pt` (`senegal_traffic_best.pt`, `senegal_best.pt`, `pothole_yolo11m_seg.pt`, `yolov8s.pt`) y modelo de profundidad en formato Hugging Face |
| Tamaño del repositorio | 0,1 GB |
| Interfaz de despliegue | Docker (SDK de Spaces), puerto 7860 |
| Endpoints | `GET /health`, `POST /analyze` (modos `traffic` y `pothole`), `POST /analyze-potholes` |

## Arquitectura y entrenamiento

La arquitectura es un servicio de inferencia que encadena modelos especializados en lugar de una red única. Para el modo tráfico combina `senegal_traffic_best.pt` con `yolov8s.pt` para detección multi-entidad (taxis, autobuses AFTU, camiones, berlinas, peatones), `senegal_best.pt` para localización de matrículas y EasyOCR para su lectura, con una etapa de clasificación cromática en espacio HSV calibrada al contexto senegalés. Para el modo bache emplea `pothole_yolo11m_seg.pt` (YOLO11m en variante de segmentación), una señal visual para baches con agua superficial y `Depth-Anything-V2-Metric-Outdoor-Small-hf` para estimar profundidad métrica y superficie en metros cuadrados.

No se publican detalles sobre el dataset de entrenamiento de los checkpoints propios: ni número de imágenes, ni composición, ni si hubo aumento de datos o ajuste fino desde pesos preentrenados. Tampoco se documenta ningún proceso de RLHF, DPO ni evaluación cuantitativa. La innovación técnica destacable es la combinación de segmentación con profundidad monocular métrica para convertir detecciones 2D en estimaciones físicas de volumen y área del bache, algo poco habitual en pipelines de inspección vial de código abierto.

## Capacidades

- Detección de múltiples entidades de tráfico: vehículos senegaleses (taxis, autobuses AFTU, camiones, berlinas) y peatones.
- Reconocimiento automático de matrículas (ANPR) con lectura OCR de placas senegalesas y de la CEDEAO.
- Clasificación cromática de vehículos mediante espacio HSV calibrado para el contexto local.
- Segmentación de baches sobre imagen de calzada.
- Detección específica de baches inundados mediante señal de superficie de agua (útil en hivernage).
- Estimación de profundidad monoccular y cálculo de superficie del bache en metros cuadrados.
- Exposición de resultados vía API HTTP con entrada multipart o JSON en base64.
- Endpoint de salud (`/health`) que informa del estado de carga de los modelos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo en tiempo real.

## Casos de uso

- Inspección de calzada municipal: enviar fotografías de carretera a `/analyze-potholes` para obtener segmentación del bache y estimación de superficie en m², lo que permite priorizar reparaciones por área afectada y presupuestar asfalto.
- Mantenimiento preventivo en temporada de lluvias: el detector de baches con agua superficial ayuda a identificar puntos críticos durante el hivernage, cuando el agua oculta la profundidad real del deterioro.
- Control de tráfico urbano: el modo `traffic` permite contar y clasificar vehículos por tipo (taxi, AFTU, camión) y detectar peatones, útil para estudios de movilidad en Dakar u otras ciudades senegalesas.
- Peaje o control de acceso con ANPR: la combinación de detección de matrícula y OCR permite registrar entradas y salidas de vehículos en instalaciones controladas, con soporte para placas CEDEAO de vehículos transfronterizos.
- Auditoría de flota y clasificación de vehículos: la clasificación cromática HSV permite agrupar vehículos por color para analítica de flota o verificación de registro.
- Integración en un centro de comando: al exponerse como microservicio Docker con `/health`, puede desplegarse detrás de un orquestador y alimentar paneles de supervisión en tiempo casi real.
- Prototipado de sistemas de mantenimiento vial en otros países de la CEDEAO: la arquitectura es reutilizable sustituyendo los checkpoints locales por otros entrenados con datos del país objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por la composición del pipeline (YOLOv8s, YOLO11m-seg, EasyOCR y Depth-Anything-V2-Small) es razonable esperar un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: no especificadas. Un servicio de este tipo suele ejecutarse en GPU de gama media; no se confirma compatibilidad con A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No confirmado por el autor; el tamaño del repositorio (0,1 GB) sugiere que los pesos son ligeros, pero la memoria en tiempo de ejecución depende de los frameworks cargados (Ultralytics, EasyOCR, Depth-Anything).
- Opciones de despliegue: Docker con SDK de Spaces en el puerto 7860; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| DigitalRoutier Vision AI | Pipeline YOLO + OCR + profundidad | ANPR y auditoría de baches | no disponible | Hugging Face (repo 0,1 GB) |
| YOLOv8 / YOLO11 (Ultralytics) | Detector/segmentador genérico | Detección y segmentación de objetos | AGPL-3.0 (Ultralytics) | Público, ampliamente adoptado |
| Depth-Anything-V2 | Modelo de profundidad monocular | Estimación de profundidad | según variante (no verificada aquí) | Hugging Face |
| EasyOCR | OCR multiidioma | Lectura de texto en imagen | Apache 2.0 | Público |

No se dispone de datos de rendimiento del modelo frente a estas alternativas; la comparación se limita a naturaleza y licencia de los componentes.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de precisión, recall ni mAP publicadas para los checkpoints propios, lo que impide evaluar su calidad objetivamente.
- Licencia no declarada: no puede confirmarse el uso comercial; además, los componentes subyacentes (Ultralytics YOLO) arrastran licencia AGPL-3.0, lo que condiciona su explotación en productos propietarios.
- Sesgo geográfico: los checkpoints están entrenados para el contexto senegalés (placas, tipos de vehículo, estado de las vías); su rendimiento fuera de Senegal o la CEDEAO es incierto.
- OCR dependiente de condiciones de captura: la lectura de matrículas con EasyOCR es sensible a iluminación, ángulo, oclusión y resolución; no se documenta tasa de acierto.
- Estimación de profundidad monocular: la conversión a metros cuadrados depende de la calibración de la cámara y de la escena; los errores métricos no están cuantificados.
- Riesgo de falsos positivos y negativos en detección de baches, especialmente con superficies mojadas o texturas similares.
- Idiomas no declarados en metadatos; la documentación está en francés y la interfaz en inglés/francés.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y mantenimiento no verificables.
- Fechas de creación y actualización (2026) posteriores a la fecha habitual de referencia; conviene verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ahmadous/digitalroutier-vision-models
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
