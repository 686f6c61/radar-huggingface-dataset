# abdullahg7/AUTOPS-yolo_models

## Resumen

AUTOPS YOLO Models es una colección de pesos de modelos YOLO ajustados (fine-tuned) para la detección y segmentación de daños en carrocerías de vehículos. El autor, AbdullahG7, los entrena sobre el conjunto de datos CarDD (Car Damage Detection) y los publica como parte de la aplicación AUTOPS, una herramienta de código abierto de inspección de daños para el sector de seguros. El repositorio contiene cuatro versiones con distintos backbones: YOLOv8s (solo detección), YOLOv8s-seg, YOLO11s-seg y YOLO26s-seg.

La versión recomendada, V3.0.8.4.226, emplea YOLO26s-seg, tiene 10,4 millones de parámetros y consume 34,3 GFLOPs. Sobre el conjunto de test oficial de CarDD supera al mejor modelo del artículo original (DCN+ con ResNet-101) en box AP (62,7 frente a 60,6) y en mask AP (57,9 frente a 57,0). Se trata de un modelo de visión por computador, no de un modelo de lenguaje: no genera texto ni razona, sino que localiza y segmenta instancias de seis tipos de daño.

Su relevancia radica en que demuestra que un modelo YOLO de tamaño pequeño (10,4 M de parámetros, 23,3 MB) puede igualar o superar a arquitecturas de segmentación de dos etapas con backbone ResNet-101 en una tarea especializada, y además se entrena en una GPU de portátil de 4 GB. Esto lo hace atractivo para despliegues en producción con recursos limitados dentro del sector asegurador y de la automoción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics); V1: YOLOv8s detección; V2: YOLOv8s-seg; V2.8.4.226: YOLO11s-seg; V3: YOLO26s-seg |
| Parámetros totales | 11,8 M (V2.8.0.196), 10,1 M (V2.8.4.226), 10,4 M (V3.0.8.4.226) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiquetas de clase y documentación) |
| Licencia | AGPL-3.0 |
| Formato de pesos | checkpoints `.pt` de PyTorch (Ultralytics) |

## Arquitectura y entrenamiento

Se trata de modelos de la familia YOLO para detección de objetos y segmentación de instancias, implementados sobre el framework Ultralytics. Las tres versiones de segmentación añaden una cabeza de máscaras sobre el detector, de modo que producen simultáneamente cajas delimitadoras y máscaras por instancia. La versión V1 es únicamente de detección. Los tamaños de entrada de entrenamiento varían: 1024 px para las versiones de la serie 8.0.196 y 736 px para las de la serie 8.4.226.

El entrenamiento se realiza sobre el conjunto CarDD (Car Damage Detection), que contiene seis clases de daño: dent, scratch, crack, glass_shatter, lamp_broken y tire_flat. El conjunto de test oficial consta de 374 imágenes y 785 instancias. No se detalla en la información disponible el número de tokens ni la composición exacta del conjunto de entrenamiento más allá de la referencia a CarDD, ni si se aplicaron técnicas de aumento de datos específicas. Las versiones se nombran con el patrón `V<versión del modelo>.<versión de Ultralytics>`; la V3 requiere Ultralytics 8.4.226 o superior.

## Capacidades

- Detección de objetos: localiza cajas delimitadoras de seis tipos de daño en carrocerías (dent, scratch, crack, glass_shatter, lamp_broken, tire_flat).
- Segmentación de instancias: genera máscaras por píxel para cada daño detectado en las versiones -seg.
- Procesamiento de imágenes en inglés: las etiquetas de clase y la documentación están en inglés.
- Inferencia en tiempo casi real: 14,2 ms por imagen a 736 px en una RTX 3050 Laptop para la V3.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- No dispone de modo thinking ni capacidades de audio o vídeo nativas más allá del procesamiento fotograma a fotograma.

## Casos de uso

- Inspección automatizada de daños en seguros: el modelo detecta y segmenta abolladuras, arañazos y cristales rotos en fotografías enviadas por el asegurado, permitiendo estimar la gravedad del siniestro y priorizar peritajes. Su mask AP de 57,9 en CarDD lo hace adecuado para esta tarea.
- Peritaje remoto en aplicaciones móviles: al necesitar solo 23,3 MB y 14,2 ms por imagen en una GPU de portátil, puede integrarse en el backend de una app de peritaje o incluso ejecutarse en dispositivos con recursos moderados.
- Clasificación y triaje de siniestros: las máscaras por clase permiten distinguir entre daños menores (scratch) y graves (glass_shatter, tire_flat) para enrutar automáticamente los casos a distintos flujos de tramitación.
- Control de calidad en talleres y concesionarios: comparación automática del estado del vehículo antes y después de una reparación mediante detección de daños residuales.
- Gestión de flotas: análisis masivo de fotografías de vehículos de una flota para detectar daños y planificar mantenimiento, aprovechando el bajo coste computacional del modelo.
- Investigación en visión por computador: como baseline reproducible para experimentos de segmentación de daños con YOLO, dado que el repositorio incluye curvas de entrenamiento, matrices de confusión y comparativas con el artículo original de CarDD.
- Integración en pipelines de inspección con cámaras: al ser un modelo Ultralytics estándar, puede desplegarse con la API de Ultralytics y procesar flujos de imágenes en lote.

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial de CarDD (374 imágenes, 785 instancias), AP COCO (IoU 0,50–0,95) calculado con pycocotools.

Box AP:

| Versión | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 | 58,3 | 75,2 | 62,4 | 39,1 | 46,4 | 60,2 |
| V2.8.4.226 | 59,8 | 75,5 | 63,6 | 36,7 | 53,2 | 64,2 |
| V3.0.8.4.226 | 62,7 | 79,5 | 65,6 | 38,9 | 57,2 | 69,5 |

Mask AP:

| Versión | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 | 55,5 | 74,9 | 55,7 | 34,2 | 44,3 | 58,7 |
| V2.8.4.226 | 54,6 | 73,7 | 54,8 | 31,9 | 48,3 | 59,1 |
| V3.0.8.4.226 | 57,9 | 76,7 | 58,2 | 36,0 | 51,1 | 65,8 |

Mask AP por clase:

| Clase | V2.8.0.196 | V2.8.4.226 | V3.0.8.4.226 |
|---|---|---|---|
| dent | 34,9 | 33,5 | 38,5 |
| scratch | 30,0 | 30,1 | 31,1 |
| crack | 20,5 | 14,4 | 19,3 |
| glass_shatter | 87,9 | 90,6 | 93,6 |
| lamp_broken | 73,0 | 72,0 | 77,2 |
| tire_flat | 86,8 | 87,2 | 88,0 |

Comparativa con el artículo de CarDD (Wang et al.):

| Método | Box AP50 | Box AP | Mask AP50 | Mask AP |
|---|---|---|---|---|
| Mask R-CNN | 67,7 | 51,1 | 66,0 | 49,4 |
| Cascade Mask R-CNN | 65,4 | 52,0 | 63,9 | 49,2 |
| GCNet | 69,3 | 52,6 | 67,6 | 50,9 |
| HTC | 68,4 | 53,4 | 65,8 | 50,9 |
| DCN | 69,8 | 54,3 | 68,7 | 52,5 |
| DCN+ (mejor del artículo) | 78,8 | 60,6 | 77,7 | 57,0 |
| V2.8.0.196 (YOLOv8s-seg) | 75,2 | 58,3 | 74,9 | 55,5 |
| V3.0.8.4.226 (YOLO26s-seg) | 79,5 | 62,7 | 76,7 | 57,9 |

Tamaño y velocidad:

| Versión | Params | GFLOPs | Tamaño de fichero | Inferencia (RTX 3050 Laptop) |
|---|---|---|---|---|
| V2.8.0.196 | 11,8 M | 39,9 | 23,9 MB | 21,9 ms a 1024 px |
| V2.8.4.226 | 10,1 M | 32,9 | 20,5 MB | 13,6 ms a 736 px |
| V3.0.8.4.226 | 10,4 M | 34,3 | 23,3 MB | 14,2 ms a 736 px |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño del modelo (10–12 M de parámetros, 20–24 MB de pesos), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- GPU recomendadas: RTX 3050 Laptop es suficiente para 13,6–21,9 ms por imagen según versión; GPUs superiores (RTX 4090, A100, H100) reducirán la latencia proporcionalmente. El entrenamiento se realizó en una GPU de portátil de 4 GB.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; incluso es plausible su ejecución en CPU para lotes pequeños, aunque no se aportan cifras de latencia en CPU.
- Opciones de despliegue: API de Ultralytics (Python), exportación a ONNX, TensorRT u otros formatos soportados por Ultralytics; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput: 14,2 ms por imagen a 736 px en RTX 3050 Laptop para la V3; no se aportan cifras de throughput en lote.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Box AP (CarDD) | Mask AP (CarDD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AUTOPS V3.0.8.4.226 (YOLO26s-seg) | 10,4 M | no aplica | 62,7 | 57,9 | AGPL-3.0 | Hugging Face |
| AUTOPS V2.8.0.196 (YOLOv8s-seg) | 11,8 M | no aplica | 58,3 | 55,5 | AGPL-3.0 | Hugging Face |
| DCN+ ResNet-101 (Wang et al.) | no disponible | no aplica | 60,6 | 57,0 | no disponible | artículo original |
| Mask R-CNN ResNet-101 | no disponible | no aplica | 51,1 | 49,4 | no disponible | artículo original |

La comparativa se limita a los modelos evaluados en el artículo de CarDD y a las versiones del propio repositorio; no se dispone de datos de otros modelos de segmentación de daños en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo detecta seis clases de daño en vehículos; no es un modelo de propósito general ni un modelo de lenguaje.
- Riesgo de falsos negativos y positivos: la clase crack obtiene el mask AP más bajo (19,3 en la V3), lo que indica dificultad para detectar grietas finas.
- Rendimiento inferior al baseline en algunas clases: DCN+ supera a la V3 en dent (−2,0), scratch (−3,2) y tire_flat (−2,0) en mask AP, y en objetos grandes (65,8 frente a 71,6).
- Dependencia de la versión de Ultralytics: la V3 requiere Ultralytics 8.4.226 o superior; las versiones antiguas se entrenaron con 8.0.196 y pueden no cargar correctamente en versiones nuevas.
- Bandera de "unsafe" en Hugging Face: el fichero V2.8.0.196/best.pt está marcado como no seguro por el escáner debido al uso de `getattr` en la cabeza de segmentación de Ultralytics 8.0.x; es un falso positivo, pero conviene cargar solo pesos de fuentes de confianza.
- Licencia AGPL-3.0: el uso comercial en un servicio en red puede obligar a liberar el código fuente del servicio; es una restricción relevante para producción en el sector asegurador.
- Idioma: etiquetas y documentación solo en inglés; no hay soporte multilingüe.
- Sin datos de sesgos: no se documentan sesgos demográficos, geográficos o de otro tipo en la información disponible.
- Sin datos de cuantización: no se especifican formatos cuantizados oficiales (GGUF, ONNX cuantizado, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/abdullahg7/AUTOPS-yolo_models
- Repositorio de la aplicación AUTOPS: https://github.com/AbdullahG7/AUTOPS
- Dataset CarDD: https://cardd-ustc.github.io
- Framework Ultralytics: https://github.com/ultralytics/ultralytics
