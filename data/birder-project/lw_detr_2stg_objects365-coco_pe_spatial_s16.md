# birder-project/lw_detr_2stg_objects365-coco_pe_spatial_s16

## Resumen

`lw_detr_2stg_objects365-coco_pe_spatial_s16` es un detector de objetos de dos etapas basado en LW-DETR, publicado por el proyecto birder. Combina una arquitectura transformer de deteccion en tiempo real (LW-DETR) con un backbone visual Perception Encoder (PE-Spatial S/16) y se ha inicializado desde un checkpoint preentrenado en Objects365-2020 antes de ajustarse en COCO 2017 (80 clases).

El modelo resuelve la tarea de deteccion de objetos con un compromiso entre precision y coste computacional: con 32,2 millones de parametros alcanza 55,22 mAP a 640x640 px sobre COCO, un resultado competitivo frente a detectores tipo YOLO de tamano similar. Su relevancia radica en que demuestra que un transformer de deteccion puede sustituir a los detectores convolucionales clasicos en escenarios de tiempo real, y en que aprovecha un backbone de Perception Encoder entrenado con datos a gran escala.

El entrenamiento empleo resoluciones multiples muestreadas entre 512 y 672 px, seguidas de una etapa final a resolucion fija de 640 px. El modelo se distribuye bajo licencia Apache 2.0 y se integra en la libreria `birder`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LW-DETR de dos etapas con backbone Perception Encoder PE-Spatial S/16 |
| Parametros totales | 32,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); tamano de entrada 640 x 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch cargados via libreria `birder`; tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno LW-DETR (Lightweight DETR), un detector transformer de dos etapas pensado para deteccion en tiempo real. La primera etapa genera propuestas de regiones y la segunda refina las cajas y clasifica. El backbone es un Perception Encoder en variante PE-Spatial S/16, que aporta representaciones visuales densas y espacialmente alineadas. Las operaciones de Deformable Attention se ejecutan con kernels personalizados optimizados; si aparecen problemas de compilacion, puede activarse la implementacion pura de PyTorch definiendo la variable de entorno `DISABLE_CUSTOM_KERNELS=1` antes de cargar el modelo.

El entrenamiento parte de un checkpoint preentrenado en Objects365-2020 (birder-project/lw_detr_2stg_objects365_pe_spatial_s16) y se ajusta posteriormente en COCO 2017 con 80 clases. Durante el ajuste se emplearon resoluciones multiples muestreadas entre 512 y 672 px, con una etapa final a 640 px fijos. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un detector).

## Capacidades

- Deteccion de objetos en imagenes RGB con 80 clases de COCO 2017.
- Salida estructurada con cajas en formato `[x1, y1, x2, y2]`, etiquetas de clase y puntuaciones de confianza.
- Funcionamiento con resolucion dinamica: la transformacion de inferencia puede adaptarse al tamano de entrada (`dynamic_size=model_info.signature["dynamic"]`).
- Robustez a distintas resoluciones de entrada (evaluado entre 576 y 672 px).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Deteccion de objetos en tiempo real en video: con 32,2 M de parametros y 55,22 mAP a 640 px, el modelo es adecuado para pipelines de videovigilancia o analisis de trafico donde se necesita procesar fotogramas a alta cadencia en GPU de gama media.
- Automatizacion de inventario y comercio minorista: deteccion de productos en estanterias o imagenes de catalogo, aprovechando las 80 clases de COCO como base y el ajuste fino posterior sobre clases propias.
- Sistemas de asistencia a la conduccion: deteccion de peatones, vehiculos y senales de trafico en imagenes de camara, con la precision de mAP@0.50 de 74,39 a 640 px como referencia.
- Analisis de imagenes aereas o de dron: la capacidad de trabajar con resoluciones variables entre 576 y 672 px permite adaptar la entrada a la escala de los objetos en escenas de gran tamano.
- Moderacion de contenido visual: localizacion de objetos y personas en imagenes enviadas por usuarios para filtrar contenido no deseado en plataformas.
- Pipeline de anotacion asistida: generacion automatica de cajas candidatas que un anotador humano revisa y corrige, reduciendo el coste de crear datasets propios.
- Integracion en aplicaciones de vision embebida: el reducido numero de parametros (32,2 M) y el repo de 0,3 GB facilitan el despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO 2017:

| Resolucion | mAP | mAP @ 0.50 | mAP @ 0.75 |
|---|---|---|---|
| 576 x 576 px | 53,85 | 73,37 | 58,19 |
| 608 x 608 px | 54,59 | 73,92 | 59,00 |
| 640 x 640 px | 55,22 | 74,39 | 59,72 |
| 672 x 672 px | 55,34 | 74,74 | 60,22 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 32,2 M de parametros en precision FP32 el peso del modelo ronda los 130 MB, y en FP16 alrededor de 65 MB, mas el coste de activaciones que depende del tamano de lote y de la resolucion de entrada.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: libreria `birder` (PyTorch) con `birder.load_pretrained_model` y `birder.inference.detection.infer_image`; no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento COCO | Licencia |
|---|---|---|---|---|
| lw_detr_2stg_objects365-coco_pe_spatial_s16 | 32,2 M | 640 x 640 px | 55,22 mAP a 640 px | Apache 2.0 |
| LW-DETR (paper original) | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Detectores YOLO de tamano similar | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos concretos de modelos comparables para completar la comparativa con cifras verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse en COCO 2017, hereda los sesgos de ese dataset (clases desbalanceadas, predominio de escenas cotidianas).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y falsos negativos en detecciones con baja confianza.
- Limitaciones de contexto o idioma: no tiene capacidades linguisticas; las 80 clases de COCO estan definidas en ingles y no se garantiza generalizacion a clases fuera de ese conjunto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de los datasets de entrenamiento (Objects365 y COCO) por si imponen restricciones adicionales.
- Caveat de produccion: el modelo depende de kernels personalizados de Deformable Attention; si la compilacion falla en el entorno de despliegue, es necesario definir `DISABLE_CUSTOM_KERNELS=1`, lo que puede afectar al rendimiento.
- La resolucion de entrada debe respetar el rango de entrenamiento (512-672 px, con 640 px como referencia) para no degradar la precision.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/lw_detr_2stg_objects365-coco_pe_spatial_s16
- Modelo base: https://huggingface.co/birder-project/lw_detr_2stg_objects365_pe_spatial_s16
- Paper LW-DETR: https://arxiv.org/abs/2406.03459
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
