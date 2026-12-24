# arudaev/chexvision-scratch

## Resumen

CheXVision-ResNet es un modelo de clasificación de imágenes radiográficas de tórax desarrollado por el autor arudaev (equipo BIG D(ATA)) como proyecto universitario de Deep Learning y Big Data. Detecta 14 patologías pulmonares mediante clasificación multi-etiqueta y, además, produce una predicción binaria normal/anormal sobre el dataset NIH Chest X-ray14 (112.120 imágenes).

El modelo emplea una CNN residual personalizada con atención de canal Squeeze-Excitation (profundidad [3, 4, 6, 3]) entrenada desde cero, sin pesos preentrenados, con dos cabezas de clasificación que comparten características. Es relevante como referencia reproducible de un pipeline completo de visión médica: preprocesado CLAHE, entrenamiento con AMP en fp16, aumento de datos y métricas por clase publicadas.

El repositorio ocupa 0,9 GB y se distribuye bajo licencia MIT, lo que facilita su uso en investigación y docencia, aunque el propio autor advierte de que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual personalizada con Squeeze-Excitation (depth [3, 4, 6, 3]) y dos cabezas (multi-etiqueta 14 clases + binaria) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen redimensionada, tamaño exacto no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería pytorch; formato exacto del checkpoint no disponible) |

## Arquitectura y entrenamiento

La arquitectura es una CNN residual con atención de canal Squeeze-Excitation y profundidad [3, 4, 6, 3] por etapa, entrenada desde cero (sin inicialización preentrenada). El modelo comparte el tronco convolucional y bifurca en dos cabezas: una de clasificación multi-etiqueta con 14 salidas sigmoideas independientes (una por patología NIH) y otra binaria normal/anormal.

El entrenamiento se realizó sobre el dataset `arudaev/chest-xray-14-320` (derivado de NIH Chest X-ray14, 112.120 imágenes) en una GPU NVIDIA T4/P100 de Kaggle, con batch efectivo de 96 (batch 24 × grad_accum 4), AMP en fp16, preprocesado CLAHE, label smoothing de 0,1, optimizador AdamW y scheduler CosineAnnealingLR. Se configuraron 100 épocas con paciencia de early stopping de 15; el mejor checkpoint se alcanzó en la época 41.

## Capacidades

- Clasificación multi-etiqueta de 14 patologías torácicas: Atelectasis, Cardiomegaly, Effusion, Infiltration, Mass, Nodule, Pneumonia, Pneumothorax, Consolidation, Edema, Emphysema, Fibrosis, Pleural_Thickening y Hernia.
- Clasificación binaria normal/anormal mediante una segunda cabeza sigmoidea.
- Inferencia sobre imágenes de radiografía de tórax con preprocesado CLAHE.
- Salidas probabilísticas independientes por clase (sigmoides), aptas para umbralización configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del etiquetado en inglés.

## Casos de uso

- Investigación académica en visión médica: el modelo sirve como línea base reproducible (arquitectura, hiperparámetros y métricas por clase documentados) para comparar técnicas de clasificación multi-etiqueta en radiografías de tórax.
- Docencia en deep learning: proyecto completo con pipeline de preprocesado, entrenamiento con AMP, early stopping y evaluación, útil como material didáctico de extremo a extremo.
- Sistemas de triaje experimental: la cabeza binaria normal/anormal permite priorizar estudios en un entorno de laboratorio, siempre con supervisión profesional y sin uso clínico.
- Detección asistida de patologías concretas: las clases con mayor AUC (Edema 0,9122, Cardiomegaly 0,9059, Effusion 0,8831) son candidatas para prototipos de cribado en investigación.
- Generación de etiquetas preliminares para curación de datasets: las probabilidades por clase pueden usarse para preetiquetar imágenes y acelerar la revisión humana en proyectos de anotación.
- Integración en demos interactivas: el autor publica un Space de Hugging Face con inferencia en vivo, útil para validar el comportamiento del modelo antes de integrarlo en un pipeline propio.
- Comparación de arquitecturas: al estar entrenado desde cero, permite medir la brecha frente a modelos preentrenados como DenseNet-121 en la misma tarea.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor (mejor checkpoint, época 41):

| Metrica | Valor |
|---|---|
| Macro AUC-ROC (validación) | 0,8141 |
| AUC-ROC binaria (validación) | 0,7739 |
| F1 binario (validación) | 0,6587 |

AUC-ROC por clase en el mejor checkpoint:

| Patología | AUC-ROC |
|---|---|
| Atelectasis | 0,8022 |
| Cardiomegaly | 0,9059 |
| Effusion | 0,8831 |
| Infiltration | 0,7060 |
| Mass | 0,8596 |
| Nodule | 0,7525 |
| Pneumonia | 0,7298 |
| Pneumothorax | 0,8329 |
| Consolidation | 0,8080 |
| Edema | 0,9122 |
| Emphysema | 0,8545 |
| Fibrosis | 0,7622 |
| Pleural_Thickening | 0,7782 |
| Hernia | 0,8101 |

Contexto comparativo aportado por el autor: CheXNet (Rajpurkar et al., 2017) reportó 0,841 de macro AUC-ROC en su propio split de test; el autor advierte de que las métricas de CheXVision son de validación (split que también seleccionó el checkpoint) y no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB, por lo que la inferencia en fp16 debería caber holgadamente en GPUs consumer de 8 GB o menos (estimación orientativa, no confirmada por el autor).
- GPU de entrenamiento utilizada: NVIDIA T4 / P100 (Kaggle), con AMP en fp16 y batch efectivo de 96.
- Compatibilidad con GPU consumer: previsible en RTX 3060/4060 y superiores por el tamaño del repositorio, aunque no hay datos publicados de VRAM en inferencia.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documentan exportaciones a ONNX, TorchScript ni otros formatos. Existe un Space de Hugging Face para demo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrenamiento | Macro AUC-ROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CheXVision-ResNet | SE-ResNet personalizada [3,4,6,3] | Desde cero, NIH Chest X-ray14 | 0,8141 (validación) | MIT | Hugging Face |
| CheXNet (Rajpurkar et al., 2017) | DenseNet-121 | Preentrenado en ImageNet, fine-tuning en ChestX-ray14 | 0,841 (test propio) | no disponible en la información | Referencia académica |
| DenseNet-121 genérico | DenseNet-121 | Preentrenado en ImageNet | no disponible | no disponible | Ampliamente disponible |

La comparación directa no es concluyente: CheXNet reporta sobre test y CheXVision sobre validación con selección de checkpoint, tal como advierte el propio autor.

## Limitaciones y advertencias

- No validado para uso clínico: las predicciones no sustituyen el juicio de un profesional médico.
- Entrenado sobre NIH Chest X-ray14, con anotaciones ruidosas a nivel de paciente (no de lesión), lo que introduce etiquetas imprecisas.
- El rendimiento se degrada con equipos, poblaciones de pacientes o pipelines de preprocesado distintos de la distribución NIH.
- Las métricas reportadas son de validación, no de un conjunto de test independiente; existe riesgo de sesgo optimista por selección de checkpoint.
- Clases con rendimiento más bajo (Infiltration 0,7060, Pneumonia 0,7298, Nodule 0,7525) son menos fiables para cribado.
- Licencia MIT: permite uso comercial, pero la ausencia de validación clínica desaconseja cualquier aplicación médica real sin evaluación adicional.
- No hay información sobre calibración de probabilidades, sesgos demográficos ni rendimiento por subgrupos.
- El modelo solo procesa radiografías de tórax; no es un modelo multimodal ni de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/arudaev/chexvision-scratch
- Repositorio GitHub: https://github.com/arudaev/chexvision
- Presentación del proyecto: https://arudaev.github.io/chexvision/
- Demo en vivo: https://huggingface.co/spaces/arudaev/chexvision-demo
- Dataset: https://huggingface.co/datasets/arudaev/chest-xray-14-320
