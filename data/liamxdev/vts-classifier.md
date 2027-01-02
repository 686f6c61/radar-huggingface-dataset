# liamxdev/vts-classifier

## Resumen

VTS-Classifier es un conjunto de modelos de clasificación de imágenes basados en MobileNetV1 para 39 clases de señales de tráfico vietnamitas, desarrollado por el usuario liamxdev. El repositorio compara tres variantes del mismo backbone: un modelo base en Keras FP32 (12,95 MB), una versión cuantizada a INT8 mediante Post-Training Quantization (PTQ) y una versión cuantizada a INT8 mediante Quantization-Aware Training (QAT), ambas de 3,39 MB.

El objetivo es ofrecer un clasificador ligero desplegable en entornos con recursos muy limitados (dispositivos móviles, edge, CPU), donde el modelo QAT logra una precisión del 96,97 % sobre 792 imágenes de test con una latencia de 17,28 ms en CPU, superando incluso al modelo FP32 (96,59 %). El repositorio incluye los artefactos TFLite listos para inferencia, el mapeo de etiquetas en vietnamita e inglés y los resultados de benchmark.

Por su tamaño reducido (3,39 MB en INT8), su licencia no especificada y su enfoque en un dominio muy concreto (señales vietnamitas), es relevante para proyectos de visión en el borde y para estudiar el impacto de PTQ frente a QAT en modelos de clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV1, entrada 224 x 224 x 3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | FP32 (Keras H5) e INT8 (PTQ y QAT en TFLite) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | H5 (Keras) y TFLite (INT8) |

## Arquitectura y entrenamiento

El modelo utiliza MobileNetV1 como backbone con entrada de 224 x 224 x 3 píxeles y una cabeza de clasificación de 39 clases. Se publican tres artefactos: `mobilenet_base.h5` (FP32, 12,95 MB), `mobilenet_ptq.tflite` (INT8, 3,39 MB) y `mobilenet_qat.tflite` (INT8, 3,39 MB). El framework es TensorFlow 2.15 y el formato de despliegue es TFLite.

La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a una tarea de clasificación). Los resultados de benchmark se calculan sobre 792 imágenes de test con 10 iteraciones de warmup en CPU. La innovación destacable es la comparación sistemática entre PTQ y QAT: el modelo QAT recupera e incluso supera la precisión del FP32 (96,97 % frente a 96,59 %) manteniendo el tamaño reducido de 3,39 MB, mientras que el PTQ cae al 90,66 %.

## Capacidades

- Clasificación de imágenes en 39 clases de señales de tráfico vietnamitas.
- Salida con mapeo de etiquetas en vietnamita e inglés mediante `label_mapping.json` y `classes.json`.
- Inferencia en CPU con latencias bajas (15,75 ms en PTQ, 17,28 ms en QAT).
- Despliegue en dispositivos con recursos limitados mediante TFLite INT8.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de visión general más allá de la clasificación.

## Casos de uso

- Asistencia a la conducción en el borde: integración del modelo QAT en dashcams o sistemas ADAS embebidos para reconocer señales vietnamitas en tiempo real, aprovechando sus 17,28 ms de latencia en CPU y 3,39 MB de tamaño.
- Aplicaciones móviles de reconocimiento de señales: despliegue en Android o iOS mediante TFLite para usuarios que fotografían señales y necesitan su descripción en vietnamita o inglés.
- Sistemas de inventario y auditoría vial: procesamiento por lotes de imágenes capturadas por vehículos de inspección para catalogar señales y detectar su estado.
- Prototipado educativo en visión por computador: caso de estudio para comparar PTQ y QAT con métricas publicadas (accuracy, F1 macro, F1 weighted) sobre 792 imágenes de test.
- Clasificación offline en dispositivos sin conectividad: al ser un modelo TFLite de 3,39 MB, puede ejecutarse localmente en entornos sin red.
- Validación de datasets de señales vietnamitas: uso del clasificador para etiquetar automáticamente imágenes nuevas y detectar clases problemáticas a partir del F1 macro (0,9387 en QAT).
- Filtro previo en pipelines de visión: primera etapa de clasificación para descartar imágenes irrelevantes antes de modelos más pesados.

## Benchmarks y rendimiento

Resultados publicados en la model card (CPU, 792 imágenes de test, warmup = 10):

| Modelo | Accuracy | F1 macro | F1 weighted | Latencia (ms) | RAM (MB) | Tamano (MB) |
|---|---:|---:|---:|---:|---:|---:|
| Base_H5 (FP32) | 0,9659 | 0,9361 | 0,9649 | 114,08 | 0,65 | 12,95 |
| PTQ_TFLite (INT8) | 0,9066 | 0,8718 | 0,9053 | 15,75 | 1,29 | 3,39 |
| QAT_TFLite (INT8) | 0,9697 | 0,9387 | 0,9690 | 17,28 | 1,29 | 3,39 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos externos (MMLU, HumanEval, GSM8K no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU el modelo INT8 de 3,39 MB requiere menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU con soporte TFLite o TensorFlow es suficiente.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU sin aceleración.
- Opciones de despliegue: TensorFlow 2.15 (para el H5), TFLite Runtime (para los modelos INT8), integración en Android/iOS mediante TFLite.
- Latencia estimada en CPU: 15,75 ms (PTQ) y 17,28 ms (QAT) por imagen, según la model card.
- Throughput: no disponible de forma explícita; a partir de la latencia, aproximadamente 57-63 imágenes por segundo en un único hilo de CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede comparar internamente las tres variantes del propio repositorio:

| Variante | Precision | Tamano (MB) | Accuracy | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---|
| Base_H5 | FP32 | 12,95 | 0,9659 | 114,08 | no disponible |
| PTQ_TFLite | INT8 | 3,39 | 0,9066 | 15,75 | no disponible |
| QAT_TFLite | INT8 | 3,39 | 0,9697 | 17,28 | no disponible |

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El modelo está entrenado específicamente para señales de tráfico vietnamitas; su precisión fuera de ese dominio no está garantizada.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB reportado, lo que sugiere que los artefactos pueden no estar completos o que el proyecto es muy reciente.
- El PTQ pierde más de 5 puntos de accuracy respecto al FP32 (90,66 % frente a 96,59 %); se recomienda usar la variante QAT.
- No se documenta el número de parámetros totales, la composición del dataset de entrenamiento ni la distribución de clases, lo que limita la evaluación de sesgos.
- El F1 macro del QAT (0,9387) es inferior al accuracy (0,9697), lo que indica posibles desequilibrios entre clases.
- No hay información sobre el rendimiento en GPU ni sobre cuantización a otros formatos (por ejemplo, ONNX o GGUF).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/liamxdev/vts-classifier
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/liamxdev/vts-classifier
