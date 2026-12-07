# Lindsey-cyber/leaf-trait-readers

## Resumen

Leaf-trait-readers es una colección de tres modelos de visión por computador publicados por Lindsey Ma (usuario Lindsey-cyber) bajo el paraguas del proyecto arborphy/fieldguidevision. No se trata de un modelo de lenguaje, sino de un pipeline de detección y clasificación de rasgos botánicos de hojas a partir de fotografías de campo. Los tres pesos están construidos sobre la familia Ultralytics YOLO26: un detector de hojas (`leaf_det_yolo26s.pt`) y dos clasificadores de rasgos del borde foliar (`leaf_teeth_yolo26s_cls_v2.pt` y `leaf_edge_yolo26s_cls_v2.pt`).

El problema que resuelve es la lectura automática de caracteres morfológicos usados en claves dicotómicas de identificación de plantas. Las etiquetas de rasgo provienen exclusivamente de la guía de campo Go Botany (nivel de especie, sin anotaciones manuales de hojas), y todas las métricas reportadas se calculan sobre especies no vistas durante el entrenamiento, lo que hace los resultados relevantes para generalización real en campo.

Es relevante ahora por dos motivos: emplea la arquitectura YOLO26 (la generación más reciente de Ultralytics) y propone un flujo de trabajo desacoplado detección-then-clasificación que permite sustituir o ampliar lectores de rasgos de forma modular. El repositorio es de tamaño 0.0 GB según Hugging Face, sin descargas ni likes, y la licencia figura como "other", lo que exige revisar los términos antes de cualquier uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 (detector `yolo26s` y clasificador `yolo26s-cls`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch; exportación a otros formatos vía Ultralytics no documentada en la model card) |
| Idiomas soportados | no aplica (visión); etiquetas en inglés (`leaf`, `no`, `yes`, `entire`, `lobed`, `toothed`) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | `.pt` (PyTorch, cargables con `ultralytics.YOLO`) |

Resumen por archivo:

| Archivo | Tarea | Clases | Datos de entrenamiento | Resultado en especies no vistas |
|---|---|---|---|---|
| `leaf_det_yolo26s.pt` | Detección de cada hoja (nivel 1), desde `yolo26s.pt` (COCO) | `leaf` | 3.689 fotos de iNaturalist 2026, 368 especies; cajas de Grounding DINO-base; 20 épocas, 640 px | mAP50 0,875 frente a cajas del teacher, 12 ms/foto |
| `leaf_teeth_yolo26s_cls_v2.pt` | Borde foliar con dientes (nivel 2), desde `yolo26s-cls.pt` (ImageNet) | `no`, `yes` | 2.117 fotos (5.950 recortes de hoja), 304 especies; 10 épocas, 384 px | balanced accuracy 0,82 [0,72-0,90], 40 especies |
| `leaf_edge_yolo26s_cls_v2.pt` | Lector de borde foliar de 3 clases (lobulado gana a dentado, como en la guía) | `entire`, `lobed`, `toothed` | 2.146 fotos, 262 especies | balanced accuracy 0,825 [0,72-0,90], 37 especies |

## Arquitectura y entrenamiento

Los tres modelos pertenecen a la familia YOLO26 de Ultralytics, una arquitectura de detección y clasificación de objetos de una sola etapa. El detector parte de pesos preentrenados en COCO (`yolo26s.pt`) y se ajusta con 3.689 fotografías de iNaturalist 2026 que cubren 368 especies; las cajas de anotación no son manuales, sino que se generan con Grounding DINO-base, actuando este como modelo teacher. El entrenamiento se realizó durante 20 épocas a 640 píxeles de resolución.

Los dos clasificadores parten de pesos preentrenados en ImageNet (`yolo26s-cls.pt`) y se ajustan sobre recortes de hoja: 2.117 fotos y 5.950 recortes en el caso de `leaf_teeth`, y 2.146 fotos en el caso de `leaf_edge`, ambos a 384 píxeles y 10 épocas. La innovación metodológica destacable es el uso de etiquetas derivadas de una guía de campo (Go Botany) en lugar de anotación manual, y la evaluación exclusiva sobre especies no vistas en entrenamiento. La regla de decisión del lector de tres clases replica la jerarquía de la guía: si hay lobulado, prevalece sobre dentado. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en modelos de visión.

## Capacidades

- Detección de hojas individuales en fotografías de campo, con salida de cajas delimitadoras y confianza por caja.
- Clasificación binaria de presencia de dientes en el borde foliar (`no`/`yes`).
- Clasificación ternaria del tipo de borde foliar (`entire`, `lobed`, `toothed`) con prioridad de lobulado sobre dentado.
- Lectura de rasgos botánicos a nivel de especie a partir de imágenes, sin etiquetas manuales de hoja.
- Generalización a especies no vistas, con métricas reportadas fuera del conjunto de entrenamiento.
- Integración con el ecosistema Ultralytics (predicción, exportación y despliegue estándar de la librería).
- Integración con el servicio arq-api mediante variables de entorno (`FGV_LEAF_DETECTOR`, `FGV_TRAIT_READER_LEAF_EDGE_HAS_TEETH`) y el módulo `fieldvision/trait_expansion.py`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un pipeline puramente perceptivo.

## Casos de uso

- Identificación asistida de plantas en campo: el detector localiza cada hoja en la foto y el clasificador de borde aporta un rasgo morfológico que alimenta una clave dicotómica; es adecuado porque las métricas se han medido sobre especies no vistas, que es la situación real del usuario.
- Digitalización de herbarios y colecciones: procesar lotes de fotografías para extraer recortes de hoja y etiquetas de borde, reduciendo la anotación manual previa a la revisión experta.
- Aplicaciones móviles de botánica ciudadana: el detector a 640 px y 12 ms por foto permite inferencia interactiva en servidor; el clasificador a 384 px es ligero para el recorte ya localizado.
- Investigación en fenotipado vegetal: usar los rasgos leídos como variables de entrada en estudios de morfología foliar a escala de paisaje, con la ventaja de que las etiquetas siguen una fuente estandarizada (Go Botany).
- Control de calidad de datasets botánicos: detectar hojas mal recortadas o imágenes sin hojas válidas (descartando cajas mayores del 25 % de la foto, según la model card) antes de alimentar otros modelos.
- Extensión modular de lectores de rasgos: el diseño detección-then-clasificación permite añadir nuevos clasificadores de rasgo (por ejemplo, forma del ápice o margen) reutilizando el mismo detector y el mismo esquema de integración en arq-api.
- Docencia y divulgación: demostraciones de visión por computador aplicada a botánica con un pipeline reproducible y pesos públicos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los siguientes, medidos sobre especies no vistas en entrenamiento:

| Modelo | Métrica | Valor | Conjunto de evaluación |
|---|---|---|---|
| `leaf_det_yolo26s.pt` | mAP50 frente a cajas del teacher | 0,875 | Especies no vistas |
| `leaf_det_yolo26s.pt` | Latencia | 12 ms/foto | No especificado el hardware |
| `leaf_teeth_yolo26s_cls_v2.pt` | Balanced accuracy | 0,82 (IC 0,72-0,90) | 40 especies no vistas |
| `leaf_edge_yolo26s_cls_v2.pt` | Balanced accuracy | 0,825 (IC 0,72-0,90) | 37 especies no vistas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros detectores o clasificadores botánicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamaño de la variante `s` de YOLO26 y las resoluciones de entrada (640 px en detección, 384 px en clasificación), es razonable esperar un consumo moderado, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible. La latencia de 12 ms/foto del detector sugiere una GPU de gama media o superior, sin que se especifique el modelo empleado en la medición.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño de la variante `s`, pero no se confirma en la documentación.
- Opciones de despliegue: la librería Ultralytics (`ultralytics.YOLO`) es la vía documentada; el resto de opciones (exportación a ONNX, TensorRT, OpenVINO, TFLite) no se detallan en la model card, aunque son habituales en el ecosistema Ultralytics.
- Latencia y throughput: 12 ms por foto para el detector según la model card; no se reporta throughput ni latencia para los clasificadores.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas en la información proporcionada. Como referencia de categoría, los tres modelos se sitúan en la familia Ultralytics YOLO26 en variante `s`, pero no se aportan datos frente a alternativas como YOLOv8, YOLO11, Detectron2 o clasificadores botánicos específicos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `leaf_det_yolo26s.pt` | no disponible | no aplica | mAP50 0,875 (especies no vistas) | other | Hugging Face |
| `leaf_teeth_yolo26s_cls_v2.pt` | no disponible | no aplica | balanced accuracy 0,82 | other | Hugging Face |
| `leaf_edge_yolo26s_cls_v2.pt` | no disponible | no aplica | balanced accuracy 0,825 | other | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere contactar con el autor o revisar el repositorio arborphy/fieldguidevision antes de desplegar.
- Sesgos de dominio: el entrenamiento usa iNaturalist 2026 y etiquetas de Go Botany, lo que puede introducir sesgo geográfico y taxonómico hacia la flora cubierta por esa guía.
- Calidad de las cajas: las anotaciones del detector provienen de Grounding DINO-base, no de anotación humana; los errores del teacher pueden propagarse al detector.
- Riesgo de falsos positivos y negativos en el clasificador: los intervalos de confianza son amplios (0,72-0,90), lo que indica incertidumbre considerable en especies no vistas.
- Dependencia de la calidad de la foto: la model card recomienda descartar cajas mayores del 25 % de la foto, lo que sugiere sensibilidad a encuadres y escalas.
- Cobertura limitada: el detector se ha entrenado con 368 especies y los clasificadores con 262-304; especies fuera de ese rango pueden degradar el rendimiento.
- Sin soporte de lenguaje natural ni multilingüe: las etiquetas de salida están en inglés y no hay interfaz conversacional.
- Sin datos de benchmarks estándar ni de hardware: no es posible estimar coste de despliegue a partir de la documentación publicada.
- Repositorio sin descargas ni likes y de tamaño 0.0 GB reportado: conviene verificar la integridad de los pesos con los hashes SHA-256 incluidos en la model card antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Lindsey-cyber/leaf-trait-readers
- Repositorio de código y experimentos: arborphy/fieldguidevision, directorio `botanical-computer-vision/trait_kg/` (S10, S16)
- Módulo de integración: `fieldvision/trait_expansion.py` dentro de arq-api
- Guía de campo de referencia: Go Botany
- Dataset de imágenes: iNaturalist 2026
- Modelo teacher de anotación: Grounding DINO-base
- Librería de inferencia: Ultralytics (YOLO26)
