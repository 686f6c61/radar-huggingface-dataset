# acoimbra001/leaf-classifier

## Resumen

`acoimbra001/leaf-classifier` es un modelo de clasificación de imágenes basado en `google/mobilenet_v2_1.0_224`, afinado mediante transfer learning por el usuario acoimbra001 para distinguir tres estados de hojas de judía: `angular_leaf_spot`, `bean_rust` y `healthy`. El modelo se ha publicado como material didáctico para el curso «AI for Strategic Impact» de MK:U, y el propio autor advierte explícitamente de que no debe emplearse para decisiones reales sobre cultivos.

Con 2.261.827 parámetros, es un modelo muy ligero (MobileNetV2 con factor de ancho 1.0 y entrada de 224×224 píxeles) pensado para ejecutarse en CPU o en hardware modesto, lo que lo hace adecuado para demostraciones en aula y prototipos de visión por computador. El repositorio ocupa 0.0 GB y el peso se distribuye en formato safetensors bajo licencia MIT.

Su relevancia es limitada fuera del ámbito docente: se entrenó sobre el dataset `AI-Lab-Makerere/beans` con un único ajuste fino de una época y no se ha validado en condiciones de iluminación adversas, otras regiones ni otros cultivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional ligera con bloques residuales invertidos) |
| Parámetros totales | 2.261.827 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional diseñada para inferencia eficiente en dispositivos con recursos limitados. Se parte del checkpoint preentrenado `google/mobilenet_v2_1.0_224` y se aplica transfer learning para adaptar la cabeza de clasificación a tres clases de hojas de judía. Según la model card, el ajuste se realizó durante una época con una tasa de aprendizaje de 0.0003.

El conjunto de entrenamiento es `AI-Lab-Makerere/beans`, un dataset de imágenes de hojas de judía etiquetadas con las tres clases mencionadas. La model card reporta dos valores de precisión de validación (1.000 y 0.962) correspondientes a dos ejecuciones o épocas registradas bajo el nombre `one_epoch`; no se documenta el número total de imágenes, la partición de entrenamiento/validación ni si se aplicaron aumentos de datos. No consta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Entrada de imagen RGB de 224×224 píxeles (resolución estándar de MobileNetV2 1.0_224).
- Inferencia ligera apta para CPU y dispositivos de borde.
- Integración con la pipeline `image-classification` de Hugging Face Transformers.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües.

## Casos de uso

- Demostración docente de transfer learning: el modelo sirve para ilustrar en clase cómo se afina un backbone preentrenado sobre un dataset pequeño y cómo se evalúa con métricas de validación.
- Prototipado rápido de pipelines de visión: permite montar un flujo de clasificación de imágenes con `pipeline("image-classification")` en pocas líneas para validar la infraestructura antes de sustituir el modelo por uno mayor.
- Pruebas de integración en aplicaciones móviles o de borde: por su tamaño (2,26 M de parámetros), cabe en dispositivos con poca memoria y sirve para validar el formato de entrada y salida antes de desplegar modelos más pesados.
- Ejercicios de evaluación crítica de modelos: el propio autor lo etiqueta como material didáctico, por lo que es útil para que estudiantes analicen limitaciones de datasets y riesgos de sobreajuste.
- Clasificación exploratoria de imágenes de hojas en entornos controlados con buena iluminación, siempre que se trate como ejercicio académico y no como diagnóstico agronómico.
- Base para experimentos comparativos de transfer learning: puede usarse como línea base frente a otros backbones (ResNet, EfficientNet) en asignaturas de aprendizaje automático.

## Benchmarks y rendimiento

La model card únicamente reporta precisión de validación en el dataset `AI-Lab-Makerere/beans`:

| Métrica | Valor |
|---|---|
| val_accuracy (época 1) | 1.000 |
| val_accuracy (época 2) | 0.962 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa, dado el tamaño de 2,26 M de parámetros; en la práctica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU de portátil.
- Cabe en cualquier GPU consumer y en dispositivos de borde.
- Opciones de despliegue: Hugging Face Transformers (`pipeline("image-classification")`), exportación a ONNX o TensorFlow Lite para móvil (no documentada en la model card), y servidores de inferencia compatibles con Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `acoimbra001/leaf-classifier` | 2.261.827 | Imagen 224×224 | MIT | Hugging Face |
| `google/mobilenet_v2_1.0_224` | ~3,5 M (base original) | Imagen 224×224 | Apache 2.0 | Hugging Face |
| `google/efficientnet-b0` | ~5,3 M | Imagen 224×224 | Apache 2.0 | Hugging Face |

La comparativa se limita al backbone base y a un modelo de tamaño similar; no se dispone de datos de rendimiento comparativo en el dataset de judía para ninguno de ellos.

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo docente y que no debe usarse para decisiones reales sobre cultivos.
- Entrenado únicamente con fotos bien iluminadas de un solo dataset; no se ha probado con imágenes oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de sobreajuste: la precisión de validación reportada (1.000 en una época) sugiere un conjunto de validación pequeño o poco representativo.
- No se documenta el tamaño del dataset ni la partición de entrenamiento/validación, lo que dificulta reproducir o interpretar las métricas.
- Licencia MIT: permite uso comercial, pero el propio autor desaconseja su uso en producción agronómica.
- No dispone de información sobre sesgos, calibración ni robustez frente a cambios de dominio.
- No hay soporte multilingüe ni de texto; es exclusivamente un clasificador de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/acoimbra001/leaf-classifier
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
