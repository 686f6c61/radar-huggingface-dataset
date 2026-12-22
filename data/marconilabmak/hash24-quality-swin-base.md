# marconilabmak/hash24-quality-swin-base

## Resumen

HASH24 · quality · swin-base es un modelo de clasificación de imágenes por ultrasonido obstétrico, desarrollado por marconilabmak en el marco del proyecto HASH (benchmarking de IA para ecografía point-of-care). Se trata de un fine-tuning de `microsoft/swin-base-patch4-window7-224` sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

El modelo resuelve una tarea concreta: asignar a una imagen 2D de ecografía obstétrica en modo B una de tres etiquetas de calidad (good, moderate, bad), excluyendo la clase not_applicable. Su relevancia radica en que aborda un cuello de botella real en la ecografía point-of-care en entornos de bajos recursos, donde la calidad de la imagen condiciona la utilidad clínica, y lo hace con evaluación externa explícita (dataset hash_2025) y sin fuga de pacientes entre splits.

El modelo tiene 86.803.923 parámetros, un tamaño de repo de 0,3 GB, licencia restringida marconi-lab-restricted y está marcado explícitamente por su autor como de uso exclusivamente investigador, no como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer (base, patch 4, window 7, 224×224) |
| Parámetros totales | 86.803.923 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificación de imagen, entrada 224×224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | other / marconi-lab-restricted |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `microsoft/swin-base-patch4-window7-224`, un Swin Transformer base con parches de 4×4 y ventanas de atención de 7×7 sobre entradas de 224×224 píxeles. El fine-tuning se realizó con AdamW (learning rate 5e-05, weight decay 0,05, schedule coseno, warmup 0,1), batch size 16 con acumulación de gradiente 2, entropía cruzada con pesos inversos a la frecuencia de clase, y hasta 50 épocas con early stopping (paciencia 8) sobre macro-F1 de validación. Se ejecutaron 15 épocas con semilla 42 sobre una NVIDIA L4.

Los datos de entrenamiento provienen de `marconilabmak/hash-kisenyi-2024-ultrasound-planes`, con splits a nivel de paciente estratificados por dispositivo: 905 imágenes de entrenamiento y 308 de validación para la clase good; 211 y 78 para moderate; 156 y 52 para bad. La aumentación incluyó rotación ±10°, random resized crop (escala 0,85–1), flip horizontal y variaciones de brillo/contraste de ±15%. El preprocesado en inferencia (recorte a contenido no negro con píxel > 10, conversión a escala de grises replicada en 3 canales, padding cuadrado, resize bilineal a 224×224 y normalización con media [0,485, 0,456, 0,406] y desviación [0,229, 0,224, 0,225]) está incluido en el repo como `hash_preprocessing.py` y `preprocessing.json`.

## Capacidades

- Clasificación de imágenes de ecografía obstétrica en modo B en tres clases de calidad: good, moderate y bad.
- Salida de probabilidades por clase mediante softmax sobre los logits del modelo.
- Preprocesado reproducible incluido en el repositorio (crop, gris a 3 canales, padding, resize, normalización).
- Evaluación con intervalos de confianza al 95% por bootstrap a nivel de paciente (1.000 remuestreos).
- Evaluación interna (split de test 2024) y externa (dataset hash_2025 no usado en entrenamiento ni selección).
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento: es un clasificador de imagen puro.

## Casos de uso

- Control de calidad en pipelines de ecografía point-of-care: el modelo puede filtrar automáticamente frames de calidad bad antes de que lleguen a un revisor humano o a un modelo de detección de planos, reduciendo el volumen de imágenes a revisar en entornos con recursos limitados.
- Triaje de imágenes en programas de salud materna: en un flujo de captura con dispositivos portátiles (tipo Philips Lumify), el modelo asigna una probabilidad de calidad a cada frame para decidir si se repite la captura en el momento.
- Investigación en benchmarking de IA médica: sirve como componente de referencia en el proyecto HASH para comparar sistemas de IA de ecografía point-of-care bajo una métrica de calidad común.
- Auditoría retrospectiva de datasets: permite etiquetar la calidad de imágenes ya recogidas para estratificar análisis posteriores o depurar conjuntos de entrenamiento de otros modelos.
- Selección de frames en vídeo de ecografía: aplicado frame a frame, puede identificar los instantes de mayor calidad dentro de un clip para alimentar tareas posteriores de detección de planos fetales.
- Estudio de transferencia entre dispositivos: su evaluación externa sobre escáneres GE Voluson, Aloka, Siemens y EDAN lo convierte en una herramienta para medir cuánto degrada el cambio de equipo la clasificación de calidad.
- Docencia e investigación metodológica: ejemplo reproducible de fine-tuning de Swin con splits a nivel de paciente, evaluación externa y métricas ordinales (kappa lineal ponderado).

## Benchmarks y rendimiento

Resultados publicados en la model card (estimaciones puntuales con IC 95% por bootstrap a nivel de paciente):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | interno | native | 425 | 0,673 (0,611–0,732) | 0,455 (0,391–0,526) | 0,439 (0,370–0,508) | 0,455 (0,391–0,526) | 0,733 (0,701–0,775) | 0,663 (0,585–0,736) | 0,222 (0,115–0,333) |
| hash_2025 | primario | native | 134 | 0,537 (0,457–0,622) | 0,456 (0,395–0,527) | 0,405 (0,324–0,484) | 0,456 (0,395–0,527) | 0,727 (0,700–0,758) | 0,616 (0,546–0,686) | 0,267 (0,152–0,381) |
| hash_2025 | secundario | native | 657 | 0,496 (0,456–0,534) | 0,422 (0,390–0,452) | 0,362 (0,321–0,399) | 0,422 (0,390–0,452) | 0,709 (0,696–0,722) | 0,621 (0,587–0,655) | 0,199 (0,146–0,250) |

Mejor validación (HASH 2024 validation): accuracy 0,648, balanced accuracy 0,472, macro-F1 0,464. El repositorio incluye matrices de confusión, curvas ROC, diagramas de fiabilidad y classification reports en `eval/`, además de `summary.csv` y `run_info.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7–1,5 GB en fp16/bf16 para un modelo de 86,8 M de parámetros, más overhead de activaciones y batch (no disponible un dato medido por el autor).
- GPU recomendadas: NVIDIA L4 fue la usada en entrenamiento; para inferencia son suficientes GPUs de gama media como T4, L4, RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2–4 GB de VRAM (por ejemplo GTX 1650, RTX 3050 en adelante).
- Opciones de despliegue: transformers con `AutoModelForImageClassification` (el repo incluye ejemplo de código); exportación a ONNX o TorchScript no documentada; despliegue en endpoints compatibles con el Hub (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 quality swin-base | 86,8 M | 224×224 | Calidad de ecografía obstétrica (3 clases) | marconi-lab-restricted | Hugging Face (marconilabmak) |
| microsoft/swin-base-patch4-window7-224 | 88 M aprox. | 224×224 | Clasificación de imagen genérica (ImageNet) | MIT (según el modelo base) | Hugging Face |
| Modelos de calidad de imagen médica genéricos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con otros modelos específicos de calidad de ecografía obstétrica en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor indica explícitamente que no es un dispositivo médico, no ha sido validado prospectivamente y no debe usarse para decisiones clínicas.
- Datos de entrenamiento de un único centro (Kisenyi HC IV) y una única semana (julio de 2024), lo que limita la generalización.
- El dispositivo está confundido con la apariencia de la imagen; los datasets externos usan escáneres distintos (GE Voluson, Aloka, Siemens, EDAN), y el rendimiento cae de forma notable en ellos (accuracy 0,537 en hash_2025 primario frente a 0,673 en el test interno).
- Las etiquetas no son homogéneas entre datasets: la clase other de FETAL_PLANES_DB incluye vistas que este modelo etiqueta como spine, placenta o heart_rate.
- Rendimiento moderado-bajo: balanced accuracy de 0,455 en test interno y kappa lineal ponderado de 0,222, lo que indica acuerdo débil con las etiquetas de referencia; el modelo no distingue bien las clases minoritarias (moderate y bad tienen pocos ejemplos: 211 y 156 en entrenamiento).
- Licencia marconi-lab-restricted: restringe el uso comercial; debe revisarse el texto completo de la licencia antes de cualquier despliegue.
- Riesgo de alucinación en sentido amplio: al ser un clasificador, el riesgo se traduce en asignar una etiqueta de calidad incorrecta con alta confianza; no hay calibración publicada más allá de los diagramas de fiabilidad en `eval/`.
- No se ha validado en tipos de imagen o sitios distintos a los de entrenamiento; cualquier uso fuera de ecografía obstétrica en modo B está fuera de alcance.
- Sin información sobre cuantización ni sobre rendimiento en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-quality-swin-base
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/microsoft/swin-base-patch4-window7-224
- Preprocesado incluido en el repo: `hash_preprocessing.py` y `preprocessing.json`
- Resultados de evaluación incluidos en el repo: carpeta `eval/`, `summary.csv`, `run_info.json`
