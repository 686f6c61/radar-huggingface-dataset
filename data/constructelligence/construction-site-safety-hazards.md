# constructelligence/construction-site-safety-hazards

## Resumen

Construction Site Safety Hazards es un detector de objetos YOLOv8s especializado en seguridad laboral en obras de construcción. Lo desarrolla Constructelligence, una empresa de software de inteligencia para contratistas, y se distribuye como modelo abierto bajo licencia AGPL-3.0. Su función es identificar en una sola pasada a trabajadores, equipos de protección individual (EPI) puestos y ausentes —cascos, chalecos de alta visibilidad, guantes, gafas y calzado de seguridad— y maquinaria pesada como excavadoras, cargadoras de ruedas y camiones volquete.

El modelo parte de los pesos COCO de YOLOv8s de Ultralytics y se afina sobre conjuntos de datos públicos de seguridad en obra. Con 44,8 MB de pesos, está pensado para inferencia en el dispositivo, incluyendo ejecución en navegador mediante ONNX Runtime. Detecta 14 clases en una única pasada sobre imágenes de 640 × 640 píxeles.

Es relevante ahora porque cubre una necesidad operativa concreta —la monitorización de EPI y maquinaria en tiempo real— con un modelo ligero y desplegable en edge, y porque el autor lo presenta como la versión abierta de una gama de modelos de producción de mayor tamaño. La versión publicada es la v0.3, con mejoras sustanciales frente a la v0.1 en clases críticas como la ausencia de casco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), fine-tuned desde COCO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 1×3×640×640) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX; cuantización no especificada) |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

| Parametro adicional | Valor |
|---|---|
| Versión | v0.3 |
| Entrada | RGB 1×3×640×640, float32 en [0, 1], letterbox con relleno gris (114) |
| Salida | 1×18×anchors: cx, cy, w, h en píxeles de entrada + una puntuación por clase (aplicar NMS) |
| Clases | 14: person, hardhat, no-hardhat, safety vest, no-safety vest, no-mask, gloves, safety shoes, excavator, wheel loader, dump truck, goggles, no-goggles, no-gloves |
| Archivos | buildvision-hazards-v0.3.onnx, buildvision-hazards-v0.3.pt, predict_onnx.py, config.json, metrics.json |
| Tamaño del repo | 0,1 GB |
| Descargas | 679 |
| Likes | 3 |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa basado en la arquitectura YOLOv8s de Ultralytics, afinado a partir de pesos preentrenados en COCO. La entrada es una imagen RGB de 640 × 640 píxeles normalizada a float32 en el rango [0, 1], con letterbox y relleno gris de valor 114. La salida tiene forma 1×18×anchors: cuatro coordenadas de caja (cx, cy, w, h) en píxeles de la entrada más una puntuación por cada una de las 14 clases, sobre la que hay que aplicar supresión no máxima (NMS).

El entrenamiento se realizó sobre dos conjuntos de datos públicos de Roboflow: roboflow-universe-projects/construction-site-safety y roboflow-100/construction-safety-gsnvb. La evaluación se hizo sobre 573 imágenes reservadas procedentes de las particiones de test de cuatro conjuntos públicos de seguridad en construcción, tras eliminar casi duplicados de las imágenes de entrenamiento y validación. La model card no detalla el número de tokens ni de épocas, la composición exacta del dataset ni si hubo técnicas de aumento más allá del pipeline estándar de Ultralytics; esos datos figuran como no disponibles.

## Capacidades

- Detección de personas (trabajadores) en imágenes de obra, con mAP@50 de 0,908 en la clase person.
- Detección de EPI puesto: casco (hardhat), chaleco de alta visibilidad (safety vest), guantes (gloves), gafas (goggles) y calzado de seguridad (safety shoes).
- Detección de EPI ausente: no-hardhat, no-safety vest, no-goggles, no-gloves y no-mask, orientada a señalar incumplimientos.
- Detección de maquinaria pesada: excavadora (excavator), cargadora de ruedas (wheel loader) y camión volquete (dump truck).
- Inferencia en una sola pasada sobre imágenes de 640 × 640, apta para fotogramas de vídeo.
- Ejecución en navegador mediante ONNX Runtime, sin que la imagen salga del equipo del usuario.
- Despliegue en edge por su tamaño reducido (44,8 MB).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto; es exclusivamente un detector visual.

## Casos de uso

- Monitorización de EPI en tiempo real: el modelo procesa fotogramas de cámaras fijas o corporales en obra y marca trabajadores sin casco o sin chaleco, lo que permite alertar al supervisor en el momento en que se produce el incumplimiento.
- Auditoría de seguridad a partir de imágenes: análisis por lotes de fotografías de obra para generar informes de cumplimiento de EPI por zona y turno, usando las detecciones de no-hardhat y no-safety vest como indicadores.
- Control de acceso a zonas de riesgo: integración en un pipeline de vídeo que verifica que quien entra en una zona de maquinaria lleva el EPI requerido antes de permitir el paso.
- Seguridad en la proximidad de maquinaria: la detección conjunta de personas y de excavadoras, cargadoras y camiones permite calcular distancias y generar avisos cuando un trabajador se aproxima a una máquina en movimiento.
- Inspección asistida desde dispositivos móviles: una aplicación de campo que envía la foto al modelo ONNX en el propio teléfono y devuelve las detecciones sin conexión, útil en obras con cobertura limitada.
- Análisis retrospectivo de incidentes: revisión de grabaciones archivadas para localizar fotogramas con EPI ausente o presencia de maquinaria cerca de personas, como apoyo a la investigación posterior.
- Despliegue en navegador para formación: la demo pública permite a los equipos subir fotos de su propia obra y ver las detecciones sin instalar nada, lo que sirve para concienciación y validación rápida del modelo en un contexto concreto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de seguridad en construcción (573 imágenes de 4 fuentes, con casi duplicados eliminados). Los valores no están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| mAP@50 | 0,6337 |
| mAP@50-95 | 0,3729 |
| Precisión | 0,754 |
| Recall | 0,604 |

Rendimiento por clase:

| Clase | Cajas | Precisión | Recall | mAP@50 | mAP@50-95 | mAP@50 v0.1 |
|---|---:|---:|---:|---:|---:|---:|
| person | 713 | 0,874 | 0,892 | 0,908 | 0,555 | 0,807 |
| hardhat | 547 | 0,873 | 0,861 | 0,899 | 0,468 | 0,795 |
| no-hardhat | 126 | 0,452 | 0,381 | 0,379 | 0,143 | 0,047 |
| safety vest | 382 | 0,827 | 0,809 | 0,860 | 0,508 | 0,708 |
| no-safety vest | 222 | 0,635 | 0,581 | 0,522 | 0,241 | 0,368 |
| no-mask | 2 | 1,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| gloves | 248 | 0,917 | 0,685 | 0,776 | 0,341 | 0,000 |
| safety shoes | 268 | 0,840 | 0,616 | 0,709 | 0,399 | 0,000 |
| excavator | 133 | 0,864 | 0,895 | 0,928 | 0,699 | 0,698 |
| wheel loader | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor declara además que el modelo ocupa el primer puesto de 10 detectores públicos de seguridad en construcción en Hugging Face, con un mAP@50 de EPI core de 0,642 sobre un conjunto reservado en el que ninguno de los modelos había entrenado, frente a 0,543 del siguiente mejor. Esa comparativa procede del propio autor y no se ha verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños; el modelo pesa 44,8 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y en dispositivos móviles.
- Opciones de despliegue: PyTorch (Ultralytics), ONNX Runtime (incluido en navegador), y exportación a otros formatos de Ultralytics como TensorRT o CoreML no documentada en la model card.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del modelo y la entrada de 640 × 640 sugieren inferencia en tiempo real en GPU de consumo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

El autor incluye una comparativa propia frente a 10 detectores públicos de seguridad en construcción de Hugging Face, en la que este modelo ocupa el primer puesto. Los detalles de esa comparativa no están disponibles en la información proporcionada, salvo el dato agregado de mAP@50 de EPI core de 0,642 frente a 0,543 del siguiente mejor.

| Modelo | Arquitectura | Clases | mAP@50 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| construction-site-safety-hazards (este) | YOLOv8s | 14 | 0,634 | AGPL-3.0 | Hugging Face, PyTorch y ONNX |
| Siguiente mejor detector público de seguridad (sin identificar) | no disponible | no disponible | 0,543 (EPI core) | no disponible | Hugging Face |
| YOLOv8s base (COCO) | YOLOv8s | 80 (COCO) | no disponible para clases de obra | AGPL-3.0 | Ultralytics |

La comparativa con alternativas concretas de la misma categoría no está disponible en la información proporcionada más allá del ranking agregado del autor.

## Limitaciones y advertencias

- El modelo es una ayuda a la decisión: señala imágenes y fotogramas que merecen revisión, pero no está certificado para seguridad, no sustituye la inspección por una persona competente y no debe usarse como registro de cumplimiento.
- La clase no-hardhat tiene un rendimiento bajo (mAP@50 de 0,379, recall de 0,381), por lo que puede pasar por alto ausencias de casco; no es fiable como único mecanismo de alerta.
- La clase no-mask no se detecta en absoluto (mAP@50 de 0,000 con solo 2 cajas en el test), por lo que debe considerarse no funcional.
- La detección de guantes y calzado de seguridad tiene recall moderado (0,685 y 0,616), lo que implica falsos negativos en condiciones difíciles.
- El modelo se entrenó y evalúa con etiquetas en inglés; no se documentan capacidades multilingües ni adaptación a otros contextos normativos.
- No se detallan sesgos conocidos, pero al entrenarse con datasets públicos de construcción puede presentar sesgos de dominio (tipo de obra, iluminación, equipamiento y geografía) no caracterizados.
- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el código fuente derivado bajo la misma licencia; para uso propietario sería necesaria una licencia comercial del autor.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- No se documentan latencia, throughput ni comportamiento con cuantización, lo que limita la planificación de capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-site-safety-hazards
- Demo en navegador (Space): https://huggingface.co/spaces/constructelligence/construction-site-safety-detector
- Web de Constructelligence: https://constructelligence.co/
- Herramientas y modelos open source: https://constructelligence.co/open-source/
- Benchmark ConstructBench AI: https://constructelligence.co/constructbench/
- Todos los modelos del autor en Hugging Face: https://huggingface.co/constructelligence
- Dataset roboflow-universe-projects/construction-site-safety: https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety
- Dataset roboflow-100/construction-safety-gsnvb: https://universe.roboflow.com/roboflow-100/construction-safety-gsnvb
- Ultralytics YOLOv8 (modelo base): https://github.com/ultralytics/ultralytics
