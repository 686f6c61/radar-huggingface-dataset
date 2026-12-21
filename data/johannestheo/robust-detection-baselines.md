# JohannesTheo/robust-detection-baselines

## Resumen

`robust-detection-baselines` es una colección de checkpoints preentrenados en formato `.safetensors` publicada por el usuario JohannesTheo, asociada al artículo de TMLR 2026 "Robustness and Out-of-Distribution Generalization in Object Detection and Instance Segmentation Models". No es un modelo generativo ni un LLM: es un repositorio de referencia con 275 checkpoints de detectores e instanciadores (fundamentalmente Mask R-CNN con distintos backbones) orientados a medir robustez y generalización fuera de distribución (OOD).

El repositorio cubre una exploración sistemática de 44 backbones bajo el mismo protocolo de entrenamiento (Mask R-CNN, schedule 3x con Large Scale Jittering) y evalúa cada checkpoint en MS-COCO, NAO, COCO-O, COCO-C y OCS-COCO, reportando métricas de precisión nominal, robustez efectiva (ER) y precisión corrupta (mPC/rPC). Su relevancia actual radica en que ofrece una línea base reproducible y comparable para investigar robustez en detección y segmentación, un área donde los benchmarks de OOD están menos estandarizados que en clasificación.

El tamaño del repositorio es de 65,3 GB, con 0 descargas y 0 likes en el momento de la consulta. El pipeline declarado es `object-detection` y la licencia es `apache-2.0-and-third-party` (etiquetada como `other` en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN con FPN y distintos backbones (TransNeXt, DAT++, BiFormer, InternImage, MogaNet, SMT, ResNet, Swin, MaxViT, entre otros); no es un transformer generativo |
| Parametros totales | Variable por checkpoint: 42,2 M (SMT-S) a 48,9 M (InternImage-T) en los backbones de la tabla; el total del detector no se detalla en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | apache-2.0-and-third-party (declarada como `other` en la model card) |
| Formato de pesos | safetensors (con metadatos embebidos: config, metricas, licencia, URL de W&B y comando de evaluacion) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a detectores de dos etapas tipo Mask R-CNN con Feature Pyramid Network (FPN) sobre backbones de vision variados. La exploracion de backbones incluye familias como TransNeXt-T, DAT-T++, BiFormer-S, InternImage-T, MogaNet-S y SMT-S, todas inicializadas con pesos preentrenados en ImageNet-1k (etiqueta `in1k`) y entrenadas sobre MS-COCO con schedule `swin_mm_3x` y pipeline de datos `train_lsj.py` (Large Scale Jittering). El protocolo de evaluacion principal usa resize por lado corto a 800 px (`1333x800`, registrado como `val.se_800`).

El repositorio no documenta en la informacion proporcionada el numero de tokens ni la composicion detallada del dataset de entrenamiento mas alla de MS-COCO. Tampoco se indica si hubo tecnicas de aumento especificas para robustez OOD (por ejemplo, entrenamiento con corrupciones) o si los modelos son lineas base nominales evaluadas bajo corrupciones. La innovacion principal no es arquitectonica sino metodologica: un conjunto estandarizado de checkpoints con metricas de robustez (NAO, COCO-O, COCO-C, OCS-COCO, ER, mPC, rPC) y metadatos embebidos en cada `.safetensors` para reproducibilidad.

## Capacidades

- Deteccion de objetos (bounding boxes) sobre imagenes naturales, con evaluacion en MS-COCO.
- Segmentacion de instancias (mascaras) y evaluacion de calidad de frontera (boundary AP).
- Evaluacion de robustez fuera de distribucion: NAO (imagenes OOD), COCO-O (corrupciones), COCO-C (corrupciones comunes) y OCS-COCO (objetos estilizados).
- Metricas de robustez efectiva (ER) y precision corrupta (mPC/rPC) calculadas por checkpoint.
- Integracion con MMDetection y con el codebase `robdet` del autor (`robdet.hub.list_models`, `get_model_info`).
- Carga directa via `hf://<run_name>` en el script de entrenamiento/evaluacion.
- Metadatos embebidos en la cabecera safetensors (config, metricas, licencia, URL de W&B, comando de eval).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Investigacion en robustez OOD: usar los 275 checkpoints como linea base para comparar metodos de aumento, regularizacion o arquitecturas bajo el mismo protocolo de evaluacion (MS-COCO, NAO, COCO-O, COCO-C).
- Seleccion de backbone para produccion: comparar TransNeXt-T (52,1 AP bbox en MS-COCO) frente a SMT-S (49,8 AP pero 24,3 AP en NAO) para decidir el compromiso entre precision nominal y robustez OOD segun el dominio objetivo.
- Reproduccion de resultados del paper TMLR 2026: cargar cualquier checkpoint via `hf://<run_name>` y ejecutar `train.py --val-only` con los pipelines `test_se_800.py` para replicar las tablas del articulo.
- Auditoria de modelos de deteccion: inspeccionar la cabecera safetensors (`safe_open(path).metadata()`) para extraer config, metricas y licencia de cada checkpoint sin ejecutar inferencia.
- Benchmarking de segmentacion de instancias: evaluar AP de mascara y boundary AP en SAMA-COCO y COCO-ReM usando los checkpoints del zoo.
- Desarrollo de pipelines de deteccion con MMDetection: reutilizar los ficheros de configuracion (`mask_rcnn_*.py`) como plantilla para entrenar detectores propios con backbones modernos.
- Analisis de corrupciones especificas: usar los desglosamientos por shift de COCO-O y COCO-C (disponibles en `manifest.json` y en las cabeceras) para identificar que tipo de corrupcion degrada mas cada backbone.

## Benchmarks y rendimiento

Resultados de la tabla de exploracion de backbones (Mask R-CNN, 3x LSJ, protocolo `val.se_800`, escala 0-100). AP^b = bbox, AP^m = mascara, AP^o = boundary; NAO w/o = sin imagenes OOD; ER = robustez efectiva; mPC/rPC = precision corrupta media/relativa.

| Backbone | MS-COCO AP^b | MS-COCO AP^m | MS-COCO AP^o | NAO AP^b | NAO w/o | COCO-O AP^b | COCO-O ER | COCO-C mPC | COCO-C rPC | OCS-obj mPC | OCS-obj rPC | Params (M) | MACs (G) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TransNeXt-T | 52,1 | 46,5 | 31,1 | 22,9 | 32,2 | 31,8 | 8,4 | 36,7 | 70,5 | 37,1 | 71,3 | 47,9 | 357 |
| DAT-T++ | 50,8 | 45,5 | 30,2 | 23,5 | 32,9 | 30,6 | 7,8 | 36,2 | 71,3 | 36,1 | 71,1 | 43,6 | 301 |
| BiFormer-S | 50,7 | 45,5 | 30,0 | 22,5 | 33,9 | 30,5 | 7,6 | 35,2 | 69,4 | 36,6 | 72,1 | 45,2 | 287 |
| InternImage-T | 50,0 | 45,1 | 29,7 | 23,2 | 32,0 | 26,8 | 4,3 | 32,6 | 65,1 | 33,9 | 67,8 | 48,9 | 275 |
| MogaNet-S | 49,9 | 44,8 | 29,7 | 23,7 | 33,9 | 26,2 | 3,7 | 32,5 | 65,1 | 33,0 | 66,1 | 45,0 | 276 |
| SMT-S | 49,8 | 44,5 | 29,6 | 24,3 | 34,3 | 25,8 | 3,4 | 32,7 | 65,8 | 34,1 | 68,6 | 42,2 | 350 |

La tabla completa de 44 backbones, asi como benchmarks adicionales (SAMA-COCO, COCO-ReM, desglose por shift de COCO-O, COCO-C segm/boundary, OCS-COCO completo/background y complejidad a 1280x800) estan en `manifest.json` y en las cabeceras de cada `.safetensors`. Los desgloses completos TIDE y por IoU estan en W&B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 42-49 M de parametros por backbone y el detector completo Mask R-CNN con FPN, la inferencia a 1333x800 cabe con holgura en GPUs de consumo (8-12 GB) en precision FP32/FP16.
- GPU recomendadas: el script de ejemplo usa `--nproc-per-node=8` (8 GPUs por nodo), lo que sugiere evaluacion/entrenamiento en nodos multi-GPU tipo A100/H100. Para inferencia individual no se especifica.
- GPU de consumo: por el tamano de parametros (decenas de millones) es esperable que quepa en RTX 3060/4060/4090, aunque no se documenta VRAM medida.
- Opciones de despliegue: MMDetection (via el codebase `robdet` del autor), carga directa de safetensors con `safetensors.safe_open`, y evaluacion con `train.py --val-only`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de una comparativa externa en la informacion proporcionada. Como referencia interna, la tabla de benchmarks anterior compara los backbones entre si bajo el mismo protocolo. Frente a lineas base estandar de Mask R-CNN con ResNet-50 (referencia habitual en MMDetection), este repositorio aporta checkpoints con backbones mas modernos y metricas OOD, pero no se incluyen en la informacion los numeros de ResNet-50 para comparar directamente.

| Modelo | Parametros (M) | Contexto | MS-COCO AP^b | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| TransNeXt-T (Mask R-CNN) | 47,9 | No aplica | 52,1 | apache-2.0-and-third-party | HF (`robust-detection-baselines`) |
| DAT-T++ (Mask R-CNN) | 43,6 | No aplica | 50,8 | apache-2.0-and-third-party | HF (`robust-detection-baselines`) |
| SMT-S (Mask R-CNN) | 42,2 | No aplica | 49,8 | apache-2.0-and-third-party | HF (`robust-detection-baselines`) |
| Mask R-CNN ResNet-50 (referencia MMDetection) | No disponible en la informacion | No aplica | No disponible en la informacion | Apache-2.0 (MMDetection) | Disponible en MMDetection Model Zoo |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni multilingues.
- El repositorio pesa 65,3 GB y contiene 275 checkpoints; la descarga completa puede ser costosa y conviene seleccionar checkpoints concretos.
- La licencia es `apache-2.0-and-third-party` (etiquetada como `other`), lo que implica que algunos componentes o pesos de terceros pueden tener terminos adicionales; es necesario revisar el fichero `LICENSE` antes de uso comercial.
- Los modelos estan entrenados sobre MS-COCO; el rendimiento en dominios muy distintos puede degradarse (los propios resultados de NAO y COCO-O muestran caidas notables respecto a MS-COCO).
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de falsos positivos y detecciones erroneas en escenarios OOD, documentado en las metricas de robustez.
- No se documentan sesgos especificos ni composicion del dataset mas alla de MS-COCO.
- No hay informacion sobre cuantizacion, latencia ni throughput en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente (creado en diciembre de 2026) sin validacion comunitaria amplia.
- La evaluacion principal usa un protocolo concreto (`val.se_800`, 1333x800); resultados con otras resoluciones o pipelines pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/JohannesTheo/robust-detection-baselines
- Paper (OpenReview, TMLR): https://openreview.net/forum?id=M2Kw5EHTsC
- Codebase (GitHub): https://github.com/JohannesTheo/robust-detection-baselines
- Logs y curvas (Weights & Biases): https://wandb.ai/theodoridis/robust-detection-baselines
- Indice legible por maquina: `manifest.json` (en el repositorio de Hugging Face)
- Ejemplo de run en W&B: https://wandb.ai/theodoridis/robust-detection-baselines/runs/1o44rchh
