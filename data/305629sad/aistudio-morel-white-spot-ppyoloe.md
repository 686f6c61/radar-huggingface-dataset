# 305629sad/aistudio-morel-white-spot-ppyoloe

## Resumen

El modelo `aistudio-morel-white-spot-ppyoloe` es un detector de objetos especializado en la identificacion de manchas blancas en esporocarpos de colmenilla (morel, *Morchella* spp.), desarrollado originalmente por el usuario tongdangno1 en Baidu AI Studio y redistribuido en Hugging Face por el usuario 305629sad. Se trata de un modelo de vision por computador orientado a un caso de uso agronomico muy concreto: la deteccion automatica de una patologia o defecto superficial en un hongo comestible de alto valor comercial.

Tecnicamente se basa en la arquitectura PP-YOLOE (la variante indicada en el nombre del repositorio es PP-YOLO-PLUS-S, aunque el identificador del modelo apunta a PP-YOLOE), implementada sobre el framework PaddlePaddle. Es, por tanto, un detector de una sola etapa (single-stage) de la familia YOLO, optimizado para inferencia con Paddle Inference. El repositorio conserva los pesos originales en formato Paddle, la configuracion de inferencia, la tabla de evaluacion y las notas de publicacion originales.

La relevancia de este modelo es acotada y de nicho: no compite en capacidades generales con los grandes modelos multimodales, sino que resuelve una tarea de clasificacion y localizacion visual extremadamente especifica dentro del sector agricola y de la inspeccion de calidad alimentaria. Su interes practico reside en la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en su reducido tamano (repositorio de 0,1 GB), que lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-YOLOE / PP-YOLO-PLUS-S (detector de objetos single-stage sobre PaddlePaddle) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no procesa texto) |
| Tipos de cuantizacion | no disponible (pesos originales en formato Paddle; se desconoce si se publicaron variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; las etiquetas de clase estan en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paddle (Paddle Inference); no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea la familia PP-YOLOE, una arquitectura de deteccion de objetos de una sola etapa disenada por el equipo de PaddleDetection. Estas redes combinan un backbone tipo CSPRepResNet (o similar dentro de la familia PP), un cuello de agregacion de caracteristicas y una cabeza de deteccion desacoplada (clasificacion y regresion de cajas separadas), con asignacion de etiquetas tipo Task Alignment Learning en las variantes mas recientes. La variante "S" indica un tamano pequeno dentro de la escala de la familia, orientada a un equilibrio entre precision y coste computacional.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de imagenes anotadas ni si se aplicaron tecnicas de aumento de datos o destilacion. La model card original solo indica que se trata de un modelo de deteccion de manchas blancas en colmenilla procedente de AI Studio, sin detallar el pipeline de entrenamiento. No consta informacion sobre RLHF, DPO ni otras tecnicas de alineacion, algo esperable en un modelo puramente visual.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica la presencia de manchas blancas en esporocarpos de colmenilla mediante cajas delimitadoras.
- Tarea de vision especializada: no realiza generacion de texto, razonamiento, codigo ni matematicas.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades multilingues en el sentido de procesamiento de lenguaje natural; las etiquetas de clase estan definidas en chino.
- Sin modo de razonamiento (thinking mode), vision general, audio ni otras modalidades adicionales.
- Inferencia via Paddle Inference, con configuracion incluida en el repositorio.

## Casos de uso

- Inspeccion de calidad en linea de produccion de colmenilla: el modelo puede integrarse en una camara industrial sobre una cinta transportadora para detectar manchas blancas en cada esporocarpo antes del envasado, descartando automaticamente las piezas afectadas.
- Clasificacion automatizada en plantas de procesado: permite separar lotes en funcion de la presencia o ausencia de la patologia, reduciendo la dependencia de inspeccion visual manual y el error humano asociado al cansancio.
- Monitorizacion de cultivos en invernadero: desplegado sobre imagenes capturadas por camaras fijas o drones, puede alertar de la aparicion temprana de manchas blancas y facilitar la intervencion agronomica temprana.
- Investigacion agronomica y fitopatologia: sirve como herramienta de anotacion asistida o de cuantificacion objetiva de la incidencia de la enfermedad en experimentos controlados, aportando metricas reproducibles.
- Aplicaciones moviles de diagnostico en campo: dado su reducido tamano, puede ejecutarse en dispositivos con recursos limitados para que tecnicos agricolas fotografien muestras y obtengan una evaluacion inmediata.
- Control de calidad en exportacion: verifica el cumplimiento de estandares visuales antes del envio, generando registros automaticos de las piezas rechazadas para trazabilidad.
- Docencia y prototipado en vision artificial aplicada a la agricultura: por su licencia permisiva y su tamano contenido, es util como punto de partida para proyectos de deteccion de patologias en otros cultivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de una "tabla de evaluacion" conservada en el repositorio, pero no se proporcionan sus valores numericos en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) y la variante "S" de la familia PP-YOLOE, es esperable que quepa en GPUs de gama baja, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponibles. Por la naturaleza del modelo, GPUs de consumo como la serie RTX 30/40 serian suficientes en principio, pero no hay confirmacion oficial.
- Cabe en GPU de consumo: probablemente si, dado el reducido tamano, aunque no se especifica.
- Opciones de despliegue: Paddle Inference (configuracion incluida en el repositorio). No consta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aistudio-morel-white-spot-ppyoloe | PP-YOLOE / PP-YOLO-PLUS-S | no disponible | no aplica | Apache 2.0 | Hugging Face |
| YOLOv8 (Ultralytics) | CNN single-stage | variable por variante (n/s/m/l/x) | no aplica | AGPL-3.0 (o licencia comercial) | GitHub / Ultralytics |
| YOLOv5 (Ultralytics) | CNN single-stage | variable por variante | no aplica | GPL-3.0 | GitHub |
| PP-YOLOE generico (PaddleDetection) | PP-YOLOE | variable por variante | no aplica | Apache 2.0 | GitHub / PaddleDetection |

La comparativa se limita a la familia de detectores de objetos de una etapa, ya que no existe un equivalente publico especifico para la deteccion de manchas blancas en colmenilla. La ventaja principal de este modelo frente a alternativas genericas es su especializacion y su licencia Apache 2.0, mas permisiva que las de Ultralytics.

## Limitaciones y advertencias

- Modelo de nicho con muy pocas descargas y likes (0 en el momento de la consulta), lo que sugiere ausencia de validacion independiente por parte de la comunidad.
- No se documenta el dataset de entrenamiento, por lo que se desconoce su cobertura, diversidad de condiciones de iluminacion, variedad de camaras y posible sesgo hacia un unico entorno de captura.
- Riesgo de falsos positivos y falsos negativos fuera de las condiciones de entrenamiento; no se aportan metricas de precision, recall ni mAP.
- Las etiquetas de clase estan en chino, lo que puede requerir traduccion o mapeo en pipelines en castellano.
- La model card no detalla limitaciones de contexto ni de idioma porque el modelo no procesa texto; las limitaciones son puramente visuales.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la procedencia original en AI Studio y conservar el aviso de licencia.
- No se garantiza compatibilidad con frameworks distintos de PaddlePaddle sin conversion previa de los pesos.
- El identificador del repositorio menciona "ppyoloe" mientras que la model card indica "PP-YOLO-PLUS-S"; esta discrepancia debe tenerse en cuenta al cargar la configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/305629sad/aistudio-morel-white-spot-ppyoloe
- Publicacion original en Baidu AI Studio: https://aistudio.baidu.com/modelsdetail/35023/intro
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- PaddleDetection (framework de referencia): https://github.com/PaddlePaddle/PaddleDetection
- Paddle Inference (documentacion): https://www.paddlepaddle.org.cn/inference
