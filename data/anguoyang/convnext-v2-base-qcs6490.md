# anguoyang/convnext-v2-base-qcs6490

## Resumen

ConvNeXt V2 Base es una red neuronal convolucional moderna para clasificación de imágenes, desarrollada originalmente por FAIR y la Universidad de KAIST. Este repositorio concreto, publicado por el usuario anguoyang, no distribuye pesos del modelo, sino los resultados de una medición de rendimiento realizada sobre el chip Qualcomm QCS6490 en el kit Dragonwing RB3 Gen 2 Vision Kit. El objetivo es documentar por primera vez el tiempo de inferencia de ConvNeXt V2 Base en esa plataforma, dado que la versión 0.66.0 de `qai-hub-models` no incluía una entrada para este modelo en su fichero `perf.yaml`.

La medición reportada es de 125,4 ms (125.445 µs) de tiempo de inferencia estimado para una entrada de imagen de 1 × 3 × 224 × 224 píxeles, produciendo 1000 logits de clase. Se ejecutó con el runtime QNN de Qualcomm sobre un grafo ONNX en precisión fp32, sin cuantización explícita, usando las opciones de compilación por defecto de AI Hub. La relevancia de esta ficha es acotada: sirve como referencia de rendimiento para desarrolladores que despliegan modelos de visión en hardware edge de Qualcomm, no como modelo listo para uso productivo, ya que no se publican pesos ni artefactos compilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional pura, familia ConvNeXt) |
| Parametros totales | no disponible (el ONNX exportado ocupa 355.123.021 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224 × 224) |
| Tipos de cuantizacion | no disponible (la medición se hizo en fp32 sin cuantización explícita) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 (licencia del modelo upstream; la tarjeta solo publica mediciones) |
| Formato de pesos | ONNX (exportado desde `qai-hub-models` 0.66.0); sin pesos publicados en el repositorio |

## Arquitectura y entrenamiento

ConvNeXt V2 es una arquitectura convolutional pura que moderniza el diseño de ResNet incorporando elementos inspirados en transformers, como convoluciones de mayor tamaño de kernel y normalización LayerNorm. La variante Base corresponde a la escala intermedia de la familia. El modelo upstream fue entrenado con el objetivo de clasificación de imágenes en ImageNet y, según la literatura original, emplea aprendizaje auto-supervisado con una función de pérdida de reconstrucción de características (FCMAE) como innovación destacable.

En este repositorio no se aportan detalles sobre el entrenamiento: no se indica número de tokens o imágenes de entrenamiento, composición del dataset, ni si hubo ajuste con RLHF o DPO (no aplica en un modelo de visión). La información técnica disponible se limita al proceso de exportación a ONNX desde la definición `convnext_v2_base` de `qai-hub-models` 0.66.0 y a la compilación con QNN en AI Hub mediante una única ejecución de perfilado (`submit_inference_job(..., profile=True)`).

## Capacidades

- Clasificación de imágenes en 1000 clases (salida de 1000 logits), típica de ImageNet.
- Extracción de características visuales mediante la red convolucional.
- Inferencia en hardware edge de Qualcomm (QCS6490) mediante runtime QNN.
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- No incluye modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el modelo puede ejecutarse en el QCS6490 con un tiempo estimado de 125,4 ms por imagen de 224 × 224, adecuado para aplicaciones de cámara o inspección en dispositivos con recursos limitados.
- Referencia de rendimiento para despliegue en Qualcomm: los desarrolladores pueden usar la cifra publicada como línea base al comparar otras arquitecturas de visión en el mismo kit Dragonwing RB3 Gen 2.
- Selección de modelo para visión embebida: el dato de latencia permite decidir si ConvNeXt V2 Base cumple los requisitos de tiempo real de una aplicación concreta antes de invertir en compilación propia.
- Validación de pipelines de AI Hub: la metodología descrita (exportación ONNX desde `qai-hub-models` y perfilado con `submit_inference_job`) sirve como plantilla reproducible para medir otros modelos.
- Investigación sobre eficiencia de CNNs en NPUs: los resultados contribuyen al conjunto `qcs-model-zoo` y `qcs-bench`, útiles para estudios comparativos de rendimiento en hardware heterogéneo.
- Planificación de presupuesto de cómputo en producción: con 125,4 ms por inferencia en fp32, se puede estimar el throughput máximo teórico por dispositivo antes de considerar cuantización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 125,4 ms (125.445 µs) |
| Entrada | 1 × 3 × 224 × 224 imagen |
| Salida | 1000 logits de clase |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub (sin cuantización explícita) |
| Fecha de medición | 2026-11-27 |
| IDs de trabajo | compilación `jpvy9qzmp`, perfilado `jpe0lo40g` |

No se han publicado resultados de benchmarks de precisión (top-1, top-5) en la información disponible. La cifra de 125,4 ms es una estimación de perfilado por grafo, no una latencia extremo a extremo de aplicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ONNX exportado ocupa 355.123.021 bytes, lo que da una cota inferior del espacio de pesos en fp32.
- GPU recomendadas: no aplica directamente; el objetivo declarado es el SoC Qualcomm QCS6490 del Dragonwing RB3 Gen 2 Vision Kit.
- Cabe en GPU de consumo: no hay datos publicados sobre ejecución en GPUs consumer.
- Opciones de despliegue: runtime QNN mediante Qualcomm AI Hub; exportación desde `qai-hub-models` 0.66.0 a ONNX. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: 125,4 ms por inferencia en QCS6490 con QNN en fp32; el throughput máximo teórico sería de aproximadamente 8 imágenes por segundo en esas condiciones, sin tener en cuenta otros cuellos de botella.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt V2 Base (este repositorio) | no disponible (ONNX de 355 MB) | Imagen 224 × 224, 1000 clases | 125,4 ms en QCS6490 (QNN, fp32) | Apache-2.0 (upstream) | Solo mediciones; sin pesos publicados |
| ConvNeXt V2 Base (upstream) | ~89 M (dato de la literatura original, no confirmado en esta ficha) | Imagen 224 × 224, 1000 clases | no disponible en esta ficha | Apache-2.0 | Pesos disponibles en el repositorio oficial de FAIR |
| Otros modelos de visión en `qai-hub-models` 0.66.0 | no disponible | no disponible | no disponible en esta ficha | no disponible | Disponibles en AI Hub |

La comparativa con alternativas concretas no está desarrollada en la información proporcionada; el autor indica únicamente que no existía entrada previa para este modelo en `perf.yaml` de `qai-hub-models` 0.66.0.

## Limitaciones y advertencias

- El repositorio no publica pesos ni artefactos compilados: solo contiene números medidos y metodología, por lo que no es directamente utilizable para inferencia sin obtener los pesos upstream.
- La cifra de 125,4 ms es una estimación de perfilado por grafo, no una latencia extremo a extremo de aplicación; no incluye preprocesado, postprocesado ni transferencia de datos.
- La medición se realizó en fp32 sin cuantización explícita; los tiempos con cuantización INT8 u otras precisiones serían previsiblemente distintos y no se reportan.
- No hay datos de precisión (top-1, top-5) en la información disponible, por lo que no se puede evaluar la calidad de las predicciones a partir de esta ficha.
- Los sesgos del modelo no están documentados en la información proporcionada; al ser un clasificador de ImageNet, hereda los sesgos del dataset de entrenamiento original.
- Riesgo de alucinación: no aplica en el sentido generativo, pero un clasificador puede producir predicciones erróneas con alta confianza en clases fuera de distribución.
- Restricciones de licencia: la licencia upstream es Apache-2.0, pero la tarjeta no especifica términos adicionales para el uso de las mediciones publicadas.
- El modelo no procesa texto ni idiomas; cualquier uso multilingüe queda fuera de su ámbito.
- La fecha de creación del repositorio (2026-11-27) y la publicación de la tarjeta (2026-11-28) son posteriores a la versión 0.66.0 de `qai-hub-models` citada; conviene verificar compatibilidad con versiones más recientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/convnext-v2-base-qcs6490
- Colección de modelos medidos `qcs-model-zoo`: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido `qcs-bench`: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación e integración: https://forwarddeployedge.com/solutions/evaluation/
- Repositorio upstream de ConvNeXt V2 (FAIR): no disponible en la información proporcionada
- Paper de ConvNeXt V2: no disponible en la información proporcionada
