# fparodi/primateface-models

## Resumen

PrimateFace Models es una suite de pesos preentrenados para el análisis facial de primates no humanos, publicada por el autor fparodi bajo el paraguas del KordingLab. No es un modelo de lenguaje, sino un conjunto de modelos de visión por computador especializados que cubren detección de cara, estimación de pose con 68 puntos clave, clasificación de género de primate y conversión entre esquemas de landmarks. La versión `v1.0.0` se distribuye como un benchmark estandarizado entrenado sobre el dataset fparodi/PrimateFace, que abarca 69 géneros de primates de las 6 superfamilias, con 240.241 imágenes y 291.231 cajas faciales verificadas.

La relevancia de esta suite radica en que unifica en un único repositorio herramientas que tradicionalmente estaban dispersas entre frameworks de seguimiento animal (DeepLabCut, Lightning Pose, SLEAP) y de pose humana (MMPose con ViTPose, RTMPose y HRNet). Todos los modelos se entrenaron y evaluaron sobre un split canónico grupo-disjunto 80/10/10, lo que permite comparaciones justas entre arquitecturas. El tamaño total de los nueve archivos de pesos de la versión `v1.0.0` es de 2,13 GB.

La licencia es mixta: los modelos principales usan Apache-2.0 y BSD-3-Clause, mientras que el checkpoint de DeepLabCut emplea LGPL-3.0/Apache-2.0. La suite no tiene dependencias AGPL y mantiene compatibilidad hacia atrás con los pesos `v0.1.0` en la raíz del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite heterogénea: RF-DETR-M (detección), ViTPose-L / RTMPose-M / HRNetV2-W18-DARK (pose), ConvNeXt-Small (clasificación), ResNet-18 y ConvNeXt-Tiny (cross-platform) |
| Parametros totales | No disponible por modelo individual; tamaño agregado de pesos `v1.0.0`: 2.133.926.432 bytes (2,13 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (visión); etiquetas de género taxonómico en latín |
| Licencia | Mixta: Apache-2.0, BSD-3-Clause, MIT y LGPL-3.0/Apache-2.0 (sin AGPL) |
| Formato de pesos | `.pth` (PyTorch), `.pt` (DeepLabCut), `.ckpt` (Lightning Pose, SLEAP), `.npz` (conversor NumPy), `.py` (configs MMPose) |

## Arquitectura y entrenamiento

La suite combina detectores y estimadores de pose con enfoques distintos. Para detección facial se emplea RF-DETR-M en su checkpoint EMA de la época 6 (137,35 MB). Para pose de 68 landmarks se ofrecen tres variantes MMPose: ViTPose-L (1,23 GB), RTMPose-M (62,41 MB) y HRNetV2-W18-DARK (41,05 MB), junto con tres implementaciones cross-platform: DeepLabCut 3.0.2 con RTMPose-M, Lightning Pose 2.0 con ResNet-18 y SLEAP-NN con ConvNeXt-Tiny. La clasificación de género usa ConvNeXt-Small (198,15 MB). El conversor 68↔48 landmarks es un kernel ridge regression con Procrustes RBF implementado en NumPy puro (2,60 MB, `allow_pickle=False`).

El entrenamiento se realizó sobre el split canónico grupo-disjoint 80/10/10 del dataset PrimateFace: 23.897 imágenes y 28.912 cajas para el test de detección, 15.814 caras para el test de pose de 68 landmarks y 11.149 caras para el test de clasificación de género. No se especifican en la información disponible el número de tokens ni detalles de RLHF/DPO, dado que no son modelos de lenguaje. La innovación principal es la estandarización del benchmark y la conversión entre esquemas de 68 y 48 landmarks mediante regresión de kernel ridge con validación cruzada de 5 folds disjunta por fecha.

## Capacidades

- Detección de caras de primates no humanos con AP 0,6704 y AP@50 0,9608 sobre el test canónico.
- Estimación de pose facial con 68 landmarks en tres arquitecturas con precisión variable (NME mediana entre 0,58% y 1,09%).
- Clasificación de género de primate en 69 clases con Top-1 95,95% y Top-5 98,75%.
- Conversión bidireccional entre esquemas de 68 y 48 landmarks (68→48 con 2,86%–2,88% IOD; 48→68 con 1,81% IOD).
- Integración con frameworks de seguimiento animal: DeepLabCut 3.0.2, Lightning Pose 2.0 y SLEAP-NN.
- Compatibilidad con MMPose para los tres checkpoints de pose principales.
- Gestión unificada vía `primateface.ModelManager` con configuraciones arquitectónicas incluidas.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales fuera de visión.

## Casos de uso

- Estudio de comportamiento animal en laboratorio: el detector RF-DETR-M y el estimador ViTPose-L permiten localizar y seguir caras de primates en vídeo de colonias, con FPR del 0,00% en imágenes nulas de LILA BC a umbral 0,70, lo que reduce falsos positivos en escenas sin animales.
- Etología comparada multi-especie: el clasificador ConvNeXt-Small de 69 géneros permite etiquetar automáticamente caras en datasets de campo con Top-1 95,95%, facilitando análisis comparativos entre superfamilias.
- Análisis de expresiones faciales: los 68 landmarks de ViTPose-L (NME mediana 0,58%) permiten calcular distancias interoculares y ángulos de expresión con precisión sub-píxel para estudios de comunicación facial.
- Integración en pipelines de DeepLabCut: el checkpoint RTMPose-M para DLC 3.0.2 (NME 0,62%) permite reutilizar flujos de trabajo existentes de seguimiento de puntos clave sin reentrenar.
- Despliegue en Lightning Pose 2.0: el checkpoint ResNet-18 (NME 0,85%) encaja en flujos de pose supervisada con anotaciones escasas, habitual en neurociencia de sistemas.
- Conversión de anotaciones entre esquemas: el conversor 68↔48 permite reutilizar datasets anotados en un esquema con herramientas que esperan el otro, con error IOD inferior al 3%.
- Benchmarking de nuevos modelos de pose animal: el split canónico grupo-disjoint 80/10/10 y los SHA-256 publicados permiten reproducir comparaciones entre arquitecturas de forma justa.

## Benchmarks y rendimiento

| Modelo | Tarea | Métrica principal | Resultado |
|---|---|---|---|
| RF-DETR-M | Detección facial | AP / AP@50 / AP@75 | 0,6704 / 0,9608 / 0,7735 (n=28.912) |
| RF-DETR-M | Falsos positivos | FPR en LILA BC nulas | 0,00% (0/600) a thr=0,70 |
| ViTPose-L | Pose 68 kpts | NME mediana / p95 | 0,58% / 1,294% (n=15.814) |
| RTMPose-M | Pose 68 kpts | NME mediana / p95 | 0,71% / 1,638% (n=15.814) |
| HRNetV2-W18-DARK | Pose 68 kpts | NME mediana / p95 | 0,85% / 1,825% (n=15.814) |
| DLC 3.0.2 RTMPose-M | Pose 68 kpts | NME mediana / p95 | 0,62% / 1,510% (n=15.814) |
| Lightning Pose ResNet-18 | Pose 68 kpts | NME mediana / p95 | 0,85% / 2,076% (n=15.814) |
| SLEAP-NN ConvNeXt-Tiny | Pose 68 kpts | NME mediana / p95 | 1,09% / 2,665% (n=15.814) |
| ConvNeXt-Small | Clasificación 69 géneros | Top-1 / Top-5 | 95,95% / 98,75% (n=11.149) |
| ConvNeXt-Small | Clasificación 69 géneros | Macro-F1 (55 géneros) / ECE | 0,9457 / 0,0135 (T=0,8358) |
| Conversor KRR | 68→48 | IOD (5-fold CV) | 2,86%–2,88% (n=539) |
| Conversor KRR | 48→68 | IOD | 1,81% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, ViTPose-L (1,23 GB) requiere al menos 2–3 GB en FP32 para inferencia por lotes pequeños; RTMPose-M y HRNetV2-W18 caben en menos de 1 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA; para ViTPose-L se recomienda al menos 8 GB para lotes moderados; los modelos pequeños funcionan en GPUs de gama media.
- Cabe en GPU consumer: sí, todos los checkpoints individuales caben en GPUs consumer modernas (RTX 3060 en adelante); ViTPose-L es el más exigente.
- Opciones de despliegue: PyTorch nativo, MMPose, DeepLabCut 3.0.2, Lightning Pose 2.0, SLEAP-NN y el gestor `primateface.ModelManager`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrimateFace ViTPose-L | 1,23 GB | Imagen facial | NME 0,58% | Apache-2.0 | Hugging Face |
| PrimateFace RTMPose-M | 62,41 MB | Imagen facial | NME 0,71% | Apache-2.0 | Hugging Face |
| PrimateFace HRNetV2-W18 | 41,05 MB | Imagen facial | NME 0,85% | Apache-2.0 | Hugging Face |
| PrimateFace DLC RTMPose-M | 62,41 MB | Imagen facial | NME 0,62% | LGPL-3.0/Apache-2.0 | Hugging Face |
| PrimateFace Lightning Pose ResNet-18 | 45,27 MB | Imagen facial | NME 0,85% | MIT | Hugging Face |
| PrimateFace SLEAP ConvNeXt-Tiny | 350,31 MB | Imagen facial | NME 1,09% | BSD-3-Clause | Hugging Face |

No se dispone de comparativas con modelos externos de pose animal en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en primates no humanos; no se garantiza su rendimiento en otras especies ni en caras humanas.
- El clasificador de género cubre 69 géneros, pero el macro-F1 se reporta sobre 55 géneros, lo que sugiere clases con pocas muestras o ausentes en el test.
- La calibración del clasificador (ECE 0,0135 con T=0,8358) requiere aplicar temperature scaling para obtener probabilidades calibradas.
- La licencia es mixta y depende del checkpoint: el de DeepLabCut incluye LGPL-3.0, lo que puede condicionar su uso comercial en productos derivados.
- Los pesos `v0.1.0` se mantienen en la raíz del repositorio por compatibilidad, pero no deben confundirse con los artefactos canónicos `v1.0.0`.
- No se especifican sesgos demográficos ni de composición del dataset más allá de la cobertura taxonómica; la distribución por género, edad o condición de cautiverio no está detallada.
- El conversor 68↔48 se validó sobre 539 fotogramas, una muestra reducida en comparación con los benchmarks de pose.
- No hay información sobre latencia, throughput ni requisitos de VRAM medidos experimentalmente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/fparodi/primateface-models
- Dataset en Hugging Face: https://huggingface.co/datasets/fparodi/PrimateFace
- Repositorio de código: https://github.com/KordingLab/PrimateFace
- DOI de archivo en Zenodo: https://doi.org/10.5281/zenodo.24690050
- Resumen de licencias: https://huggingface.co/fparodi/primateface-models/blob/main/LICENSE_SUMMARY.md
