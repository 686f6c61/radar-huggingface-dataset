# DJPAUL25/metric_depth_network-dp2

## Resumen

El modelo `DJPAUL25/metric_depth_network-dp2` es un estimador de profundidad métrica desarrollado por el usuario DJPAUL25 a partir de Depth Anything V2 Small (ViT-S), destilado a partir de las pseudo-etiquetas generadas por Depth Pro 2-H de Apple. Resuelve el problema de obtener mapas de profundidad con escala métrica absoluta (hasta 80 metros) con un coste computacional muy reducido: 24,8 millones de parámetros y 254 GFLOPs por fotograma de 960×540, frente a los 872 millones de parámetros y 4,6 TFLOPs del profesor.

El modelo se orienta a investigación en visión por computador, concretamente a la estimación de profundidad en escenas de conducción (dataset DDAD) y a la detección de peatones con profundidad asociada (dataset PIE). Su relevancia práctica radica en que ofrece una alternativa ligera a modelos de profundidad métrica de gran tamaño, con latencias de 55 ms por fotograma en una GPU L4 en bf16.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor; no se dispone de datos adicionales sobre el dataset de entrenamiento, los hiperparámetros o los benchmarks completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder ViT-Small), cabeza de profundidad métrica |
| Parámetros totales | 24,8 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos publicados en `.pth`; inferencia en bf16 según la model card) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | apple-amlr-derived-research-only (solo investigación, derivada de la licencia del profesor Apple) |
| Formato de pesos | `.pth` (PyTorch), checkpoints por época |
| Carga | `DepthAnythingV2(encoder='vits', features=64, out_channels=[48, 96, 192, 384], max_depth=80)` |
| Resolución de entrada | 960×540 (cámara pinhole; para PIE, f = 403 px tras undistort) |
| Profundidad máxima | 80 m |
| Coste computacional | 254 GFLOPs por fotograma (bf16) |
| Latencia | 55 ms por fotograma en NVIDIA L4 (bf16) |
| Tamaño del repo | 1,9 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Depth Anything V2 con encoder ViT-Small y una cabeza de predicción de profundidad métrica configurada con `max_depth=80`. Se trata de un modelo de destilación: el estudiante (ViT-S, 24,8 M de parámetros) se entrena para imitar las predicciones de Depth Pro 2-H de Apple (872 M de parámetros, 4,6 TFLOPs), que actúa como profesor generando pseudo-etiquetas. La model card indica que el entrenamiento se realizó sobre etiquetas pseudo-generadas por Depth Pro 2-H, sin especificar el número total de imágenes ni la composición exacta del dataset más allá de los subconjuntos DDAD y PIE.

Se publican dos checkpoints principales. El primero, `pie_dp2_run1/epoch_1.pth`, es el modelo PIE: un modelo LiDAR de DDAD afinado sobre etiquetas de Depth Pro 2 en 33.472 fotogramas de PIE, con un AbsRel de 0,143 en validación DDAD. El segundo, `ddad_vits_dp2distill_full/epoch_3.pth`, es un experimento de DDAD entrenado solo con etiquetas de Depth Pro 2 (sin LiDAR) y el mismo presupuesto, con AbsRel de 0,191. El resto de carpetas del repositorio corresponden a ejecuciones intermedias o ablaciones conservadas como referencia. No se detalla si hubo RLHF, DPO ni otras técnicas de alineación, algo esperable al no ser un modelo generativo de texto.

## Capacidades

- Estimación de profundidad métrica absoluta en metros (rango hasta 80 m) a partir de una única imagen RGB.
- Funcionamiento con cámaras pinhole; requiere undistort previo en el caso de PIE.
- Inferencia en bf16 con 254 GFLOPs por fotograma, adecuada para procesamiento por vídeo a 30 fps.
- Generación de mapas de profundidad densos por píxel, aptos para tareas de percepción 3D.
- Capacidad de servir como extractor de profundidad para cajas de peatones anotadas (dataset auxiliar `DJPAUL25/pie-pedestrian-depth` con 738.970 cajas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión multimodal, audio ni generación de texto.

## Casos de uso

- **Percepción en conducción autónoma**: estimación de profundidad métrica en escenas de tráfico con DDAD, útil para planificación de trayectorias y detección de obstáculos, gracias a la escala métrica absoluta hasta 80 m y a la latencia de 55 ms por fotograma.
- **Detección de peatones con profundidad**: uso del checkpoint PIE para asignar distancia a cajas de peatones anotadas; el dataset auxiliar con 738.970 cajas sobre 53 vídeos a 30 fps facilita el entrenamiento y la validación de sistemas de alerta.
- **Destilación y compresión de modelos de profundidad**: el modelo sirve como referencia para estudiar la pérdida de precisión al destilar Depth Pro 2-H (872 M) en un ViT-S (24,8 M), con métricas AbsRel publicadas para comparar.
- **Prototipado en hardware modesto**: con 24,8 M de parámetros y 254 GFLOPs, puede ejecutarse en GPUs de gama media para experimentos de investigación sin acceso a clústeres.
- **Procesamiento de vídeo a gran escala**: a 55 ms por fotograma en L4, permite procesar secuencias de 30 fps en tiempo casi real para anotación automática de datasets de conducción.
- **Evaluación de robustez de estimadores de profundidad**: los checkpoints de ablación (DDAD solo con pseudo-etiquetas frente a LiDAR) permiten analizar el impacto de la fuente de supervisión en la precisión métrica.
- **Generación de ground truth sintético**: las predicciones del modelo pueden emplearse como pseudo-etiquetas para entrenar otros estimadores en dominios con escasez de LiDAR.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los valores de AbsRel en validación DDAD para los dos checkpoints principales:

| Checkpoint | Descripción | DDAD val AbsRel |
|---|---|---|
| `pie_dp2_run1/epoch_1.pth` | Modelo PIE: DDAD LiDAR afinado con etiquetas Depth Pro 2 en 33.472 fotogramas PIE | 0,143 |
| `ddad_vits_dp2distill_full/epoch_3.pth` | DDAD solo con etiquetas Depth Pro 2 (sin LiDAR), mismo presupuesto | 0,191 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo coherente con la naturaleza del modelo, que no es lingüístico. Tampoco se ofrecen comparaciones numéricas con otros estimadores de profundidad métrica más allá del profesor Depth Pro 2-H en coste computacional (872 M de parámetros, 4,6 TFLOPs, 170 ms frente a 24,8 M, 254 GFLOPs y 55 ms).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 24,8 M de parámetros en bf16, el peso ronda los 50 MB, por lo que la VRAM necesaria es mínima (inferior a 1 GB para un fotograma de 960×540).
- **GPU recomendadas**: NVIDIA L4 (referencia de la model card, 55 ms por fotograma en bf16); cualquier GPU con soporte bf16 es válida.
- **GPU de consumo**: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamaño del modelo.
- **Opciones de despliegue**: el modelo se carga con la librería `depth-anything-v2` mediante `DepthAnythingV2(...)`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- **Latencia y throughput**: 55 ms por fotograma de 960×540 en L4 con bf16, lo que equivale a unos 18 fotogramas por segundo en esa GPU; el profesor tarda 170 ms por fotograma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DJPAUL25/metric_depth_network-dp2` (este modelo) | 24,8 M | Imagen 960×540, profundidad hasta 80 m | AbsRel 0,143 en DDAD val (checkpoint PIE) | apple-amlr-derived-research-only | Hugging Face |
| Depth Pro 2-H (profesor, Apple) | 872 M | Imagen, profundidad métrica | No disponible en la información | Solo investigación (según la model card) | No disponible en la información |
| Depth Anything V2 Metric VKITTI Small (base) | no disponible | Imagen, profundidad métrica | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros estimadores de profundidad métrica como Metric3D, ZoeDepth o UniDepth; la información proporcionada solo permite contrastar con el modelo base y con el profesor.

## Limitaciones y advertencias

- **Licencia restrictiva**: los pesos heredan la licencia `apple-amlr-derived-research-only` del profesor Depth Pro 2-H, por lo que su uso comercial está prohibido; solo se permite investigación.
- **Dependencia de pseudo-etiquetas**: el modelo se entrena con predicciones de Depth Pro 2-H, de modo que hereda sus sesgos y errores sistemáticos, especialmente en escenas fuera de la distribución de DDAD y PIE.
- **Sesgo de dominio**: el entrenamiento se centra en escenas de conducción (DDAD, PIE); el rendimiento en interiores, escenas aéreas u otros dominios no está documentado.
- **Requisito de cámara pinhole**: las entradas deben ser imágenes pinhole; para PIE es obligatorio aplicar undistort previo (`tools/prepare_pie.py`), lo que añade un paso de preprocesado.
- **Rango métrico limitado**: la profundidad máxima está fijada en 80 m, insuficiente para aplicaciones que requieran distancias mayores.
- **Riesgo de alucinación geométrica**: como todo estimador monocular, puede producir profundidades plausibles pero incorrectas en regiones ocluidas, superficies reflectantes o texturas repetitivas.
- **Sin datos de cuantización ni formatos alternativos**: solo se publican pesos `.pth`; no hay versiones GGUF, ONNX ni TensorRT, lo que puede complicar el despliegue en algunos entornos.
- **Documentación incompleta**: no se detallan hiperparámetros, composición exacta del dataset ni métricas más allá de AbsRel en DDAD val.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DJPAUL25/metric_depth_network-dp2
- Dataset auxiliar de profundidad de peatones PIE: https://huggingface.co/datasets/DJPAUL25/pie-pedestrian-depth
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-VKITTI-Small
- Repositorio de código y resultados completos: GitHub `djpaul-dev/metric_depth_network` (no se proporciona URL directa en la información disponible)
