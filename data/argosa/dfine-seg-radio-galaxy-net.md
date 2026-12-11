# ArgoSA/dfine-seg-radio-galaxy-net

## Resumen

D-FINE-seg para galaxias de radio y sus anfitrionas infrarrojas es un modelo de deteccion de objetos con estimacion de keypoints, desarrollado por ArgoSA y publicado bajo licencia Apache 2.0. Resuelve una tarea astronomica concreta sobre recortes del sondeo piloto EMU: localizar cada galaxia de radio extendida mediante una caja delimitadora, clasificar su morfologia en una de cuatro categorias (FR-I, FR-II, FR-X o R) y localizar su galaxia anfitriona en el infrarrojo mediante un unico keypoint. Se distribuye en dos variantes, S (13,4 M de parametros) y M (22,8 M de parametros), ambas inicializadas desde deteccion COCO y entrenadas sobre el conjunto de datos RadioGalaxyNET.

El modelo se apoya en la arquitectura D-FINE-seg, una evolucion de la familia DETR con refinamiento de cajas, y se distribuye en formato PyTorch (`.pt`) a traves de la libreria `dfine-seg`. Su relevancia actual radica en que mejora de forma sustancial los mejores resultados publicados hasta la fecha en esta tarea: 67,2-68,0 de box AP frente a los 54,5 de Gal-YOLOv8, y 70,4-71,1 de host AP frente a los 48,1 de Gal-DINO, con latencias de 1,9-2,4 ms en TensorRT fp16 sobre una RTX 5070 Ti.

La entrada es muy especifica: PNG de 450 x 450 px a 2"/px centrados en la anfitriona, con los canales empaquetados de una forma particular (R = WISE W1, B y G = bytes alto y bajo de la senal de radio). El modelo esta pensado para astronomos e investigadores que trabajen con datos de EMU-PS1 a 944 MHz y WISE W1, no como un detector generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-seg (familia DETR con refinamiento de cajas; deteccion + keypoint) |
| Parametros totales | 13,4 M (S) / 22,8 M (M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 (TensorRT); no se documentan otras |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); exportacion a TensorRT documentada |
| Entrada | PNG 450 x 450 px a 2"/px, upsampled interno a 640 px |
| Clases | FR-II, FR-I, FR-X, R (ids 1-4 de RadioGalaxyNET) |
| Salida | cajas, scores, etiquetas de clase y un keypoint de anfitriona por deteccion |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

D-FINE-seg es un detector de la familia DETR con un modulo de refinamiento de cajas que predice simultaneamente cajas delimitadoras y keypoints. El modelo se inicializa desde pesos de deteccion COCO y se entrena con entrada de 640 px durante 75 epocas, seleccionando la mejor epoca sobre el split de validacion. La aumentacion se limita a volteos horizontales y verticales y rotaciones de 90 grados, sin aumentacion fotometrica, algo coherente con el empaquetado de la senal de radio en dos canales (cualquier cambio de brillo o contraste corrompe el valor). La perdida de keypoints usa el OKS con sigma = 0,107, el mismo criterio que el codigo de evaluacion de Gal-DINO.

El entrenamiento se realizo sobre RadioGalaxyNET, con aproximadamente 2.000 imagenes de entrenamiento y un split de test de 420 imagenes con 611 fuentes. La tarea combina tres subtareas en una sola pasada: deteccion de la galaxia de radio, clasificacion morfologica en cuatro clases y localizacion de la anfitriona infrarroja. No se documenta en la informacion disponible el numero exacto de tokens ni detalles adicionales sobre el dataset mas alla de su procedencia (EMU-PS1 a 944 MHz y WISE W1).

## Capacidades

- Deteccion de galaxias de radio extendidas en recortes de EMU-PS1, devolviendo cajas delimitadoras con score de confianza.
- Clasificacion morfologica en cuatro categorias: FR-I, FR-II, FR-X y R.
- Localizacion de la galaxia anfitriona infrarroja mediante un keypoint unico por deteccion.
- Inferencia en una sola pasada end-to-end (deteccion + clasificacion + keypoint).
- Exportacion a TensorRT fp16 con latencias de 1,9 ms (S) y 2,4 ms (M) por imagen en una RTX 5070 Ti.
- Evaluacion compatible con el protocolo COCO AP@[.5:.95] y OKS sigma = 0,107.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Catalogacion automatizada de galaxias de radio en el sondeo piloto EMU: el modelo procesa recortes de 450 x 450 px y devuelve caja, clase morfologica y posicion de la anfitriona, lo que permite generar catalogos preliminares a partir de mosaicos EMU-PS1 con una latencia de 2 ms por imagen.
- Identificacion de anfitrionas infrarrojas para estudios de poblaciones: la prediccion del keypoint sobre WISE W1 facilita el cruce con catalogos infrarrojos existentes y reduce el trabajo manual de asignacion.
- Triaje y priorizacion de candidatos: dado que las clases FR-I, FR-II y FR-X son a menudo ambiguas, el modelo sirve como filtro previo para que astronomos revisen solo las detecciones con mayor score, usando el umbral de confianza de 0,75 (M) o 0,77 (S).
- Seleccion de morfologias de interes para seguimiento espectroscopico: las cajas y clases predichas permiten preseleccionar candidatos FR-II o FR-X para observacion de seguimiento con otros instrumentos.
- Control de calidad de recortes centrados en candidatas a anfitriona: el modelo funciona mejor cuando el recorte se centra en la posicion candidata de la anfitriona, por lo que encaja en un pipeline que genere cutouts centrados en fuentes CatWISE y luego puntue cada uno.
- Investigacion reproducible en deteccion astronomica: el codigo de reproduccion y el benchmark publico permiten usar el modelo como linea base frente a Gal-YOLOv8, Gal-DINO, YOLO26-pose o RF-DETR en experimentos comparativos.

## Benchmarks y rendimiento

Resultados sobre el split de test de RadioGalaxyNET (420 imagenes, 611 fuentes), evaluados con el codigo de Gal-DINO (COCO AP@[.5:.95], OKS sigma = 0,107), top 300 detecciones por imagen sin NMS.

| Modelo | Box AP | Box AP50 | Host AP | Host AP50 | Latencia e2e |
|---|---|---|---|---|---|
| D-FINE-seg S (seed 42) | 67,2 | 73,5 | 70,4 | 72,5 | 1,9 ms |
| D-FINE-seg M (seed 42) | 68,0 | 75,0 | 71,1 | 73,3 | 2,4 ms |
| Gal-YOLOv8 (mejor publicado) | 54,5 | no disponible | no disponible | no disponible | no disponible |
| Gal-DINO (mejor publicado) | no disponible | no disponible | 48,1 | no disponible | no disponible |

Medias de 3 semillas: 66,4 ± 0,7 de box AP y 70,9 ± 0,4 de host AP para S; 67,1 ± 1,0 de box AP y 72,4 ± 1,2 de host AP para M. Con NMS a IoU 0,7 el AP baja 5-10 puntos en todos los modelos; para M queda en 58,5 de box AP y 62,7 de host AP (media de 3 semillas). El remuestreo de las imagenes de test mueve el AP unos 2 puntos. A los umbrales de confianza recomendados (0,75 para M y 0,77 para S), los modelos identifican el 71,9 % (S) y el 74,8 % (M) de las 608 fuentes de test cuya anfitriona cae dentro de la imagen.

## Requisitos de hardware

- VRAM estimada: muy baja; con 13,4 M y 22,8 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer con varios GB libres.
- GPU recomendadas: RTX 5070 Ti (referencia medida, 1,9-2,4 ms en TensorRT fp16); cualquier GPU NVIDIA moderna sirve para inferencia.
- Cabe en GPU consumer: si, sin problema, incluidas gamas medias y bajas.
- Opciones de despliegue: libreria `dfine-seg` (version 0.7.0), exportacion a TensorRT fp16; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplican a un modelo de vision de este tipo).
- Latencia: 1,9 ms (S) y 2,4 ms (M) end-to-end, batch 1, TensorRT fp16, RTX 5070 Ti. Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Box AP | Host AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| D-FINE-seg S | 13,4 M | no aplica | 67,2 | 70,4 | Apache 2.0 | Hugging Face |
| D-FINE-seg M | 22,8 M | no aplica | 68,0 | 71,1 | Apache 2.0 | Hugging Face |
| Gal-YOLOv8 | no disponible | no aplica | 54,5 | no disponible | no disponible | publicado |
| Gal-DINO | no disponible | no aplica | no disponible | 48,1 | no disponible | publicado |
| YOLO26-pose | no disponible | no aplica | comparado en repo | comparado en repo | no disponible | no disponible |
| RF-DETR | no disponible | no aplica | comparado en repo | comparado en repo | no disponible | no disponible |

La comparacion completa con YOLO26-pose y RF-DETR esta en el README del repositorio de codigo, no en la model card.

## Limitaciones y advertencias

- Sesgo de centrado: la anfitriona esta en el centro de la imagen en 2.789 de las 2.799 imagenes de RadioGalaxyNET, y el modelo lo ha aprendido. M obtiene unos 76 de host AP en anfitrionas centradas y unos 33 en descentradas; sobre recortes centrados en posiciones CatWISE (0-6 px del centro original), S baja de 82,9 a 76,5 de host AP. Para uso en sondeos, conviene centrar los recortes en las posiciones candidatas en lugar de deslizar una ventana.
- Dominio restringido: entrenado solo con EMU-PS1 a 944 MHz y WISE W1 con el preprocesado descrito. Sobre imagenes de test reconstruidas desde los datos publicos del sondeo, el box AP baja unos 7 puntos (S, media de 3 semillas) y el host AP unos 1,5. Otros sondeos (LoTSS, VLASS, teselas del sondeo principal EMU) y otras resoluciones no estan probados.
- Convencion de cajas: las etiquetas del benchmark estan 1,5 px arriba y a la izquierda de la emision de radio que encierran, y el modelo las reproduce con un error de 0,5 px. Hay que desplazar las cajas predichas +1,5 px en x e y para centrarlas en la emision, por ejemplo antes de convertirlas a coordenadas celestes. Los keypoints de anfitriona no tienen este desfase.
- Ambiguedad de clases: entrenado con cuatro clases sobre unas 2.000 imagenes; FR-I, FR-II y FR-X son a menudo ambiguas. Las clases predichas deben tratarse como candidatas a inspeccionar, no como un catalogo.
- Sensibilidad fotometrica: no se debe alterar brillo ni contraste de la entrada, porque el valor de radio esta repartido entre dos canales y cualquier cambio fotometrico lo corrompe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo solo es valido para la tarea astronomica descrita.

## Enlaces

- Hugging Face: https://huggingface.co/ArgoSA/dfine-seg-radio-galaxy-net
- Paper: https://arxiv.org/abs/2611.29798
- Codigo D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg
- Repositorio de reproduccion y comparativa: https://github.com/ArgoHA/radiogalaxynet-dfine-vs-galdino
- Demo: https://dfine-seg.argoai.space
- RadioGalaxyNET (dataset): https://doi.org/10.1017/pasa.2023.64
- Preprocesado (Gupta et al. 2023): https://doi.org/10.1017/pasa.2023.46
