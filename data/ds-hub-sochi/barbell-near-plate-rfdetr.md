# ds-hub-sochi/barbell-near-plate-rfdetr

## Resumen

RF-DETR para el disco cercano de la barra es un detector de objetos especializado en localizar la cara frontal del disco de una barra de halterofilia que queda mas proximo a la camara lateral. Lo desarrolla el usuario ds-hub-sochi y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema muy concreto de vision por computador aplicada al deporte: proporcionar la posicion 2D del disco en cada fotograma para alimentar un tracker de seguimiento de la barra durante el levantamiento.

Tecnicamente es un fine-tuning de RF-DETR Medium, la arquitectura de deteccion basada en transformer (DETR) con backbone DINOv2 desarrollada por Roboflow, inicializada desde los pesos preentrenados de esa variante. El autor exporta tres modelos ONNX con resoluciones de entrada distintas (1280, 320 y 576 pixeles) para cubrir tres modos de operacion: busqueda en fotograma completo, seguimiento sobre recorte y re-busqueda cuando el tracker pierde la observacion. El repositorio ocupa 0,4 GB e incluye pesos en formato ONNX listos para ONNX Runtime y TensorRT.

La relevancia es de nicho pero clara para quien construye analitica de halterofilia: el autor publica una comparativa medida sobre un conjunto de regresion de 12 videos y 3101 fotogramas consecutivos que muestra mejoras frente a una linea base YOLO en continuidad de track y error de centro, con latencias P95 por debajo de 9 ms en busqueda completa sobre una H100 con TensorRT FP16. No es un modelo de lenguaje ni un modelo generativo: es un detector de cajas delimitadoras para un unico objeto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer DETR con backbone DINOv2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 en TensorRT; exportaciones ONNX en precision original, cuantizacion adicional no documentada |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres exportaciones: plate_1280.onnx, plate_320.onnx, plate_retry_576.onnx) y cache TensorRT generado en el primer arranque |
| Resoluciones de entrada | 1280x1280 (busqueda completa), 320x320 (seguimiento sobre recorte), 576x576 (re-busqueda) |
| Tamano del repositorio | 0,4 GB |
| Libreria | rfdetr 1.12.1 |
| Requisitos de entorno | Python 3.10+, OpenCV, ONNX Runtime; TensorRT 10 y ONNX Runtime GPU para aceleracion NVIDIA |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Medium, un detector de la familia DETR que combina un backbone DINOv2 con un decoder transformer y prediccion de conjuntos (set prediction) sin necesidad de anchors ni de supresion no maxima. Sobre esa base, el autor realiza un fine-tuning especifico para la tarea de localizar la cara frontal del disco cercano a la camara lateral. La model card indica que la inicializacion fue RF-DETR Medium y que para la anotacion automatica de la barra de trabajo se emplearon cajas de referencia generadas por un VLM y SAM 3.1 de Meta, lo que sugiere un pipeline de etiquetado semiautomatico con segmentacion asistida.

No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de aumento de datos o ajuste fino adicional. El autor describe el modelo como "los pesos de un experimento SAM3 v3 completado" y menciona que un experimento con 10000 fotogramas nuevos esta en fase piloto de anotacion, por lo que el conjunto de entrenamiento actual es acotado y el modelo debe considerarse una version de investigacion mas que un detector validado en produccion. La innovacion practica no esta en la arquitectura sino en el diseno de tres exportaciones ONNX con resoluciones distintas que permiten alternar entre busqueda global y seguimiento local segun el estado del tracker, reduciendo el coste computacional del seguimiento continuo.

## Capacidades

- Deteccion de la cara frontal del disco cercano de una barra de halterofilia en imagenes RGB.
- Salida de cajas delimitadoras en coordenadas xyxy y puntuacion de confianza por deteccion.
- Tres modos de inferencia: busqueda en fotograma completo a 1280 px, seguimiento sobre recorte a 320 px y re-busqueda en fotograma completo a 576 px.
- Integracion con un tracker externo: las coordenadas del modo recorte son relativas al recorte y deben desplazarse sumando el origen de la ventana.
- Estimacion del centro 2D del disco como punto medio de los bordes de la caja.
- Exportacion ONNX y ejecucion acelerada con TensorRT FP16 en GPU NVIDIA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual mono-clase.

## Casos de uso

- Seguimiento de trayectoria de la barra en entrenamiento de halterofilia: el detector alimenta un tracker fotograma a fotograma con la posicion del disco cercano, permitiendo reconstruir la curva de desplazamiento vertical y horizontal del levantamiento. El modo de seguimiento a 320 px mantiene latencias P95 de 2,22 ms en H100.
- Analisis tecnico automatizado de arrancada y dos tiempos: a partir de la trayectoria extraida se pueden calcular velocidad, aceleracion y desviacion respecto a patrones de referencia, util para entrenadores que revisan series completas de un atleta.
- Control de calidad de video de competicion: el re-busqueda a 576 px permite recuperar la deteccion cuando el tracker pierde el objeto por oclusion o desenfoque de movimiento, reduciendo los cortes de track de 14 a 8 frente a la linea base YOLO en el conjunto de regresion del autor.
- Vision por computador embebida en gimnasio: al ser un modelo de deteccion de un solo objeto con exportaciones ONNX ligeras, puede desplegarse en un mini-PC con GPU de consumo para procesar en directo el video de una camara lateral fija.
- Generacion de datasets anotados para otros modelos: las cajas producidas sirven como pseudoetiquetas para entrenar detectores mas genericos de material de halterofilia, dado el pipeline de anotacion automatica descrito por el autor.
- Investigacion en deteccion DETR aplicada a deporte: el modelo y su comparativa con YOLO sirven como referencia reproducible para estudiar el comportamiento de RF-DETR en dominios con un unico objeto y movimiento rapido.
- Sincronizacion de multiples camaras: la estimacion del centro 2D del disco permite alinear vistas laterales y frontales de un mismo levantamiento para analisis biomecanico.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de regresion de 12 videos, 3101 fotogramas consecutivos y 583 fotogramas con etiqueta SAM, medidos en una H100 con batch=1 y TensorRT FP16:

| Metrica | YOLO | RF-DETR con re-busqueda |
|---|---:|---:|
| Fallos en fotogramas etiquetados | 6 | 6 |
| Cortes de track | 14 | 8 |
| Error medio de centro (px) | 1,71 | 1,05 |
| Error de centro P95 (px) | 4,41 | 3,87 |
| Busqueda en fotograma completo P95 (ms) | 11,59 | 8,78 |
| Seguimiento P95 (ms) | 2,42 | 2,22 |

No se han publicado resultados de benchmarks estandar (COCO, LVIS u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repositorio (0,4 GB para tres exportaciones ONNX) y la resolucion de entrada, se espera un consumo moderado, aunque el dato no esta confirmado.
- GPU recomendadas: NVIDIA H100 para las cifras publicadas; cualquier GPU NVIDIA compatible con CUDA y TensorRT 10 para aceleracion; el modelo tambien funciona con ONNX Runtime en CPU, con latencias no documentadas.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo, aunque TensorRT 10 es compatible con arquitecturas Ampere y Ada; faltan mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) y TensorRT 10 con ONNX Runtime GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: P95 de 8,78 ms para busqueda completa y 2,22 ms para seguimiento en H100 con TensorRT FP16 y batch=1, segun el autor.
- El primer arranque con TensorRT genera una cache especifica para el dispositivo, lo que anade un paso de compilacion inicial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR para disco cercano (este modelo) | Detector DETR especializado | no disponible | Imagen 1280/576/320 px | Apache 2.0 | Hugging Face, ONNX |
| RF-DETR Medium (base de Roboflow) | Detector DETR generico | no disponible | Imagen, resolucion configurable | Apache 2.0 | Hugging Face, Roboflow |
| Linea base YOLO del autor | Detector CNN | no disponible | Imagen | no disponible | usada solo como referencia interna |
| SAM 3.1 de Meta | Segmentacion promptable | no disponible | Imagen | no disponible en la informacion | usada para anotacion automatica |

La comparativa publica disponible se limita a la linea base YOLO del propio autor, sin identificar la variante concreta ni su version. No hay datos que permitan comparar con otros detectores especializados de halterofilia.

## Limitaciones y advertencias

- Modelo de un solo objeto y una sola clase: no detecta personas, discos lejanos ni otros elementos de la escena.
- Entrenado para una camara lateral fija; el rendimiento en otros angulos, iluminaciones o tipos de disco no esta validado.
- El autor advierte de que el conjunto de validacion es el mismo sobre el que se ajusto el re-busqueda, y que falta un test independiente en otras instalaciones. Riesgo de sobreajuste al conjunto de regresion.
- El experimento con 10000 fotogramas nuevos esta en fase piloto de anotacion, por lo que la cobertura del dominio es limitada.
- Riesgo de alucinacion en el sentido de detecciones falsas positivas en escenas sin barra o con discos parcialmente ocultos; no se documentan umbrales de confianza recomendados.
- Las coordenadas del modo recorte son relativas al recorte; un uso incorrecto sin sumar el origen de la ventana produce errores de posicion.
- No se documentan sesgos demograficos ni de another tipo porque el modelo no procesa personas, pero si puede heredar sesgos del dataset de anotacion automatica con VLM y SAM.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de rendimiento en produccion ni soporte.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ds-hub-sochi/barbell-near-plate-rfdetr
- RF-DETR (Roboflow), repositorio y documentacion de la arquitectura base: no disponible en la informacion proporcionada
- SAM 3.1 de Meta, usado para anotacion automatica: no disponible en la informacion proporcionada
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
