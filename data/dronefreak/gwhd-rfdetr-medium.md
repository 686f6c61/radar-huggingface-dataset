# dronefreak/gwhd-rfdetr-medium

## Resumen

`dronefreak/gwhd-rfdetr-medium` es un modelo de deteccion de objetos basado en RF-DETR Medium (33,7 M de parametros) y ajustado por el autor dronefreak sobre el Global Wheat Head Dataset (GWHD) para localizar espigas de trigo en imagenes de campo. Pertenece a la familia de detectores DETR de Roboflow, una arquitectura transformer de deteccion end-to-end que no requiere supresion no maxima (NMS) en inferencia.

El modelo resuelve un problema de deteccion densa de una unica clase (`wheat_head`) en condiciones de solapamiento y oclusion elevados: las imagenes del dataset contienen de media unas 45 espigas, con hasta 129 en una sola imagen, y cerca del 54 % de las cajas ocupan menos del 0,5 % del area de la imagen. Sobre el split de test alcanza 67,1 de mAP@50 y 27,11 de mAP@50-95, con 2,22 ms de latencia (451 FPS) en un motor TensorRT bf16 sobre RTX 4070 SUPER.

Su relevancia practica esta en la agricultura de precision: permite contar y localizar espigas a escala de parcela sobre imagenes aereas o de campo, con un coste computacional bajo y sin NMS, lo que simplifica el despliegue en pipelines de vision en tiempo real. La licencia del modelo es Apache 2.0 y el dataset de origen se distribuye bajo CC BY 4.0 (uso comercial permitido con atribucion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion end-to-end estilo DETR (RF-DETR Medium, familia Roboflow) |
| Parametros totales | 33,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen a 576 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor reporta latencias con motor TensorRT bf16 |
| Idiomas soportados | No aplica / no disponible (modelo de vision, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); el repo tambien incluye safetensors como tag de libreria |

Otros datos declarados: libreria `rfdetr`, pipeline `object-detection`, tamano del repo 0,3 GB, modelo base `Roboflow/rf-detr-medium`, 70 descargas y 2 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de `Roboflow/rf-detr-medium`, un detector DETR (Detection Transformer) que reformula la deteccion como un problema de prediccion de conjuntos: un backbone extrae caracteristicas de la imagen y un decoder transformer predice directamente las cajas y sus puntuaciones, eliminando la necesidad de anclas y de supresion no maxima. La entrada durante la evaluacion es de 576 px por lado.

El ajuste se realizo con el framework DetectionBench del autor: 500 epocas configuradas, detenido en la epoca 109 con paciencia 100, batch de 5, resolucion de 576 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. El dataset de entrenamiento (GWHD) agrupa imagenes de campo de multiples paises e instituciones con genotipos, estadios de crecimiento y condiciones de captura diversos; aproximadamente el 1,4 % del split de entrenamiento contiene imagenes sin espigas, incluidas con ground truth vacio segun la convencion de la publicacion oficial. No se reporta informacion sobre uso de RLHF/DPO (no aplica a un detector) ni sobre tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Deteccion de objetos de clase unica (`wheat_head`) en imagenes RGB de campo, con salida de cajas delimitadoras y puntuaciones de confianza.
- Deteccion densa: maneja escenas con decenas de instancias solapadas por imagen (media de ~45, maximo de 129).
- Deteccion end-to-end sin NMS, lo que reduce la carga de postprocesado y facilita el despliegue en tiempo real.
- Inferencia de alta velocidad: 2,22 ms por imagen (451 FPS) con TensorRT bf16, batch 1, en una RTX 4070 SUPER.
- Integracion con la libreria `rfdetr` de Python mediante `RFDETRMedium(pretrain_weights=...)` y `model.predict(..., threshold=...)`.
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No hay modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- **Conteo de espigas en parcela experimental**: el modelo localiza cada espiga y permite derivar el numero de cabezas por imagen o por metro cuadrado; su capacidad para escenas densas (hasta 129 instancias por imagen) lo hace adecuado para parcelas con alta densidad de siembra.
- **Monitorizacion fenologica con drones**: al procesarse a 451 FPS en bf16, puede ejecutarse sobre secuencias de video o vuelos de dron en tiempo casi real, generando mapas de densidad de espigas por parcela.
- **Estimacion de rendimiento previa a cosecha**: la densidad de espigas por area, combinada con pesos por espiga, sirve como proxy de produccion; el modelo aporta la componente de deteccion con mAP@50 de 67,1 sobre test.
- **Segmentacion de ensayos multi-pais**: el autor reporta metricas por pais (China 88,71 de mAP@50, Australia 57,87), lo que permite usar el modelo como linea base en ensayos comparativos entre localidades, con cautela en las regiones de peor desempeno.
- **Automatizacion de fenotipado en invernadero o campo**: integrado en una pipeline PyTorch/`rfdetr`, el modelo procesa lotes de imagenes y exporta cajas a CSV o bases de datos para analisis agronomico posterior.
- **Preprocesado para modelos de mayor nivel**: las cajas detectadas pueden recortarse y alimentar clasificadores de estadio de crecimiento o de enfermedades, reduciendo el area de analisis a las regiones de interes.
- **Despliegue en hardware de borde**: con 33,7 M de parametros y latencias de milisegundos, es candidato para estaciones de campo con GPU de gama media o Jetson, siempre que se valide el rendimiento en la GPU concreta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del Global Wheat Head Dataset (576 px, metrica mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los valores no estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 | 67,1 |
| mAP@50-95 | 27,11 |
| Precision | 78,6 |
| Recall | 65,66 |
| Parametros | 33,7 M |
| FLOPs | No disponible |
| Latencia | 2,22 ms (451 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER) |

Nota del autor: la precision se midio en PyTorch, no sobre el motor bf16; la latencia es solo de red y sin NMS.

Comparativa del zoo GWHD publicado por el autor (misma receta DetectionBench y mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 | 4,32 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 | 1,73 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 | 0,86 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 | 1,94 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 | 0,80 |
| **RF-DETR Medium (este modelo)** | **67,1** | **27,11** | **78,6** | **65,66** | **2,22** |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,3 | 0,44 |
| RF-DETR Small | 64,51 | 26,12 | 77,6 | 63,61 | 1,63 |
| RF-DETR Nano | 53,82 | 19,65 | 72,52 | 53,64 | 1,21 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La NMS de YOLOv8 y YOLO11 no esta incluida.

Resultados por pais (mismo modelo y split, metadatos de `domain_metadata.json`):

| Pais | mAP@50 | mAP@50-95 | Imagenes de test |
|---|---:|---:|---:|
| Australia | 57,87 | 22,49 | 281 |
| China | 88,71 | 43,81 | 200 |
| Japon | 71,1 | 38,82 | 60 |
| Mexico | 68,54 | 27,99 | 205 |
| Sudan | 74,03 | 34,04 | 30 |
| EE. UU. | 64,97 | 23,76 | 605 |

Por clase: unica clase `wheat_head`, con los mismos valores globales (67,1 / 27,11).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. El autor no publica consumo de memoria; el unico dato de hardware es la latencia sobre RTX 4070 SUPER (16 GB de VRAM) con TensorRT bf16, batch 1.
- **GPU de referencia**: RTX 4070 SUPER para las latencias reportadas. No se ofrecen cifras para A100, H100 ni otras GPU de centro de datos.
- **GPU de consumo**: el modelo (33,7 M de parametros, repo de 0,3 GB) es de gama de consumo por diseno; la propia medicion del autor se hizo en una RTX 4070 SUPER. No hay datos de latencia para GPU de gama inferior.
- **Opciones de despliegue**: libreria `rfdetr` (PyTorch) como via oficial; el autor midio con motor TensorRT bf16. No se mencionan exportaciones a ONNX, llama.cpp, Ollama, vLLM ni TGI (no aplican a un detector).
- **Latencia y throughput**: 2,22 ms por imagen y 451 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1, solo red y sin NMS.
- **Resolucion de entrada**: 576 px durante la evaluacion; el modelo base admite otras resoluciones segun la familia RF-DETR (Nano 384, Small 512), pero no se detallan para este finetune.

## Comparativa con modelos similares

Alternativas del mismo zoo GWHD, con la misma receta de evaluacion:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Recall | Latencia (ms) | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|---|
| RF-DETR Medium (este) | 33,7 M | 67,1 | 27,11 | 65,66 | 2,22 | N/A (vision) | Apache 2.0 | Hugging Face (dronefreak/gwhd-rfdetr-medium) |
| RF-DETR Small | No disponible | 64,51 | 26,12 | 63,61 | 1,63 | N/A (vision) | No disponible | Zoo GWHD del autor |
| RF-DETR Nano | No disponible | 53,82 | 19,65 | 53,64 | 1,21 | N/A (vision) | No disponible | Zoo GWHD del autor |
| YOLO11x | No disponible | 74,25 | 34,92 | 67,92 | 4,32 | N/A (vision) | No disponible | Zoo GWHD del autor |
| YOLOv8m | No disponible | 69,55 | 29,34 | 63,74 | 1,94 | N/A (vision) | No disponible | Zoo GWHD del autor |

Lectura de la comparativa: YOLO11x y YOLOv8m superan a RF-DETR Medium en mAP sobre este dataset, mientras que YOLO26m logra mejor mAP con menor latencia. RF-DETR Medium destaca en recall (65,66, por encima de YOLO26m y YOLOv8m) y en no requerir NMS, lo que reduce el coste real de postprocesado frente a los YOLO. Las licencias de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Clase unica**: el dataset es de una sola clase, por lo que no puede discriminar entre variedades, estados sanitarios ni otras categorias; el reto es la densidad de localizacion, no la clasificacion.
- **Rendimiento desigual por pais**: Australia (57,87 mAP@50) y EE. UU. (64,97) quedan muy por debajo de China (88,71); en condiciones, genotipos o estadios no representados el rendimiento es no verificado.
- **mAP moderado en localizacion estricta**: 27,11 de mAP@50-95 indica cajas poco precisas en umbrales de IoU altos, relevante si se necesita medir el tamano de cada espiga y no solo contarla.
- **Clases no representadas**: no se ha probado con otras variedades de trigo, otros cultivos ni condiciones de captura distintas de las del dataset; requiere validacion propia antes de produccion.
- **Sesgos del dataset**: las imagenes provienen de un conjunto limitado de paises e instituciones; la distribucion de genotipos, iluminacion y camaras introduce sesgos de dominio.
- **Riesgo de falsos positivos y negativos en escenas atipicas**: la precision (78,6) y el recall (65,66) se midieron en el umbral que maximiza F1; en umbrales mas exigentes o permisivos el comportamiento cambia y debe calibrarse por caso de uso.
- **Licencia del modelo**: Apache 2.0, permisiva para uso comercial. El dataset GWHD se distribuye bajo CC BY 4.0, que exige atribucion pero permite uso comercial; conviene revisar la tarjeta del dataset para el texto completo y la procedencia.
- **Metricas no verificadas**: los resultados del model-index llevan `verified: false`; la precision se midio en PyTorch y no sobre el motor bf16 usado para la latencia.
- **Datos faltantes**: FLOPs, requisitos de VRAM, cuantizaciones soportadas y latencias en otras GPU no estan disponibles, lo que dificulta el dimensionamiento previo de infraestructura.
- **Idiomas**: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-medium
- Dataset GWHD: https://huggingface.co/datasets/dronefreak/GWHD
- Framework de evaluacion DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper GWHD 2021 (David et al., Plant Phenomics, doi: 10.34133/2021/9846158)
- Referencia en tags: arxiv:2511.09554
- Referencia en tags: arxiv:2304.07193
