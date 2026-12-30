# LibreYOLO/LibreYOLO26m-pose

## Resumen

LibreYOLO26m-pose es un modelo de estimación de pose humana en tiempo real desarrollado por LibreYOLO, diseñado para detectar personas y localizar los 17 puntos clave del esqueleto COCO sobre entradas de 640 x 640 píxeles. Se trata del modelo de tamano medio (16,69 millones de parámetros) de la familia LibreYOLO26 en su variante de pose, construido como un ajuste fino del detector LibreYOLO26m.

El modelo resuelve la tarea de keypoint detection (detección de puntos clave) con una latencia de 4,98 ms en una GPU NVIDIA T4 y 43,4 GFLOPs, lo que lo situa en el rango de la inferencia en tiempo real para video y aplicaciones embebidas. Su relevancia actual radica en que se distribuye bajo licencia Apache 2.0, con pesos abiertos y una librería propia (libreyolo), y alcanza un mAP de puntos clave de 69,0 en COCO val2017, compitiendo con los modelos YOLO de referencia en el segmento medio.

El modelo se publica en Hugging Face el 24 de diciembre de 2026, con 146 descargas y un tamano de repositorio de 0,1 GB. Los pesos (`LibreYOLO26m-pose.pt`, 68,4 MB) se descargan en el primer uso a través de la librería libreyolo a partir de la versión 1.10.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector de un solo estadio tipo YOLO (LibreYOLO26) con backbone HGNetv2 y cabeza de puntos clave; entrada de 640 x 640 píxeles |
| Parámetros totales | 16,69 M |
| Parámetros activos | No disponible (arquitectura densa, no MoE) |
| Longitud de contexto | No aplica (modelo de visión); ventana de entrada fija de 640 x 640 píxeles |
| Tipos de cuantización | No disponible (solo pesos `.pt` en precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), 68,4 MB; SHA-256 `c3e1209327ad5ac4f9ff65f2e89f68d2a14ece85774dba0443f1e176d94f2e95` |

## Arquitectura y entrenamiento

La arquitectura parte de la familia LibreYOLO26, un detector de un solo estadio con backbone HGNetv2 y una cabeza específica de estimación de pose que predice 17 puntos clave por persona (esquema COCO), además de las cajas delimitadoras correspondientes. El modelo procesa imágenes de 640 x 640 píxeles y se ejecuta con 43,4 GFLOPs. La documentación del autor indica que el modelo deriva por ajuste fino (finetune) del detector LibreYOLO26m.

El entrenamiento se describe en cuatro fases encadenadas: (1) el backbone HGNetv2 parte del checkpoint Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez se inicializa con pesos de ImageNet procedentes de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2, lo que da lugar a LibreYOLO26m-obj365; (3) se ajusta dicho detector sobre COCO train2017, obteniendo LibreYOLO26m; y (4) se reeentrena ese detector para estimación de pose sobre COCO train2017, lo que produce este modelo. La model card no detalla el número total de tokens ni la composición exacta del dataset más allá de las fuentes citadas (Objects365 v2 y COCO train2017), ni indica si se empleó RLHF o DPO (no aplica en visión).

## Capacidades

- Detección de personas con cajas delimitadoras y 17 puntos clave del esqueleto COCO por instancia.
- Estimación de pose en tiempo real con 4,98 ms por imagen en una T4, adecuada para flujos de vídeo.
- Procesamiento de imágenes de 640 x 640 píxeles, lo que la hace apta para domos de vigilancia, cámaras fijas y grabaciones de alta resolución redimensionadas.
- Integración mediante la librería Python libreyolo con una interfaz de alto nivel (`LibreYOLO("LibreYOLO26m-pose.pt")`) y descarga automática de pesos.
- Compatible con guardado de resultados visuales (`save=True`) y con el formato de salida estándar de la librería.
- Soporte de tool calling, agentes y razonamiento multi-step: no aplica/ no disponible (modelo de visión puro).
- Capacidades multilingües: no aplica/ no disponible.

## Casos de uso

- Análisis de vídeo para seguridad laboral: detección de posturas inadecuadas o caídas en entornos industriales. El modelo localiza directamente los 17 puntos clave sobre cada trabajador en cada fotograma, lo que permite calcular ángulos de codo, rodilla y hombro para señalar posturas levanta-cargas antes de que causen lesión, con la latencia de 4,98 ms en T4 como clave para procesar varias cámaras simultáneamente.
- Gimnasios y entrenamiento físico: corrección automática de ejercicios en tiempo real. Un sistema embebido consume el flujo de vídeo y compara los ángulos articulares inferidos del esqueleto con patrones de referencia; el modelo de 16,69 M parámetros es ligero (68,4 MB) y cabe en un mini-PC con GPU integrada, lo que abarata el despliegue en cadena de gimnasios.
- Animación y captura de movimiento de bajo coste: con una o dos webcams se obtienen esqueletos 2D por fotograma que alimentan pipelines de rigging o animación de avatares. El modelo cubre los 17 puntos de COCO, suficientes para detectores de miembro superior e inferior, y permite un flujo en directo sin hardware de captura dedicado.
- Monitorización de pacientes y personas mayores: detección de caídas y análisis de marcha en domicilios. La inferencia de 43,4 GFLOPs se puede ejecutar en un equipo de bajo consumo; el modelo procesa la imagen de la cámara y marca estados de sospecha de caída (postura y trayectoria) que un sistema de reglas convierte en alertas.
- Control de gestos y deportes de competición: seguimiento de jugadores para estadísticas de trayectoria y pose. Sobre imágenes a 640 x 640, el modelo produce los puntos clave de cada jugador; combinado con el detector general LibreYOLO26m para asociar identidades, se obtienen redes de trayectorias y estadísticas de movimiento.
- Robótica e interacción persona-máquina: un brazo o sistema de seguimiento que necesita la posición del cuerpo del operador. El modelo da la pose 2D y, con calibración de cámara, se proyecta a 3D; su reducida huella de memoria permite ejecutarlo junto a otros módulos de navegación en GPU compartida.
- Auditoría de aforo y comportamiento en transporte público: uso de puntos clave para estimar dirección de la mirada y postura de pie/sentado en estaciones, como señal auxiliar de planificación de capacidad. La salida de 17 keypoints por persona puede agregarse sin grabación de imágenes en claro.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (Keypoint mAP 50:95 sobre COCO val2017):

| Métrica | Dataset | Valor | Verificado |
|---|---|---|---|
| Keypoint mAP 50:95 | COCO val2017 | 69,0 | No |

Tabla comparativa dentro de la familia LibreYOLO26-pose (datos de la model card del autor):

| Modelo | Keypoint mAP 50:95 | Params (M) | FLOPs (G) | T4 (ms) |
|---|---|---|---|---|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, FPS en otros hardwares o mAP de cajas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos son de 68,4 MB, por lo que la huella de memoria es reducida y el cuello de botella es la activación durante el paso de 640 x 640. Con 2 GB de VRAM es razonable albergar el modelo y su salida, aunque la cifra no la publica el autor.
- GPU recomendadas: NVIDIA T4 es la referencia de latencia de la model card (4,98 ms). Por cómputo (43,4 GFLOPs), también cabe en A100, H100, L4, RTX 4090 y GPUs MIG de bajo perfil.
- GPU de consumo: sí, cabe en GPUs de consumo recientes (RTX 3060 o superiores) y previsiblemente en iGPUs y NPUs con soporte ONNX/TensorRT, aunque no hay benchmark publicado para estos casos.
- Opciones de despliegue: librería `libreyolo` (pip install -U libreyolo), exportación a PyTorch; el modelo es `.pt`, y no se documenta conversión a ONNX, TensorRT o OpenVINO en la model card.
- Latencia y throughput: 4,98 ms por imagen en NVIDIA T4 con entrada 640 x 640. El throughput en otras GPUs no está publicado.

## Comparativa con modelos similares

| Modelo | Params (M) | Keypoint mAP 50:95 | Licencia | Disponibilidad |
|---|---|---|---|---|
| LibreYOLO26m-pose | 16,69 | 69,0 | Apache 2.0 | Hugging Face, librería propia |
| LibreYOLO26s-pose | 11,72 | 66,3 | Apache 2.0 | misma familia, HF |
| LibreYOLO26l-pose | 36,28 | 71,1 | Apache 2.0 | misma familia, HF |
| Modelos YOLO-pose de otros ecosistemas | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparativa con modelos de terceros no puede completarse con datos de la información proporcionada; solo se dispone de la tabla interna de la familia LibreYOLO26-pose, que muestra que el modelo medio ocupa el punto de equilibrio entre precisión (69,0 frente a 66,3 del s) y coste (43,4 GFLOPs frente a 99,2 del l).

## Limitaciones y advertencias

- El modelo solo detecta la clase persona y sus 17 puntos clave COCO; no reconoce objetos, animales ni otras clases.
- El entrenamiento se apoya exclusivamente en COCO train2017 tras pasar por Objects365 v2; el sesgo de esos datasets (personas en su mayoría de cuerpo completo, poses fotográficas habituales, iluminación de cámara) se traslada al modelo.
- Riesgo de degradación en oclusiones graves, poses acrobáticas, cuerpos muy recortados o escalas pequeñas; no se publican métricas de error por oclusión.
- No hay información sobre rendimiento en dominios no convencionales (cámaras térmicas, visión nocturna, imágenes médicas).
- No se documenta cuantización ni exportación a formatos de inferencia optimizados; los usuarios que necesiten ONNX/TensorRT deben asumir la conversión por su cuenta.
- El resultado 69,0 está marcado como `verified: false` en el model-index: es un dato declarado por el autor, no reproducido de forma independiente.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia; conviene revisar el archivo NOTICE para las atribuciones a D-FINE y PaddleClas.
- No hay información sobre idiomas porque el modelo no procesa texto; las aplicaciones multilingües deben usar un modelo aparte.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-pose
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del artículo: https://github.com/LibreYOLO/libreyolo26
- Documentación: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint Objects365 de D-FINE: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Modelos de la familia: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose ; https://huggingface.co/LibreYOLO/LibreYOLO26s-pose ; https://huggingface.co/LibreYOLO/LibreYOLO26l-pose ; https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
