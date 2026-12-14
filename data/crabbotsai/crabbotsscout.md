# CrabbotsAI/CrabbotsScout

## Resumen

CrabbotsScout es un conjunto de modelos de visión por computador publicados por CrabbotsAI para dar soporte a Crabbots Scout, una herramienta que hace seguimiento de robots en vídeos de partidas de la FIRST Robotics Competition (FRC). No es un modelo de lenguaje ni un modelo generativo: el repositorio agrupa siete artefactos especializados que cubren el pipeline completo de análisis de vídeo, desde la calibración de cámara hasta la lectura del número de equipo en el parachoques del robot.

El paquete incluye detectores YOLO11 (vH2 con 20,1 M de parámetros y vA0 con 9,4 M), un modelo de keypoints de campo YOLO11s de 9,5 M de parámetros con 82 clases, un filtro de espectadores basado en YOLOE-11L-seg, un lector de parachoques fine-tuneado desde microsoft/trocr-base-str, un extractor de apariencia ResNet-34 y un clasificador de roles LightGBM de 1 MB. El repositorio ocupa 1,0 GB en total y cada carpeta contiene un modelo independiente que puede descargarse por separado.

Su relevancia es acotada pero clara: ofrece pesos ya entrenados sobre retransmisiones reales de FRC para un dominio muy específico (robots de competición, campos de 2025 y 2026, parachoques con números de equipo), algo que no cubren los modelos genéricos de detección. Todo el repositorio se distribuye bajo AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline heterogéneo: YOLO11s/m (detección), YOLOE-11L-seg (segmentación), TrOCR (OCR), ResNet-34 (embeddings), LightGBM (clasificación tabular) |
| Parametros totales | No disponible como cifra única; por componente: 9,5 M (camera-keypoints-v3b), 20,1 M (detector-vH2), 9,4 M (detector-vA0), 9,5 M aprox. (spectator-filter, YOLOE-11L-seg), TrOCR base (bumper-reader-v6), ResNet-34 (appearance-v2), LightGBM (roles-v2-irl) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en formato nativo de Ultralytics (.pt) y safetensors según las etiquetas del repo |
| Idiomas soportados | No disponible (el OCR de parachoques lee dígitos numéricos de números de equipo) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (Ultralytics) y safetensors; tamaño total del repo 1,0 GB |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo único sino un pipeline secuencial de siete componentes. El orden de ejecución en Scout es: calibración de cámara (camera-keypoints-v3b), detección de robots fusionando vH2 y vA0 mediante weighted box fusion con test-time augmentation y confianza 0,3, filtro de espectadores, lectura de parachoques, modelo de apariencia y, sobre las trayectorias ya cerradas, el clasificador de roles.

Los detectores YOLO11 se entrenaron a 1280 px sobre fotogramas de retransmisiones de partidas FRC. detector-vH2 (YOLO11m, 20,1 M de parámetros) se fine-tuneó desde el detector vM1 sobre un conjunto de fotogramas difíciles (`det_hard2`) durante 16 épocas, con tres clases: `robot_red`, `robot_blue` y `bumper`. detector-vA0 (YOLO11s, 9,4 M) se entrenó en varias rondas de fotogramas etiquetados partiendo del detector v2. camera-keypoints-v3b (YOLO11s, 9,5 M) se entrenó 40 épocas con 82 clases, una por punto nombrado del campo (centros de AprilTag y landmarks de los campos de 2025 y 2026, por ejemplo `2025:reef_blue_v030` o `2026:tag8`); el centro de cada caja es el punto detectado.

El filtro de espectadores no fue entrenado por CrabbotsAI: es el `yoloe-11l-seg` de Ultralytics con el prompt de texto fijado a la clase `person` y guardado sin codificador de texto. El lector de parachoques es un fine-tune de microsoft/trocr-base-str (MIT). El modelo de apariencia es un embedding ResNet-34 y el de roles es un LightGBM que asigna un rol por robot cada 5 segundos. No se documentan volúmenes de datos de entrenamiento ni procesos de RLHF/DPO (no aplican a este tipo de modelos).

## Capacidades

- Detección de robots FRC en fotogramas de vídeo con distinción de color de alianza (`robot_red`, `robot_blue`) y clase `bumper`.
- Detección de puntos nombrados del campo FRC (AprilTags y landmarks) para los campos de 2025 y 2026, con 82 clases.
- Segmentación de personas para descartar árbitros y personal de campo que podrían confundirse con robots pequeños.
- Lectura OCR del número de equipo en el parachoques del robot (TrOCR).
- Extracción de embeddings de apariencia de robot completo (ResNet-34).
- Clasificación de rol por robot en ventanas de 5 segundos (LightGBM).
- Fusión de detecciones de dos detectores mediante weighted box fusion y test-time augmentation.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Análisis automático de partidas FRC: el pipeline detecta y sigue robots a lo largo de una retransmisión, fusionando vH2 y vA0 para reducir falsos negativos en fotogramas difíciles, y permite generar estadísticas de movimiento por robot.
- Calibración automática de cámara en retransmisiones: camera-keypoints-v3b localiza AprilTags y landmarks del campo; tomando la mediana de los centros en varios fotogramas se ajusta una cámara pinhole (focal, rotación, posición y distorsión) y se refina buscando los AprilTags.
- Identificación de equipos por parachoques: bumper-reader-v6 lee el número de equipo directamente del vídeo, lo que permite asociar cada trayectoria detectada a un equipo concreto sin etiquetado manual.
- Filtrado de árbitros y personal: spectator-filter descarta detecciones de robot solo cuando la mayor parte de la caja son píxeles de una persona, el centro cae en cabeza y hombros y la confianza es baja, preservando robots parcialmente ocultos.
- Re-identificación de robots entre oclusiones: appearance-v2 genera un embedding ResNet-34 del robot completo que permite mantener la identidad de la trayectoria cuando el detector pierde el objeto durante unos fotogramas.
- Etiquetado de roles tácticos: roles-v2-irl asigna un rol a cada robot cada 5 segundos sobre las trayectorias cerradas, útil para análisis táctico posterior al partido.
- Investigación en visión aplicada a robótica de competición: los pesos permiten reproducir o extender el pipeline sin entrenar desde cero sobre un dominio con pocos datasets públicos.

## Benchmarks y rendimiento

Resultados publicados en la model card, cada uno sobre el conjunto indicado y no extrapolables a otros vídeos:

| Modelo | Conjunto | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| camera-keypoints-v3b | Validación propia | 0,726 | 0,684 | 0,681 | 0,327 |
| detector-vH2 | Validación de `det_hard2` | 0,939 | 0,927 | 0,967 | 0,809 |
| detector-vA0 | Validación propia | 0,891 | 0,891 | 0,939 | 0,737 |
| detector-vA0 | Test held-out (479 robots, solo clases robot) | — | 95,6 % (conf 0,3) / 90,0 % (conf 0,5) | 0,972 (rojo 0,975, azul 0,969) | 0,663 |

En el test held-out de detector-vA0 a confianza 0,3: 458 robots encontrados, 21 perdidos y 50 falsos positivos (precisión 90,2 %). A confianza 0,5: precisión 96,0 %. No se registró una puntuación held-out separada para detector-vH2. No hay benchmarks publicados para spectator-filter, bumper-reader-v6, appearance-v2 ni roles-v2-irl.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaños de pesos, los detectores YOLO11s/m (19-41 MB) caben con holgura en cualquier GPU consumer, mientras que bumper-reader-v6 (774 MB, TrOCR) es el componente más exigente y requiere varios GB de VRAM en inferencia.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060 o superior es suficiente para el pipeline completo en tiempo real sobre vídeo 1080p.
- Cabe en GPU consumer: sí, todos los componentes individualmente; el pipeline completo ejecuta varios modelos en secuencia, por lo que conviene al menos 8 GB de VRAM para cargarlos simultáneamente.
- Opciones de despliegue: los modelos YOLO se ejecutan con el paquete `ultralytics` (Python); el resto mediante PyTorch/ONNX según el componente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. Los detectores se entrenaron a 1280 px, lo que marca el coste computacional por fotograma.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrabbotsScout (detector-vA0) | YOLO11s fine-tuneado a dominio FRC | 9,4 M | No aplica | AGPL-3.0 | Hugging Face, repo CrabbotsAI/CrabbotsScout |
| YOLO11s (Ultralytics, base) | Detector genérico COCO | 9,4 M | No aplica | AGPL-3.0 | Ultralytics |
| YOLO11m (Ultralytics, base) | Detector genérico COCO | 20,1 M | No aplica | AGPL-3.0 | Ultralytics |
| YOLOE-11L-seg (Ultralytics) | Segmentación abierta por prompt de texto | No disponible | No aplica | AGPL-3.0 | Ultralytics |

La ventaja de CrabbotsScout frente a los YOLO base es el ajuste al dominio FRC (clases de alianza, parachoques, puntos de campo 2025/2026), que los modelos COCO no cubren. No se dispone de comparativas con otros proyectos de seguimiento de robots FRC.

## Limitaciones y advertencias

- Los números de la model card son los registrados en el entrenamiento o test de cada modelo sobre sus propios conjuntos; el autor advierte explícitamente de que no son garantía para otros vídeos.
- Entrenado sobre fotogramas de retransmisiones de partidas FRC: el uso de ese material y de los pesos puede estar sujeto a restricciones; el autor recomienda verificar que el uso propio del vídeo y de los pesos está permitido.
- La licencia AGPL-3.0 es obligatoria para los modelos basados en YOLO (cámara, ambos detectores y filtro de espectadores) por requisito de Ultralytics; el resto se distribuye bajo AGPL-3.0 por elección del autor. Esto condiciona el uso comercial y la distribución de derivados.
- camera-keypoints-v3b solo cubre los campos de 2025 y 2026; no hay soporte documentado para campos de otras temporadas.
- El filtro de espectadores es un modelo de Ultralytics no entrenado por CrabbotsAI y su precisión no está documentada; el autor indica que robots oscuros pueden parecerse a una persona y que los límites de descarte (confianza baja, centro en cabeza y hombros) están diseñados para evitarlo, pero no hay métricas.
- No hay métricas publicadas para bumper-reader-v6, appearance-v2 ni roles-v2-irl.
- El repositorio no incluye código ni datos, solo pesos; cualquier uso requiere reconstruir el pipeline descrito en la model card.
- Los modelos de detección pueden fallar en oclusiones severas, robots parcialmente tapados o condiciones de iluminación distintas a las de las retransmisiones de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CrabbotsAI/CrabbotsScout
- Modelo base del lector de parachoques: https://huggingface.co/microsoft/trocr-base-str
- Ultralytics (framework de los modelos YOLO): https://github.com/ultralytics/ultralytics
