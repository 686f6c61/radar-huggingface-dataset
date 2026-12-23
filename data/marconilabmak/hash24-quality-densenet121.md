# marconilabmak/hash24-quality-densenet121

## Resumen

HASH24 · quality · densenet121 es un clasificador de imágenes de ultrasonido obstétrico desarrollado por el laboratorio Marconi (autor `marconilabmak`) dentro del proyecto HASH, orientado a la evaluación automática de la calidad de ecografías fetales en entornos de salud materna con recursos limitados. El modelo clasifica cada fotograma 2D en modo B en tres categorías ordinales de calidad: `good`, `moderate` y `bad`, excluyendo la clase `not_applicable`.

Se trata de un fine-tuning de `timm/densenet121.tv_in1k`, una red convolucional DenseNet-121 preentrenada en ImageNet-1k, adaptada sobre el split de entrenamiento del dataset HASH Kisenyi 2024 (Kampala, Uganda). Con 7.040.579 parámetros, es un modelo ligero pensado para investigación y benchmarking de IA en ecografía point-of-care, no para uso clínico.

Su relevancia actual radica en que aborda un problema real de control de calidad en cribado prenatal: filtrar automáticamente imágenes no diagnósticas antes de que lleguen a un experto, con métricas reportadas con intervalos de confianza del 95 % y evaluación tanto interna como externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN convolucional, `timm_wrapper`) |
| Parámetros totales | 7.040.579 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 px) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no aplica (clasificación de imagen; sin componente textual) |
| Licencia | `marconi-lab-restricted` (etiqueta `other`) |
| Formato de pesos | safetensors (librería `transformers`) |
| Pipeline | `image-classification` |
| Modelo base | `timm/densenet121.tv_in1k` |
| Dataset de entrenamiento | `marconilabmak/hash-kisenyi-2024-ultrasound-planes` |
| Entrada | fotograma 2D B-mode obstétrico, 224×224, 3 canales |
| Salida | probabilidades sobre `['good', 'moderate', 'bad']` |

## Arquitectura y entrenamiento

El modelo emplea una DenseNet-121 estándar de la librería `timm`, en la que cada capa recibe como entrada las salidas de todas las capas anteriores mediante concatenación, lo que reduce el número de parámetros y favorece la reutilización de características. Se parte del checkpoint `timm/densenet121.tv_in1k` (preentrenado en ImageNet-1k) y se fine-tunea como clasificador de tres clases.

El entrenamiento se realizó sobre el split de entrenamiento de HASH Kisenyi 2024 (Kisenyi Health Centre IV, Kampala, julio de 2024), con 905 imágenes `good`, 211 `moderate` y 156 `bad`. Los splits son a nivel de paciente (ningún paciente aparece en más de un split) y están estratificados por dispositivo (Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2). Se usó AdamW con lr 0.0003, weight decay 0.05, schedule coseno con warmup 0.1, batch 32, cross-entropy con pesos inversos a la frecuencia de clase, aumento de datos (rotación ±10°, random resized crop 0.85–1, flip horizontal, brillo/contraste ±15 %), semilla 42 y hardware NVIDIA L4. Se ejecutaron 31 épocas con early stopping (paciencia 8 sobre macro-F1 de validación). La selección del modelo se hizo únicamente con el split de validación de 2024.

El preprocesado es parte integral del pipeline: recorte del contenido no negro (píxel > 10), conversión a escala de grises replicada en 3 canales, padding a cuadrado, resize bilineal a 224×224 y normalización con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para reproducirlo.

## Capacidades

- Clasificación de calidad de ecografías obstétricas 2D en modo B en tres grados ordinales (`good`, `moderate`, `bad`).
- Salida de probabilidades por clase mediante softmax, apta para umbralización o ranking.
- Inferencia sobre imágenes individuales con el pipeline `image-classification` de `transformers`.
- Preprocesado reproducible incluido en el repositorio (`base_preprocess`, `to_tensor`).
- Evaluación con intervalos de confianza del 95 % (bootstrap a nivel de paciente, 1.000 remuestreos).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general ni capacidades multilingües.

## Casos de uso

- Control de calidad previo al triaje en cribado prenatal: el modelo puntúa cada fotograma y permite descartar o marcar como `bad` las imágenes no diagnósticas antes de que un ecografista remoto las revise, reduciendo carga experta en programas de salud materna con recursos limitados.
- Benchmarking de IA en ecografía point-of-care: el proyecto HASH lo usa como referencia reproducible para comparar clasificadores de calidad sobre el mismo dataset y splits a nivel de paciente.
- Filtrado en pipelines de datasets de ecografía: al clasificar calidad, se puede priorizar o excluir imágenes en la construcción de conjuntos de entrenamiento para modelos de detección de planos fetales.
- Investigación en transferencia entre dispositivos: el modelo se evaluó en datasets externos con escáneres GE Voluson, Aloka, Siemens y EDAN, por lo que sirve para estudiar la degradación por cambio de dominio.
- Selección de fotogramas en vídeo de ecografía: aplicado fotograma a fotograma, permite quedarse con los instantes de mayor calidad dentro de un clip capturado con sonda Lumify o Mindray.
- Docencia y formación de operadores: como señal objetiva de calidad de imagen en sesiones de entrenamiento, siempre con un experto humano en el bucle.
- Auditoría retrospectiva de estudios: analizar la distribución de calidades por dispositivo o por operador en un lote de estudios históricos.

## Benchmarks y rendimiento

Resultados principales reportados por el autor (estimaciones puntuales con IC 95 % por bootstrap a nivel de paciente, 1.000 remuestreos):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 425 | 0.619 (0.568–0.673) | 0.449 (0.376–0.518) | 0.432 (0.366–0.488) | 0.449 (0.376–0.518) | 0.756 (0.718–0.792) | 0.665 (0.597–0.725) | 0.205 (0.099–0.301) |
| hash_2025 | primary | native | 134 | 0.522 (0.446–0.609) | 0.474 (0.398–0.553) | 0.472 (0.386–0.556) | 0.474 (0.398–0.553) | 0.720 (0.678–0.762) | 0.650 (0.580–0.718) | 0.261 (0.121–0.385) |
| hash_2025 | secondary | native | 657 | 0.481 (0.445–0.521) | 0.400 (0.370–0.431) | 0.383 (0.344–0.424) | 0.400 (0.370–0.431) | 0.698 (0.682–0.715) | 0.601 (0.565–0.637) | 0.147 (0.091–0.203) |

Mejor validación (HASH 2024 validation): accuracy 0.630, balanced accuracy 0.455, macro-F1 0.456. Se reportan además matrices de confusión, curvas ROC, diagramas de fiabilidad y classification reports en `eval/`, y la tabla completa en `summary.csv`. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,1–0,5 GB en FP32 para los 7 M de parámetros más activaciones a 224×224; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; el autor entrenó en NVIDIA L4. Para inferencia, RTX 3050, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (`AutoModelForImageClassification`), exportación a ONNX o TorchScript no documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos de clasificación de calidad de ecografía en la información proporcionada. Como referencia estructural, el modelo base `timm/densenet121.tv_in1k` (DenseNet-121, ~8 M parámetros, licencia Apache-2.0, entrenado en ImageNet-1k) es el punto de partida del que deriva este fine-tuning, pero no es un comparable funcional porque no clasifica calidad de ecografía. No disponible para alternativas específicas de la misma tarea.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico, no está validado prospectivamente y no debe usarse para decisiones clínicas.
- Todos los datos de entrenamiento provienen de un único centro (Kisenyi HC IV) y de una única semana, lo que limita la generalización.
- El dispositivo está confundido con la apariencia de la imagen; los datasets externos usan escáneres distintos (GE Voluson, Aloka, Siemens, EDAN).
- Las etiquetas no son homogéneas entre datasets: en FETAL_PLANES_DB, la clase `other` incluye vistas que este modelo etiqueta como spine, placenta o heart_rate.
- El rendimiento decae de forma marcada en evaluación externa (accuracy 0.481 en hash_2025 secondary frente a 0.619 en internal) y el kappa es bajo (0.147–0.261), indicando acuerdo ordinal débil.
- Desequilibrio de clases en entrenamiento (905 good frente a 156 bad), con balanced accuracy y macro-F1 por debajo de 0.5.
- Licencia `marconi-lab-restricted`: restricciones para uso comercial no detalladas en la información disponible; consultar los términos del autor antes de cualquier despliegue.
- Requiere aplicar exactamente el preprocesado del repositorio; cambios en recorte, resize o normalización alteran las predicciones.
- No hay información sobre sesgos demográficos ni sobre subgrupos de pacientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-quality-densenet121
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/timm/densenet121.tv_in1k
- Repositorio del modelo (preprocesado y evaluación): https://huggingface.co/marconilabmak/hash24-quality-densenet121/tree/main
