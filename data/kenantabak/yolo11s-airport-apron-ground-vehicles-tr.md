# kenantabak/yolo11s-airport-apron-ground-vehicles-tr

## Resumen

El modelo `yolo11s-airport-apron-ground-vehicles-tr` es un detector de objetos basado en la arquitectura YOLO11s de Ultralytics, especializado en la identificacion de vehiculos y equipos de servicio en rampa de aeropuerto (apron). Lo desarrolla Kenan Tabak en el marco de la plataforma turca EVREN (SSYZ), y esta entrenado sobre un conjunto de datos propio de 1402 imagenes y 18762 anotaciones distribuidas en 10 clases: `aircraft`, `fire truck`, `baggage`, `oiltruck`, `stair`, `bus`, `tractor`, `conveyor`, `truck` y `followme`.

El modelo resuelve un problema concreto de vision artificial aplicada a operaciones aeroportuarias: la deteccion simultanea de aeronaves y vehiculos de asistencia en tierra (turnaround) para tareas de seguimiento operativo y seguridad en rampa. Su relevancia practica radica en que esta ajustado especificamente para escenas con objetos muy pequenos y densos (el 80,1 % de las cajas ocupa menos del 1 % del area de la imagen, con una mediana del 0,40 %), un regimen donde los detectores genericos suelen degradarse notablemente.

La variante `s` de YOLO11 mantiene un tamano de pesos reducido (19,2 MB) y un coste de entrenamiento bajo (0,162 horas de GPU), lo que lo hace apto para despliegue en entornos de borde o en infraestructura modesta. La ficha tecnica siguiente recoge las especificaciones declaradas por el autor; los datos no presentes en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa con cabeza P3 + NMS |
| Parametros totales | no disponible (pesos de 19,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (existe exportacion a ONNX segun los tags del repositorio) |
| Idiomas soportados | turco (tr), ingles (en) en documentacion y etiquetas |
| Licencia | CC BY 4.0 (con las condiciones del marco AGPL-3.0 de Ultralytics aplicables) |
| Formato de pesos | PyTorch (`.pt`) y ONNX (segun tags) |

## Arquitectura y entrenamiento

La arquitectura es un detector YOLO11s de Ultralytics, un transformer convolucional de una sola etapa con cabeza de deteccion P3 y supresion no maxima (NMS) clasica. El autor justifica explicitamente esta eleccion frente a alternativas mas modernas: en escenas con objetos pequenos y densos, la cabeza P3 + NMS de YOLO11s ofrece un comportamiento mas estable que otras variantes. El modelo se entreno con entrada de 768 px, batch de 16 y 75 epocas con paciencia de 25, alcanzando el mejor resultado en la epoca 69.

El entrenamiento se realizo sobre el dataset `Havalimanı Apron ve Yer Hizmetleri Araçları Tespiti (10 Sınıf) v1.0`, con 1402 imagenes y 18762 etiquetas, procedente de Roboflow Universe (ace-oy7jh / airport-kqvi1, v6, CC BY 4.0). Se aplico un pipeline de aumento de datos adaptado a la perspectiva aerea: `fliplr=0.5`, `flipud=0.5` (justificado por la vista cenital), `degrees=10.0`, `erasing=0.0`, `hsv_h=0.012` y `hsv_s=0.4`, con optimizador `auto` y `cos_lr=true`. El coste total de entrenamiento fue de 0,162 horas de GPU (1,62 creditos CR). No se documenta el uso de RLHF, DPO ni tecnicas de destilacion.

## Capacidades

- Deteccion de objetos en imagenes aereas y de vigilancia de rampa de aeropuerto, con 10 clases especializadas.
- Deteccion simultanea de aeronaves y vehiculos de servicio en tierra: camion de combustible, escalera de pasajeros, cinta transportadora de equipaje, autobus, tractor, camion, vehiculo de seguimiento (followme) y camion de bomberos.
- Soporte de inferencia en tiempo real sobre flujos de camara (kule y apron), adecuado para seguimiento de turnaround.
- Exportacion a ONNX para despliegue en entornos no-PyTorch.
- Capacidades multilingues limitadas a la documentacion (turco e ingles); el modelo no procesa texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No dispone de modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Seguimiento de turnaround de aeronaves: el modelo detecta simultaneamente la aeronave y los vehiculos de servicio (combustible, equipaje, escalera) en cada fotograma, permitiendo medir tiempos de cada fase del servicio en rampa.
- Seguridad en apron: la deteccion de `followme`, `fire truck` y vehiculos en zonas restringidas permite generar alertas automaticas cuando un vehiculo entra en un area no autorizada.
- Monitorizacion de flotas de servicio en tierra: conteo y localizacion de `bus`, `tractor`, `truck` y `conveyor` para optimizar la asignacion de recursos en funcion de la ocupacion real de la rampa.
- Analisis forense de incidentes: procesamiento por lotes de grabaciones de camaras de apron para reconstruir la secuencia de vehiculos alrededor de un evento.
- Automatizacion de inventario de equipos: deteccion de escaleras (`stair`) y cintas (`conveyor`) en imagenes de vigilancia para auditar la disponibilidad de equipos en cada posicion.
- Integracion en sistemas de vision en el borde: gracias a sus 19,2 MB de pesos y a la exportacion ONNX, puede desplegarse en dispositivos con recursos limitados junto a la camara, reduciendo el ancho de banda necesario.
- Prototipado rapido en investigacion aeroportuaria: base preentrenada para fine-tuning sobre nuevos aeropuertos o clases adicionales con coste de entrenamiento muy bajo (0,162 GPU-horas).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion del dataset de 10 clases (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 98,03 % |
| mAP@50-95 | 66,45 % |
| Precision | 95,03 % |
| Recall | 96,18 % |
| F1 | 95,57 % |
| Mejor epoca | 69 / 75 |

Rendimiento por clase (AP@50 / Precision / Recall / F1):

| Clase | AP@50 | Precision | Recall | F1 |
|---|---|---|---|---|
| `aircraft` | 99,07 % | 98,44 % | 98,73 % | 98,58 % |
| `fire truck` | 98,45 % | 93,58 % | 97,21 % | 95,36 % |
| `baggage` | 98,25 % | 95,62 % | 98,44 % | 97,01 % |
| `oiltruck` | 98,17 % | 93,49 % | 98,69 % | 96,02 % |
| `stair` | 98,11 % | 95,00 % | 97,56 % | 96,27 % |
| `bus` | 98,02 % | 94,49 % | 95,59 % | 95,04 % |
| `tractor` | 98,01 % | 91,44 % | 95,64 % | 93,49 % |
| `conveyor` | 97,81 % | 94,16 % | 94,27 % | 94,21 % |
| `truck` | 97,62 % | 96,07 % | 93,13 % | 94,58 % |
| `followme` | 96,58 % | 95,33 % | 94,95 % | 95,14 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 19,2 MB y entrada de 768 px, la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para entrenamiento o inferencia por lotes, A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime, TensorRT, OpenVINO; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste de entrenamiento declarado (0,162 GPU-horas) sugiere una inferencia del orden de milisegundos por imagen en GPU consumer, pero no se aporta una cifra medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo11s-airport-apron-ground-vehicles-tr` | no disponible (19,2 MB) | imagen 768 px | mAP@50 98,03 % (validacion propia) | CC BY 4.0 + AGPL-3.0 | Hugging Face |
| YOLO11s base (Ultralytics) | no disponible | imagen configurable | no comparable (sin fine-tuning en este dominio) | AGPL-3.0 | Ultralytics |
| YOLOv8s (Ultralytics) | no disponible | imagen configurable | no comparable (sin fine-tuning en este dominio) | AGPL-3.0 | Ultralytics |
| Detectores genericos COCO (p. ej. Faster R-CNN) | no disponible | imagen variable | no comparable (sin clases de apron) | variable | variable |

No se dispone de resultados de benchmarks de modelos alternativos sobre el mismo dataset, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- Los resultados declarados (mAP@50 98,03 %) no estan verificados de forma independiente (`verified: false` en el model-index); deben tomarse como cifras del autor.
- El dataset de validacion es pequeno (1402 imagenes) y de un unico origen (Roboflow Universe, aeropuerto concreto); el rendimiento puede degradarse en otros aeropuertos, condiciones de iluminacion, climas o angulos de camara.
- El modelo esta entrenado para vista aerea/cenital (se aplica `flipud=0.5`); su comportamiento en vistas oblicuas o a nivel del suelo no esta documentado.
- Riesgo de confusion entre clases visualmente similares (`truck` vs `oiltruck`, `bus` vs `tractor`) en escenas con oclusion o baja resolucion.
- No procesa texto ni mantiene contexto conversacional; no es adecuado para tareas de razonamiento, agentes o tool calling.
- La licencia CC BY 4.0 exige atribucion; ademas, el marco AGPL-3.0 de Ultralytics impone condiciones adicionales para uso comercial y redistribucion, que deben revisarse antes de un despliegue en produccion.
- No se documentan sesgos demograficos (no aplica), pero si posibles sesgos de dominio derivados del unico aeropuerto de entrenamiento.
- No se aportan datos de latencia, throughput ni curvas de calibracion, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo11s-airport-apron-ground-vehicles-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/havalimani-apron-ve-yer-hizmetleri-araclari-tespiti
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/havalimani-apron-ve-yer-hizmetleri-araclari-tespiti-10-sinif
- Perfil del desarrollador en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador en turco: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Origen del dataset en Roboflow Universe: https://universe.roboflow.com/ace-oy7jh/airport-kqvi1
