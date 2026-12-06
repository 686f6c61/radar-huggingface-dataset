# KhangTruong/PIM

## Resumen

PIM es un modelo de segmentación de imágenes orientado a la detección de imágenes sintéticas generadas por difusión. Lo publica el usuario KhangTruong en Hugging Face bajo licencia Apache 2.0, con un tamaño de repositorio de 2,0 GB y la etiqueta de pipeline `image-segmentation`. El checkpoint principal, denominado `sid_pim_swin`, se enmarca dentro de la familia de modelos SID-UNet y se evaluó junto a un segundo checkpoint de referencia (`sid_focal_hrnet`) sobre el protocolo MVSS-v1.

El modelo resuelve la tarea de localizar y segmentar a nivel de píxel las regiones manipuladas o sintéticas de una imagen, distinguiendo entre contenido auténtico y contenido generado o alterado. Es relevante en el contexto actual de proliferación de imágenes generadas por modelos de difusión, donde la verificación forense a nivel de píxel resulta necesaria para pipelines de moderación de contenido, periodismo de verificación y análisis forense digital.

La información pública disponible es limitada: no se detalla la arquitectura exacta más allá de la etiqueta `sid-unet`, no se especifican parámetros totales ni longitud de contexto, y no hay datos sobre el dataset de entrenamiento más allá del utilizado en la evaluación cruzada (`KhangTruong/Tampered-Images-Combined-Dataset-Fake`). El mejor score de validación reportado es 0,852 en la época 10, con un total de 10 épocas de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SID-UNet con backbone Swin (checkpoint `sid_pim_swin`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, checkpoint `checkpoint_best.pt`) |

## Arquitectura y entrenamiento

El modelo se basa en SID-UNet, una variante de arquitectura UNet adaptada a la detección de imágenes sintéticas, con un backbone Swin Transformer en el checkpoint `sid_pim_swin`. La librería asociada es `sid-unet` y el framework es PyTorch. El checkpoint se entrenó durante 10 épocas, alcanzando su mejor score de validación de 0,852 en la época 10, lo que sugiere que el modelo podría beneficiarse de un entrenamiento más prolongado o de ajuste fino adicional.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica en el mismo sentido que en modelos de lenguaje), la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en segmentación de imágenes). La evaluación cruzada se realizó sobre el dataset `KhangTruong/Tampered-Images-Combined-Dataset-Fake` con el protocolo `eval_mvss_v1_protocol`, que incluye subconjuntos como CASIA_V1 y CASIA_V2.

## Capacidades

- Segmentación de imágenes a nivel de píxel para detección de contenido sintético o manipulado.
- Detección de imágenes generadas por modelos de difusión (etiqueta `diffusion-detection`).
- Localización de regiones tampered o falsificadas dentro de una imagen.
- Salida de máscaras de segmentación compatibles con pipelines de `image-segmentation`.
- Evaluación sobre protocolos forenses (MVSS-v1) con métricas de IoU, Dice/F1, AUROC y precisión por píxel.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a un modelo de visión).

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede integrarse en pipelines de revisión para marcar imágenes sospechosas de ser generadas por difusión, segmentando las regiones sintéticas y permitiendo una revisión humana más dirigida.
- Verificación periodística: redacciones y agencias de fact-checking pueden usar el modelo para analizar imágenes virales y localizar áreas manipuladas, apoyando la decisión editorial con una máscara de píxeles.
- Análisis forense digital: peritos pueden emplear el checkpoint como herramienta auxiliar para identificar regiones alteradas en evidencias gráficas, complementando el análisis manual.
- Investigación en detección de deepfakes y síntesis de imágenes: el modelo sirve como baseline reproducible sobre el protocolo MVSS-v1 para comparar nuevos métodos de detección.
- Filtrado en datasets de entrenamiento: equipos que construyen datasets de imágenes pueden usar PIM para descartar o aislar muestras sintéticas antes de entrenar otros modelos.
- Automatización de auditorías de contenido en redes sociales: integrado en un servicio de ingesta, el modelo puede priorizar imágenes para revisión según la probabilidad de manipulación a nivel de píxel.
- Evaluación comparativa de modelos de detección: el repositorio incluye matrices de evaluación cruzada que permiten usar PIM como referencia frente a otros checkpoints (por ejemplo, `sid_focal_hrnet`).

## Benchmarks y rendimiento

Resultados de evaluación cruzada sobre el protocolo `eval_mvss_v1_protocol` (dataset `KhangTruong/Tampered-Images-Combined-Dataset-Fake`, 17.929 muestras):

| Checkpoint | Loss | IoU | Dice / F1 | AUROC | Pixel Acc | Precision | Recall | Specificity |
|---|---|---|---|---|---|---|---|---|
| sid_focal_hrnet | 1,0069 | 0,2333 | 0,2944 | 0,7230 | 0,7836 | 0,2799 | 0,4681 | 0,8291 |
| sid_pim_swin | 0,9034 | 0,1675 | 0,2019 | 0,7176 | 0,8557 | 0,2766 | 0,2316 | 0,9447 |

Desglose por sub-dataset para `sid_focal_hrnet`:

| Sub-dataset | IoU | Dice / F1 | AUROC | Pixel Acc | Precision | Recall | Specificity | Muestras |
|---|---|---|---|---|---|---|---|---|
| CASIA_V1 | 0,6363 | 0,7178 | 0,9450 | 0,9576 | 0,6671 | 0,8480 | 0,9665 | 920 |
| CASIA_V2 | 0,7391 | 0,8136 | 0,9842 | 0,9641 | 0,7505 | 0,9647 | 0,9662 | no disponible |

El checkpoint `sid_pim_swin` obtiene menor IoU y Dice que `sid_focal_hrnet`, pero mayor precisión por píxel (0,8557 frente a 0,7836) y mayor especificidad (0,9447 frente a 0,8291), a costa de un recall mucho menor (0,2316 frente a 0,4681). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que no aplican a un modelo de segmentación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,0 GB, por lo que un checkpoint en fp32 podría requerir del orden de 2-4 GB de VRAM en función del backbone Swin y la resolución de entrada.
- GPU recomendadas: no disponible. Por tamaño, es plausible su ejecución en GPUs consumer (RTX 3060/4070/4090), pero el autor no lo confirma.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repositorio, aunque no hay confirmación oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de segmentación). El checkpoint es un `.pt` de PyTorch cargable con la librería `sid-unet`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | IoU (MVSS-v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PIM (`sid_pim_swin`) | SID-UNet + Swin | no disponible | no aplica | 0,1675 | Apache 2.0 | Hugging Face |
| `sid_focal_hrnet` (mismo repo) | SID-UNet + Focal HRNet | no disponible | no aplica | 0,2333 | Apache 2.0 | Hugging Face |
| Otros detectores de imágenes sintéticas | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables externos en la documentación proporcionada. La única comparación directa posible es con el checkpoint `sid_focal_hrnet` incluido en el mismo repositorio.

## Limitaciones y advertencias

- El rendimiento en IoU y Dice es bajo (0,1675 y 0,2019 respectivamente) sobre el protocolo MVSS-v1, lo que limita su uso en producción sin validación adicional.
- El recall es muy bajo (0,2316), lo que implica que el modelo tiende a no detectar regiones manipuladas; la alta especificidad (0,9447) sugiere un sesgo hacia predecir "auténtico".
- Solo se ha entrenado durante 10 épocas y el mejor score se alcanza en la última, lo que indica posible infraentrenamiento.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre su composición demográfica o de dominio.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos negativos y falsos positivos en la segmentación.
- No se documentan limitaciones de idioma (no aplica) ni de contexto (no aplica).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene muy pocas descargas (96) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.
- No se especifican los datos exactos de entrenamiento ni la procedencia de las imágenes, lo que dificulta evaluar su generalización a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhangTruong/PIM
- Dataset de evaluación: https://huggingface.co/datasets/KhangTruong/Tampered-Images-Combined-Dataset-Fake
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
