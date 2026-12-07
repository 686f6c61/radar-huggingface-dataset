# Ganesh-0509/sih26057-sonar-debris

## Resumen

SIH26057 Sonar Debris Intelligence es un modelo de deteccion de objetos e instancia-segmentacion basado en YOLOv8s-seg, entrenado especificamente para identificar escombros y peligros submarinos en imagenes de sonar de barrido lateral (side-scan sonar). Lo desarrolla Ganesh-0509 en el contexto del Smart India Hackathon 2026, con vinculacion declarada a MoES (Ministry of Earth Sciences) y NIOT (National Institute of Ocean Technology) de la India. El modelo resuelve un problema operativo concreto: la revision manual de miles de fotogramas de sonar en campanas de prospeccion marina, que el autor estima reducible en un 80 por ciento mediante deteccion automatica.

Tecnicamente es una red convolucional YOLOv8s-seg con salida de cajas delimitadoras, mascaras poligonales y puntuaciones de confianza, con entrada de 640x640 pixeles y cinco clases: tuberias (Pipe), pecios (Shipwreck), cilindros (Cylinder), objetos naturales (Natural Object) y aparejos de pesca (Fishing Gear). El repositorio ocupa 0,1 GB y distribuye pesos en formato ONNX (aproximadamente 22 MB), lo que facilita el despliegue en dispositivos de borde como Jetson Nano, Raspberry Pi 4 o Coral Edge TPU.

Su relevancia actual radica en la combinacion de un caso de uso de alto impacto (seguridad de navegacion, integridad de infraestructura offshore, limpieza de aparejos fantasma) con un conjunto de validacion disenado para evitar fuga de datos entre fotogramas de la misma prospeccion, un detalle metodologico poco habitual en modelos de este tipo. La licencia AGPL-3.0 condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-seg (CNN, deteccion de objetos con instancia-segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640 px) |
| Tipos de cuantizacion | ONNX (opset 12); cuantizacion para Edge TPU mencionada, sin detalle de esquemas |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (aproximadamente 22 MB); libreria Ultralytics |
| Entrada | 640x640 px, RGB o escala de grises |
| Clases | 5 (Pipe, Shipwreck, Cylinder, Natural Object, Fishing Gear) |
| Salida | Cajas, mascaras poligonales y confianza |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la variante pequena de YOLOv8 con cabeza de segmentacion (YOLOv8s-seg), una CNN de una sola etapa que produce simultaneamente cajas delimitadoras y mascaras poligonales por instancia. La entrada se normaliza a 640x640 pixeles y el modelo acepta tanto imagenes RGB como en escala de grises, lo que encaja con la naturaleza monocromatica habitual del sonar de barrido lateral. No se especifica el numero de parametros ni la configuracion exacta de la cabeza de segmentacion.

El entrenamiento se realizo sobre 4.450 imagenes procedentes de cinco conjuntos publicos: SeabedObjects-KLSG (1.874 imagenes, Alemania), SubPipe (842, Reino Unido), Marine_PULSE (515, Armada de EE. UU.), GhostVision (3.225, Delaware Bay) y China Offshore SSS-AI (668, China), sumando 11.223 imagenes totales con particiones de entrenamiento (4.450), validacion (901) y test (1.872). La innovacion metodologica destacable es la division por grupos disjuntos por prospeccion, con cero solapamiento de fotogramas entre train y validacion, auditada en un informe de fuga de datos publicado en el repositorio. La aumentacion se limita a transformaciones geometricas (volteo, rotacion, escala) e de intensidad (brillo, contraste), con un maximo de dos aplicaciones por imagen para evitar sobreajuste sintetico. No se documenta uso de RLHF ni de tecnicas de alineacion, algo esperable en un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes de sonar de barrido lateral con cinco clases predefinidas.
- Instancia-segmentacion con mascaras poligonales, no solo cajas delimitadoras.
- Puntuacion de confianza por deteccion, configurable mediante umbral (por ejemplo, conf=0.5).
- Procesamiento de imagenes individuales y de tiras largas de sonar (500x5000 px) en inferencia por fragmentos.
- Exportacion a ONNX para despliegue en dispositivos de borde (Jetson, Raspberry Pi, Coral Edge TPU).
- Integracion con el ecosistema Ultralytics (API `YOLO`, `predict`, `export`).
- Generacion de informes geoespaciales (GeoJSON, PDF) a traves del sistema completo del repositorio, no del modelo en si.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente visual.

## Casos de uso

- Prospeccion marina automatizada: el modelo procesa lotes de imagenes de sonar de barrido lateral y reduce la revision manual de mas de 10.000 fotogramas a unos 2.000 marcados, segun la estimacion del autor, lo que acelera campanas de cartografiado del fondo marino.
- Seguridad de navegacion: deteccion de pecios y cilindros (posible material explosivo) para actualizar cartas nauticas y mantener canales seguros, con la clase Shipwreck alcanzando 0,823 AP50.
- Monitorizacion de integridad de tuberias offshore: la clase Pipe obtiene 0,978 AP50, lo que la hace adecuada para revision automatizada de conducciones submarinas en inspecciones periodicas de operadores energeticos.
- Limpieza de aparejos de pesca fantasma: identificacion de trampas de cangrejo abandonadas (clase Fishing Gear, 0,386 AP50) para planificar operaciones de retirada, con la advertencia de que no cubre redes.
- Despliegue en vehiculos submarinos no tripulados: la exportacion ONNX permite ejecutar inferencia a bordo en Jetson Nano (aproximadamente 1,2 s por imagen) o Coral Edge TPU (aproximadamente 0,3 s), reduciendo la dependencia de enlace de comunicaciones.
- Deteccion de municion sin explosionar (UXO): la clase Cylinder (0,728 AP50) sirve como primer filtro en operaciones de desminado y evaluacion de riesgos en zonas de ejercicios navales.
- Analisis geoespacial en GIS: el sistema asociado genera GeoJSON y PDF georreferenciados que se integran en plataformas SIG para planificacion de dragados y rutas de cable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el conjunto de validacion SIH26057 de 901 imagenes con divisiones sin solapamiento:

| Clase | AP50 | Precision | Recall |
|---|---|---|---|
| Pipe | 0,978 | 0,946 | 0,914 |
| Shipwreck | 0,823 | 0,824 | 0,832 |
| Cylinder | 0,728 | 0,666 | 0,684 |
| Natural Object | 0,539 | 0,499 | 0,568 |
| Fishing Gear | 0,386 | 0,670 | 0,248 |
| Global (mAP50) | 0,691 | 0,721 | 0,649 |

Rendimiento de inferencia declarado: aproximadamente 0,4 s por imagen de 640 px y 4 s por tira de 500x5000 px en CPU; aproximadamente 1,2 s en Jetson Nano (GPU), 5 s en Raspberry Pi 4 (CPU) y 0,3 s en Coral Edge TPU cuantizado. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el peso ONNX de aproximadamente 22 MB sugiere un consumo muy bajo, compatible con GPUs de gama baja y aceleradores de borde.
- GPU recomendadas: cualquier GPU con soporte CUDA para Ultralytics; el modelo esta pensado para despliegue en borde mas que en servidor.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien en Jetson Nano y Coral Edge TPU.
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime, Docker con docker-compose del repositorio (backend en el puerto 8000, frontend en el 3000), exportacion a formatos de borde.
- Latencia estimada: 0,4 s por imagen en CPU, 1,2 s en Jetson Nano, 0,3 s en Edge TPU cuantizado; no se documenta throughput por lotes ni latencia en GPU de servidor.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIH26057 Sonar Debris (YOLOv8s-seg) | Deteccion y segmentacion en sonar | no disponible | 640x640 px | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8s-seg generico (Ultralytics) | Deteccion y segmentacion COCO | no disponible | 640x640 px | AGPL-3.0 | Ultralytics, ampliamente disponible |
| Mask R-CNN (COCO) | Deteccion y segmentacion de instancias | no disponible | variable | MIT (Detectron2) | Ampliamente disponible |
| Otros detectores especificos de sonar | Deteccion en sonar | no disponible | variable | variable | no disponible |

La comparacion con YOLOv8s-seg generico es la mas directa: mismo esqueleto y licencia, pero el modelo especializado incorpora cinco clases de dominio marino y validacion por prospeccion disjunta. Frente a Mask R-CNN, YOLOv8s-seg prioriza velocidad y despliegue en borde. No se dispone de datos publicados de otros detectores especificos de sonar para una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de datos operativos de sonar indio: el entrenamiento usa datos del Mediterraneo, mar del Norte y Delaware Bay, por lo que se espera un desplazamiento de dominio en frecuencia y resolucion.
- Clase Fishing Gear muy debil (0,386 AP50, recall 0,248): solo cubre trampas de cangrejo, no redes de pesca.
- Clase Natural Object limitada (0,539 AP50): rocas y formaciones del fondo pueden generar falsos positivos o detecciones incompletas.
- No apto para video en tiempo real: esta optimizado para imagenes estaticas.
- No soporta sonar batimetrico, solo sonar de barrido lateral.
- No detecta objetivos biologicos (peces, mamiferos marinos): no fue entrenado para ello.
- Riesgo de alucinacion entendido como falsos positivos y falsos negativos, especialmente en clases con bajo recall; requiere umbral de confianza ajustado y revision humana.
- Licencia AGPL-3.0: el uso comercial exige cumplir obligaciones de copyleft, incluida la publicacion del codigo modificado si se ofrece como servicio en red; conviene revisar con asesoria legal antes de integrarlo en productos propietarios.
- Sesgos de dataset: predominio de imagenes de prospecciones de Alemania, Reino Unido y EE. UU., con posible infrarrepresentacion de condiciones tropicales o de aguas turbias.
- Resultados no verificados de forma independiente: las metricas proceden de la model card del autor y no de una evaluacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ganesh-0509/sih26057-sonar-debris
- Repositorio del proyecto: https://github.com/Ganesh-0509/SIH26057
- Documentacion completa: https://github.com/Ganesh-0509/SIH26057/tree/main/docs
- Guia de Docker: https://github.com/Ganesh-0509/SIH26057/blob/main/docs/DOCKER_SETUP.md
- Informe de auditoria de fuga de datos: https://github.com/Ganesh-0509/SIH26057/blob/main/ml/reports/leakage_audit/LEAKAGE_AUDIT.md
- Demo en vivo: https://github.com/Ganesh-0509/SIH26057
