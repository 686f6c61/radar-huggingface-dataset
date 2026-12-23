# marconilabmak/hash24-quality-resnet50

## Resumen

HASH24 · quality · resnet50 es un clasificador de imágenes médicas desarrollado por el proyecto HASH (marconilabmak) para evaluar la calidad de fotogramas de ecografía obstétrica en modo B 2D. Se obtiene mediante ajuste fino de `microsoft/resnet-50` sobre el split de entrenamiento del conjunto HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV (Kampala, Uganda) en julio de 2024 con ecógrafos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2. La tarea consiste en asignar cada fotograma a una de tres clases ordinales de calidad: `good`, `moderate` o `bad`, excluyendo la clase `not_applicable`.

El modelo tiene 23.567.299 parámetros (ResNet-50 estándar, ~0,1 GB en safetensors) y una entrada fija de 224×224 píxeles en tres canales, tras recorte al contenido no negro, conversión a escala de grises y normalización ImageNet. Su relevancia radica en que forma parte de un benchmark de IA para ecografía point-of-care en salud materna, con evaluación explícita de transferencia a conjuntos externos (HASH 2025) y métricas con intervalos de confianza del 95% obtenidos por bootstrap a nivel de paciente.

Es un modelo de investigación, no un dispositivo médico: no ha sido validado prospectivamente y no debe emplearse para decisiones clínicas. Su licencia es `marconi-lab-restricted` (etiquetada como `other` en el Hub), lo que condiciona su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (imagen-classification) |
| Parametros totales | 23.567.299 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | marconi-lab-restricted (etiqueta Hub: other) |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | microsoft/resnet-50 |
| Pipeline | image-classification |
| Clases de salida | good, moderate, bad (not_applicable excluida) |
| Tamaño del repositorio | 0,1 GB |
| Preprocesado incluido | hash_preprocessing.py, preprocessing.json |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 convolucional estándar de 50 capas con conexiones residuales, adaptada a clasificación de imágenes médicas mediante ajuste fino desde el checkpoint `microsoft/resnet-50`. La entrada se preprocesa con recorte al contenido no negro (píxel > 10), conversión a escala de grises replicada en tres canales, padding cuadrado con negro, redimensionado bilineal a 224×224 y normalización por canal con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]. El repositorio incluye los scripts de preprocesado para garantizar consistencia en inferencia.

El entrenamiento se realizó con AdamW (lr 0,0003, weight decay 0,05), schedule coseno con warmup 0,1, batch size 32, pérdida cross-entropy con pesos inversos a la frecuencia de clase, y aumento de datos (rotación ±10°, random resized crop 0,85–1, flip horizontal, brillo/contraste ±15%). Se ejecutaron 15 epochs con parada temprana (paciencia 8 sobre macro-F1 de validación) y semilla 42, sobre una NVIDIA L4. Los splits son a nivel de paciente y estratificados por dispositivo: 905/211/156 imágenes de entrenamiento y 308/78/52 de validación para good/moderate/bad respectivamente. No se documenta RLHF, DPO ni técnicas de decodificación especulativa, al no ser un modelo generativo.

## Capacidades

- Clasificación de fotogramas de ecografía obstétrica en modo B 2D en tres grados de calidad: good, moderate, bad.
- Salida de probabilidades por clase (softmax sobre los logits del clasificador).
- Preprocesado determinista incluido en el repositorio (`base_preprocess`, `to_tensor`, `preprocessing.json`) para reproducir la cadena de inferencia.
- Evaluación documentada con intervalos de confianza del 95% (bootstrap a nivel de paciente, 1.000 remuestreos), matrices de confusión, curvas ROC y diagramas de fiabilidad en `eval/`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general fuera del dominio ecográfico, audio ni capacidades multilingües.

## Casos de uso

- Control de calidad en pipelines de cribado ecográfico: el modelo puede filtrar automáticamente fotogramas con calidad `bad` antes de que un experto los revise, reduciendo el volumen de imágenes que llegan a lectura humana en programas de salud materna con recursos limitados.
- Investigación en benchmarks de ecografía point-of-care: sirve como línea base reproducible (con semilla 42 y splits a nivel de paciente) para comparar nuevos modelos de clasificación de calidad en el proyecto HASH.
- Monitorización de adquisición en formación de operadores: al clasificar en tiempo casi real fotogramas como good/moderate/bad, permite señalar adquisiciones deficientes durante el entrenamiento de personal sanitario, siempre con un experto en el bucle.
- Estudio de transferencia entre dispositivos: el modelo está entrenado con tres ecógrafos concretos (Mindray DC-N3, DP-10, Philips Lumify C5-2) y evaluado en escáneres GE Voluson, Aloka, Siemens y EDAN; es útil para cuantificar la degradación por cambio de dispositivo.
- Triaje previo en conjuntos de datos de investigación: al excluir la clase `not_applicable` y etiquetar calidad, facilita la curación de datasets ecográficos antes de entrenar modelos de detección de planos fetales.
- Análisis de sesgo y calibración: los diagramas de fiabilidad y las métricas por clase con IC permiten estudiar el comportamiento del clasificador en clases minoritarias (bad: 156 imágenes de entrenamiento), útil para diseñar estrategias de reequilibrado.

## Benchmarks y rendimiento

Resultados publicados en la model card (estimaciones puntuales con IC 95% por bootstrap a nivel de paciente, 1.000 remuestreos):

| Conjunto | Ámbito | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 425 | 0,614 (0,549–0,684) | 0,420 (0,343–0,497) | 0,404 (0,334–0,473) | 0,420 (0,343–0,497) | 0,730 (0,696–0,768) | 0,606 (0,534–0,672) | 0,184 (0,088–0,293) |
| hash_2025 | primary | native | 134 | 0,485 (0,398–0,574) | 0,381 (0,323–0,445) | 0,334 (0,255–0,411) | 0,381 (0,323–0,445) | 0,696 (0,666–0,727) | 0,626 (0,550–0,697) | 0,131 (0,013–0,249) |
| hash_2025 | secondary | native | 657 | 0,463 (0,425–0,501) | 0,367 (0,344–0,389) | 0,312 (0,277–0,345) | 0,367 (0,344–0,389) | 0,684 (0,672–0,696) | 0,603 (0,571–0,638) | 0,080 (0,037–0,125) |

Mejor validación en HASH 2024: accuracy 0,626, balanced accuracy 0,455, macro-F1 0,452. Los resultados detallados por clase (sensibilidad, especificidad, PPV, NPV, F1, AUROC), matrices de confusión, curvas ROC y diagramas de fiabilidad están en el directorio `eval/` del repositorio, con la tabla completa en `summary.csv` y los detalles de ejecución en `run_info.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (23,6 M de parámetros, ~0,1 GB de pesos más activaciones de una entrada 224×224), adecuado para GPUs de gama baja.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4, pero la inferencia cabe en GPUs consumer como RTX 3050, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch) vía `AutoModelForImageClassification`; exportación a ONNX o TorchScript no documentada en la información disponible; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos de clasificación de calidad ecográfica en la información disponible. Como referencia estructural, el modelo base `microsoft/resnet-50` (25,6 M de parámetros, licencia Apache 2.0, 1.000 clases ImageNet) es la alternativa genérica, pero no está especializado en calidad ecográfica. Otros clasificadores de planos fetales como los asociados a FETAL_PLANES_DB no se han comparado numéricamente en la model card.

| Modelo | Parámetros | Contexto/Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 quality resnet50 | 23,6 M | 224×224 px | Calidad ecográfica (3 clases) | marconi-lab-restricted | Hugging Face |
| microsoft/resnet-50 | 25,6 M | 224×224 px | Clasificación ImageNet (1.000 clases) | Apache 2.0 | Hugging Face |
| Otros clasificadores de calidad ecográfica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico, no ha sido validado prospectivamente y no debe usarse para decisiones clínicas.
- Todos los datos de entrenamiento provienen de un único centro (Kisenyi HC IV) y de una única semana (julio de 2024), lo que limita la generalización.
- El dispositivo está confundido con la apariencia de la imagen; los conjuntos externos usan escáneres distintos (GE Voluson, Aloka, Siemens, EDAN), lo que explica la caída de rendimiento en HASH 2025 (accuracy 0,485 frente a 0,614 interno).
- Las etiquetas difieren entre conjuntos: `other` en FETAL_PLANES_DB incluye vistas que este modelo etiqueta como spine, placenta o heart_rate; la gradación de calidad en HASH 2025 es revisada por expertos y más estricta que en el entrenamiento de 2024.
- El rendimiento en clases minoritarias es bajo: balanced accuracy 0,420 en test interno y kappa lineal ponderado 0,184, indicando acuerdo débil con el etiquetado ordinal.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con confianza alta; se recomienda revisión humana en el bucle.
- Restricciones de licencia: `marconi-lab-restricted` (etiqueta Hub `other`); el uso comercial no está autorizado explícitamente y requiere consultar los términos del proyecto HASH.
- Fuera de alcance: diagnóstico, cualquier uso sin experto humano en el bucle, y tipos de imagen o sitios distintos a los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-quality-resnet50
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Repositorio de evaluación y artefactos: directorio `eval/` dentro del repositorio del modelo (summary.csv, run_info.json, hash_preprocessing.py, preprocessing.json)
