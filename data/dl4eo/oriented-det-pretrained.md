# dl4eo/oriented-det-pretrained

## Resumen

OrientedDet pretrained es una coleccion de checkpoints preentrenados para deteccion de objetos orientados (oriented bounding boxes, OBB) en imagenes aereas y de satelite, desarrollada por DL4EO y publicada bajo el nombre `dl4eo/oriented-det-pretrained`. A diferencia de los modelos de deteccion clasicos (HBB, bounding boxes alineados a los ejes), estos detectores predicen rectangulos rotados, lo que resulta critico en teledeteccion donde barcos, aviones y puentes aparecen en cualquier angulo. La libreria asociada, `oriented-det`, ofrece un comando `odet pretrained download <slug>` para descargar por identificador unidades concretas.

El repositorio agrupa multiples arquitecturas y backbones: variantes two-stage (Oriented R-CNN, Rotated Faster R-CNN) y one-stage (Rotated FCOS, Rotated RetinaNet, Rotated RTMDet, YOLO-OBB), con backbones ResNet, Swin Transformer y PKINet-V2-S. Los pesos se entrenan sobre DOTA v1.0 (le90) y HRSC2016, con informes oficiales de mAP50 (Task 1) y resultados held-out en el split de test de HRSC. Es relevante ahora porque cubre todo el espectro precision/coste en deteccion rotada con licencia Apache-2.0 sobre los pesos exportados, y porque el autor documenta explicitamente la diferencia entre metrica publicitaria y metrica oficial (incluyendo el aviso de evaluacion leaky en el manifiesto).

El repositorio pesa 11,1 GB e incluye pares `.pth` (content-addressed) y ficheros sidecar `.json`/`.log`. La distribucion se hace por "slug" y no por nombre de fichero, y la primera version con slugs sin sufijo en Rotated RetinaNet (v0.3.1) interpreta estos como OBB (`use_hbb_for_matching: false`), reservando `*_hbb` para el modo circum-HBB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de detectores: Oriented R-CNN, Rotated Faster R-CNN, Rotated FCOS, Rotated RetinaNet, Rotated RTMDet, YOLO-OBB; backbones ResNet, Swin-T/S, PKINet-V2-S |
| Parametros totales | no disponible (depende del slug) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada visual; clases de DOTA/HRSC en ingles) |
| Licencia | Apache-2.0 (pesos OrientedDet); las licencias de los datasets DOTA/HRSC son separadas |
| Formato de pesos | `.pth` (PyTorch, content-addressed) mas sidecar `.json` y `.log` |
| Pipeline | object-detection |
| Libreria | oriented-det (`pip install oriented-det`) |
| Tamano del repo | 11,1 GB |
| Tarea | deteccion de objetos orientada (OBB) sobre imagen aerea/satellite |
| Descodificacion | NMS / decodificacion especifica por arquitectura (no disponible en detalle) |

## Arquitectura y entrenamiento

La coleccion combina detectores two-stage que generan propuestas rotadas y luego refinan (Oriented R-CNN, Rotated Faster R-CNN) con detectores one-stage que predicen directamente rectangulos orientados (Rotated FCOS, Rotated RetinaNet, Rotated RTMDet, YOLO-OBB). Los backbones varian entre CNN clasicos (ResNet), transformers jerarquicos (Swin-T y Swin-S) y PKINet-V2-S, una familia orientada especificamente a teledeteccion. Los slugs se distinguen por backbone, arquitectura, dataset (DOTA le90 o HRSC2016 le90), esquema de repeticion (1x, 3x, 12x) y modo de caja (OBB vs circum-HBB en RetinaNet).

El preentrenamiento usa DOTA v1.0 en angulo le90 (objetos de 0 a 90 grados) y HRSC2016, dos referencias estandar para deteccion aerea de barcos, aviones, vehiculos y estructuras. El autor advierte que los slugs de 3x en DOTA estan disenados para maximizar AP75, mientras que los de 1x son la base recomendada para finetuning; la metrica que aparece en el manifiesto del paquete (`eval_map50`) es leaky porque evalua sobre tiles de validacion vistos en entrenamiento, y la mAP50 publicitada en la model card corresponde a la tarea oficial DOTA Task 1. Solo los slugs con sufijo `_ms` usan multi-scale training/testing, y no son comparables directamente con los de escala unica.

## Capacidades

- Deteccion de objetos con cajas orientadas (OBB) en imagenes aereas y de satelite.
- Deteccion en cajas alineadas a ejes (circum-HBB) mediante slugs `*_hbb` en Rotated RetinaNet.
- Múltiples arquitecturas intercambiables para ajustar el equilibrio precision/latencia: two-stage de alta precision (Oriented R-CNN, Rotated Faster R-CNN), one-stage de alta velocidad (YOLO-OBB, Rotated RTMDet, Rotated FCOS) y Rotated RetinaNet como baseline.
- Soporte de backbones CNN (ResNet), transformer (Swin) y especificos de teledeteccion (PKINet-V2-S).
- Finetuning documentado sobre datasets relacionados como SSDD, HRSID y FAIR1M (no incluidos en el zoo de Hub; se indican como finetune local desde los slugs DOTA 1x).
- Multi-scale training/testing (variantes `_ms`).
- No es un modelo multimodal de lenguaje: no tiene soporte de tool calling, agentes ni generacion de texto.

## Casos de uso

- Deteccion de barcos en imagenes satelite: usar los checkpoints `oriented_rcnn_hrsc2016_le90_3x` (90,41% mAP50 en test held-out) para caracterizar embarcaciones en cualquier orientacion, donde los HBB tendrian alto solapamiento y modica precision.
- Inventario de aeronaves y vehiculos en imagenes aereas: los slugs DOTA de Oriented R-CNN (`oriented_rcnn_dota_le90_1x`, 76,73% mAP50 oficial) estan disenados para las 15 clases de DOTA (avion, barco, vehiculo grande, puente, etc.).
- Monitorizacion de infraestructura critica (puentes, puertos, depots): los detectores two-stage con backbone Swin (`oriented_rcnn_swin_t_dota_le90_1x`, 77,53%) capturan mejor objetos alargados en escenas complejas.
- Pipelines en tiempo cuasi-real con presupuesto de computo bajo: `yolo_obb_dota_le90_12x` (77,80% Task 1 single-scale) y `rotated_rtmdet_dota_le90_3x` (77,60%) ofrecen one-stage rapido para streaming de tiles satelite.
- Analisis de series temporales de teledeteccion: reentrenar en local los slugs DOTA 1x sobre datasets propios (SSDD, HRSID, FAIR1M) para tareas especificas, segun indica el autor.
- Baseline de investigacion en deteccion rotada: comparar arquitecturas con metricas oficiales (Task 1 mAP50, HRSC test) para abla estudios sobre backbones y estrategias de entrenamiento.
- Evaluacion de calidad de anotacion: usar los slugs con mejor mAP50 (por ejemplo `rotated_rtmdet_dota_le90_3x_ms`, 80,13% en MS/MS, o `oriented_rcnn_pkinet_v2_s_dota_le90_3x`, 78,52%) como propuesta previa para revision humana.

## Benchmarks y rendimiento

DOTA v1.0 le90 (Task 1 oficial, single-scale salvo filas `_ms`):

| Slug | Repeticion | Task 1 mAP50 |
|---|---|---|
| `oriented_rcnn_pkinet_v2_s_dota_le90_3x` | 3x | 78,52% |
| `yolo_obb_dota_le90_12x` | 12x SS | 77,80% |
| `rotated_rtmdet_dota_le90_3x` | 3x SS | 77,60% |
| `oriented_rcnn_swin_t_dota_le90_1x` | 1x | 77,53% |
| `oriented_rcnn_dota_le90_1x` | 1x | 76,73% |
| `oriented_rcnn_pkinet_v2_s_dota_le90_1x` | 1x | 76,71% |
| `oriented_rcnn_swin_s_dota_le90_1x` | 1x | 76,53% |
| `oriented_rcnn_dota_le90_3x` | 3x (AP75) | 74,88% |
| `rotated_faster_rcnn_dota_le90_1x` | 1x | 74,42% |
| `rotated_faster_rcnn_dota_le90_3x` | 3x (AP75) | 74,48% |
| `rotated_fcos_dota_le90_1x` | 1x | 73,07% |
| `rotated_fcos_dota_le90_3x` | 3x (AP75) | 72,91% |
| `rotated_retinanet_dota_le90_1x` | 1x OBB | 71,72% |
| `rotated_retinanet_dota_le90_3x` | 3x OBB | 73,89% |
| `rotated_retinanet_dota_le90_1x_hbb` | 1x circum-HBB | 67,87% |
| `rotated_retinanet_dota_le90_3x_hbb` | 3x circum-HBB | 70,70% |
| `rotated_rtmdet_dota_le90_3x_ms` | 3x MS/MS | 80,13% |
| `yolo_obb_dota_le90_12x_ms` | 12x MS/MS | 79,90% |

HRSC2016 le90 (test held-out):

| Slug | Repeticion | mAP50 |
|---|---|---|
| `oriented_rcnn_hrsc2016_le90_3x` | 3x | 90,41% |
| `rotated_faster_rcnn_hrsc2016_le90_3x` | 3x | 88,77% |
| `rotated_fcos_hrsc2016_le90_3x` | 3x | 88,34% |

Advertencia del autor: los datos de benchmarks del manifiesto (`eval_map50`) usan tiles de validacion leaky; las cifras de arriba son las oficiales (DOTA Task 1) o held-out (HRSC test). Las filas con `_ms` usan multi-scale y no son comparables cara a cara con las single-scale. No se reportan HumanEval, GSM8K, MMLU ni otros benchmarks de lenguaje (no aplican a este modelo).

## Requisitos de hardware

- Los pesos se distribuyen como `.pth` (no cuantizados publicados). El repo completo ocupa 11,1 GB, pero cada slug se descarga de forma independiente.
- VRAM estimada: no disponible en la model card. Como orden de magnitud orientativo (no confirmado por el autor), los detectores ResNet two-stage en inferencia suelen requerir entre 4 y 12 GB en funcion del tamano de tile y del backbone; Swin y PKINet-V2-S implican mayor huella de memoria.
- GPU recomendadas: no disponible. Para los one-stage (YOLO-OBB, RTMDet) cabe esperar uso en RTX 3090/4090 o superiores; los two-stage con Swin/PKINet pueden requerir A100/H100 o particionado de tiles a mayor resolucion.
- Consumer GPU: plausible para one-stage y ResNet en tiles pequenos; confirmar con pruebas locales.
- Despliegue: paquete `oriented-det` (`pip install oriented-det`) con descarga via `odet pretrained download <slug>` o `load_from_checkpoint: hf://<slug>`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican, es un modelo de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OrientedDet (Oriented R-CNN + PKINet-V2-S, 3x) | Detector rotado two-stage | no disponible | Imagen variable (tiles DOTA 1024x1024) | DOTA Task 1 mAP50 78,52% | Apache-2.0 (pesos) | Hub + libreria |
| OrientedDet (Rotated RTMDet 3x MS/MS) | Detector rotado one-stage | no disponible | Multi-scale | DOTA Task 1 mAP50 80,13% (MS/MS) | Apache-2.0 (pesos) | Hub + libreria |
| OrientedDet (YOLO-OBB 12x) | Detector rotado one-stage | no disponible | Single-scale | DOTA Task 1 mAP50 77,80% | Apache-2.0 (pesos) | Hub + libreria |
| Otros detectores rotados publicos (por ejemplo variantes OBB de Ultralytics o MMDetection) | Detector rotado | no disponible | Imagen variable | no disponible en esta ficha | varia (AGPL-3.0 en Ultralytics) | distintos repositorios |

La comparativa detallada frente a otros zoos OBB no disponible en la informacion proporcionada; la licencia Apache-2.0 sobre los pesos OrientedDet es un diferencial claro frente a alternativas con licencias copyleft como AGPL-3.0 en algunos ecosistemas YOLO.

## Limitaciones y advertencias

- La metrica `eval_map50` del manifiesto del paquete es leaky (tiles de validacion memorizados en entrenamiento); solo son fiables las cifras oficiales DOTA Task 1 y las HRSC test held-out reportadas en la model card.
- Los slugs DOTA 3x estan optimizados para AP75 (con menor mAP50) y no se recomiendan como punto de partida de finetuning; el autor indica finetune desde 1x para los slugs ResNet two-stage.
- SSDD, HRSID y FAIR1M no tienen zoo en Hub; hay que hacer finetune local desde los slugs DOTA 1x.
- Las licencias de los datasets DOTA y HRSC son independientes de la Apache-2.0 de los pesos; su uso comercial puede estar sujeto a sus propios terminos (ver el post del autor sobre Apache 2.0 vs DOTA/HRSC).
- Riesgo de sesgo y alucinacion (en el sentido de detecciones falsas): no se documenta analisis de sesgo; los modelos entrenados sobre DOTA/HRSC heredan la distribucion de clases y regiones geograficas de esos datasets.
- Cambio de comportamiento en v0.3.1: los slugs sin sufijo de Rotated RetinaNet pasan a OBB; los nombres de v0.3.0 sin sufijo permanecen para clientes antiguos, lo que puede causar confusion en scripts no actualizados.
- No hay garantia de generalizacion fuera de resoluciones y sensores similares a DOTA/HRSC; recomendable reentrenamiento local.
- No aplica soporte multilingue ni de texto; la salida es puramente de deteccion (clases y cajas rotadas).
- Entrada multimodal (visión-lenguaje) no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dl4eo/oriented-det-pretrained
- Libreria oriented-det: https://github.com/DL4EO/oriented-det
- Documentacion de pretrained: https://github.com/DL4EO/oriented-det/blob/main/pretrained/README.md
- Post sobre licencias Apache 2.0 frente a DOTA/HRSC: https://deeplearning.earth/posts/2026-09-10_oriented_det_apache_license_versus_dota/
- Paper o demo adicional: no disponible
