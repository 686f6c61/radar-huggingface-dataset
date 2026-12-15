# JohannesTheo/robust-detection-baselines

## Resumen

`robust-detection-baselines` es una colección de checkpoints preentrenados en formato `.safetensors` publicada por JohannesTheo como material complementario del artículo TMLR 2026 "Robustness and Out-of-Distribution Generalization in Object Detection and Instance Segmentation Models". El repositorio aloja 76 checkpoints de modelos de detección de objetos e instancia-segmentación (principalmente Mask R-CNN con distintos backbones) entrenados sobre MS-COCO y evaluados frente a perturbaciones y dominios fuera de distribución (NAO, COCO-O, COCO-C, OCS-COCO, SAMA-COCO, COCO-ReM).

No es un modelo generativo ni un LLM: es un banco de pesos de referencia (baselines) para investigar robustez y generalización OOD en visión por computador. Su relevancia radica en que todos los checkpoints exponen su configuración, métricas, información de licencia y comando de evaluación embebidos en la cabecera del propio fichero safetensors, y se acompañan de un `manifest.json` con resultados completos. El tamaño del repositorio es de 16,3 GB en total.

La arquitectura subyacente es Mask R-CNN con FPN y distintos backbones (TransNeXt-T, DAT-T++, BiFormer-S, InternImage-T, MogaNet-S, SMT-S, entre otros), entrenada con el pipeline estándar 3x LSJ de MMDetection y evaluada con protocolo shortest-edge 800 (1333×800).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN con FPN y backbone variable (TransNeXt, DAT++, BiFormer, InternImage, MogaNet, SMT, etc.) |
| Parametros totales | Entre 42,2 M y 48,9 M en los backbones mostrados en la tabla (medidos a 1024×1024, 896×896 para MaxViT-T) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 1333×800 en evaluación) |
| Tipos de cuantizacion | No disponible (checkpoints en safetensors de precisión original; algunos con AMP) |
| Idiomas soportados | No aplica (visión por computador) |
| Licencia | `apache-2.0-and-third-party` (campo `license: other`, `license_name: apache-2.0-and-third-party`) |
| Formato de pesos | `.safetensors` (metadatos embebidos en la cabecera: config, métricas, licencia, URL de W&B, comando de evaluación) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a Mask R-CNN con Feature Pyramid Network y distintos backbones preentrenados en ImageNet-1k (o variantes como `tv2_in1k`, `tx_in1k`, `tc_in1k`, `hf_in1k`, `wl_in1k`, `smt_in1k`, `bi_in1k`). El entrenamiento sigue el schedule `swin_mm_3x` con data augmentation LSJ (Large Scale Jittering) y pipeline de entrenamiento `train_lsj.py`, sobre MS-COCO. La evaluación principal usa el pipeline `test_se_800.py` (resize shortest-edge 800, 1333×800) y se complementa con conjuntos OOD: NAO, COCO-O, COCO-C, OCS-COCO (objetos estilizados), SAMA-COCO y COCO-ReM.

El diseño experimental compara 44 backbones bajo el mismo head de detección/segmentación para medir robustez efectiva (ER), precisión en corrupción (mPC) y precisión relativa en corrupción (rPC), además de AP de bbox, máscara y contorno (boundary). La innovación técnica principal no está en la arquitectura sino en la infraestructura de reproducibilidad: cada `.safetensors` embebe su configuración, métricas, licencia y comando de evaluación, y existe un `manifest.json` con benchmarks adicionales (SAMA-COCO, COCO-ReM, COCO-O por shift, COCO-C segm/boundary, OCS-COCO completo/fondo y complejidad a 1280×800).

## Capacidades

- Detección de objetos (bounding boxes) sobre imágenes naturales en formato COCO.
- Segmentación de instancias (máscaras) y evaluación de calidad de contorno (boundary AP).
- Evaluación de robustez frente a corrupciones y estilos: COCO-C, COCO-O, OCS-COCO.
- Evaluación de generalización fuera de distribución con NAO y COCO-ReM.
- Integración con MMDetection mediante el paquete `robdet` (`robdet.hub.list_models`, `get_model_info`).
- Carga directa de pesos vía `hf://<run_name>` en el script de entrenamiento/evaluación.
- Inspección programática de metadatos del checkpoint mediante `safetensors.safe_open(path).metadata()`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión supervisado.

## Casos de uso

- Investigación en robustez OOD: usar los 76 checkpoints como línea base para comparar nuevos backbones o métodos de aumento de datos bajo los mismos protocolos (NAO, COCO-O, COCO-C), aprovechando que las métricas están embebidas en cada fichero.
- Reproducción de resultados del artículo TMLR 2026: cargar los pesos con `hf://<run_name>` y ejecutar `train.py --val-only` con los pipelines `test_se_800.py` y datasets `nao coco-o` para replicar las tablas del paper.
- Selección de backbone para producción: comparar AP de bbox, máscara y contorno entre TransNeXt-T (52,1 AP bbox), DAT-T++ (50,8) o BiFormer-S (50,7) según el compromiso entre precisión limpia y robustez (SMT-S obtiene el mejor NAO AP bbox con 24,3 y NAO w/o 34,3).
- Auditoría de detección bajo corrupción: emplear los checkpoints con mayor mPC en COCO-C (TransNeXt-T con 36,7) para escenarios donde la imagen de entrada puede degradarse (cámaras de vigilancia, imágenes comprimidas).
- Segmentación de instancias en pipelines de visión: los checkpoints Mask R-CNN ofrecen máscaras y contorno (AP^m y AP^o) listos para tareas de conteo, recorte o análisis de formas en imágenes COCO-like.
- Benchmarking interno de nuevos modelos: usar el `manifest.json` y las métricas embebidas como referencia machine-readable para comparar automáticamente un modelo propio frente a los 76 baselines.
- Evaluación de generalización a dominios estilizados: los resultados OCS-COCO (mPC/rPC) permiten medir cuánto degrada un detector al cambiar el estilo visual, útil para decidir si un backbone es adecuado en dominios con estética no fotorrealista.
- Docencia y formación: el repositorio sirve como ejemplo práctico de evaluación reproducible con MMDetection, W&B y metadatos embebidos en safetensors.

## Benchmarks y rendimiento

Resultados principales del Model Zoo (protocolo shortest-edge 800, escala 0-100; AP^b = bbox, AP^m = máscara, AP^o = contorno; ER = robustez efectiva; mPC/rPC = precisión en corrupción media/relativa):

| Backbone | MS-COCO AP^b | MS-COCO AP^m | MS-COCO AP^o | NAO AP^b | NAO w/o | COCO-O AP^b | COCO-O ER | COCO-C mPC | COCO-C rPC | OCS-obj mPC | OCS-obj rPC | Params (M) | MACs (G) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TransNeXt-T | 52,1 | 46,5 | 31,1 | 22,9 | 32,2 | 31,8 | 8,4 | 36,7 | 70,5 | 37,1 | 71,3 | 47,9 | 357 |
| DAT-T++ | 50,8 | 45,5 | 30,2 | 23,5 | 32,9 | 30,6 | 7,8 | 36,2 | 71,3 | 36,1 | 71,1 | 43,6 | 301 |
| BiFormer-S | 50,7 | 45,5 | 30,0 | 22,5 | 33,9 | 30,5 | 7,6 | 35,2 | 69,4 | 36,6 | 72,1 | 45,2 | 287 |
| InternImage-T | 50,0 | 45,1 | 29,7 | 23,2 | 32,0 | 26,8 | 4,3 | 32,6 | 65,1 | 33,9 | 67,8 | 48,9 | 275 |
| MogaNet-S | 49,9 | 44,8 | 29,7 | 23,7 | 33,9 | 26,2 | 3,7 | 32,5 | 65,1 | 33,0 | 66,1 | 45,0 | 276 |
| SMT-S | 49,8 | 44,5 | 29,6 | 24,3 | 34,3 | 25,8 | 3,4 | 32,7 | 65,8 | 34,1 | 68,6 | 42,2 | 350 |

Benchmarks adicionales (SAMA-COCO, COCO-ReM, COCO-O por shift, COCO-C segm/boundary, OCS-COCO completo/fondo y complejidad a 1280×800) están disponibles en `manifest.json` y en la cabecera de cada `.safetensors`; los desgloses completos de TIDE y por umbral de IoU están en W&B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los checkpoints (modelos de ~42-49 M de parámetros y 275-357 G MACs a 1024×1024), la inferencia cabe holgadamente en GPUs de consumo, aunque el repositorio completo ocupa 16,3 GB.
- GPU recomendadas: no se especifican en la información proporcionada; el quickstart usa `torchrun --nproc-per-node=8` para entrenamiento/evaluación distribuida, lo que sugiere GPUs de datacenter (A100/H100) para reproducir los experimentos completos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 para inferencia de un único checkpoint, dado el rango de parámetros; no hay cifras oficiales de VRAM en la información disponible.
- Opciones de despliegue: MMDetection (vía `train.py` del repositorio GitHub), carga de pesos con `hf://<run_name>`, e inspección con `robdet.hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Params (M) | MS-COCO AP^b | NAO AP^b | COCO-O AP^b | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| TransNeXt-T (Mask R-CNN) | Detección + segmentación | 47,9 | 52,1 | 22,9 | 31,8 | apache-2.0-and-third-party | HF `JohannesTheo/robust-detection-baselines` |
| DAT-T++ (Mask R-CNN) | Detección + segmentación | 43,6 | 50,8 | 23,5 | 30,6 | apache-2.0-and-third-party | HF `JohannesTheo/robust-detection-baselines` |
| BiFormer-S (Mask R-CNN) | Detección + segmentación | 45,2 | 50,7 | 22,5 | 30,5 | apache-2.0-and-third-party | HF `JohannesTheo/robust-detection-baselines` |
| SMT-S (Mask R-CNN) | Detección + segmentación | 42,2 | 49,8 | 24,3 | 25,8 | apache-2.0-and-third-party | HF `JohannesTheo/robust-detection-baselines` |

La comparativa se limita a los propios checkpoints del repositorio, ya que no se proporcionan datos de modelos externos comparables (por ejemplo, detectores estándar de MMDetection o Detectron2) en la información disponible.

## Limitaciones y advertencias

- Licencia `apache-2.0-and-third-party`: los pesos pueden arrastrar licencias de terceros (backbones preentrenados en ImageNet con orígenes distintos); es necesario revisar el fichero `LICENSE` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por la comunidad fuera del artículo asociado.
- Los checkpoints están orientados a investigación en robustez; no se documentan garantías de rendimiento en dominios de producción distintos de COCO y los conjuntos OOD evaluados.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de falsos positivos/negativos en detección bajo corrupción severa, como reflejan los valores de NAO AP^b (22-24) y COCO-O ER (3,4-8,4).
- No hay información sobre sesgos demográficos o geográficos de los datos de entrenamiento (MS-COCO) más allá de lo habitual en el dataset.
- El protocolo de evaluación está fijado a shortest-edge 800 (1333×800); el rendimiento a otras resoluciones solo se documenta parcialmente (complejidad a 1280×800 en `manifest.json`).
- El tamaño total del repositorio (16,3 GB) puede ser prohibitivo para descargas completas; conviene descargar checkpoints individuales.
- No se proporcionan métricas de latencia ni throughput, por lo que la idoneidad para despliegue en tiempo real debe medirse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/JohannesTheo/robust-detection-baselines
- Paper (OpenReview, TMLR): https://openreview.net/forum?id=M2Kw5EHTsC
- Código (GitHub): https://github.com/JohannesTheo/robust-detection-baselines
- Logs y curvas (Weights & Biases): https://wandb.ai/theodoridis/robust-detection-baselines
- Índice machine-readable: `manifest.json` dentro del repositorio de Hugging Face
