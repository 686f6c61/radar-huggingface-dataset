# fareedmughal/karachi-traffic-yolo11l

## Resumen

Karachi Traffic Vehicle Detection es un detector de objetos YOLO11l ajustado (fine-tuned) por el autor fareedmughal para identificar auto-rickshaws (rickshaws), autobuses/coches y motocicletas en el tráfico mixto del sur de Asia, con las condiciones de carretera de Karachi (Pakistán) como escenario objetivo. El modelo parte de los pesos preentrenados de Ultralytics YOLO11 en su variante "large" y se ha especializado en tres clases de vehículos que los detectores genéricos entrenados en COCO reconocen mal, como el rickshaw.

La relevancia del proyecto reside en la brecha de dominio: los detectores COCO estándar obtienen un mAP@0.5 de apenas 0,259 sobre el benchmark de proxy del sur de Asia, mientras que este ajuste alcanza 0,742. El modelo se distribuye en formato PyTorch/Ultralytics y ONNX (con una variante int8 de 640 px para ejecución en navegador), con un tamaño de repositorio de 0,1 GB. La licencia del código es MIT, y el modelo está pensado para investigación, analítica de tráfico y demos educativas.

La arquitectura es la del YOLO11 de Ultralytics (detector denso de una sola etapa) evaluado a 768 px con TTA (test-time augmentation) en el punto de mejor validación. No se dispone de información sobre el número de parámetros del checkpoint concreto ni sobre el conjunto de datos de entrenamiento completo, más allá de las referencias a IDD y DhakaAI en el benchmark de proxy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), detector de objetos de una etapa tipo CNN; variante "large" (YOLO11l) |
| Parametros totales | no disponible (el repo pesa 0,1 GB e incluye pesos `.pt` y `.onnx`) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (visión por computador; la entrada es una imagen) |
| Tipos de cuantizacion | ONNX float y ONNX int8 (variante `xl_yolo11l_640_int8.onnx` para demos en navegador); pesos PyTorch estándar |
| Idiomas soportados | no aplica (idiomas no disponibles; el modelo procesa imágenes, no texto) |
| Licencia | MIT (código; los datasets IDD y DhakaAI y los pesos preentrenados de Ultralytics conservan sus propias licencias) |
| Formato de pesos | PyTorch `.pt` (`xl_yolo11l_768_best.pt`) y ONNX (`xl_yolo11l_640_int8.onnx`) |
| Clases detectadas | `0` rickshaw, `4` bus/coach/minibús, `5` motorcycle/scooter (los IDs `1`–`3` están reservados sin instancias) |
| Tamano de entrada recomendado | 768 px (evaluación oficial con TTA); 640 px en la variante ONNX int8 |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de YOLO11 en su variante grande (YOLO11l), la arquitectura de detección de objetos de una etapa de Ultralytics. YOLO11 emplea un backbone convolucional con bloques CSP y un cuello tipo PAN-FPN, entrenado con pérdidas estándar de YOLO (clasificación, caja y DFL). El checkpoint conserva los IDs canónicos de clase para mantener compatibilidad con anotaciones existentes: las clases activas son rickshaw (ID 0), bus/coach (ID 4) y motorcycle/scooter (ID 5), mientras que los IDs 1 a 3 quedan reservados sin instancias anotadas.

No se ha publicado en la información disponible el número de pasos de entrenamiento, la composición exacta del dataset de entrenamiento, el número de épocas ni si se aplicaron técnicas de aumento de datos específicas. El autor indica que el benchmark publicado usa un split de proxy del sur de Asia construido a partir de IDD y DhakaAI (139 imágenes, 659 vehículos), con separación por imagen y eliminación de casi-duplicados, evaluado a `imgsz=768` con TTA. El código y el pipeline de entrenamiento están disponibles en el repositorio de GitHub enlazado en la model card.

## Capacidades

- Detección de objetos en imágenes de tráfico con las tres clases activas: rickshaw, bus/coach/minibús y motorcycle/scooter.
- Detección en escenas de tráfico mixto del sur de Asia, un dominio donde los detectores COCO fallan (mAP@0.5 de 0,259 en el baseline frente a 0,742 del ajuste).
- Inferencia sobre imágenes individuales a 768 px con umbral de confianza e IoU configurables vía la API de Ultralytics (`model.predict(..., imgsz=768, conf=0.25, iou=0.45)`).
- Exportación a ONNX (variante int8 a 640 px) para ejecución en navegador con ONNX Runtime Web.
- Demo local mediante Gradio con el script `python -m src.app --weights xl_yolo11l_768_best.pt --imgsz 768`.
- Evaluación con TTA y con intervalos de confianza bootstrap a nivel de imagen (95 % CI de mAP@0.5: 0,702–0,782, n=300).
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni procesamiento de lenguaje; no es un modelo de texto.

## Casos de uso

- Análisis de tráfico urbano en Karachi y ciudades similares: contar y clasificar rickshaws, autobuses y motocicletas en imágenes o fotogramas de vídeo para estimar volumen de tráfico y composición del parque móvil.
- Proyectos de investigación sobre movilidad en el sur de Asia: el modelo sirve como línea base reproducible para comparar arquitecturas o métodos de aumento de datos sobre tráfico mixto, con código y pipeline de entrenamiento abiertos.
- Demos educativas en el navegador: la variante ONNX int8 de 640 px corre íntegramente en el cliente con ONNX Runtime Web, lo que facilita talleres y prototipos sin infraestructura de GPU.
- Anotación asistida: el detector puede preetiquetar imágenes de tráfico para acelerar la creación de datasets anotados, aprovechando la compatibilidad de IDs canónicos con esquemas existentes.
- Monitorización peatonal y de seguridad viaria en entornos de investigación: detección de autobuses y motocicletas en intersecciones a partir de cámaras fijas, siempre que el uso se limite a investigación y analítica agregada.
- Integración en pipelines de visión con Ultralytics: el formato `.pt` permite cargar el modelo en cualquier código Python que use el paquete `ultralytics` y exportarlo a ONNX, TensorRT o OpenVINO para despliegue en edge.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el benchmark de proxy del sur de Asia: split retenido de 139 imágenes y 659 vehículos anotados (IDD + DhakaAI), evaluación a `imgsz=768` con TTA.

| Modelo | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Baseline YOLO11s preentrenado en COCO | 0,259 | 0,166 | 0,279 | 0,264 | 0,271 |
| **YOLO11l ajustado (`xl_yolo11l_768_best.pt`)** | **0,742** | **0,511** | **0,627** | **0,707** | **0,665** |

Rendimiento por clase del modelo ajustado:

| Clase | AP@0.5 | AP@0.5:0.95 | Precision | Recall | F1 | GT |
|---|---:|---:|---:|---:|---:|---:|
| Rickshaw | 0,706 | 0,521 | 0,660 | 0,669 | 0,664 | 142 |
| Bus / Coach | 0,816 | 0,589 | 0,750 | 0,809 | 0,778 | 89 |
| Motorcycle | 0,706 | 0,422 | 0,594 | 0,699 | 0,642 | 428 |

El intervalo de confianza bootstrap al 95 % a nivel de imagen para el mAP@0.5 global es 0,702–0,782 (n=300). No se han publicado otros benchmarks (ni de otros datasets ni de la variante ONNX int8) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un YOLO11l a 768 px suele requerir del orden de 1–2 GB de VRAM en FP32/FP16 según el batch; el autor no ha publicado mediciones.
- Variante ONNX int8 de 640 px: pensada para ejecución en navegador con ONNX Runtime Web, sin GPU dedicada en el cliente.
- GPU recomendadas: no disponibles; el modelo se puede ejecutar con la API de Ultralytics en GPUs NVIDIA (por ejemplo RTX 4090, A100, H100) o en CPU, pero no se han publicado requisitos ni números de throughput.
- Cabe en GPU de consumo: previsiblemente sí (YOLO11l es un detector de tamaño "large"), aunque no hay datos publicados específicos del checkpoint.
- Opciones de despliegue: Ultralytics Python API, ONNX Runtime (incluido ONNX Runtime Web), Gradio local y exportación estándar de Ultralytics a otros formatos. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en proxy sur de Asia (mAP@0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Karachi Traffic YOLO11l** | no disponible (variante YOLO11l) | imagen, 768 px + TTA | 0,742 | MIT (código) | Hugging Face y GitHub |
| YOLO11s preentrenado en COCO (baseline) | no disponible | imagen | 0,259 | Ultralytics (no MIT) | Ultralytics |
| YOLO11l preentrenado en COCO | no disponible | imagen | no disponible | Ultralytics | Ultralytics |
| Otros detectores para tráfico del sur de Asia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible datos de otros modelos especializados en tráfico de Karachi o del sur de Asia comparados en el mismo benchmark.

## Limitaciones y advertencias

- El benchmark publicado es un proxy basado en IDD y DhakaAI, no en imágenes anotadas de Karachi; el autor reconoce que falta un benchmark independiente de carreteras de Karachi para validar la transferencia directa de dominio.
- Modelo declarado "para investigación, analítica de tráfico y demos educativas"; no debe usarse para vigilancia ni aplicación de la ley automatizada.
- Precision global de 0,627: el equilibrio precisión/recall es conservador y puede generar falsos positivos en escenas densas; para producción conviene ajustar `conf` e `iou`.
- El rendimiento en la clase motorcycle es el más bajo (AP@0.5:0.95 de 0,422), probablemente por la densidad y el tamaño pequeño de los objetos en el tráfico.
- La variante ONNX int8 de 640 px no tiene métricas publicadas; no se puede comparar su rendimiento con el checkpoint principal a 768 px.
- Licencia MIT para el código del proyecto, pero los datasets IDD y DhakaAI y los pesos preentrenados de Ultralytics mantienen sus licencias originales, con posibles restricciones para uso comercial.
- No cubre clases habituales de COCO como coches, camiones o peatones: los IDs 1 a 3 están reservados y sin instancias, por lo que el modelo no detecta esos vehículos si no se reentrena.
- No se han publicado datos de sesgo, alucinación (no aplica) ni de contexto lingüístico (no aplica).
- Riesgo de degradación en condiciones climáticas adversas, nocturnas o cámaras de distinto ángulo, no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fareedmughal/karachi-traffic-yolo11l
- Demo en navegador (HF Space): https://huggingface.co/spaces/fareedmughal/karachi-traffic-vehicle-detection
- Código y pipeline de entrenamiento: https://github.com/fareed-aslam/Karachi-Traffic-Vehicle-Detection
- Ultralytics (librería y pesos base YOLO11): https://github.com/ultralytics/ultralytics
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
