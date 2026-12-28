# MBARI-org/megamidwater

## Resumen

megamidwater es un detector de objetos de una sola clase ("object") desarrollado por MBARI-org (Monterey Bay Aquarium Research Institute) para imagenes submarinas. Se basa en la arquitectura YOLOv5 (libreria yolov5 7.0.7) y fue entrenado sobre datos de ROV y AUV del propio MBARI, partiendo de un ajuste fino de MegaFishDetector (Yang et al. 2023). El modelo responde a la tarea de deteccion generica de organismos en la zona mesopelagica ("midwater"), un dominio donde las clases son extremadamente long-tailed y no resulta practico entrenar un detector con cientos de categorias superpuestas.

El entrenamiento forma parte del proyecto de beca de 2024 de Tarun Sharma (California Institute of Technology), titulado "Making use of unlabeled data: Comparing strategies for marine animal detection in long-tailed datasets using self-supervised and semi-supervised pre-training". El modelo se publica bajo licencia Apache 2.0, ocupa aproximadamente 0,2 GB en el repositorio y esta pensado como punto de partida para fine-tuning en datasets propios.

Es relevante ahora porque ofrece un baseline ligero y abierto, con licencia permisiva, para pipelines de analisis de video submarino en investigacion oceanografica y monitorizacion ambiental, evitando partir de detectores genericos de COCO que no estan adaptados al dominio bajo el agua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (detector de objetos de una etapa, backbone CSPDarknet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision por computador; la inferencia se hace a resolucion configurable, 1280 px en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | apache-2.0 |
| Formato de pesos | pesos de YOLOv5 (formato nativo PyTorch .pt), repositorio de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un YOLOv5 estandar, un detector de una etapa con backbone CSPDarknet, cuello PANet y cabeza de prediccion anclada; la libreria declarada es yolov5 7.0.7 y el modelo se carga con `yolov5.load('MBARI-org/megamidwater')`. Se entrena con una unica clase llamada "object", lo que reduce el problema a localizacion mas diferenciacion de primer plano frente a fondo marino. La resolucion utilizada en la inferencia de ejemplo es de 1280 px, coherente con imagenes de alta resolucion de camaras de ROV y AUV.

El entrenamiento parte de MegaFishDetector (Yang et al. 2023), que fue entrenado con la combinacion de seis datasets submarinos, y se ajusta fino con datos internos de ROV y AUV de MBARI (dataset i2MAP y VARS). El proyecto de beca asociado evalua estrategias de pre-entrenamiento autosupervisado y semisupervisado para datasets long-tailed, lo que sugiere que el objetivo es aprovechar datos sin etiquetar del dominio marino. No se dispone de informacion detallada sobre numero de imagenes de entrenamiento, epocas, recetas de aumentos ni regimen de regularizacion; la model card solo documenta el comando de fine-tuning: `yolov5 train --data data.yaml --img 1280 --batch 16 --weights mbari-org/megamidwater-yolov5 --epochs 10`.

No hay indicios de RLHF, DPO ni tecnicas de refinamiento por preferencias, ya que no aplican a deteccion de objetos.

## Capacidades

- Deteccion de objetos de una sola clase ("object") en imagenes submarinas.
- Generacion de cajas delimitadoras con puntuacion de confianza y umbrales NMS configurables (`conf`, `iou`, `agnostic`, `multi_label`, `max_det`).
- Inferencia sobre imagenes a resolucion configurable (ejemplo proporcionado a 1280 px).
- Integracion directa con la libreria `yolov5` de PyPI mediante `yolov5.load` y salida en pandas (`results.pandas().xyxy[0]`).
- Fine-tuning sobre datasets propios mediante el comando `yolov5 train` con pesos preentrenados del modelo.
- No soporta tool calling, razonamiento multi-paso, agentes ni comprension multimodal en lenguaje natural: es exclusivamente un detector visual.

## Casos de uso

- Conteo y localizacion de organismos en transectos de ROV/AUV: el modelo detecta cajas de la clase "object" sobre fotogramas de video submarino, permitiendo cuantificar biomasa aparente y densidad a lo largo de rutas de muestreo. Es adecuado porque esta entrenado específicamente en imagenes de midwater de MBARI y parte de un backbone ajustado a dominio marino.
- Pre-etiquetado para acelerar la creacion de datasets: los resultados (`results.pandas().xyxy[0]`) se pueden exportar como etiquetas iniciales para anotacion manual en herramientas como CVAT o Label Studio. Reduce el coste de etiquetado en datasets long-tailed.
- Filtrado de fotogramas relevantes en archivos de video masivos: con `max_det` y `conf` ajustados, se puede descartar automaticamente fotogramas sin detecciones y centrar la revision humana en los segmentos con biologia.
- Monitorizacion de habitat en campanas oceanograficas: integrado en un pipeline de procesado batch (por ejemplo, sobre discos de almacenamiento de cruceros) para generar mosaicos de detecciones georreferenciadas.
- Baseline para comparativas de metodos de deteccion marina: dado que la model card lo publica con DOI y licencia Apache 2.0, sirve como referencia reproducible frente a modelos autosupervisados o semisupervisados del mismo proyecto.
- Punto de partida para fine-tuning en nuevas clases o taxones: el comando `yolov5 train` con `--img 1280 --batch 16` permite adaptar el detector a un dataset propio con etiquetas especificas (por ejemplo, medusas, ctenoforos o larvas) sin partir de cero.
- Analisis de imagenes de camaras remotas o landers bentonicos: siempre que el dominio visual se parezca al de ROV/AUV, el modelo puede aplicar deteccion generica antes de pasar a clasificadores especificos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index son los siguientes:

| Modelo | Tarea | Metrica | Valor | Dataset | Split | Verificado |
|---|---|---|---|---|---|---|
| mbari-org/megamidwater-yolov5 | Object Detection | mAP@0.5 (declarado como precision) | 0,73555 | MBARI i2MAP and VARS (no publico) | validation | no |

El valor procede de un dataset interno no publico, por lo que no es reproducible externamente. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un YOLOv5 con pesos de ~0,2 GB, la inferencia cabe previsiblemente en GPUs de consumo, pero el dato exacto no esta documentado.
- GPU recomendadas: no disponible. En el ejemplo de la model card la inferencia se ejecuta con `size=1280`, lo que incrementa el uso de memoria respecto a resoluciones estandar de 640 px.
- Compatibilidad con GPU de consumo: probable, ya que YOLOv5 esta disenado para ejecutarse en GPUs consumer; sin embargo, no se proporcionan requisitos oficiales.
- Opciones de despliegue: libreria `yolov5` de PyPI (`pip install -U yolov5`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MBARI megamidwater | YOLOv5 (una etapa, una clase) | no disponible | no aplica (vision) | mAP@0.5 0,73555 en validacion interna | apache-2.0 | Hugging Face (MBARI-org/megamidwater) |
| MegaFishDetector (Yang et al. 2023) | YOLOv5 ajustado a seis datasets submarinos | no disponible | no aplica | no disponible | no disponible en esta ficha | fuente del fine-tuning de este modelo |
| YOLOv5 estandar (Ultralytics) | YOLOv5 (80 clases COCO) | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 / AGPL según version | ampliamente disponible |
| Detector generico COCO (por ejemplo YOLOv8) | YOLOv8 | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 / licencia comercial aparte | ampliamente disponible |

Observacion: la principal diferencia frente a YOLOv5 o YOLOv8 genericos es la especializacion en imagenes submarinas de midwater y la licencia Apache 2.0, mas permisiva que las AGPL de Ultralytics.

## Limitaciones y advertencias

- El modelo es de una sola clase ("object"): no distingue especies ni taxones, solo propone regiones donde hay algo que se parece a un organismo.
- El rendimiento declarado (mAP@0.5 = 0,73555) se mide sobre un dataset interno no publico (MBARI i2MAP y VARS); no esta verificado externamente y puede no trasladarse a otros entornos, camaras o condiciones de iluminacion.
- Sesgos conocidos: entrenado con datos de ROV y AUV de MBARI, por lo que puede degradarse en imagenes de otras zonas, profundidades o tipos de camaras; tambien en datasets long-tailed con especies raras.
- Riesgo de falsos positivos en fondos con texturas o particulas marinas; los umbrales `conf` e `iou` deben calibrarse para cada dominio.
- La model card declara `inference: false` en los metadatos, aunque el ejemplo de la model card muestra como hacer inferencia con la libreria `yolov5`; conviene validar el entorno de ejecucion antes de usarlo en produccion.
- No hay informacion sobre cuantizacion ni requisitos de VRAM oficiales; hay que medirlos en el despliegue concreto.
- Idiomas: la etiqueta de idioma es `en` y las etiquetas de salida son solo nombres genericos; no hay capacidades linguisticas.
- Uso comercial: Apache 2.0 lo permite con atribucion y manteniendo el aviso de licencia. Conviene revisar la licencia de los modelos base (MegaFishDetector y YOLOv5 de Ultralytics) para confirmar compatibilidad en productos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBARI-org/megamidwater
- DOI del modelo: https://doi.org/10.57967/hf/12649
- Model card (YOLOv5): https://huggingface.co/MBARI-org/megamidwater-yolov5
- Proyecto de beca 2024 (PDF): https://www.mbari.org/wp-content/uploads/Sharma_Tarun.pdf
- Paper de MegaFishDetector en arXiv: https://arxiv.org/abs/2305.02330
- Libreria yolov5-pip: https://github.com/fcakyon/yolov5-pip
- Contacto indicado por el autor: dcline@mbari.org
