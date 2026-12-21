# dronefreak/gwhd-rfdetr-small

## Resumen

`dronefreak/gwhd-rfdetr-small` es un modelo de deteccion de objetos especializado en la localizacion de espigas de trigo en imagenes de campo, obtenido mediante fine-tuning de `Roboflow/rf-detr-small` sobre el Global Wheat Head Dataset (GWHD). Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, que agrupa una familia de detectores entrenados con una receta y evaluacion comunes para comparar arquitecturas sobre el mismo conjunto de datos.

El problema que resuelve es la deteccion densa de un unico objeto en escenas agricolas: cada imagen contiene de media unas 45 espigas (hasta 129 en un caso), con solapamiento y oclusion frecuentes y con aproximadamente el 54 % de las cajas ocupando menos del 0,5 % del area de la imagen. La arquitectura es RF-DETR (un detector transformer con backbone DINOv2 y cabecera tipo DETR), con 32,1 M de parametros y evaluacion a 512 px.

Su relevancia es practica: ofrece una alternativa moderna basada en transformer frente a la familia YOLO para conteo y fenotipado de trigo, con licencia Apache 2.0 en el modelo y pesos publicados en un repositorio de 0,3 GB. El rendimiento es intermedio dentro del zoo publicado: queda por debajo de YOLOv8s/YOLOv8m y muy por encima de RF-DETR Nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector transformer con backbone DINOv2 y cabecera DETR), variante Small |
| Parametros totales | 32,1 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de evaluacion 512 px) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos PyTorch en `checkpoint_best_total.pth`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`); el repo declara la etiqueta `safetensors` pero la descarga documentada es `checkpoint_best_total.pth` |
| Tarea | Object detection (una clase: `wheat_head`) |
| Modelo base | Roboflow/rf-detr-small |
| Dataset de entrenamiento | dronefreak/GWHD (Global Wheat Head Dataset) |
| Libreria | `rfdetr` |
| FLOPs | no disponible (N/A en la tabla del autor) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de tipo transformer: combina un backbone preentrenado DINOv2 con una cabecera de deteccion derivada de la familia DETR, lo que elimina la necesidad de anclas y de supresion no maxima (NMS) clasica. La variante Small usada aqui tiene 32,1 M de parametros y se evalua y entrena a 512 px. El autor no detalla la configuracion interna del backbone ni el numero de capas, por lo que esos datos se consideran no disponibles.

El fine-tuning se realizo sobre el Global Wheat Head Dataset con la receta de DetectionBench: 500 epocas planificadas, detenidas en la epoca 124 con paciencia 100, batch de 6, resolucion 512 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. El dataset es de clase unica y deteccion densa, con unas 45 espigas por imagen de media (hasta 129), aproximadamente el 54 % de las cajas con menos del 0,5 % del area de la imagen, y un 1,4 % de imagenes de entrenamiento sin ninguna espiga (etiquetadas con ground truth vacio, siguiendo la convencion de la publicacion oficial). Las imagenes provienen de varios paises e instituciones, con genotipos, estadios de crecimiento y condiciones de captura diversas. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de aumento especificas.

## Capacidades

- Deteccion de objetos de una unica clase (`wheat_head`) en imagenes RGB de campo, con salida de cajas y puntuaciones de confianza.
- Deteccion densa: maneja escenas con decenas de instancias pequenas, solapadas y parcialmente ocluidas.
- Conteo de espigas por imagen derivado del numero de detecciones por encima de un umbral de confianza.
- Inferencia configurable por umbral (`model.predict("image.jpg", threshold=0.25)` en el ejemplo del autor).
- Integracion con la libreria `rfdetr` y descarga de pesos via `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No se documentan capacidades de segmentacion, vision-lenguaje ni modo de razonamiento.

## Casos de uso

- Conteo automatizado de espigas en ensayos agronomicos: el modelo devuelve las cajas de cada espiga y su numero permite estimar densidad de siembra y rendimiento potencial por parcela sin conteo manual.
- Fenotipado de alto rendimiento con drones o robots de campo: al evaluarse a 512 px y tener 32,1 M de parametros, puede ejecutarse en el borde o en un servidor modesto para procesar lotes de imagenes capturadas en vuelo.
- Monitorizacion de estadios de crecimiento: comparar el numero y la distribucion de espigas detectadas entre fechas para seguir la evolucion del cultivo en una misma parcela.
- Control de calidad en pipelines de anotacion: usar las detecciones como preetiquetado y revision humana en nuevas campanas de imagen, reduciendo el coste de etiquetado en escenas densas.
- Investigacion comparativa de detectores: el modelo forma parte de un zoo con receta y split comunes (YOLO11x, YOLO26m/s, YOLOv8m/s/n, RF-DETR Medium/Nano), lo que permite usarlo como linea base reproducible en articulos y pruebas internas.
- Deteccion en variedades y condiciones no vistas: como punto de partida para fine-tuning adicional en nuevas regiones o genotipos, dado que la licencia Apache 2.0 permite uso comercial y modificacion.
- Integracion en aplicaciones de agricultura de precision: alimentar un cuadro de mando que agregue conteos por parcela y detecte zonas de baja densidad para dirigir muestreos o tratamientos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test split del Global Wheat Head Dataset (512 px, metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Todos los valores tienen `verified: false` en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 | 64,51 |
| mAP@50-95 | 26,12 |
| Precision | 77,6 |
| Recall | 63,61 |

Comparativa dentro del zoo del autor sobre el mismo split y receta:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 |
| RF-DETR Medium | 67,1 | 27,11 | 78,6 | 65,66 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,3 |
| **RF-DETR Small (este modelo)** | **64,51** | **26,12** | **77,6** | **63,61** |
| RF-DETR Nano | 53,82 | 19,65 | 72,52 | 53,64 |

Desglose por pais en el test split:

| Pais | mAP@50 | mAP@50-95 | Imagenes de test |
|---|---:|---:|---:|
| Australia | 55,34 | 21,2 | 281 |
| China | 83,83 | 38,19 | 200 |
| Japon | 69,56 | 37,73 | 60 |
| Mexico | 63,8 | 25,41 | 205 |
| Sudan | 72,84 | 32,3 | 30 |
| EE. UU. | 64,84 | 24,91 | 605 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 32,1 M de parametros y un backbone DINOv2, la inferencia a 512 px es ligera y cabe con holgura en GPU de consumo, pero no se publican cifras medidas.
- GPU recomendadas: no se indican en la model card. Por tamano de modelo, cualquier GPU consumer con al menos 4-6 GB de VRAM deberia ser suficiente en FP32/FP16; para lotes grandes o entrenamiento se recomienda una GPU de datacenter (A100, H100, L40S) o una RTX 4090.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores; no hay confirmacion del autor.
- Opciones de despliegue: libreria `rfdetr` (documentada por el autor) con pesos `.pth`; no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (GWHD) | mAP@50-95 (GWHD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 512 px | 64,51 | 26,12 | Apache 2.0 | Hugging Face (`dronefreak/gwhd-rfdetr-small`) |
| RF-DETR Medium | no disponible | 512 px | 67,1 | 27,11 | no disponible en la informacion | Zoo de DetectionBench |
| RF-DETR Nano | no disponible | 512 px | 53,82 | 19,65 | no disponible en la informacion | Zoo de DetectionBench |
| YOLOv8s | no disponible | 512 px | 68,29 | 29,48 | no disponible en la informacion | Zoo de DetectionBench |
| YOLO11x | no disponible | 512 px | 74,25 | 34,92 | no disponible en la informacion | Zoo de DetectionBench |

Frente a RF-DETR Medium, este modelo sacrifica unos 2,6 puntos de mAP@50 a cambio de menor tamano; frente a RF-DETR Nano gana mas de 10 puntos de mAP@50. La familia YOLO (v8s, v8m, 26s, 26m, 11x) supera en mAP a RF-DETR Small en este dataset, aunque el modelo mantiene un recall competitivo (63,61, por encima de YOLOv8n y YOLO26m).

## Limitaciones y advertencias

- Clase unica: solo detecta `wheat_head`; no distingue variedades, enfermedades ni otras partes de la planta.
- Rendimiento desigual por pais: Australia (55,34 mAP@50) y Mexico (63,8) quedan muy por debajo de China (83,83), lo que sugiere sensibilidad a condiciones de captura, genotipos y estadios de crecimiento no representados.
- Generalizacion no probada: el propio autor advierte que el rendimiento en variedades o condiciones de campo ausentes del dataset es desconocido.
- Riesgo de alucinacion y falsos positivos en escenas muy densas: con cajas pequenas, solapadas y ocluidas, la precision del 77,6 % implica un porcentaje no trivial de detecciones incorrectas; conviene calibrar el umbral de confianza por aplicacion.
- Sesgos de dataset: las imagenes provienen de un conjunto limitado de instituciones y paises; el desglose por pais muestra un sesgo claro hacia el dominio de China.
- Resolucion fija de evaluacion (512 px): espigas muy pequenas en imagenes de alta resolucion pueden requerir reescalado o tiling, con el coste computacional asociado.
- Licencia: el modelo es Apache 2.0 (uso comercial permitido con atribucion); el dataset GWHD es CC BY 4.0 (atribucion obligatoria, uso comercial permitido). Verificar el cumplimiento de atribucion en productos derivados.
- Caveat de publicacion: los resultados del model-index estan marcados como no verificados (`verified: false`) y el recuento de parametros figura como no verificado en Hugging Face.
- Descargas muy bajas (67) y un solo like: ecosistema de soporte limitado, sin garantia de mantenimiento.
- No dispone de cuantizaciones publicadas ni formatos de despliegue alternativos (ONNX, TensorRT), lo que puede complicar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-small
- Dataset GWHD: https://huggingface.co/datasets/dronefreak/GWHD
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Paper GWHD 2021 (Plant Phenomics): https://doi.org/10.34133/2021/9846158
- Paper GWHD 2020 (Plant Phenomics): https://doi.org/10.34133/2020/3521
- Referencia arXiv 2511.09554: https://arxiv.org/abs/2511.09554
- Referencia arXiv 2304.07193: https://arxiv.org/abs/2304.07193
