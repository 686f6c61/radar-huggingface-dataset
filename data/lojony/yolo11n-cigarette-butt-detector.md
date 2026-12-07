# lojony/yolo11n-cigarette-butt-detector

## Resumen

El modelo `yolo11n-cigarette-butt-detector` es un detector de objetos pequeno, desarrollado por el usuario lojony, especializado en localizar colillas de cigarro sobre el pavimento urbano en fotografias de alta resolucion. Forma parte de un proyecto abierto orientado a construir un robot recolector de residuos de colillas, por lo que la velocidad de inferencia ha sido un criterio de diseno central. Se basa en la arquitectura YOLO11n de Ultralytics, con 2,6 millones de parametros, elegida frente a la variante YOLO11s por su menor coste computacional.

El modelo no procesa la imagen completa reducida a 640 px, sino que aplica un esquema de teselado: corta la fotografia original en baldosas de 640 px con un paso de 384 px y fusiona las cajas resultantes mediante NMS. Este enfoque es imprescindible porque, al reescalar una foto de 4000x1800 px a 640 px, las colillas quedarian de apenas unos pixeles y el detector las perderia. El modelo se distribuye en formato ONNX y se integra mediante la libreria `ultralytics`.

Su relevancia actual radica en que demuestra un flujo completo y reproducible de deteccion de residuos de clase muy fina con un modelo de escala "nano", incluyendo evaluacion con intervalos de confianza, validacion cruzada de 5 pliegues y comparacion con alternativas como YOLO11s y el modelo zero-shot OWLv2. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`yolo11n-cigarette-butts.onnx`) |
| Entrada | Imagenes de al menos 640 px por lado; teselado 640 px con paso 384 px |
| Pipeline | object-detection |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

YOLO11n es un detector de objetos de una etapa con backbone y cabeza de deteccion caracteristicos de la familia YOLO11 de Ultralytics. El modelo parte de pesos preentrenados en COCO y se ajusta fino durante 100 epocas con la receta `06-cv-yolo11n.json` del repositorio del autor, usando Ultralytics 8.4.184 y aumentacion por defecto, conservando la ultima epoca.

Los datos de entrenamiento consisten en 87 fotografias con 217 colillas etiquetadas, capturadas con un telefono en Valencia (Espana) en una unica sesion el 2026-10-01. Las fotos se cortan en baldosas de 640 px cada 384 px, y una colilla cuenta en una baldosa cuando al menos el 80 % de su area queda dentro. La receta incluye tres decisiones destacables: las cajas sobre las que el anotador tenia dudas se pintan en gris, el 10 % de las baldosas de entrenamiento no contienen ninguna colilla, y se anaden baldosas adicionales centradas en falsos positivos rechazados por el anotador (hojas, papel, piedras). No se menciona uso de RLHF ni DPO, algo esperable en un detector de vision.

## Capacidades

- Deteccion de colillas de cigarro sobre pavimento urbano en fotografias de alta resolucion (4000x1800 px).
- Deteccion sobre objetos de 25 a 254 px de longitud en la foto original (el 90 % entre 35 y 170 px).
- Inferencia por teselado con fusion de cajas mediante NMS (IoU 0,3) para no perder objetos pequenos.
- Umbral de confianza configurable (`conf`), con curva de compromiso recall/falsos positivos documentada.
- Ejecucion en CPU de portatil: 2,1 s por foto de 4000x1800 px (50 baldosas) en un i5-1145G7.
- Exportacion a ONNX para despliegue ligero.
- Demo web que se ejecuta en el navegador del usuario, sin subir las fotos a un servidor.
- No cubre puros ni cigarros; el alcance son exclusivamente colillas de cigarro.

## Casos de uso

- Robot recolector de colillas: el modelo se ejecuta sobre las imagenes de la camara del robot para localizar residuos y guiar la recogida; su bajo coste (322 GFLOPs por foto) y su velocidad en CPU lo acercan al requisito de tiempo real sobre hardware embebido.
- Cartografiado de residuos en aceras: procesar lotes de fotografias de una ruta urbana para generar mapas de densidad de colillas por tramo de calle y priorizar la limpieza municipal.
- Auditoria de limpieza viaria: comparar la deteccion antes y despues de una intervencion de limpieza en las mismas ubicaciones para medir su eficacia de forma cuantitativa.
- Investigacion sobre littering: obtener conteos automatizados de colillas en estudios de comportamiento o de eficacia de campanas de concienciacion.
- Prototipado de vision para robotica: servir como base preentrenada para detectar otros residuos pequenos (envoltorios, tapones) reajustando el modelo con un dataset propio.
- Demo interactiva y divulgacion: la demo web permite a cualquier persona probar el detector en su navegador sin instalar nada, util para talleres o presentaciones del proyecto.
- Filtro de calidad en pipelines de anotacion: usar el modelo para preetiquetar colillas en nuevas fotos y reducir el trabajo manual, revisando despues las detecciones.

## Benchmarks y rendimiento

Evaluacion sobre 19 fotos de validacion (43 colillas) y 19 fotos de test (29 colillas), etiquetadas sin sugerencias del detector y nunca usadas en entrenamiento. Una colilla se considera encontrada si el centro de una deteccion cae dentro de su caja o si las cajas se solapan con IoU >= 0,3.

| Metrica | Resultado |
|---|---|
| Recall en validacion, umbral 0,25 | 81,4 % (35 de 43; IC 95 %: 67,4-90,3 %) |
| Falsos positivos por foto en validacion, umbral 0,25 | 0,74 (IC 95 %: 0,37-1,16) |
| Falsos positivos por foto con recall del 72 % / 81 % / 86 % | 0,00 / 0,37 / 1,95 |
| Recall maximo alcanzado | 88,4 % |
| Recall en test, umbral 0,25 | 75,9 % (22 de 29; IC 95 %: 57,9-87,8 %) |
| Falsos positivos por foto en test, umbral 0,25 | 1,37 (IC 95 %: 0,63-2,21) |
| Validacion cruzada de 5 pliegues (106 fotos, 260 colillas), umbral 0,25 | recall 81,9 % (76,8-86,1 %), 1,01 falsos positivos por foto (0,77-1,22) |
| Tiempo por foto 4000x1800 (50 baldosas) en CPU de portatil i5-1145G7 | 2,1 s |
| Computo por foto | 322 GFLOPs |

Comparativa en las mismas 19 fotos de validacion:

| Modelo | Recall | Falsos positivos por foto | Tiempo por foto |
|---|---|---|---|
| YOLO11n (este modelo) | 81,4 % | 0,74 | 2,1 s |
| YOLO11s entrenado igual | 83,7 % | 0,84 | 6,5 s |
| OWLv2 zero-shot | 97,7 % | 7,3 | 119 s |

El autor advierte que una colilla equivale a unos 2 puntos de recall en validacion y unos 3,5 en test, por lo que las diferencias pequenas entre modelos deben interpretarse como ruido; los intervalos de validacion y test se solapan.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,6 M de parametros y entrada de 640x640, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes de fotos conviene una RTX 4090, A100 o H100, aunque el modelo esta pensado para ejecutarse en CPU.
- CPU: funciona en CPU de portatil; 2,1 s por foto de 4000x1800 px en un i5-1145G7.
- Cabe en GPU consumer: si, sin problemas, incluidas GPUs de gama baja.
- Despliegue: formato ONNX cargado mediante `ultralytics` (`YOLO(...)`), con posibilidad de usar ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 2,1 s por foto de 4000x1800 px en CPU; el tiempo en GPU no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Recall (19 fotos) | Falsos positivos/foto | Tiempo/foto | Licencia |
|---|---|---|---|---|---|---|
| YOLO11n cigarette-butt (este) | 2,6 M | Detector supervisado, teselado | 81,4 % | 0,74 | 2,1 s (CPU) | AGPL-3.0 |
| YOLO11s entrenado igual | no disponible en la informacion | Detector supervisado, teselado | 83,7 % | 0,84 | 6,5 s | AGPL-3.0 (Ultralytics) |
| OWLv2 zero-shot | no disponible en la informacion | Detector abierto texto-imagen | 97,7 % | 7,3 | 119 s | no disponible en la informacion |

## Limitaciones y advertencias

- Una sola sesion de captura: un telefono, una zona de una ciudad, luz de dia y sin lluvia. Las fotos de validacion proceden del mismo paseo que las de entrenamiento, separadas por tiempo y no por ubicacion; el rendimiento en lugares nuevos no esta medido y probablemente sera inferior.
- No es una camara de robot: las fotos son de telefono; el sensor del robot, el desenfoque de movimiento y otras condiciones no estan cubiertos.
- Alcance limitado a colillas de cigarro; puros y cigarros quedan fuera.
- Requiere teselado: reducir la foto completa a 640 px hace que el modelo pierda las colillas. Debe usarse el esquema de 640 px con paso 384 px.
- La foto debe tener al menos 640 px por lado.
- Bajar el umbral de confianza aumenta los falsos positivos; la curva recall/falsos positivos esta documentada.
- Dataset de entrenamiento muy pequeno (87 fotos, 217 colillas) y con etiquetas que han cambiado ligeramente despues del entrenamiento.
- Licencia AGPL-3.0: impone obligaciones de liberacion del codigo derivado en servicios en red; conviene revisarla antes de un uso comercial propietario.
- Riesgo de falsos positivos sobre objetos visualmente similares (hojas, papel, piedras), mitigado parcialmente con baldosas de ejemplo negativo en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lojony/yolo11n-cigarette-butt-detector
- Dataset: https://huggingface.co/datasets/lojony/cigarette-litter-street-photos
- Codigo, notebooks de entrenamiento y evaluacion: https://github.com/lorinc/litter-detection-pipeline
- Receta de entrenamiento: https://github.com/lorinc/litter-detection-pipeline/blob/main/pipeline/recipes/06-cv-yolo11n.json
- Demo web: https://lorinc.github.io/litter-detection-pipeline/web_demo/
- Curva interactiva recall/falsos positivos: https://lorinc.github.io/litter-detection-pipeline/docs/recall-fp-curve.html
- Dataset en Kaggle: https://www.kaggle.com/datasets/lorinc/butt-field-2026-10-01
