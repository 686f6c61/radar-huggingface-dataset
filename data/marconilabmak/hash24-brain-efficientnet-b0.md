# marconilabmak/hash24-brain-efficientnet-b0

## Resumen

HASH24 · brain · efficientnet-b0 es un clasificador de imagenes de ultrasonido obstetrico fetal desarrollado por marconilabmak dentro del proyecto HASH (benchmarking de IA para ecografia point-of-care en salud materna). El modelo toma un fotograma 2D en modo B y devuelve probabilidades sobre tres subplanos cerebrales fetales: trans-thalamic, trans-cerebellum y trans-ventricular.

Se trata de un fine-tuning de google/efficientnet-b0, una CNN de clasificacion de imagenes de 4.053.407 parametros, entrenada sobre el split de entrenamiento del dataset HASH Kisenyi 2024 (Kisenyi Health Centre IV, Kampala, Uganda, julio de 2024) y seleccionada unicamente con el split de validacion de 2024. El modelo se evaluo despues en el split de test interno y en datasets externos no usados ni para entrenamiento ni para seleccion.

Su relevancia radica en que publica evaluacion externa con intervalos de confianza al 95% obtenidos por bootstrap a nivel de paciente, algo poco frecuente en modelos de clasificacion de planos ecograficos, y en que expone explicitamente el gap de generalizacion entre el test interno (accuracy 0.600) y los conjuntos externos (0.518-0.548). Es un modelo de investigacion, no un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, compound scaling), fine-tuned para clasificacion de imagenes |
| Parametros totales | 4.053.407 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | marconi-lab-restricted (campo `license: other`) |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | google/efficientnet-b0 |
| Pipeline | image-classification |
| Clases de salida | 3: trans-thalamic, trans-cerebellum, trans-ventricular |
| Entrada | imagen 2D B-mode, redimensionada a 224x224, 3 canales en escala de grises replicada |
| Tamano del repo | 0.0 GB (segun metadatos del Hub) |

## Arquitectura y entrenamiento

La arquitectura es EfficientNet-B0, una red convolucional con compound scaling que escala profundidad, anchura y resolucion de forma conjunta mediante coeficientes compuestos. El modelo parte del checkpoint google/efficientnet-b0 y se adapta la cabeza de clasificacion a tres clases. La entrada se preprocesa de forma determinista: recorte al contenido no negro (pixel > 10), conversion a escala de grises replicada en tres canales, padding a cuadrado, resize bilineal a 224x224 y normalizacion por canal con media [0.485, 0.456, 0.406] y desviacion [0.4785, 0.4733, 0.4743].

El entrenamiento uso AdamW con learning rate 0.0003, weight decay 0.05, schedule coseno y warmup 0.1, batch size 32 sin acumulacion de gradientes, perdida de entropia cruzada con pesos inversos a la frecuencia de clase y early stopping con paciencia 8 sobre macro-F1 de validacion (maximo 50 epocas). Se ejecutaron 21 epocas con semilla 42 sobre una NVIDIA L4. La aumentacion incluyo rotacion de +-10 grados, random resized crop con escala 0.85-1, flip horizontal y variacion de brillo/contraste de +-15%. Los splits son a nivel de paciente y estan estratificados por dispositivo (Mindray DC-N3, Mindray DP-10, Philips Lumify C5-2). El reparto de imagenes es muy desbalanceado: 113/32 para trans-thalamic, 48/17 para trans-cerebellum y 98/36 para trans-ventricular (entrenamiento/validacion).

## Capacidades

- Clasificacion de imagenes de ultrasonido obstetrico 2D B-mode en tres subplanos cerebrales fetales.
- Salida de probabilidades por clase (softmax sobre tres logits), adecuada para umbralizacion y analisis de calibracion.
- Preprocesamiento reproducible incluido en el repo (hash_preprocessing.py y preprocessing.json) para garantizar consistencia entre entrenamiento e inferencia.
- Integracion directa con la libreria transformers mediante AutoModelForImageClassification.
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multilingues ni de texto: es un modelo puramente visual.
- No procesa video ni secuencias; trabaja fotograma a fotograma.

## Casos de uso

- Benchmarking de IA en ecografia point-of-care: el modelo sirve como referencia reproducible dentro del proyecto HASH para comparar clasificadores de planos cerebrales fetales bajo un protocolo comun de evaluacion con intervalos de confianza por bootstrap a nivel de paciente.
- Investigacion en generalizacion entre dispositivos y sitios: al estar estratificado por dispositivo y evaluado en datasets externos, permite estudiar la degradacion de rendimiento al cambiar de ecografo o de centro sanitario.
- Clasificacion asistida de planos en revision retrospectiva de estudios: con un experto humano en el bucle, el modelo puede pre-etiquetar fotogramas de cerebro fetal para acelerar la curation de datasets de investigacion.
- Filtrado de calidad de datasets de ecografia: usando las probabilidades de salida, un pipeline puede descartar o marcar fotogramas con baja confianza antes de incluirlos en conjuntos de entrenamiento.
- Docencia y formacion en imagenologia: como herramienta de apoyo para ilustrar la diferencia entre los planos trans-thalamic, trans-cerebellum y trans-ventricular en imagenes reales de un centro de recursos limitados.
- Estudio de calibracion y umbrales: las curvas ROC, diagramas de fiabilidad y matrices de confusion publicadas en eval/ permiten analizar el compromiso entre sensibilidad y especificidad por clase en distintos entornos.
- Linea base para modelos mas grandes: al ser una CNN de 4 millones de parametros, sirve como baseline ligero frente a arquitecturas ViT o modelos multimodales en tareas de clasificacion de planos ecograficos.

## Benchmarks y rendimiento

Resultados primarios (split de test interno y splits de test externos), con intervalos de confianza al 95% por bootstrap a nivel de paciente (1.000 remuestreos):

| Eval set | Ambito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| internal | interno | 105 | 0.600 (0.525-0.674) | 0.561 (0.476-0.648) | 0.563 (0.459-0.653) | 0.561 (0.476-0.648) | 0.785 (0.741-0.830) | 0.774 (0.705-0.841) | 0.360 (0.228-0.489) |
| hash_2025 | primario | 31 | 0.548 (0.387-0.710) | 0.513 (0.375-0.627) | 0.409 (0.292-0.505) | 0.513 (0.375-0.627) | 0.781 (0.707-0.860) | 0.784 (0.656-0.898) | 0.286 (0.091-0.485) |
| fetal_planes_db | primario | 595 | 0.518 (0.474-0.561) | 0.404 (0.364-0.445) | 0.412 (0.364-0.455) | 0.404 (0.364-0.445) | 0.695 (0.672-0.716) | 0.607 (0.567-0.647) | 0.106 (0.034-0.174) |

Resultados secundarios (datasets externos completos, todos los splits):

| Eval set | Ambito | n | Accuracy | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|
| hash_2025 | secundario | 166 | 0.548 (0.478-0.623) | 0.510 (0.445-0.585) | 0.504 (0.424-0.587) | 0.510 (0.445-0.585) | 0.763 (0.728-0.802) | 0.737 (0.680-0.797) | 0.288 (0.184-0.399) |
| fetal_planes_db | secundario | 2893 | 0.561 (0.541-0.581) | 0.439 (0.421-0.458) | 0.452 (0.430-0.473) | 0.439 (0.421-0.458) | 0.715 (0.705-0.725) | 0.658 (0.640-0.674) | 0.173 (0.141-0.205) |

Mejor validacion durante el entrenamiento (HASH 2024 validation): accuracy 0.694, balanced accuracy 0.668, macro-F1 0.684. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. Con 4.05 millones de parametros en fp32, los pesos ocupan aproximadamente 16 MB; en fp16 unos 8 MB. La activacion a 224x224 anade pocos cientos de MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre. Funciona sin problemas en RTX 3060, RTX 4090, T4, L4, A100 y H100. El entrenamiento se realizo en una NVIDIA L4.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (AutoModelForImageClassification), exportacion a ONNX o TorchScript para servir con ONNX Runtime o Triton, y despliegue como endpoint de inferencia del Hub (tag `endpoints_compatible`). No hay pesos GGUF ni soporte documentado en llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por imagen en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base google/efficientnet-b0 tiene la misma arquitectura y numero de parametros (4.053.407) pero esta entrenado para clasificacion generica de ImageNet-1k con 1.000 clases, frente a las 3 clases de subplano cerebral fetal de este fine-tuning. No se han encontrado en la informacion disponible otros clasificadores de subplanos cerebrales fetales con los que establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto/entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HASH24 brain efficientnet-b0 | 4.053.407 | imagen 224x224 | 3 (subplanos cerebrales) | marconi-lab-restricted | Hugging Face |
| google/efficientnet-b0 | 4.053.407 | imagen 224x224 | 1.000 (ImageNet-1k) | no disponible en la informacion | Hugging Face |
| Otros clasificadores de planos fetales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el modelo no es un dispositivo medico, no ha sido validado prospectivamente y no debe usarse para decisiones clinicas.
- Rendimiento modesto: accuracy de 0.600 en test interno y 0.518-0.548 en conjuntos externos; el kappa de Cohen baja a 0.106 en fetal_planes_db, lo que indica un acuerdo debil con la etiqueta de referencia.
- Gap de generalizacion: la caida entre validacion (accuracy 0.694) y test externo (0.518-0.548) sugiere sobreajuste a las condiciones de adquisicion de Kisenyi (Mindray DC-N3, Mindray DP-10, Philips Lumify C5-2).
- Datos de entrenamiento muy limitados: 259 imagenes de entrenamiento en total, con solo 48 para la clase trans-cerebellum, lo que explica la inestabilidad por clase.
- Sensibilidad baja en clases minoritarias: la balanced accuracy de 0.404 en fetal_planes_db indica que algunas clases se detectan mal.
- Sesgo geografico y de dispositivo: entrenado en un unico centro de Uganda con tres ecografos concretos; el rendimiento en otros sitios, poblaciones o equipos no esta caracterizado.
- Ambito de entrada restringido: solo fotogramas 2D B-mode de cerebro fetal; no debe aplicarse a otros planos, otras modalidades ni imagenes sin cerebro.
- Requiere el preprocesamiento exacto documentado; usar otra normalizacion o recorte degrada las predicciones.
- Licencia restrictiva: marconi-lab-restricted (license: other); las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse con el autor antes de cualquier despliegue productivo.
- Sin validacion prospectiva ni estudio con expertos en el bucle; cualquier uso requiere supervision humana.
- Riesgo de falsos positivos y negativos en un contexto clinico; no usar como cribado ni como apoyo a diagnostico sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-brain-efficientnet-b0
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/google/efficientnet-b0
- Carpeta de evaluacion del repo: https://huggingface.co/marconilabmak/hash24-brain-efficientnet-b0/tree/main/eval
- Preprocesamiento incluido: https://huggingface.co/marconilabmak/hash24-brain-efficientnet-b0/blob/main/hash_preprocessing.py y https://huggingface.co/marconilabmak/hash24-brain-efficientnet-b0/blob/main/preprocessing.json
