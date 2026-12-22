# marconilabmak/hash24-plane-resnet50

## Resumen

HASH24 · plane · resnet50 es un modelo de clasificación de imágenes por ultrasonido obstétrico materno-fetal, desarrollado por marconilabmak en el marco del proyecto HASH. Se trata de un fine-tuning de `microsoft/resnet-50` (23,58 M de parámetros) entrenado sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con ecógrafos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2.

El modelo resuelve la clasificación de un fotograma 2D en modo B en 9 clases del conjunto de etiquetas HASH: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate. Su relevancia radica en que evalúa explícitamente la generalización a conjuntos externos no usados ni en entrenamiento ni en selección (hash_2025, fetal_planes_db), lo que resulta poco habitual en modelos de ultrasonido y es clave para valorar su robustez en contextos clínicos distintos.

Es un modelo de investigación, no un dispositivo médico: no ha sido validado prospectivamente y no debe emplearse para decisiones clínicas. La licencia es restringida (marconi-lab-restricted) y el repositorio ocupa 0,1 GB en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales), fine-tuning de `microsoft/resnet-50` |
| Parametros totales | 23.579.593 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | marconi-lab-restricted (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de 23,58 M de parámetros, adaptada a clasificación de 9 clases. La entrada es un fotograma 2D en modo B de ultrasonido obstétrico que se preprocesa recortando el contenido no negro (píxel > 10), convirtiendo a escala de grises y replicando a 3 canales, rellenando a cuadrado con negro, redimensionando a 224×224 (bilineal) y normalizando por canal con media [0,485; 0,456; 0,406] y desviación [0,229; 0,224; 0,225]. El repositorio incluye `hash_preprocessing.py` y `preprocessing.json` para replicar exactamente ese pipeline en inferencia.

El entrenamiento usó AdamW con lr 0,0003, weight decay 0,05, schedule coseno y warmup 0,1; batch size 32, hasta 50 épocas con early stopping (paciencia 8 sobre macro-F1 de validación), pérdida de entropía cruzada con pesos de clase inversos a la frecuencia, y aumento de datos con rotación ±10°, random resized crop (escala 0,85-1), flip horizontal y brillo/contraste ±15 %. Se ejecutaron 29 épocas con semilla 42 sobre una NVIDIA L4. Los splits son a nivel de paciente (ningún paciente aparece en más de un split) y estratificados por dispositivo. El conjunto de entrenamiento tiene 1.289 imágenes y el de validación 442; las clases más representadas son brain (403/125) y abdomen (195/77), y las menos spine (49/16) y heart_rate (33/14).

## Capacidades

- Clasificación de fotogramas de ultrasonido obstétrico en 9 clases: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate.
- Salida de probabilidades por clase (softmax sobre 9 logits), apta para umbralización y análisis de confianza.
- Evaluación documentada en vistas restringidas: core4 (abdomen, brain, femur, thorax) y native (las 9 clases del modelo).
- Preprocesado reproducible incluido en el repositorio (`base_preprocess`, `to_tensor`, `preprocessing.json`).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo thinking, visión general fuera de ultrasonido, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de planos en estudios de ultrasonido obstétrico de punto de atención: el modelo asigna a cada fotograma una de las 9 etiquetas, lo que permite etiquetar o preclasificar grandes volúmenes de capturas en contextos de recursos limitados, como el Kisenyi Health Centre IV donde se recogieron los datos.
- Triaje de calidad de adquisición en investigación: al detectar la clase "other" y la confianza por clase, puede señalar fotogramas que no corresponden a planos estándar para revisión humana antes de análisis posteriores.
- Benchmarking de IA en ecografía de punto de atención: el proyecto HASH lo emplea como línea base reproducible para comparar modelos sobre los mismos conjuntos internos y externos (hash_2025, fetal_planes_db).
- Filtrado de conjuntos de datos para entrenamiento: puede usarse para separar automáticamente planos core4 (abdomen, brain, femur, thorax) del resto y construir subconjuntos etiquetados en pipelines de curación de datos.
- Investigación en generalización entre dispositivos y centros: al estar entrenado con datos de tres ecógrafos y evaluado en conjuntos externos, sirve para estudiar la degradación del rendimiento al cambiar de dispositivo o de población.
- Docencia y formación en imagen obstétrica: como herramienta de apoyo para mostrar la clasificación de planos en sesiones de formación, siempre con un experto humano en el bucle y sin uso clínico.

## Benchmarks y rendimiento

Los resultados se presentan como estimaciones puntuales con intervalos de confianza del 95 % obtenidos por bootstrap a nivel de paciente (1.000 remuestreos).

| Conjunto | Vista | n | Accuracy | Balanced acc. | Macro F1 | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|
| Validación HASH 2024 | native | no disponible | 0,819 | 0,806 | 0,788 | no disponible | no disponible |
| Test interno | native | 435 | 0,809 (0,772-0,848) | 0,777 (0,725-0,822) | 0,759 (0,711-0,799) | 0,943 (0,920-0,963) | 0,773 (0,730-0,818) |
| Test interno | core4 | 278 | 0,971 (0,947-0,990) | 0,960 (0,927-0,985) | 0,961 (0,927-0,986) | 0,999 (0,997-1,000) | 0,958 (0,923-0,985) |
| hash_2025 (externo) | native | 127 | 0,772 (0,697-0,847) | 0,774 (0,697-0,855) | 0,754 (0,662-0,834) | 0,969 (0,948-0,985) | 0,727 (0,643-0,816) |
| hash_2025 (externo) | core4 | 72 | 0,875 (0,794-0,944) | 0,868 (0,784-0,944) | 0,839 (0,729-0,929) | 0,995 (0,983-1,000) | 0,809 (0,690-0,914) |
| fetal_planes_db (externo) | native | 2395 | 0,727 (0,696-0,759) | 0,716 (0,695-0,735) | 0,660 (0,631-0,685) | 0,934 (0,925-0,943) | 0,644 (0,602-0,684) |
| fetal_planes_db (externo) | core4 | 1313 | 0,973 (0,965-0,981) | 0,969 (0,956-0,979) | 0,966 (0,954-0,977) | 0,996 (0,993-0,998) | 0,960 (0,947-0,972) |

La model card menciona además una fila de evaluación externa en África que aparece truncada en la información disponible, por lo que no se incluyen sus valores. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) porque no aplican a este modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un lote pequeño (23,58 M de parámetros, unos 94 MB de pesos en fp32); en fp16 rondaría 47 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una NVIDIA L4, y para inferencia bastan tarjetas como RTX 4090, RTX 3090 o incluso GPUs integradas con soporte CUDA.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: transformers (`AutoModelForImageClassification`), con exportación posible a ONNX o TorchScript para servir con Triton o similares; no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 plane resnet50 | 23,58 M | imagen 224×224 | Accuracy 0,809 en test interno native; 0,727 en fetal_planes_db native | marconi-lab-restricted | Hugging Face |
| microsoft/resnet-50 (base) | 25,56 M | imagen 224×224 | No entrenado en planos de ultrasonido; sin métricas en esta tarea | Apache 2.0 (según el modelo base) | Hugging Face |
| Otros clasificadores de planos fetales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables específicos de clasificación de planos de ultrasonido obstétrico con métricas publicadas en los mismos conjuntos.

## Limitaciones y advertencias

- Modelo de uso exclusivamente investigador: no es un dispositivo médico, no ha sido validado prospectivamente y no debe usarse para decisiones clínicas.
- Riesgo de alucinación y errores de clasificación: la precisión en la vista native cae a 0,727 en fetal_planes_db y a 0,772 en hash_2025, con Kappa de 0,644 y 0,727 respectivamente; las clases minoritarias (spine con 49 imágenes de entrenamiento, heart_rate con 33) son las más expuestas a error.
- Sesgo de dominio: entrenado con datos de un único centro (Kisenyi Health Centre IV, Kampala) y tres dispositivos concretos; el rendimiento puede degradarse con otros ecógrafos, poblaciones o protocolos de adquisición.
- Dependencia estricta del preprocesado: es obligatorio aplicar el mismo pipeline (recorte de píxel > 10, escala de grises replicada a 3 canales, relleno cuadrado, resize 224×224 y normalización con media y desviación específicas); desviarse de él invalida los resultados.
- Restricciones de licencia: la licencia marconi-lab-restricted no permite uso comercial sin autorización expresa; debe revisarse el texto completo de la licencia antes de cualquier despliegue.
- Sin soporte multilingüe ni de texto: no es aplicable a tareas de lenguaje, tool calling ni agentes.
- Sin cuantizaciones publicadas ni pesos GGUF: el despliegue en entornos sin PyTorch requiere exportación manual.
- Cualquier uso en producción exige un experto humano en el bucle y validación local adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-plane-resnet50
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/microsoft/resnet-50
