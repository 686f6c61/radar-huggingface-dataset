# 10vro/yugioh-card-finder

## Resumen

`10vro/yugioh-card-finder` es un modelo de deteccion de puntos clave (keypoint detection) basado en YOLO11s-pose, entrenado especificamente para localizar cartas Yu-Gi-Oh! en fotografias y devolver las cuatro esquinas de cada carta. Lo desarrolla el usuario 10vro y se publica bajo licencia AGPL-3.0 en Hugging Face. Su proposito es servir como primer eslabon de un pipeline de reconocimiento de cartas: detectar cada carta y sus esquinas para enderezarla mediante una transformacion de perspectiva antes de pasarla a un detector de campos.

El modelo tiene una unica clase (`card`) y predice cuatro keypoints correspondientes a las esquinas de la carta en orientacion vertical: superior izquierda, superior derecha, inferior derecha e inferior izquierda. Se entreno con aproximadamente 3.000 fotografias de cartas Yu-Gi-Oh! publicadas en Reddit, anotadas automaticamente con SAM3. La entrada esperada es una imagen a `imgsz=1024`.

Es relevante porque demuestra un flujo de trabajo completo y reproducible de vision por computador aplicada a un dominio muy concreto (cartas coleccionables), combinando un detector YOLO11-pose de tamano pequeno con anotacion automatica y un modulo posterior de rectificacion geometrica. El modelo se usa en el Space "Yu-Gi-Oh! Card Lens" del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-pose (Ultralytics), deteccion de objetos con keypoints |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, archivo `cards_pose.pt`) |

## Arquitectura y entrenamiento

El modelo es una variante YOLO11s-pose de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa que, ademas de predecir cajas delimitadoras, regresa coordenadas de keypoints por instancia. En este caso se configura con una clase (`card`) y cuatro keypoints por deteccion, correspondientes a las esquinas de la carta en orientacion vertical. La resolucion de inferencia recomendada es `imgsz=1024`, superior a la habitual en YOLO, para preservar la precision de las esquinas en cartas pequenas dentro de la foto.

El entrenamiento se realizo sobre aproximadamente 3.000 fotografias de cartas Yu-Gi-Oh! procedentes de Reddit, anotadas de forma automatica con SAM3 (Segment Anything Model 3). No se especifica en la informacion disponible el numero de epocas, el esquema de aumento de datos ni si hubo una fase de refinamiento manual de las anotaciones. La validacion reportada por el autor durante el entrenamiento es: box mAP50 de 0,961 y mAP50-95 de 0,855; keypoints mAP50 de 0,947 y mAP50-95 de 0,930; precision de caja 0,974 y recall 0,913.

## Capacidades

- Deteccion de cartas Yu-Gi-Oh! en fotografias, con una unica clase `card`.
- Prediccion de cuatro keypoints por carta: esquina superior izquierda, superior derecha, inferior derecha e inferior izquierda (en orientacion vertical).
- Salida de cajas delimitadoras (`boxes.xyxy`) y coordenadas de keypoints (`keypoints.xy`) con sus confianzas.
- Entrada de imagen a resolucion `imgsz=1024` con umbral de confianza configurable (ejemplo con `conf=0.4`).
- Integracion directa con el ecosistema Ultralytics (`YOLO(...).predict(...)`).
- No soporta texto, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Digitalizacion de colecciones de cartas: el modelo detecta todas las cartas presentes en una foto y devuelve sus cuatro esquinas, lo que permite recortar y enderezar cada carta individualmente con `cv2.getPerspectiveTransform` y `cv2.warpPerspective` antes de catalogarla.
- Pipeline de reconocimiento de campos: las esquinas permiten rectificar la carta a 826x1204 px (59x86 mm a 14 px/mm), el formato que espera el detector de campos `10vro/yugioh-card-fields`, encadenando deteccion de carta, rectificacion e identificacion de atributos.
- Aplicacion movil o web de identificacion de cartas: el modelo es lo bastante pequeno (YOLO11s) para ejecutarse en tiempo real sobre fotos de usuario en un Space de Hugging Face o en un backend ligero, como demuestra el Space "Yu-Gi-Oh! Card Lens".
- Creacion de inventarios automaticos: a partir de fotos de colecciones, extraer cajas y esquinas para generar recortes normalizados que alimenten una base de datos de cartas poseidas.
- Control de calidad en escaneo masivo: usar la confianza de los keypoints (por debajo de 0,3 suele indicar esquina oculta) para marcar fotos problematicas y solicitar una nueva captura al usuario.
- Investigacion en vision por computador con dominios especificos: sirve como ejemplo reproducible de anotacion automatica con SAM3 y entrenamiento de YOLO11-pose sobre un dataset de dominio muy acotado.

## Benchmarks y rendimiento

Resultados de validacion reportados por el autor durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Box mAP50 | 0,961 |
| Box mAP50-95 | 0,855 |
| Keypoints mAP50 | 0,947 |
| Keypoints mAP50-95 | 0,930 |
| Box precision | 0,974 |
| Box recall | 0,913 |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un YOLO11s-pose con inferencia a `imgsz=1024`, es un modelo ligero que cabe con holgura en GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-6 GB de VRAM es suficiente en la practica; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: si, previsiblemente en modelos como RTX 3060, RTX 4060, RTX 4090, entre otras; no se aportan mediciones concretas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) aunque no se documenta en la informacion disponible; tambien se usa en un Space de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio autor menciona el detector de campos `10vro/yugioh-card-fields`, que es un modelo complementario (no alternativo) en el pipeline.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10vro/yugioh-card-finder | Keypoint detection (YOLO11s-pose) | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| 10vro/yugioh-card-fields | Deteccion de campos de carta | no disponible | no aplica | no disponible | Hugging Face |

## Limitaciones y advertencias

- Las cartas invertidas (boca abajo) pueden devolver las esquinas en orden incorrecto; el Space asociado comprueba el detector de campos en ambas orientaciones para mitigarlo.
- Las cartas pequenas, borrosas o con reflejos se detectan con menor fiabilidad.
- Cuando la confianza de un keypoint es baja (por debajo de 0,3), la esquina suele estar oculta; en ese caso se recomienda usar la caja delimitadora como alternativa.
- El modelo esta entrenado exclusivamente con cartas Yu-Gi-Oh! y una unica clase; no se garantiza su generalizacion a otras cartas coleccionables u otros dominios.
- La licencia AGPL-3.0 impone obligaciones copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado. Es un caveat importante para uso comercial en produccion.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica a un modelo de vision), pero si existe riesgo de falsos positivos y falsos negativos en condiciones de imagen adversas.
- El repositorio indica un tamano de 0,0 GB y 0 descargas en el momento de la consulta; la informacion sobre versiones y mantenimiento es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10vro/yugioh-card-finder
- Space asociado: https://huggingface.co/spaces/10vro/yugioh-card-lens
- Detector de campos complementario: https://huggingface.co/10vro/yugioh-card-fields
