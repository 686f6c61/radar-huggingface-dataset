# guarin/rt-detr-v2-object-detection-ade20k-things-det

## Resumen

rt-detr-v2-object-detection-ade20k-things-det es un modelo de deteccion de objetos basado en la arquitectura RT-DETR v2, desarrollado por el usuario guarin como un fine-tuning del checkpoint oficial PekingU/rtdetr_v2_r18vd. El modelo parte de un backbone ResNet-18 y ha sido reentrenado sobre un dataset no especificado (la model card no documenta la composicion de los datos), probablemente derivado de las anotaciones de deteccion de objetos del conjunto ADE20K (categoria "things").

Se trata de un modelo compacto, con unos 20,1 millones de parametros totales y un tamano de repositorio de 0,2 GB, lo que lo hace muy ligero y apto para despliegue en entornos con recursos limitados. El entrenamiento se realizo con Hugging Face Jobs sobre hardware a10g-small durante 2000 pasos (aproximadamente 6,2 epocas), alcanzando un mAP50-95 de 0,2791 en el conjunto de evaluacion.

Su relevancia es limitada pero concreta: sirve como ejemplo de fine-tuning reproducible de RT-DETR v2 con la libreria Transformers y como punto de partida para tareas de deteccion en dominios con clases propias. No obstante, la ausencia de documentacion sobre el dataset y las clases dificulta su uso directo en produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (transformer detector end-to-end con backbone ResNet-18) |
| Parametros totales | 20.128.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RT-DETR v2 del checkpoint base PekingU/rtdetr_v2_r18vd, un detector end-to-end que combina un backbone convolucional ResNet-18 con un encoder transformer y un decoder de consultas (queries) que predice directamente las cajas y clases sin necesidad de NMS posterior. Esta variante v2 incorpora mejoras en la eficiencia del encoder respecto a la primera version de RT-DETR.

El fine-tuning se realizo con Hugging Face Jobs sobre hardware `a10g-small`, con un learning rate de 1e-4, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 10 %, batch de entrenamiento de 16, batch de evaluacion de 32, semilla 42 y 2000 pasos totales (aproximadamente 6,19 epocas). El dataset de entrenamiento no esta documentado en la model card ("unknown dataset"). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un modelo de deteccion.

## Capacidades

- Deteccion de objetos en imagenes: prediccion de cajas delimitadoras y etiquetas de clase en una sola pasada.
- Deteccion end-to-end sin NMS: la arquitectura RT-DETR elimina la necesidad de post-procesado con supresion de no maximos.
- Fine-tuning sobre clases especificas: al derivar de ADE20K "things", esta ajustado a un conjunto concreto de categorias (no documentado en la model card).
- Inferencia ligera: 20,1 millones de parametros permiten ejecucion en CPU y GPU de gama baja.
- Compatibilidad con Transformers: se carga mediante `AutoModelForObjectDetection` y el pipeline `object-detection`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modalidades de audio o texto.

## Casos de uso

- Deteccion de objetos en imagenes de escenas interiores: el modelo, ajustado sobre categorias tipo ADE20K, puede localizar objetos cotidianos (muebles, utensilios, etc.) en fotografias de interiores, siempre que se validen las clases reales del checkpoint.
- Prototipado rapido de pipelines de vision: gracias a su tamano reducido y a la integracion con Transformers, sirve para montar un detector funcional en pocas lineas de codigo antes de invertir en modelos mayores.
- Fine-tuning adicional sobre dominios propios: el checkpoint es un buen punto de partida para reentrenar con un dataset especifico (por ejemplo, deteccion de productos en estanterias) partiendo de una base ya ajustada.
- Inferencia en dispositivos con recursos limitados: con 20,1 M de parametros y pesos safetensors de 0,2 GB, puede ejecutarse en GPUs de gama baja o incluso en CPU para tareas de baja frecuencia.
- Educacion e investigacion: util como ejemplo reproducible de entrenamiento con Hugging Face Jobs y de evaluacion con metricas COCO (mAP50, mAP75, mAP50-95).
- Pre-etiquetado semi-automatico: puede generar cajas candidatas sobre grandes lotes de imagenes para que un humano las revise, acelerando la anotacion de datasets propios.
- Comparacion de arquitecturas: sirve como referencia ligera de RT-DETR v2 frente a detectores basados en YOLO o DETR clasico en experimentos academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas adicionales; los datos provienen de la tabla de entrenamiento de la model card):

| Metrica | Valor final (paso 2000) |
|---|---|
| Loss de validacion | 7,2897 |
| mAP50-95 | 0,2791 |
| mAP50 | 0,3889 |
| mAP75 | 0,3022 |

Evolucion del mAP50-95 durante el entrenamiento:

| Paso | Epoca | mAP50-95 | mAP50 | mAP75 |
|---|---|---|---|---|
| 200 | 0,62 | 0,1189 | 0,1721 | 0,1287 |
| 600 | 1,86 | 0,2292 | 0,3245 | 0,2496 |
| 1000 | 3,10 | 0,2607 | 0,3669 | 0,2811 |
| 1400 | 4,33 | 0,2731 | 0,3816 | 0,2977 |
| 1800 | 5,57 | 0,2787 | 0,3883 | 0,3016 |
| 2000 | 6,19 | 0,2791 | 0,3889 | 0,3022 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (20,1 M de parametros, aproximadamente 80 MB de pesos); en FP16 alrededor de 40 MB, mas memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entreno en una NVIDIA A10G (a10g-small), por lo que esa es una referencia valida para reentrenamiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline `object-detection` de Transformers, `AutoModelForObjectDetection`, exportacion a ONNX, y servidores de inferencia compatibles con Transformers (por ejemplo, TGI no aplica a vision; usar TorchServe o un endpoint de Hugging Face). El tag `endpoints_compatible` indica compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guarin/rt-detr-v2-object-detection-ade20k-things-det | 20,1 M | no aplica | 0,2791 (eval. autor) | apache-2.0 | Hugging Face |
| PekingU/rtdetr_v2_r18vd (base) | ~20 M | no aplica | no disponible en la informacion | apache-2.0 | Hugging Face |
| PekingU/rtdetr_v2_r50vd | no disponible | no aplica | no disponible en la informacion | apache-2.0 | Hugging Face |
| YOLOv8n (referencia de la misma categoria ligera) | ~3,2 M | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |

La comparacion cuantitativa con alternativas no puede realizarse con rigor porque la informacion proporcionada no incluye resultados de benchmarks de los modelos de referencia. El mAP50-95 de 0,2791 corresponde a un dataset de evaluacion no documentado, por lo que no es directamente comparable con cifras COCO publicas.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "unknown dataset", por lo que se desconocen las clases reales, el numero de imagenes y la distribucion de categorias.
- Rendimiento moderado: un mAP50-95 de 0,2791 es bajo en terminos absolutos y sugiere que el modelo no es adecuado para produccion sin un reentrenamiento o validacion adicional.
- Riesgo de falsos positivos y negativos: al ser un fine-tuning corto (6,19 epocas) sobre un dataset desconocido, la calibracion de confianza puede ser deficiente.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset, por lo que no se pueden evaluar sesgos demograficos, geograficos o de clase.
- Limitacion de dominio: el nombre sugiere que las clases provienen de ADE20K "things"; fuera de ese dominio el rendimiento probablemente caiga de forma abrupta.
- Sin soporte de texto ni multilingue: es un modelo exclusivamente de vision; no procesa lenguaje.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni documentacion sobre el origen de los datos, lo que puede afectar a la trazabilidad legal en produccion.
- Sin resultados de benchmarks comparativos publicados: el model-index esta vacio y no hay evaluaciones externas.
- Repositorio con muy poca actividad (27 descargas, 0 likes en el momento de la consulta): no hay senales de mantenimiento o soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guarin/rt-detr-v2-object-detection-ade20k-things-det
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Paper de RT-DETR (referencia de la arquitectura base): no disponible en la informacion proporcionada
- Repositorio oficial de RT-DETR: no disponible en la informacion proporcionada
- Documentacion de Transformers para deteccion de objetos: no disponible en la informacion proporcionada
- Hugging Face Jobs: no disponible en la informacion proporcionada
- Dataset ADE20K: no disponible en la informacion proporcionada
