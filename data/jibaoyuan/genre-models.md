# jibaoyuan/GenRe-Models

## Resumen

GenRe-Models es un repositorio de 46 checkpoints preentrenados de modelos de puntuación (scorers) de calidad de agarre 6-DoF, desarrollado por jibaoyuan y vinculado al artículo arXiv:2612.38039. El paquete se distribuye como pesos de PyTorch para robots y se orienta específicamente a la reordenación (reranking) de candidatos de agarre generados por otros métodos: en lugar de generar nuevos agarres, el modelo evalúa y prioriza los que ya produce un generador como GraspNet.

El repositorio separa 36 checkpoints `generalist` (18 scorers neuronales por cada cámara, RealSense y Kinect) y 10 checkpoints `zeroshot` (5 scorers por cámara). Los tamaños de checkpoint son muy dispares, desde 478 KiB (`gtg2`) hasta 154,43 MiB (`graspgen`), con un total de 598,74 MiB. La relevancia ahora tiene que ver con que integrar un reranker ligero sobre el output de un generador de agarres permite subir la tasa de éxito en recogida sin cambiar la política de generación.

Los modelos están ligados a linajes conocidos del campo como GE-HGN, GraspNet-1Billion, PointNetGPD, GPD, Giga, GRARé, L2G, NeuGraspNet, RegNet, SE(3)-DiF, MSCQ-OpNet y EdgeGrasp. La metadata del repo indica 0 descargas, indicando publicación reciente (22-26 de diciembre de 2026) y por tanto baja adopción todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Scorers neuronales de agarre 6-DoF (familia heterogénea: 18 arquitecturas distintas, entre ellas GE-HGN, PointNet-based, regresores y modelos de difusión de pose); no es un transformer de lenguaje |
| Parámetros totales | no disponible (rango aproximado según tamaño de checkpoint: desde 478 KiB hasta 154,43 MiB) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (modelo robótico, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiqueta de metadata; el modelo consume nubes de puntos 3D, no texto) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0, "other") |
| Formato de pesos | `.pt` (checkpoints PyTorch; el repo advierte que `pointnetgpd_kinect_generalist.pt` usa `final_bn_recal.pt`, BatchNorm-recalibrado) |

## Arquitectura y entrenamiento

El repositorio no expone una arquitectura monolítica: agrupa 18 scorers de reranking de agarres 6-DoF, cada uno con su diseño (GE-HGN, PointNetGPD, GPD, Giga, GRARé, L2G, NeuGraspNet, RegNet, SE(3)-DiF, MSCQ-OpNet, EdgeGrasp, Generalizing Grasp, GraspGen, GTG2, gpnet…). El número de "state keys" por checkpoint varía entre 30 (GPD) y 341 (GraspGen), lo que confirma la heterogeneidad arquitectónica. Todos operan sobre nubes de puntos 3D y, presumiblemente, producen un score escalar por candidato de agarre (6-DoF pose).

El entrenamiento se realizó, según la propia tabla de checkpoints, con 80 épocas (`_80ep`) sobre el conjunto GraspNet-1Billion. No se documentan en la información disponible el número de tokens (no aplica), composición exacta del dataset, uso de RLHF/DPO (no procede) ni innovaciones de decodificación especulativa. La única innovación técnica destacable documentada es el recalibrado de BatchNorm en `pointnetgpd_kinect_generalist.pt` (fichero `final_bn_recal.pt`).

## Capacidades

- Puntuación de calidad de agarres 6-DoF sobre nubes de puntos 3D: dado un conjunto de poses candidatas, produce un score por agarre para reranking.
- Reranking de candidatos de agarre generados por métodos externos (GraspNet, etc.).
- Protocolos diferenciados: `generalist` (entrenado para generalizar entre objetos) y `zeroshot` (evaluación sin fine-tuning sobre objetos no vistos).
- Soporte dual de cámara: checkpoints específicos para RealSense y Kinect, con pipeline de captura compatible con ambas.
- Salida compatible con pipelines robóticos (formato de poses 6-DoF en marco de cámara).
- No dispone de generación de texto, razonamiento simbólico, tool calling, soporte multi-turno ni capacidades multilingües.
- No hay modo thinking, ni visión 2D general, ni audio.

## Casos de uso

- Bin picking en líneas de ensamblaje: cargar el checkpoint `gehgn` (2,11 MiB) o `gpnet` (19,70 MiB) sobre la salida de un generador GraspNet para reordenar candidatos por probabilidad de éxito y ejecutar solo el top-1.
- Recogida en almacén con RealSense: usar `graspgen_realsense_generalist.pt` (154,43 MiB) para reranking de alta fidelidad en objetos desconocidos capturados a 0,3–0,8 m.
- Integración con brazos Kinect legacy: el repo ofrece checkpoints `_kinect_` equivalentes para reutilizar instalaciones existentes sin recambiar el sensor.
- Evaluación zero-shot en nuevos datasets robóticos: usar los 5 checkpoints `zeroshot` para medir la generalización de distintos rerankers sin reentrenar.
- Benchmarking comparativo de scorers: los 18 backbones distintos permiten evaluar cuál funciona mejor sobre la distribución específica de objetos del cliente.
- Investigación en reranking de agarres: los checkpoints pequeños (`gtg2`, 478 KiB; `grare`, 1,61 MiB) permiten experimentos rápidos en CPU sin GPU dedicada, adecuados para prototipar en un portátil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card referencia el artículo `arxiv:2612.38039`, pero no incluye una tabla de métricas (tasa de éxito, precisión de ranking, etc.) ni comparativas numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaños, los checkpoints por debajo de 20 MiB (`gtg2`, `grare`, `gehgn`, `giga`, `mscq_opnet`, `neugraspnet`, `regnet`, `se3_dif`, `l2g`, `edge_grasp`, `gpd`, `gpnet`) caben con holgura en cualquier GPU consumer (por debajo de 1 GB en FP32). El mayor, `graspgen` (154 MiB en disco), seguirá por debajo de ~1 GB en GPU.
- GPU recomendadas: no hay requisito mínimo indicado. Los checkpoints pequeños pueden ejecutarse en CPU; para pipelines en tiempo real se sugiere GPU (RTX 3060/4090 o superiores).
- Cabe en GPU consumer: sí, todos los checkpoints.
- Opciones de despliegue: PyTorch nativo (la model card usa un CLI propio `genre fetch`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| GenRe-Models (este) | Reranker de agarre 6-DoF (46 ckpts) | No disponible (0,5–154 MiB por ckpt) | no aplica | MITNC-1.0 | 18 backbones distintos, dual cámara RealSense/Kinect |
| PointNetGPD | Generador/scorer de agarre | No disponible | no aplica | no disponible | Uno de los backbones integrados en el repo |
| GraspNet-1Billion | Generador de agarre 6-DoF | No disponible | no aplica | no disponible | Dataset de entrenamiento citado; su modelo se distingue del reranker |
| GPD (Grasp Pose Detection) | Generador de agarre 6-DoF | No disponible | no aplica | no disponible | Integrado como backbone (`gpd`) |

La comparativa no es estrictamente de igual a igual: GenRe-Models es un conjunto de rerankers, mientras que los comparables son generadores. La información disponible no incluye tablas de rendimiento que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo robótico, no de lenguaje: no admite prompts en lenguaje natural ni tool calling convencional.
- Aviso de licencia: la licencia es MITNC-1.0 (`LicenseRef-MITNC-1.0`), no es MIT estándar; revisar el fichero `LICENSE` antes de uso comercial.
- El checkpoint `pointnetgpd_kinect_generalist.pt` proviene de un fichero distinto (`final_bn_recal.pt`) con BatchNorm recalibrado; comportamiento puede diferir del resto.
- Los demás checkpoints provienen de `final.pt`; no hay garantía de paridad entre backbones.
- La tabla de checkpoints no documenta métricas de precisión ni intervalos de confianza por backbone.
- Dependencia de librería PyTorch y presumiblemente de un CLI propio (`genre`); no se detalla en la metadata.
- Idiomas: etiquetado `en`, pero no hay componente lingüístico real; la etiqueta es de conveniencia.
- Riesgo de sobreajuste a GraspNet-1Billion: todos los checkpoints se entrenaron durante 80 épocas sobre ese dataset, lo que puede limitar la transferencia a otras distribuciones de objetos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jibaoyuan/GenRe-Models
- Vídeo de la charla (YouTube): https://youtu.be/QcWJ5ZNSZ2c
- Demo robótica (MP4): https://huggingface.co/jibaoyuan/GenRe-Models/resolve/main/media/GenRe-Demo.mp4
- Artículo: arXiv:2612.38039
