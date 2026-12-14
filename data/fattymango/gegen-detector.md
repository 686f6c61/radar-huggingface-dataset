# fattymango/gegen-detector

## Resumen

Gegen detector es un modelo de deteccion de objetos basado en RF-DETR Medium, afinado por el desarrollador independiente fattymango para localizar el balon y los jugadores en metraje de futbol amateur. El modelo resuelve un problema muy concreto: en grabaciones de ligas dominicales, especialmente las capturadas con camaras de seguimiento tipo Veo, el balon ocupa apenas unos pocos pixeles y los detectores genericos entrenados sobre COCO fallan con frecuencia. Gegen detector esta especializado en ese dominio y detecta el balon con mucha mas frecuencia que el detector generalista que el proyecto Gegen usa como respaldo.

El modelo forma parte de Gegen, una herramienta local y gratuita de analisis de partidos a partir de un unico video. Se distribuye como un checkpoint de 137 MB en formato .pth, con dos clases de salida: balon (clase 0) y jugador (clase 1, que agrupa jugadores, porteros y arbitros). Se entreno a resolucion 896 y en produccion Gegen lo ejecuta a 1344 pixeles de entrada.

Es relevante para desarrolladores que construyen pipelines de analitica deportiva porque demuestra como un fine-tuning ligero sobre un detector moderno (RF-DETR, licencia Apache-2.0) puede superar a alternativas genericas en un dominio de nicho, con un coste de computo modesto y un conjunto de datos de entrenamiento relativamente pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detector transformer en tiempo real, fine-tune de Roboflow/rf-detr-medium) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint .pth en precision original) |
| Idiomas soportados | no aplica (modelo de deteccion visual) |
| Licencia | AGPL-3.0 (modelo base RF-DETR: Apache-2.0) |
| Formato de pesos | .pth (PyTorch), 137 MB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de RF-DETR Medium, un detector de objetos basado en transformer con decodificacion tipo DETR orientado a inferencia en tiempo real. La entrada se entrena a resolucion 896 y en produccion se ejecuta a 1344 pixeles, lo que ayuda a preservar el balon cuando ocupa muy pocos pixeles en el fotograma. La salida sigue el formato de detecciones de la libreria `supervision`, con `class_id` 0 para el balon y 1 para jugadores.

El conjunto de entrenamiento combina aproximadamente 860 fotogramas de un dataset publico de futbol de Roboflow Universe (licencia CC BY 4.0) y unos 720 fotogramas de cuatro partidos amateur grabados con camara Veo follow-cam, etiquetados especificamente para este proyecto. El entrenamiento se realizo con el script `gegen/train_ball.py` del repositorio de Gegen. No se documentan en la informacion disponible detalles sobre numero de epocas, aumentos de datos, funcion de perdida ni estrategia de validacion.

## Capacidades

- Deteccion del balon de futbol en metraje amateur, incluida la camara de seguimiento Veo, panorama o plano fijo amplio.
- Deteccion de jugadores en el campo, agrupando jugadores, porteros y arbitros bajo una unica clase.
- Inferencia a resolucion 1344 pixeles para mejorar la deteccion de objetos pequenos (el balon lejano).
- Integracion con la libreria `rfdetr` mediante `RFDETRMedium` y con el pipeline completo de Gegen.
- Salida de detecciones compatible con `supervision` (`Detections`), lo que facilita su uso en pipelines de vision existentes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No distingue equipos, porteros ni arbitros por separado; esa separacion la realiza Gegen posteriormente a partir de los colores de la equipacion.

## Casos de uso

- Analisis de partidos amateur: procesar un video completo de un partido de liga dominical para extraer trayectorias del balon y posiciones de jugadores, alimentando estadisticas como posesion o zonas de actividad.
- Deteccion del balon en camaras de seguimiento Veo: usar el modelo a resolucion 1344 para localizar el balon cuando ocupa pocos pixeles, escenario en el que los detectores COCO genericos fallan.
- Generacion automatica de clips y resumenes: detectar momentos con presencia del balon para segmentar el video y producir highlights sin revision manual.
- Etiquetado asistido de datos: usar las detecciones como preanotaciones para acelerar el etiquetado de nuevos partidos y reentrenar el modelo de forma iterativa.
- Investigacion en vision deportiva: servir como baseline especializado en futbol amateur para comparar tecnicas de deteccion de objetos pequenos.
- Integracion en herramientas de analitica local: desplegar el modelo en una maquina con GPU de consumo dentro del pipeline de Gegen, sin depender de servicios en la nube.
- Seguimiento de jugadores: combinar la clase jugador con un tracker (por ejemplo, ByteTrack sobre las detecciones) para obtener trayectorias y mapas de calor por jugador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que el modelo encuentra el balon "mucho mas a menudo" que el detector general de COCO que Gegen usa como respaldo, sin cifras de mAP, precision o recall.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del checkpoint (137 MB) y la arquitectura RF-DETR Medium, se espera un consumo moderado, apto para GPU de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no documentadas por el autor. RF-DETR Medium esta disenado para inferencia en tiempo real, por lo que una GPU de consumo reciente (por ejemplo, RTX 4090 o similar) deberia ser suficiente para procesar video, aunque no se confirma.
- Cabe en GPU de consumo: probable por el tamano del modelo, pero no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `rfdetr` (PyTorch) y el pipeline de Gegen (`python -m gegen.run`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Resolucion de inferencia | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gegen detector | RF-DETR Medium (fine-tune) | balon, jugador | 1344 | AGPL-3.0 | Futbol amateur, balon pequeno |
| Roboflow/rf-detr-medium (base) | RF-DETR Medium | clases COCO | configurable | Apache-2.0 | Deteccion general |
| Detectores COCO genericos | YOLO/DETR de proposito general | clases COCO | variable | variable | Deteccion general, sin especializacion en balon |

La comparativa cuantitativa con alternativas especializadas en futbol no esta disponible en la informacion proporcionada. La ventaja declarada frente al detector COCO de respaldo es cualitativa: mayor frecuencia de deteccion del balon en metraje amateur.

## Limitaciones y advertencias

- El modelo sigue fallando en detectar el balon cuando esta lejos, desenfocado u oculto.
- No distingue equipos, porteros ni arbitros; solo separa balon de jugador. La asignacion de equipos la hace Gegen a partir del color de la equipacion.
- Entrenado para metraje amateur grabado desde un unico punto; su rendimiento puede degradarse en retransmisiones profesionales, multiples camaras o condiciones de iluminacion muy distintas.
- Conjunto de entrenamiento relativamente pequeno (unos 1580 fotogramas en total), lo que puede limitar la generalizacion a otros campos, equipaciones o condiciones climaticas.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el codigo fuente derivado; revisar implicaciones antes de un despliegue comercial.
- Riesgo de falsos positivos y falsos negativos no cuantificado por el autor.
- No se documentan sesgos especificos mas alla de los derivados del dominio de entrenamiento (futbol amateur).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fattymango/gegen-detector
- Repositorio de Gegen: https://github.com/fattymango/gegen
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Dataset publico de futbol de Roboflow Universe (CC BY 4.0): no disponible el enlace exacto en la informacion proporcionada
