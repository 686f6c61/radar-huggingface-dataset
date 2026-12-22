# berkimren/goat-icaerus-uav-yolo26s-640-v1

## Resumen

`goat-icaerus-uav-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado para localizar ganado caprino y pequenos rumiantes en imagenes capturadas por drones. Lo publica el usuario `berkimren` en Hugging Face como parte del ecosistema ICAERUS, un proyecto orientado a aplicaciones de drones en agricultura y ganaderia. El modelo parte de pesos preentrenados en COCO y se ajusta sobre el conjunto de datos `berkimren/goat-icaerus-uav-yolo` durante hasta 100 epocas en una sola GPU, con una resolucion de entrada de 640 px.

La relevancia practica reside en su especializacion: frente a detectores genericos, ofrece un rendimiento muy alto en una unica clase (`sheep`, que agrupa el ganado pequeno en las anotaciones del dataset), con un mAP@50 del 98,6 % y un mAP@50-95 del 76,5 % en validacion. Es un modelo pequeno, ligero y facil de desplegar en entornos de inferencia en el borde o en servidores modestos, pensado para tareas de conteo y monitorizacion de rebanos desde plataformas aereas no tripuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable mediante la libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa con backbone y cabezal convolucionales, optimizado para inferencia en tiempo real. Se inicializa desde pesos preentrenados en COCO y se ajusta con el pipeline estandar de Ultralytics a una resolucion de 640 px durante un maximo de 100 epocas, empleando una unica GPU. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni destilacion en la informacion disponible.

Los datos de entrenamiento provienen del conjunto `berkimren/goat-icaerus-uav-yolo`, publicado bajo licencia CC BY 4.0 y con DOI asociado en Zenodo (10.5281/zenodo.14929694). El conjunto contiene imagenes de drones con anotaciones de ganado caprino y pequenos rumiantes. La model card no detalla el numero exacto de imagenes ni la composicion del split de entrenamiento y validacion, por lo que esos datos figuran como no disponibles. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas por drones, con una unica clase anotada (`sheep`).
- Localizacion de ganado caprino y pequenos rumiantes mediante cajas delimitadoras.
- Inferencia a resolucion de 640 px, adecuada para imagenes de dron de tamano medio.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...).predict(...)`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales mas alla de la vision.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues (no aplica a un modelo de vision).

## Casos de uso

- Conteo automatico de ganado en imagenes de dron: el modelo detecta cada animal con cajas delimitadoras, permitiendo estimar el tamano del rebano a partir de una unica captura aerea con un mAP@50 del 98,6 %.
- Monitorizacion de pastos y explotaciones ganaderas: procesar lotes de imagenes capturadas periodicamente por drones para seguir la distribucion y presencia de animales en parcelas.
- Gestion de rebanos en ganaderia extensiva: integrar el detector en un pipeline que cuente animales y detecte ausencias o desplazamientos en zonas de pastoreo.
- Apoyo a tareas de busqueda y rescate de ganado: localizar animales dispersos tras eventos meteorologicos o incidencias en zonas de dificil acceso.
- Investigacion agronomica y ecologica: cuantificar la presencia de pequenos rumiantes en estudios de uso del territorio, con la ventaja de un modelo ligero y reproducible.
- Prototipado rapido de sistemas de vision aerea: servir como linea base preentrenada para reentrenar o ajustar con nuevas clases o condiciones de vuelo, dado su formato `best.pt` y su integracion con Ultralytics.
- Despliegue en el borde (edge): su tamano reducido (YOLO26S) permite ejecutar la inferencia en dispositivos con recursos limitados junto a la camara del dron o en una estacion base.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98588 |
| box mAP@50-95 | 0,7653 |
| Precision | 95,4 % |
| Recall | 96,5 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| sheep | 98,6 % | 95,3 % | 96,5 % |

Dataset de evaluacion: `berkimren/goat-icaerus-uav-yolo` (Goat / small ruminant detection in drone images, ICAERUS). No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un YOLO26S a 640 px, es un modelo ligero que cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican en la model card; por tamano del modelo, es apto para GPUs de consumo como RTX 3060/4060/4090 y para GPUs de servidor como A100 o H100 si se requiere alto throughput.
- Cabe en GPU de consumo: si, al ser un modelo de la familia YOLO en variante S y resolucion 640 px.
- Opciones de despliegue: libreria `ultralytics` (PyTorch, formato `best.pt`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goat-icaerus-uav-yolo26s-640-v1 | no disponible (YOLO26S) | 640 px | mAP@50 98,6 %; mAP@50-95 76,5 % | AGPL-3.0 (pesos) | Hugging Face |
| YOLO26S COCO-pretrained (Ultralytics) | no disponible | 640 px | no disponible en esta ficha | AGPL-3.0 / Enterprise | Ultralytics |
| Otros detectores YOLO de la familia (YOLOv8s, YOLO11s) | no disponible | 640 px | no disponible en esta ficha | AGPL-3.0 / Enterprise | Ultralytics |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con un unico conjunto de datos de imagenes de dron; su rendimiento puede degradarse ante condiciones de iluminacion, altitud, angulo de camara o fondo distintas a las del conjunto de entrenamiento.
- Riesgo de alucinacion: como detector, puede producir falsos positivos en objetos con apariencia similar a los animales o en imagenes de baja resolucion; no se documentan tasas de error fuera del conjunto de validacion.
- Limitaciones de contexto o idioma: no aplica idioma; la resolucion de entrada esta fijada en 640 px y no se documenta soporte para otras resoluciones.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados; no se documentan procesos de cuantizacion ni exportacion a formatos de despliegue en el borde; el numero de descargas (7) y de likes (0) es muy bajo, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/goat-icaerus-uav-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/goat-icaerus-uav-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.14929694
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/dron-goruntulerinde-keci-ve-kucukbas-tespiti-yolo26s
