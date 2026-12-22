# marconilabmak/hash24-brain-densenet121

## Resumen

HASH24 · brain · densenet121 es un modelo de clasificación de imágenes por ultrasonido obstétrico, desarrollado por marconilabmak en el marco del proyecto HASH (benchmarking de IA para ecografía point-of-care). Su tarea es clasificar planos cerebrales fetales en tres categorías: trans-thalamic, trans-cerebellum y trans-ventricular, a partir de una única imagen 2D en modo B.

El modelo se obtiene mediante fine-tuning de `timm/densenet121.tv_in1k` sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con dispositivos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2. Cuenta con 7.040.579 parámetros y se distribuye en formato safetensors para uso con la librería transformers.

Es relevante porque documenta de forma explícita una evaluación interna y externa con intervalos de confianza del 95% mediante bootstrap a nivel de paciente, algo poco habitual en modelos de clasificación de ecografía fetal. El propio autor lo etiqueta como uso exclusivamente de investigación y no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN, fine-tuning de `timm/densenet121.tv_in1k`) |
| Parametros totales | 7.040.579 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen, entrada 224×224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | marconi-lab-restricted (etiqueta `license: other`) |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Clases de salida | trans-thalamic, trans-cerebellum, trans-ventricular |
| Entrada | imagen 2D en modo B, reescalada a 224×224, normalizada con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225] |
| Libreria | transformers |

## Arquitectura y entrenamiento

La base es DenseNet-121, una red convolucional con conexiones densas entre capas, preentrenada en ImageNet-1k (`timm/densenet121.tv_in1k`) y adaptada a clasificación de tres clases. El entrenamiento se realizó con AdamW, learning rate 0.0003, weight decay 0.05, schedule coseno con warmup 0.1, batch size 32, pérdida de entropía cruzada con pesos inversos a la frecuencia de clase y early stopping con paciencia 8 sobre macro-F1 de validación. Se ejecutaron 29 épocas de un máximo de 50, con semilla 42 y una NVIDIA L4.

El dataset de entrenamiento contiene 259 imágenes de entrenamiento (113 trans-thalamic, 48 trans-cerebellum, 98 trans-ventricular) y 85 de validación (32, 17 y 36 respectivamente), con partición a nivel de paciente y estratificada por dispositivo. Las aumentaciones aplicadas fueron rotación ±10°, random resized crop con escala 0.85–1, flip horizontal y variación de brillo/contraste ±15%. El preprocesado de inferencia, incluido en el repositorio como `hash_preprocessing.py` y `preprocessing.json`, recorta al contenido no negro (píxel > 10), convierte a escala de grises repetida en tres canales, rellena a cuadrado con negro y redimensiona a 224×224 con interpolación bilineal.

## Capacidades

- Clasificación de planos cerebrales fetales en ultrasonido 2D en modo B en tres clases: trans-thalamic, trans-cerebellum y trans-ventricular.
- Salida de probabilidades por clase mediante softmax sobre los logits.
- Preprocesado reproducible incluido en el repositorio (funciones `base_preprocess` y `to_tensor`).
- Compatibilidad con el pipeline `image-classification` de transformers y con `AutoModelForImageClassification`.
- No dispone de generación de texto, tool calling, capacidades de agente, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Benchmarking de IA en ecografía point-of-care: el modelo sirve como referencia cuantitativa dentro del proyecto HASH para comparar sistemas de clasificación de planos cerebrales fetales en entornos con recursos limitados.
- Investigación en salud materna: permite estudiar la variabilidad de clasificación de planos cerebrales entre dispositivos (Mindray DC-N3, DP-10, Philips Lumify C5-2) y centros, usando los splits estratificados por dispositivo.
- Evaluación de generalización externa: los resultados sobre `fetal_planes_db` (n=595 y n=2893) y `hash_2025` (n=31 y n=166) permiten analizar la caída de rendimiento fuera del dominio de entrenamiento.
- Selección y curación de datasets de ultrasonido: el modelo puede usarse para etiquetado asistido de imágenes cerebrales fetales en conjuntos nuevos, siempre con revisión experta.
- Estudio de calibración y curvas ROC: el repositorio incluye diagramas de fiabilidad, matrices de confusión y curvas ROC por evaluación, útiles para investigación metodológica en clasificación médica.
- Docencia y formación en ML aplicado a imagen médica: el repositorio ofrece un ejemplo completo de fine-tuning, preprocesado y evaluación con intervalos de confianza a nivel de paciente.
- Línea base en competiciones o estudios comparativos de clasificación de planos fetales, dado su tamaño reducido (7 millones de parámetros) y su coste de inferencia bajo.

## Benchmarks y rendimiento

Resultados principales (estimaciones puntuales con IC 95% por bootstrap a nivel de paciente, 1.000 remuestreos):

| Eval set | Ambito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 105 | 0.590 (0.509–0.674) | 0.578 (0.477–0.671) | 0.591 (0.489–0.680) | 0.578 (0.477–0.671) | 0.776 (0.723–0.827) | 0.735 (0.658–0.807) | 0.345 (0.193–0.491) |
| hash_2025 | primary | native | 31 | 0.548 (0.387–0.700) | 0.557 (0.397–0.712) | 0.507 (0.319–0.651) | 0.557 (0.397–0.712) | 0.782 (0.700–0.860) | 0.706 (0.544–0.857) | 0.309 (0.094–0.509) |
| fetal_planes_db | primary | native | 595 | 0.556 (0.514–0.595) | 0.448 (0.412–0.485) | 0.458 (0.414–0.501) | 0.448 (0.412–0.485) | 0.711 (0.691–0.731) | 0.658 (0.618–0.696) | 0.167 (0.103–0.231) |

Resultados secundarios (conjuntos externos completos, todos los splits):

| Eval set | Ambito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secondary | native | 166 | 0.536 (0.462–0.605) | 0.530 (0.459–0.600) | 0.529 (0.450–0.601) | 0.530 (0.459–0.600) | 0.765 (0.729–0.800) | 0.741 (0.678–0.802) | 0.293 (0.187–0.396) |
| fetal_planes_db | secondary | native | 2893 | 0.594 (0.577–0.613) | 0.479 (0.461–0.497) | 0.495 (0.474–0.516) | 0.479 (0.461–0.497) | 0.731 (0.722–0.741) | 0.703 (0.685–0.720) | 0.229 (0.200–0.260) |

Mejor validación sobre HASH 2024 validation: accuracy 0.729, balanced accuracy 0.717, macro-F1 0.722.

No se han publicado comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 7,04 millones de parámetros en fp32 el peso ocupa aproximadamente 28 MB, y en fp16 unos 14 MB. La memoria adicional corresponde a activaciones de una imagen 224×224, del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente. El modelo se entrenó en una NVIDIA L4; para inferencia funcionan tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU consumer y también en CPU, con latencias de milisegundos por imagen en GPU y decenas de milisegundos en CPU.
- Opciones de despliegue: transformers (`AutoModelForImageClassification`), exportación a ONNX o TorchScript, y despliegue en servidores con FastAPI o TorchServe. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 · brain · densenet121 | 7.040.579 | Clasificación de planos cerebrales fetales (3 clases) | Imagen 224×224 | marconi-lab-restricted | Hugging Face, repo público |
| timm/densenet121.tv_in1k | ~8 millones | Clasificación ImageNet-1k (1.000 clases) | Imagen 224×224 | Apache 2.0 (según timm) | Hugging Face / timm |
| Modelos de clasificación de planos fetales en la literatura | no disponible | Clasificación de planos fetales | Imagen 2D | no disponible | no disponible |

La comparativa con alternativas específicas de clasificación de planos cerebrales fetales no está disponible en la información proporcionada. El modelo base `timm/densenet121.tv_in1k` es la referencia directa en cuanto a arquitectura y coste computacional.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente que no es un dispositivo médico, que no ha sido validado prospectivamente y que no debe usarse para decisiones clínicas.
- Rendimiento moderado: accuracy de 0.590 en el test interno y de 0.556 en `fetal_planes_db` (n=595); el kappa de Cohen en `fetal_planes_db` es 0.167, lo que indica una concordancia débil.
- Caída de generalización: el balanced accuracy baja de 0.578 en el test interno a 0.448 en `fetal_planes_db`, lo que sugiere desplazamiento de dominio entre centros y dispositivos.
- Dataset de entrenamiento pequeño: 259 imágenes de entrenamiento y 85 de validación, con solo 48 imágenes de entrenamiento para la clase trans-cerebellum, lo que aumenta el riesgo de sobreajuste en esa clase.
- Sesgos conocidos: los datos provienen de un único centro (Kisenyi Health Centre IV, Kampala) y de tres dispositivos concretos; el comportamiento en otras poblaciones, equipos y protocolos de adquisición no está caracterizado.
- Riesgo de alucinación: en un clasificador, se traduce en asignación de una clase con alta confianza a imágenes fuera de dominio o de baja calidad; no se documentan mecanismos de rechazo de entradas.
- Restricciones de licencia: la licencia `marconi-lab-restricted` (etiqueta `license: other`) no detalla en la información disponible las condiciones de uso comercial; debe revisarse el texto completo de la licencia antes de cualquier uso en producción.
- Requisito de preprocesado estricto: es imprescindible aplicar exactamente el pipeline incluido (`hash_preprocessing.py` y `preprocessing.json`); desviaciones en recorte, escala de grises o normalización degradan los resultados.
- Alcance limitado: solo procesa imágenes cerebrales fetales en modo B; no cubre otros planos anatómicos ni otras modalidades.
- Sin soporte multilingüe ni de texto: no aplica a tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-brain-densenet121
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/timm/densenet121.tv_in1k
- Repositorio de evaluación y artefactos: carpeta `eval/` del repositorio del modelo (incluye `summary.csv`, `run_info.json`, `preprocessing.json` y `hash_preprocessing.py`)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
