# lowlevelmalik/ppe-yolo11n

## Resumen

ppe-yolo11n es un modelo de deteccion de objetos YOLO11 Nano afinado por el usuario lowlevelmalik para la deteccion de equipos de proteccion individual (EPI) en entornos de construccion. Parte del checkpoint preentrenado yolo11n.pt de Ultralytics (entrenado sobre COCO) y se especializa en 12 clases relacionadas con seguridad laboral: casco, guantes, chaleco, botas, gafas, persona, asi como las variantes negativas no_helmet, no_goggle, no_gloves, no_boots, no_vest y la clase forklift.

El modelo resuelve un problema concreto de vision artificial industrial: detectar si un trabajador lleva puesto el EPI obligatorio y, ademas, detectar de forma explicita las ausencias (clases no_*), lo que permite construir sistemas de alerta en obra sin necesidad de inferir la negacion a partir de la ausencia de detecciones positivas. Se entrena sobre el dataset Construction-PPE de Ultralytics con solo 720 imagenes de entrenamiento y 30 epocas, lo que lo convierte en un punto de partida ligero mas que en un modelo de produccion.

Su relevancia es la de un artefacto reproducible y de bajo coste: el informe de evaluacion adjunto documenta configuracion, metricas por clase y comparacion con el modelo preentrenado. La licencia AGPL-3.0 y el uso de la libreria ultralytics condicionan fuertemente su explotacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 Nano (detector de objetos de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | no disponible (yolo11n tiene del orden de 2,6 M de parametros segun Ultralytics; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (no declarados por el autor; la libreria ultralytics soporta exportacion a ONNX, TensorRT, OpenVINO, CoreML, TFLite, pero no se confirma en la ficha) |
| Idiomas soportados | no disponible (no aplica a deteccion visual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; la model card menciona best.pt, formato PyTorch de Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un YOLO11 Nano, un detector de objetos de una sola etapa con backbone y cuello convolucionales y cabecera de prediccion densa (anchor-free, con asignacion de etiquetas tipo TAL). Se parte de yolo11n.pt preentrenado en COCO con 80 clases; antes del ajuste fino el modelo detecta personas pero ninguna clase de EPI.

El ajuste fino se realizo sobre el dataset Ultralytics Construction-PPE (CC BY 4.0), con 12 clases y 14.863 cajas en total. El autor creo una particion de test propia moviendo 80 imagenes de entrenamiento (semilla 42), resultando en 720 imagenes de train, 200 de validacion y 80 de test. La configuracion fue: 30 epocas, imagen de 640 px, batch 16, optimizador automatico con lr0=0.01, semilla 42, sobre una Tesla T4, con Ultralytics 8.4.231 y un tiempo de entrenamiento de 11,1 minutos. La mejor epoca por fitness de validacion fue la 29. No se documenta uso de RLHF, DPO ni tecnicas de destilacion; es un ajuste fino supervisado convencional con aumentos de datos por defecto de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes: 12 clases (helmet, gloves, vest, boots, goggles, Person, no_helmet, no_goggle, no_gloves, no_boots, forklift, no_vest).
- Deteccion explicita de ausencia de EPI mediante clases negativas (no_helmet, no_vest, no_gloves, no_boots, no_goggle), lo que simplifica la logica de alerta.
- Deteccion de personas (clase Person heredada del preentrenamiento COCO y refinada).
- Deteccion de maquinaria de obra limitada a la clase forklift.
- Inferencia en tiempo real: 118 FPS en Tesla T4 y 14 FPS en CPU a 640 px y batch 1.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modalidad de texto: es exclusivamente un detector visual.
- No dispone de capacidades multilingues ni de modo thinking.

## Casos de uso

- Monitorizacion de seguridad en obra en tiempo real: el modelo detecta personas y las clases no_* para generar alertas cuando un trabajador aparece sin casco, chaleco o guantes, con 118 FPS en T4 que permiten procesar varios streams de camara.
- Auditoria de cumplimiento de EPI sobre grabaciones: procesar video almacenado para cuantificar tasas de incumplimiento por zona y turno, usando las metricas por clase (por ejemplo, recall de no_helmet de 0,301, que exige umbrales conservadores).
- Control de acceso a zonas peligrosas: combinacion de deteccion de Person con vest y helmet para validar que quien entra en una zona restringida lleva el equipo obligatorio.
- Seguridad en torno a maquinaria: la clase forklift (18 instancias en test, mAP@0.5 de 0,827) permite generar avisos de proximidad entre personas y carretillas.
- Prototipado rapido en borde: al ser un modelo Nano con 14 FPS en CPU, puede desplegarse en dispositivos sin GPU para pruebas de concepto o instalaciones de bajo coste.
- Generacion de datasets y preetiquetado: usar el modelo como anotador automatico para nuevas imagenes de obra, revisando manualmente las clases con peor recall (no_goggle, no_helmet, no_gloves).
- Investigacion y docencia: el informe de evaluacion adjunto, con metricas por clase y comparacion preentrenado vs afinado, sirve como caso de estudio reproducible de ajuste fino en deteccion.

## Benchmarks y rendimiento

Resultados en la particion de test reservada (80 imagenes), segun el autor:

| Metrica | Valor |
|---|---|
| Precision | 0,862 |
| Recall | 0,641 |
| F1-score | 0,735 |
| mAP@0.5 | 0,714 |
| mAP@0.5:0,95 | 0,504 |

Referencia en validacion: mAP@0.5 = 0,749; mAP@0.5:0,95 = 0,531.

Resultados por clase (test):

| Clase | Instancias | Precision | Recall | F1 | mAP@0.5 | mAP@0.5:0,95 |
|---|---|---|---|---|---|---|
| Person | 225 | 0,947 | 0,867 | 0,905 | 0,913 | 0,752 |
| vest | 179 | 0,951 | 0,849 | 0,897 | 0,901 | 0,689 |
| goggles | 56 | 0,887 | 0,893 | 0,890 | 0,896 | 0,590 |
| helmet | 160 | 0,908 | 0,807 | 0,855 | 0,860 | 0,653 |
| forklift | 18 | 0,815 | 0,736 | 0,774 | 0,827 | 0,588 |
| no_boots | 44 | 0,752 | 0,759 | 0,756 | 0,788 | 0,643 |
| gloves | 156 | 0,874 | 0,699 | 0,776 | 0,772 | 0,571 |
| boots | 259 | 0,889 | 0,587 | 0,707 | 0,724 | 0,515 |
| no_vest | 37 | 0,926 | 0,486 | 0,638 | 0,527 | 0,357 |
| no_gloves | 96 | 0,850 | 0,406 | 0,550 | 0,492 | 0,306 |
| no_helmet | 56 | 0,849 | 0,301 | 0,444 | 0,439 | 0,252 |
| no_goggle | 20 | 0,690 | 0,300 | 0,418 | 0,432 | 0,130 |

Comparacion preentrenado vs afinado (mismas imagenes de test, conf >= 0,25, IoU >= 0,5):

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| yolo11n.pt preentrenado (COCO person -> Person) | 0,963 | 0,140 | 0,245 |
| best.pt afinado | 0,890 | 0,721 | 0,797 |

Tiempos de inferencia (imgsz 640, batch 1):

| Hardware | ms/imagen | FPS |
|---|---|---|
| GPU Tesla T4 | 8,5 | 118 |
| CPU | 72,2 | 14 |

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada por el autor; por el tamano de yolo11n es del orden de cientos de MB en FP16, aunque no se confirma en la informacion disponible.
- GPU recomendadas: el autor reporta medidas en Tesla T4 (8,5 ms/imagen, 118 FPS). Cualquier GPU consumer moderna (RTX 3060 o superior) deberia superar ese rendimiento, aunque no hay datos publicados.
- Cabe en GPU consumer: si, al tratarse de un modelo Nano; no se aportan mediciones concretas por modelo de GPU.
- Opciones de despliegue: la libreria declarada es ultralytics (Python). No se confirman en la ficha exportaciones a ONNX, TensorRT, OpenVINO, llama.cpp, vLLM, TGI ni Ollama; estas ultimas no aplican a un detector visual.
- Latencia y throughput: 8,5 ms/imagen en T4 (118 FPS) y 72,2 ms/imagen en CPU (14 FPS), a 640 px y batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppe-yolo11n (este modelo) | no disponible (familia Nano) | imagen 640 px | mAP@0.5 0,714 en test propio (80 imagenes) | AGPL-3.0 | Hugging Face, 0 descargas, 0 likes |
| yolo11n.pt preentrenado (COCO) | no disponible (familia Nano) | imagen 640 px | mAP@0.5 no disponible; en test propio F1 0,245 para Person | AGPL-3.0 | Ultralytics / GitHub |
| Otros detectores de EPI en Hugging Face | no disponible | no disponible | no disponible | variable | no verificado en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con alternativas de la misma categoria; los unicos datos comparables son los del propio preentrenado, incluidos arriba.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (720 imagenes) y solo 30 epocas: riesgo alto de sobreajuste y de baja generalizacion a obras, camaras, iluminacion y equipos distintos de los del dataset original.
- Recall global de 0,641: se pierden aproximadamente un tercio de los objetos reales, lo que es critico en un caso de seguridad laboral.
- Las clases negativas tienen recall muy bajo: no_helmet 0,301, no_goggle 0,300, no_gloves 0,406 y no_vest 0,486. No son fiables como unico mecanismo de alerta de incumplimiento.
- La particion de test se creo moviendo 80 imagenes de entrenamiento, no es una particion oficial del dataset; las metricas pueden no ser representativas.
- No hay informacion sobre sesgos demograficos, de genero, tono de piel ni sobre el desbalance de clases del dataset original.
- Riesgo de falsos positivos y negativos en condiciones de oclusion, movimiento o EPI de colores y formas no vistas en entrenamiento.
- Licencia AGPL-3.0: el uso en servicios de red puede obligar a liberar el codigo fuente; el uso comercial requiere revision legal. Ademas, la libreria ultralytics tambien es AGPL-3.0.
- El modelo no aporta informacion sobre idiomas ni texto; no debe usarse para tareas de NLP.
- Repositorio sin descargas ni likes y creado en 2026-12-09: no hay evidencia de validacion por la comunidad ni mantenimiento posterior.
- No se declaran cuantizaciones ni formatos de exportacion probados, lo que anade incertidumbre al despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlevelmalik/ppe-yolo11n
- Dataset Construction-PPE de Ultralytics: https://docs.ultralytics.com/datasets/detect/construction-ppe/
- Documentacion de YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
