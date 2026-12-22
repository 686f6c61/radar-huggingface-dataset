# marconilabmak/hash24-brain-convnext-tiny

## Resumen

HASH24 · brain · convnext-tiny es un clasificador de imágenes de ecografía obstétrica desarrollado por marconilabmak (proyecto HASH) para la clasificación de subplanos cerebrales fetales en tres categorías: trans-thalamic, trans-cerebellum y trans-ventricular. El modelo parte del checkpoint preentrenado `facebook/convnext-tiny-224` y se ha ajustado (fine-tuning) sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

Se trata de una CNN ConvNeXt-tiny de 27,8 millones de parámetros, con entrada de 224×224 píxeles en escala de grises replicada a tres canales, orientada a investigación en IA para ecografía point-of-care en salud materna. Su relevancia radica en que forma parte de un benchmark abierto (HASH) que evalúa modelos en conjuntos externos nunca vistos durante el entrenamiento, con intervalos de confianza a nivel de paciente.

El modelo está restringido a uso de investigación y no es un dispositivo médico: no ha sido validado prospectivamente y no debe emplearse para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny (CNN) |
| Parametros totales | 27.822.435 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada 224×224) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 según checkpoint base) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | marconi-lab-restricted (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ConvNeXt-tiny, una red convolucional moderna que moderniza el diseño de ResNet incorporando ideas de Vision Transformers (kernels grandes 7×7, normalización LayerNorm, activación GELU y menos capas de normalización). Se parte de los pesos preentrenados de `facebook/convnext-tiny-224` y se ajusta sobre el dataset `marconilabmak/hash-kisenyi-2024-ultrasound-planes`, con splits a nivel de paciente (ningún paciente aparece en más de un split) y estratificados por dispositivo.

El entrenamiento usó AdamW con learning rate 1e-4, weight decay 0.05, schedule coseno con warmup 0.1, batch size 32, hasta 50 épocas con early stopping (paciencia 8 sobre macro-F1 de validación), pérdida de entropía cruzada con pesos inversos a la frecuencia de clase y aumentación de datos (rotación ±10°, random resized crop con escala 0.85–1, flip horizontal, brillo/contraste ±15%). Se ejecutaron 22 épocas en una NVIDIA L4 con semilla 42. El conjunto de entrenamiento contiene 113 imágenes trans-thalamic, 48 trans-cerebellum y 98 trans-ventricular; el de validación, 32, 17 y 36 respectivamente.

## Capacidades

- Clasificación de imágenes de ecografía B-mode 2D en tres subplanos cerebrales fetales (trans-thalamic, trans-cerebellum, trans-ventricular).
- Salida de probabilidades por clase (softmax sobre logits).
- Preprocesado específico incluido en el repositorio (`hash_preprocessing.py` y `preprocessing.json`): recorte a contenido no negro, conversión a escala de grises replicada a 3 canales, padding cuadrado, resize bilineal a 224×224 y normalización con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225].
- Integración directa con `transformers` mediante `AutoModelForImageClassification`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).

## Casos de uso

- Investigación en benchmark HASH: evaluar clasificadores de subplanos cerebrales fetales en conjuntos internos y externos con métricas reproducibles (accuracy, balanced accuracy, macro-F1, AUROC, kappa) e intervalos de confianza por bootstrap a nivel de paciente.
- Selección asistida de frames en estudios de ecografía obstétrica: filtrar automáticamente frames de cerebro fetal y etiquetarlos por subplano para reducir el tiempo de revisión manual en pipelines de investigación.
- Desarrollo de sistemas de triaje en point-of-care: como componente de un pipeline que priorice frames para revisión por un experto humano en entornos con recursos limitados (siempre con humano en el bucle).
- Validación de generalización entre dispositivos: el modelo se entrenó con datos de tres equipos distintos (Mindray DC-N3, DP-10, Philips Lumify C5-2), lo que permite estudiar la robustez frente a variabilidad de hardware.
- Línea base para fine-tuning: servir como punto de partida para ajustar clasificadores de subplanos en nuevos sitios o dispositivos, aprovechando los scripts de preprocesado incluidos.
- Educación y docencia: ilustrar el flujo completo de un modelo médico de clasificación de imágenes con evaluación externa rigurosa y avisos de uso responsable.
- Auditoría de sesgo y calibración: los diagramas de fiabilidad y matrices de confusión incluidos en `eval/` permiten analizar el comportamiento por clase y detectar desviaciones en subplanos minoritarios (trans-cerebellum tiene solo 48 imágenes de entrenamiento).

## Benchmarks y rendimiento

Resultados primarios (punto estimado con IC 95% por bootstrap a nivel de paciente, 1.000 remuestreos):

| Eval set | Ámbito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| internal | interno | 105 | 0.590 (0.496–0.667) | 0.612 (0.523–0.689) | 0.592 (0.496–0.667) | 0.612 (0.523–0.689) | 0.789 (0.737–0.831) | 0.769 (0.693–0.831) | 0.373 (0.221–0.492) |
| hash_2025 | primario | 31 | 0.774 (0.621–0.903) | 0.797 (0.658–0.924) | 0.756 (0.561–0.893) | 0.797 (0.658–0.924) | 0.907 (0.846–0.962) | 0.909 (0.814–0.976) | 0.651 (0.431–0.849) |
| fetal_planes_db | primario | 595 | 0.467 (0.424–0.506) | 0.557 (0.518–0.597) | 0.465 (0.421–0.505) | 0.557 (0.518–0.597) | 0.751 (0.730–0.770) | 0.724 (0.694–0.752) | 0.244 (0.191–0.295) |

Resultados secundarios (conjuntos externos completos, todos los splits):

| Eval set | Ámbito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secundario | 166 | 0.639 (0.569–0.714) | 0.643 (0.572–0.717) | 0.636 (0.562–0.709) | 0.643 (0.572–0.717) | 0.821 (0.786–0.859) | 0.817 (0.766–0.870) | 0.454 (0.349–0.566) |
| fetal_planes_db | secundario | 2893 | 0.482 (0.463–0.501) | 0.567 (0.548–0.586) | 0.477 (0.457–0.497) | 0.567 (0.548–0.586) | 0.758 (0.749–0.767) | 0.727 (0.713–0.742) | 0.260 (0.236–0.285) |

Mejor validación (HASH 2024 validation): accuracy 0.741, balanced accuracy 0.756, macro-F1 0.736.

Los resultados completos por clase (sensibilidad, especificidad, PPV, NPV, F1, AUROC con IC), matrices de confusión, curvas ROC y diagramas de fiabilidad están en `eval/` y `summary.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 110 MB en fp32 (27,8 M de parámetros) más overhead de activaciones; menos de 0,5 GB en la práctica para batch pequeño.
- GPU recomendadas: cualquier GPU NVIDIA moderna es suficiente; el entrenamiento se realizó en una NVIDIA L4. Para inferencia, incluso GPUs de gama entrada (T4, L4, RTX 3060) son más que suficientes.
- Cabe holgadamente en GPUs de consumo (RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (AutoModelForImageClassification), TorchScript/ONNX export, o como servicio con FastAPI/TorchServe. No es un modelo de generación, por lo que no aplican vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 brain convnext-tiny (este) | ConvNeXt-tiny | 27,8 M | 224×224 | marconi-lab-restricted | Hugging Face |
| facebook/convnext-tiny-224 | ConvNeXt-tiny | ~28 M | 224×224 | CC-BY-NC-4.0 (según checkpoint base) | Hugging Face |
| ResNet-50 (ImageNet) | ResNet | ~25,6 M | 224×224 | Apache 2.0 / BSD | Ampliamente disponible |

No se han encontrado en la información proporcionada modelos comparables específicos para clasificación de subplanos cerebrales fetales en ecografía. La comparación con el checkpoint base y con ResNet-50 es meramente estructural; no hay datos de benchmarks comparativos directos.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el modelo no es un dispositivo médico, no ha sido validado prospectivamente y no debe usarse para decisiones clínicas.
- Rendimiento limitado en el conjunto interno (accuracy 0.590, kappa 0.373) y degradación notable en `fetal_planes_db` (accuracy 0.467), lo que indica problemas de generalización a otros sitios y dispositivos.
- El conjunto de entrenamiento es pequeño (259 imágenes en total) y desbalanceado (trans-cerebellum tiene solo 48 imágenes), lo que puede sesgar el rendimiento hacia las clases mayoritarias.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos/negativos en la clasificación; los intervalos de confianza son amplios en algunos conjuntos (p. ej., hash_2025 con n=31).
- Requiere aplicar exactamente el preprocesado incluido en el repositorio; cualquier desviación (recorte, normalización, resize) puede degradar el rendimiento.
- Licencia `marconi-lab-restricted`: restringe el uso comercial y requiere revisión de los términos completos antes de cualquier despliegue.
- No debe usarse sin un experto humano en el bucle; fuera de alcance cualquier diagnóstico o uso en tipos de imagen o sitios distintos a los de entrenamiento.
- No soporta otros idiomas ni tareas fuera de la clasificación de subplanos cerebrales fetales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-brain-convnext-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Checkpoint base: https://huggingface.co/facebook/convnext-tiny-224
- Repositorio del proyecto HASH: no disponible en la información proporcionada
- Paper o blog asociado: no disponible en la información proporcionada
