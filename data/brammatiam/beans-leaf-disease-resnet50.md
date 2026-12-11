# brammatiam/beans-leaf-disease-resnet50

## Resumen

El modelo `brammatiam/beans-leaf-disease-resnet50` es un clasificador de imágenes basado en una ResNet-50 preentrenada (`microsoft/resnet-50`) y ajustada finamente sobre el conjunto de datos `AI-Lab-Makerere/beans` para la detección de enfermedades foliares en plantas de judía. Distingue tres clases: `angular_leaf_spot` (mancha angular), `bean_rust` (roya) y `healthy` (hoja sana). Lo publica el usuario brammatiam en Hugging Face bajo licencia MIT, con un tamaño de repositorio de 0,1 GB y 23.567.299 parámetros totales.

Se trata de un modelo de visión por computador de propósito específico, no de un modelo de lenguaje: no genera texto, no razona y no admite instrucciones conversacionales. Su utilidad es la clasificación automática de imágenes de hojas para diagnóstico fitosanitario en agricultura, con una precisión de test reportada de 0,9141 sobre 128 imágenes.

Es relevante como ejemplo de transferencia de aprendizaje aplicada a un dominio concreto (agronomía) con un coste computacional muy bajo, apto para despliegue en CPU o GPU de consumo. No obstante, el autor no documenta detalles de entrenamiento, hiperparámetros ni composición del dataset, y el número de descargas y likes es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) |
| Parametros totales | 23.567.299 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Modelo base | microsoft/resnet-50 |
| Dataset de ajuste | AI-Lab-Makerere/beans |
| Clases de salida | angular_leaf_spot, bean_rust, healthy |
| Tamaño del repositorio | 0,1 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar, una CNN con conexiones residuales y 50 capas que emplea bloques bottleneck. El modelo parte de los pesos preentrenados de `microsoft/resnet-50` (entrenada originalmente sobre ImageNet-1k) y se ajusta finamente sobre el dataset `AI-Lab-Makerere/beans` para reclasificar en tres categorías de enfermedad foliar.

La model card no especifica el número de épocas, la tasa de aprendizaje, el tamaño de lote, la resolución de entrada ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco documenta la composición exacta del dataset ni el particionado train/validation/test más allá de indicar que el test set contiene 128 imágenes. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes de hojas de judía en tres clases: mancha angular, roya y hoja sana.
- Salida de probabilidades por clase mediante el pipeline `image-classification` de transformers.
- Integración directa con la API `pipeline` de Hugging Face.
- Inferencia en CPU y GPU de consumo gracias a su reducido tamaño (23,5 M de parámetros).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de generación de texto.
- No tiene modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Diagnóstico fitosanitario en campo: una aplicación móvil captura una foto de la hoja y el modelo devuelve la clase de enfermedad con su probabilidad, permitiendo al agricultor decidir un tratamiento temprano.
- Triaje automatizado en invernaderos: cámaras fijas procesan imágenes periódicamente y el modelo clasifica cada hoja, generando alertas cuando la proporción de `bean_rust` o `angular_leaf_spot` supera un umbral.
- Etiquetado asistido de datasets agrícolas: el modelo preetiqueta imágenes nuevas para que un experto las revise y corrija, acelerando la construcción de corpus más grandes.
- Investigación agronómica: permite medir la incidencia de enfermedades en parcelas experimentales de forma objetiva y repetible a partir de fotografías.
- Educación y divulgación: herramienta de demostración para explicar visión por computador aplicada a la agricultura en cursos y talleres.
- Control de calidad en viveros: clasificación de lotes de plántulas para descartar ejemplares enfermos antes de su distribución.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión en test (accuracy) | 0,9141 sobre 128 imágenes |
| Mejor precisión en validación | 0,8947 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni métricas de visión como top-5 accuracy o F1 por clase) en la información disponible. No se dispone de comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,5 M de parámetros), aproximadamente 0,1 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problemas.
- Cabe holgadamente en GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, entre otras.
- Opciones de despliegue: pipeline de transformers, TorchServe, ONNX Runtime, Triton Inference Server, FastAPI con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU moderna y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| brammatiam/beans-leaf-disease-resnet50 | 23,5 M | Clasificación de 3 enfermedades foliares de judía | MIT | Hugging Face |
| microsoft/resnet-50 | 25,6 M | Clasificación ImageNet-1k (1000 clases) | Apache 2.0 | Hugging Face |
| Modelos específicos de enfermedades de cultivos en Hugging Face | no disponible | Clasificación fitosanitaria | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo distingue tres clases y está especializado en hojas de judía; no generaliza a otras especies ni a otras enfermedades no incluidas en el entrenamiento.
- El test set es muy pequeño (128 imágenes), por lo que la precisión reportada puede no ser representativa de condiciones reales de campo.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset concreto puede fallar ante variaciones de iluminación, fondo, ángulo o calidad de imagen distintas a las del conjunto original.
- Riesgo de clasificaciones erróneas en hojas con síntomas mixtos o daños por otras causas (plagas, deficiencias nutricionales).
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No apto para diagnóstico clínico agronómico definitivo sin validación adicional en campo.
- El modelo no procesa texto ni instrucciones; cualquier uso conversacional es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brammatiam/beans-leaf-disease-resnet50
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
