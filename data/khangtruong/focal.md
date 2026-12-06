# KhangTruong/FOCAL

## Resumen

FOCAL es un modelo de segmentación de imágenes orientado a la detección y localización de imágenes sintéticas generadas por difusión. Lo desarrolla el usuario KhangTruong y se publica bajo licencia Apache 2.0. El repositorio contiene los checkpoints oficiales del modelo, evaluados en tareas de detección y segmentación de imágenes generadas por IA. No es un modelo de lenguaje: es un segmentador de imágenes (pipeline `image-segmentation`) construido sobre la librería `sid-unet`.

El modelo se distribuye en dos variantes de checkpoint: `sid_focal_hrnet` (basada en HRNet) y `sid_pim_swin` (basada en Swin Transformer). Ambas se evalúan sobre el protocolo MVSS-v1 frente al dataset `KhangTruong/Tampered-Images-Combined-Dataset-Fake`, con 17.929 muestras de test cruzado. La relevancia actual reside en la creciente necesidad de detectar y localizar manipulaciones generadas por modelos de difusión en flujos de verificación de contenido.

La información pública disponible es limitada: la model card se centra en resultados de evaluación cruzada y no detalla arquitectura interna, datos de entrenamiento ni número de parámetros. El repositorio ocupa 1,6 GB y acumula 86 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SID-UNet con backbones HRNet (`sid_focal_hrnet`) y Swin Transformer (`sid_pim_swin`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.pt`) |
| Tamano del repositorio | 1,6 GB |
| Pipeline | image-segmentation |
| Libreria | sid-unet |

## Arquitectura y entrenamiento

FOCAL se implementa sobre la librería `sid-unet`, una arquitectura de segmentación tipo U-Net orientada a la detección de imágenes sintéticas. Se publican dos checkpoints con backbones distintos: `sid_focal_hrnet`, que emplea HRNet como extractor de características, y `sid_pim_swin`, basado en Swin Transformer. La combinación de un decoder U-Net con estos backbones permite generar máscaras a nivel de píxel que localizan las regiones manipuladas o sintéticas de una imagen.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. Se sabe que el checkpoint `v1` se entrenó durante 10 épocas y alcanzó una mejor puntuación de validación de 0,824 en la época 10. La evaluación se realiza contra el dataset `KhangTruong/Tampered-Images-Combined-Dataset-Fake` bajo el protocolo MVSS-v1.

## Capacidades

- Segmentación a nivel de píxel para detectar regiones de imagen generadas o manipuladas por difusión.
- Detección de imágenes sintéticas (clasificación binaria implícita a partir de la máscara de segmentación).
- Localización espacial de manipulaciones mediante mapas de probabilidad por píxel.
- Evaluación con métricas de segmentación: IoU, Dice/F1, AUROC a nivel de píxel, precisión, recall y especificidad.
- Dos variantes de backbone (HRNet y Swin) para distintos compromisos entre precisión y coste computacional.
- Soporte de inferencia en PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Verificación de autenticidad de imágenes en plataformas de contenido: el modelo genera una máscara que señala qué regiones de una imagen han sido sintetizadas o manipuladas, útil para moderación automatizada.
- Detección de deepfakes y contenido generado por IA en redes sociales: integrado en un pipeline de premoderación, permite priorizar imágenes sospechosas antes de la revisión humana.
- Forense digital y peritaje: la máscara por píxel proporciona evidencia visual localizada de la manipulación, adecuada para informes periciales.
- Verificación de documentos e identidades: detección de regiones alteradas en imágenes de documentos o carnés antes de procesos KYC.
- Investigación en detección de difusión: el checkpoint sirve como línea base reproducible sobre el protocolo MVSS-v1 para comparar nuevos métodos de detección.
- Filtrado en datasets de entrenamiento: identificar y descartar imágenes sintéticas en corpus recolectados de la web antes de usarlos para entrenar otros modelos.
- Auditoría de campañas publicitarias o periodísticas: comprobar si las imágenes publicadas han sido generadas o retocadas con modelos de difusión.

## Benchmarks y rendimiento

Resultados de la evaluación cruzada sobre `eval_mvss_v1_protocol` (dataset `KhangTruong/Tampered-Images-Combined-Dataset-Fake`, 17.929 muestras, split `cross_test`):

| Checkpoint | Loss | IoU | Dice/F1 | AUROC | Pixel Acc | Precision | Recall | Specificity |
|---|---|---|---|---|---|---|---|---|
| `sid_focal_hrnet` | 1,0069 | 0,2333 | 0,2944 | 0,7230 | 0,7836 | 0,2799 | 0,4681 | 0,8291 |
| `sid_pim_swin` | 0,9034 | 0,1675 | 0,2019 | 0,7176 | 0,8557 | 0,2766 | 0,2316 | 0,9447 |

Intervalos de confianza al 95 % para IoU: `sid_focal_hrnet` [0,2284; 0,2381] (±0,0048); `sid_pim_swin` [0,1628; 0,1722] (±0,0047).

Desglose por sub-dataset para `sid_focal_hrnet` (parcial, según la información disponible):

| Sub-dataset | IoU | Dice/F1 | AUROC | Pixel Acc | Precision | Recall | Specificity | Muestras |
|---|---|---|---|---|---|---|---|---|
| CASIA_V1 | 0,6363 | 0,7178 | 0,9450 | 0,9576 | 0,6671 | 0,8480 | 0,9665 | 920 |
| CASIA_V2 | 0,7391 | 0,8136 | 0,9842 | 0,9641 | 0,7505 | 0,9647 | no disponible | no disponible |

No se han publicado resultados comparativos con otros modelos de detección de imágenes sintéticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio pesa 1,6 GB, lo que sugiere que ambos checkpoints caben holgadamente en GPUs de consumo, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que quepa en GPUs consumer (RTX 3060 o superiores), pero no hay confirmación oficial.
- Opciones de despliegue: inferencia en PyTorch con la librería `sid-unet`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FOCAL (`sid_focal_hrnet`, `sid_pim_swin`) | Segmentación de imágenes sintéticas (SID-UNet) | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Alternativas de detección de imágenes sintéticas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El rendimiento de segmentación es moderado: IoU de 0,2333 y Dice/F1 de 0,2944 en el mejor checkpoint sobre el protocolo MVSS-v1, lo que indica dificultad para localizar con precisión las regiones manipuladas en escenarios de test cruzado.
- El checkpoint `sid_pim_swin` presenta un recall bajo (0,2316) pese a una especificidad alta (0,9447), lo que sugiere un sesgo hacia la predicción de regiones no manipuladas.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni procedencia de los datos, lo que limita la evaluación de riesgos de dominio.
- No hay información sobre el número de parámetros, por lo que no se puede estimar con precisión el coste computacional de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de evaluación.
- El modelo está entrenado y evaluado sobre un dataset concreto (`Tampered-Images-Combined-Dataset-Fake`); su generalización a otros generadores de difusión o tipos de manipulación no está documentada.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción.
- Riesgo de falsos positivos y negativos en la detección: los valores de precisión (0,2799 y 0,2766) son bajos, por lo que no debe usarse como único criterio de decisión en flujos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhangTruong/FOCAL
- Dataset de evaluación: https://huggingface.co/datasets/KhangTruong/Tampered-Images-Combined-Dataset-Fake
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
