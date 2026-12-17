# LawrenceBai/seatrash-marine-debris

## Resumen

SeaTrash es un conjunto de tres checkpoints de detección de objetos entrenados para la tarea de detección de basura marina en 34 clases sobre el conjunto MDImageNet (publicado por el National Academy of Marine Research, NAMR, de Taiwán). Lo desarrolla LawrenceBai como configuración de participación en la competición internacional de reconocimiento de imágenes de basura marina de 2026, y corresponde exactamente a los pesos LIVE utilizados en la submission final.

El sistema combina tres arquitecturas de detección distintas —D-FINE-X, ECDet-X (EdgeCrafter) y RF-DETR-L— mediante Weighted Box Fusion (WBF) con pesos 2:2:1, alcanzando un macro mAP@0.5 de 0.7659 sobre la partición de validación LIVE de 1.512 imágenes y 0.7416315 sobre el conjunto de test privado de 2.092 imágenes. Frente a los modelos individuales (0.7219, 0.7091 y 0.6829) el ensemble aporta una mejora de +0.0068 con IC del 95 % [+0.0019, +0.0122] según un bootstrap de 1.000 réplicas a nivel de imagen.

El repositorio pesa 1,9 GB y contiene únicamente los tres archivos de pesos en formato PyTorch `.pth`, sin dataset, imágenes ni logs de entrenamiento. La licencia es mixta: los pesos derivan de MDImageNet (CC BY 4.0) y las arquitecturas de upstreams Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de tres detectores: D-FINE-X, ECDet-X (EdgeCrafter) y RF-DETR-L |
| Parámetros totales | No disponible (tamaños de fichero: D-FINE-X 1.004.469.853 B, ECDet-X 799.959.213 B, RF-DETR-L 137.791.121 B; total 1.942.220.187 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible; los checkpoints se distribuyen en precisión nativa PyTorch `.pth` |
| Idiomas soportados | zh, en (etiquetas de la model card; la tarea es visión, no texto) |
| Licencia | Mixta: Apache-2.0 (arquitecturas upstream) + CC BY 4.0 (derivados de MDImageNet) |
| Formato de pesos | PyTorch `.pth` (tres checkpoints independientes) |

## Arquitectura y entrenamiento

El sistema es un ensemble de tres detectores de objetos de la familia transformer/DETR-like. D-FINE-X es un detector basado en deformable DETR con refinamiento de distribución; ECDet-X (EdgeCrafter) es un detector orientado a eficiencia computacional; RF-DETR-L es una variante de DETR de Roboflow. Los tres se entrenaron sobre MDImageNet, un conjunto de 34 clases de basura marina publicado por NAMR bajo CC BY 4.0, con la técnica de Dense Copy-Paste usando objetos de TACO y SeaClear (este último desactivado por defecto en la versión publicada por problemas de licencia).

La inferencia combina las predicciones de los tres modelos con Weighted Box Fusion a 960 px con letterbox, NMS por modelo con IoU 0.85, WBF con `iou_thr=0.85`, `skip_box_thr=0.001`, `conf_type="avg"`, pesos 2.0:2.0:1.0, límite de 100 cajas por imagen, suelo de confianza 0.001 y semilla 42. SAM 2.1 se usó únicamente como herramienta offline para generar 150 máscaras de clases con pocos ejemplos; ningún parámetro de SAM se destiló en los checkpoints. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplica a un modelo de detección).

## Capacidades

- Detección de objetos en imágenes con 34 clases de basura marina (macro mAP@0.5 de 0.7659 en validación LIVE).
- Ensemble de tres detectores con fusión a nivel de caja (Weighted Box Fusion), lo que reduce la varianza respecto a modelos individuales.
- Inferencia a 960 px con letterbox (no fuerza imágenes cuadradas).
- Soporte de evaluación con `pycocotools` (`iouThrs=[0.5]`, `maxDets=[1,10,100]`).
- Integración con pipeline de competición: scripts `optimized_inference.py` e `infer_submit.py` en el repositorio GitHub.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni visión generalista; es exclusivamente un detector de objetos.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Monitorización de basura marina en imágenes aéreas o de dron: el ensemble puede procesar lotes de imágenes de superficie marina y localizar residuos por clase, aprovechando la fusión de tres detectores para reducir falsos positivos en escenas con fondos complejos.
- Limpieza costera automatizada: integrado en un pipeline que recibe imágenes de cámaras fijas en playa y genera listas de cajas con clase y confianza para priorizar recogida; el límite de 100 cajas por imagen y el suelo de confianza 0.001 permiten un filtrado posterior ajustable.
- Auditoría de residuos en puertos y vías navegables: el modelo se puede ejecutar sobre capturas periódicas para estimar densidad de residuos por zona, con la ventaja de que el ensemble 2:2:1 tiene una mejora estadísticamente significativa (Δ = +0.0068, IC 95 % [+0.0019, +0.0122]) frente a modelos individuales.
- Investigación sobre detección de basura marina en MDImageNet: los tres checkpoints y las SHA256 permiten reproducir los resultados del artículo de competición y servir de baseline para nuevos métodos sobre las 34 clases.
- Sistemas de alerta temprana en vídeo: aunque el modelo es de imagen fija, puede muestrearse a 1-2 fps en flujos de cámara costera, usando el ensemble para estabilizar detecciones entre fotogramas.
- Benchmarking de detectores DETR-like: el repositorio documenta los resultados individuales de D-FINE-X, ECDet-X y RF-DETR-L, útil para comparar arquitecturas en una tarea de dominio específico con métrica macro mAP@0.5.
- Integración en pipelines de anotación asistida: las cajas top-100 con confianza baja (hasta 0.001) pueden servir como propuestas para revisión humana en herramientas de etiquetado.

## Benchmarks y rendimiento

| Configuración | macro mAP@0.5 (validación LIVE, 1.512 imágenes) |
|---|---|
| D-FINE-X individual | 0.7219 |
| ECDet-X individual | 0.7091 |
| RF-DETR-L individual (epoch 21 EMA) | 0.6829 |
| Ensemble WBF 2:2:1 (configuración final) | 0.7659 |
| Re-ejecución con puerta F3 | 0.7624 (puerta 0.7659 ± 0.005 → PASS) |
| Test privado (2.092 imágenes, sin GT público) | 0.7416315 |

La mejora del ensemble de 3 fuentes frente al baseline de 2 fuentes se validó con bootstrap a nivel de imagen de 1.000 réplicas: Δ = +0.0068, IC 95 % [+0.0019, +0.0122], P(Δ > 0) = 0.9950. No se han publicado resultados de benchmarks adicionales (COCO, MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamaño de los ficheros (1,94 GB en total en `.pth`), una inferencia en FP32 requeriría aproximadamente 4-8 GB de VRAM para los tres modelos cargados simultáneamente; no se especifica la precisión de inferencia.
- GPU recomendadas: no disponible. Los modelos son DETR-like de tamaño X/L y requieren GPU con al menos 8-12 GB de VRAM para ejecutar el ensemble completo a 960 px.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el ensemble completo probablemente no cabe en GPUs de gama baja, pero cada modelo individual (especialmente RF-DETR-L de 137 MB) sí podría ejecutarse en GPUs de consumo medias.
- Opciones de despliegue: inferencia nativa PyTorch mediante los scripts del repositorio GitHub (`optimized_inference.py`, `infer_submit.py`). No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeaTrash (este ensemble) | 1,94 GB en 3 checkpoints | Imagen 960 px letterbox | 0.7659 macro mAP@0.5 (val LIVE) | Mixta Apache-2.0 + CC BY 4.0 | Hugging Face + GitHub |
| D-FINE-X (individual) | 1,00 GB | Imagen 960 px | 0.7219 macro mAP@0.5 | Apache-2.0 | Upstream público |
| ECDet-X (individual) | 0,80 GB | Imagen 960 px | 0.7091 macro mAP@0.5 | Apache-2.0 | Upstream público |
| RF-DETR-L (individual) | 0,14 GB | Imagen 960 px | 0.6829 macro mAP@0.5 | Apache-2.0 | Upstream público |

No se dispone de comparativas con otros detectores de basura marina (por ejemplo, modelos entrenados sobre TACO o SeaClear) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el dataset MDImageNet ni imágenes; es necesario registrarse en la web de NAMR para obtenerlo bajo CC BY 4.0.
- La licencia es mixta y obliga a mantener la atribución a MDImageNet (NAMR) y a los upstreams Apache-2.0 (D-FINE, EdgeCrafter/ECDet, RF-DETR) en cualquier redistribución o derivado.
- El modelo está entrenado específicamente para 34 clases de basura marina; no es un detector generalista y su rendimiento fuera de ese dominio no está documentado.
- No se han publicado métricas de sesgo, robustez ante cambios de iluminación, oclusiones o dominios distintos al de MDImageNet.
- El conjunto de test privado (2.092 imágenes) no tiene GT público, por lo que la métrica 0.7416315 no es verificable de forma independiente.
- La model card indica explícitamente que no se conservan evidencias de clasificación ni información de la final de la competición; los resultados solo llegan hasta el registro de submission del 2026-08-31.
- SAM 2.1 se usó solo en fase offline para generar 150 máscaras de clases con pocos ejemplos; no hay parámetros de SAM destilados en los checkpoints.
- El repositorio no incluye logs de entrenamiento ni configuración de hiperparámetros más allá del contrato de fusión.
- La inferencia requiere respetar el contrato de fusión (960 px, IoU 0.85, WBF con `skip_box_thr=0.001`, pesos 2:2:1, top-100, semilla 42); cambiar estos parámetros invalida los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/LawrenceBai/seatrash-marine-debris
- Repositorio GitHub: https://github.com/NextBai/seatrash
- Documentación de resultados: https://github.com/NextBai/seatrash/blob/main/docs/results.md
- Documentación de reproducción: https://github.com/NextBai/seatrash/blob/main/docs/reproduction.md
- Manifiesto de datos: https://github.com/NextBai/seatrash/blob/main/data/MANIFEST.json
