# dl4eo/oriented-det-pretrained

## Resumen

OrientedDet pretrained es una colección de checkpoints preentrenados para la librería `oriented-det` (`pip install oriented-det`), desarrollada por el equipo DL4EO. Se trata de un conjunto de detectores de objetos orientados (OBB, *oriented bounding boxes*) entrenados sobre los datasets DOTA v1.0 y HRSC2016, pensados para detección de objetos en imágenes aéreas y satelitales donde los objetos aparecen rotados arbitrariamente (barcos, aviones, vehículos, campos de cultivo, etc.).

El repositorio agrupa múltiples arquitecturas clásicas de detección adaptadas a cajas rotadas: Oriented R-CNN, Rotated Faster R-CNN, Rotated FCOS y Rotated RetinaNet, cada una con distintos schedules de entrenamiento (1× y 3×) y variantes de matching (OBB vs. circum-HBB). Los pesos se distribuyen por *slug* (no por nombre de fichero) y se cargan directamente vía `hf://` desde la librería, lo que simplifica el uso en *recipes* de entrenamiento y fine-tuning.

La relevancia actual del modelo radica en que cubre un nicho específico (detección orientada en teledetección) con pesos Apache-2.0 listos para fine-tuning, algo poco común en un ecosistema dominado por detectores de cajas alineadas a ejes (HBB). El repo ocupa 9,6 GB e incluye checkpoints `.pth` con sidecars `.json` y `.log`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Oriented R-CNN, Rotated Faster R-CNN, Rotated FCOS, Rotated RetinaNet (variantes OBB y circum-HBB) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pth` en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 (pesos); las licencias de los datasets DOTA y HRSC son independientes |
| Formato de pesos | `.pth` (PyTorch) con sidecar `.json` / `.log` |

## Arquitectura y entrenamiento

El paquete agrupa detectores de dos etapas (Oriented R-CNN, Rotated Faster R-CNN) y de una etapa (Rotated FCOS, Rotated RetinaNet), todos adaptados a la predicción de cajas orientadas. La innovación principal es el soporte nativo de *oriented bounding boxes* con distintas estrategias de matching: desde OBB puro (`use_hbb_for_matching: false`, por defecto en RetinaNet desde v0.3.1) hasta circum-HBB (caja alineada a ejes que circunscribe la OBB, disponible en slugs con sufijo `_hbb`).

Los entrenamientos se realizan sobre DOTA v1.0 (evaluación oficial Task 1, protocolo le90) y HRSC2016 (test held-out). Se ofrecen schedules 1× y 3×; el autor recomienda explícitamente hacer fine-tuning desde los checkpoints 1×, no desde los 3×, ya que los 3× están orientados a métricas AP75 y presentan memorización de *tiles* de validación (evaluación *leaky*). No se detalla el número de tokens ni la composición exacta del dataset más allá de las fuentes DOTA y HRSC2016.

## Capacidades

- Detección de objetos orientados (OBB) en imágenes aéreas y satelitales.
- Predicción de cajas rotadas con ángulo (le90, ángulos en rango [0, 90)).
- Soporte de múltiples arquitecturas intercambiables mediante *slugs*.
- Variantes con matching OBB y circum-HBB.
- Carga directa desde Hugging Face vía `hf://` en *recipes* de la librería.
- Fine-tuning sobre datasets propios (SSDD, HRSID, FAIR1M u otros) partiendo de los checkpoints DOTA 1×.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Detección de barcos en imágenes satelitales: los checkpoints `oriented_rcnn_dota_le90_1x` (76,73% mAP50) son adecuados para localizar embarcaciones con orientación arbitraria en puertos y mar abierto, donde las cajas alineadas a ejes generan solapamientos excesivos.
- Monitorización de tráfico aéreo y aeropuertos: detección de aviones en pistas con Rotated Faster R-CNN o Oriented R-CNN, aprovechando la capacidad de predecir ángulos precisos.
- Inventario de vehículos en parkings y carreteras: Rotated FCOS (73,07% mAP50) ofrece un detector de una etapa con menor coste computacional para despliegues de alto throughput.
- Análisis de infraestructura urbana: detección de campos de cultivo, piscinas, campos deportivos y otras estructuras alargadas donde la orientación es informativa.
- Fine-tuning sobre datasets específicos de dominio: el autor indica que SSDD, HRSID y FAIR1M no tienen *zoo* en el Hub, por lo que se recomienda partir de los *slugs* DOTA 1× y ajustar localmente.
- Detección de buques en HRSC2016: `oriented_rcnn_hrsc2016_le90_3x` alcanza 90,41% mAP50 en test held-out, útil para aplicaciones marítimas de alta precisión.
- Integración en pipelines de teledetección: la carga vía `hf://` y la API `odet` permiten incorporar los pesos en flujos de procesamiento por lotes de imágenes satelitales.

## Benchmarks y rendimiento

DOTA v1.0 le90 (Task 1 oficial, mAP50):

| Slug | Schedule | mAP50 |
|---|---|---|
| `oriented_rcnn_dota_le90_1x` | 1× | 76,73% |
| `oriented_rcnn_dota_le90_3x` | 3× (AP75) | 74,88% |
| `rotated_faster_rcnn_dota_le90_1x` | 1× | 74,42% |
| `rotated_faster_rcnn_dota_le90_3x` | 3× (AP75) | 74,48% |
| `rotated_fcos_dota_le90_1x` | 1× | 73,07% |
| `rotated_fcos_dota_le90_3x` | 3× (AP75) | 72,91% |
| `rotated_retinanet_dota_le90_1x` | 1× OBB | 71,72% |
| `rotated_retinanet_dota_le90_3x` | 3× OBB | 73,89% |
| `rotated_retinanet_dota_le90_1x_hbb` | 1× circum-HBB | 67,87% |
| `rotated_retinanet_dota_le90_3x_hbb` | 3× circum-HBB | 70,70% |

HRSC2016 le90 (test held-out, mAP50):

| Slug | Schedule | mAP50 |
|---|---|---|
| `oriented_rcnn_hrsc2016_le90_3x` | 3× | 90,41% |
| `rotated_faster_rcnn_hrsc2016_le90_3x` | 3× | 88,77% |
| `rotated_fcos_hrsc2016_le90_3x` | 3× | 88,34% |

Nota: el `eval_map50` del manifiesto del paquete es *leaky* (tiles de validación memorizados); las cifras anteriores corresponden a la evaluación oficial Task 1 en DOTA y a test held-out en HRSC2016.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo completo ocupa 9,6 GB, pero cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no especificadas por el autor; por el tipo de arquitecturas (ResNet-50/101 backbone típico en estos detectores), una GPU con 8-16 GB es suficiente para inferencia en FP32.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060/4070/4090) para inferencia, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: la librería `oriented-det` (instalable con `pip install oriented-det`) es la vía oficial; no se mencionan exportaciones a ONNX, TensorRT ni integraciones con vLLM/TGI (no aplicables a un detector de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | mAP50 destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrientedDet (Oriented R-CNN 1×) | Detección orientada | DOTA v1.0 | 76,73% | Apache-2.0 | Hugging Face |
| OrientedDet (Rotated FCOS 1×) | Detección orientada | DOTA v1.0 | 73,07% | Apache-2.0 | Hugging Face |
| MMrotate (OpenMMLab) | Zoo de detectores rotados | DOTA, HRSC | no disponible en esta ficha | Apache-2.0 | GitHub / pip |
| YOLOv8-OBB (Ultralytics) | Detección orientada de una etapa | DOTA | no disponible en esta ficha | AGPL-3.0 | GitHub / pip |

La comparativa con MMrotate y YOLOv8-OBB se ofrece como referencia de categoría; no se dispone de cifras verificadas de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- El `eval_map50` del manifiesto del paquete es *leaky* (memorización de tiles de validación); no debe usarse como métrica de generalización.
- Los checkpoints 3× están pensados para AP75 y presentan ese sesgo de memorización; el autor recomienda fine-tuning desde 1×.
- Las licencias de los datasets DOTA y HRSC2016 son independientes de la licencia Apache-2.0 de los pesos; el uso comercial de modelos entrenados sobre ellos puede requerir revisión legal.
- SSDD, HRSID y FAIR1M no tienen *zoo* en el Hub; requieren fine-tuning local desde los *slugs* DOTA 1×.
- Desde v0.3.1 los *slugs* sin sufijo de Rotated RetinaNet son OBB; los clientes antiguos que esperen circum-HBB deben usar los sufijos `_hbb`.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Riesgo de sesgo hacia las clases y densidades de objetos presentes en DOTA v1.0 y HRSC2016; el rendimiento en dominios no vistos (sensores, resoluciones, regiones geográficas distintas) puede degradarse.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/dl4eo/oriented-det-pretrained
- Repositorio GitHub: https://github.com/DL4EO/oriented-det
- Documentación de pretrained: https://github.com/DL4EO/oriented-det/blob/main/pretrained/README.md
- Artículo sobre licencias (Apache 2.0 vs DOTA / HRSC): https://deeplearning.earth/posts/2026-09-10_oriented_det_apache_license_versus_dota/
