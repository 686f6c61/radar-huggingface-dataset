# MK-NM/leaf-classifier

## Resumen

Leaf-classifier es un modelo de clasificación de imágenes basado en MobileNetV2, desarrollado por el usuario MK-NM y publicado en Hugging Face bajo licencia MIT. Se trata de un ajuste fino (transfer learning) de `google/mobilenet_v2_1.0_224` entrenado sobre el conjunto de datos `AI-Lab-Makerere/beans`, que clasifica fotografías de hojas de judía en tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.

El modelo tiene 2.261.827 parámetros y está pensado explícitamente como material docente para el programa "AI for Strategic Impact" de MK:U, no como herramienta de producción agrícola. Su relevancia es limitada: sirve como ejemplo práctico de transfer learning y despliegue ligero (ONNX, safetensors) en entornos educativos, pero no está validado para decisiones reales sobre cultivos.

La model card reporta una precisión de validación de 0,977 tras 3 épocas de entrenamiento con una tasa de aprendizaje de 0,0003, en una ejecución denominada `baseline`. No se proporcionan datos de benchmarks estándar ni información multilingüe (es un modelo de visión).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN de clasificación de imágenes) |
| Parámetros totales | 2.261.827 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una red convolucional ligera diseñada para inferencia en dispositivos con recursos limitados, con capas de convolución separable en profundidad y bloques residuales invertidos. El autor realizó transfer learning sobre el checkpoint `google/mobilenet_v2_1.0_224` (resolución de entrada 224×224) para adaptarlo a la clasificación de hojas de judía en tres clases.

El entrenamiento se realizó durante 3 épocas con una tasa de aprendizaje de 0,0003 sobre el dataset `AI-Lab-Makerere/beans`. No se documentan detalles sobre aumentos de datos, optimizador, tamaño de lote ni si hubo congelación de capas. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa (no aplicables a un modelo de visión).

## Capacidades

- Clasificación de imágenes de hojas de judía en tres categorías: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Inferencia ligera apta para dispositivos con poca capacidad de cómputo gracias a la arquitectura MobileNetV2.
- Exportación en ONNX y safetensors, lo que facilita su integración en pipelines de inferencia en CPU y en frameworks como ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de visión más allá de la clasificación de imagen.

## Casos de uso

- Docencia y formación en transfer learning: el modelo sirve como ejemplo completo y reproducible de ajuste fino de una CNN preentrenada sobre un dataset agrícola, adecuado para talleres y cursos.
- Demostración de despliegue en ONNX Runtime: su reducido tamaño (2,26 M de parámetros) permite ilustrar la exportación y ejecución de modelos en CPU sin GPU.
- Prototipos de aplicaciones móviles de diagnóstico foliar: puede integrarse en una app de demostración que capture una foto y devuelva una de las tres clases, siempre con fines ilustrativos.
- Pruebas de concepto de pipelines de clasificación de imágenes en entornos educativos o de laboratorio, comparando el rendimiento de MobileNetV2 frente a otras arquitecturas ligeras.
- Evaluación de conjuntos de datos agrícolas: sirve para explorar el dataset `AI-Lab-Makerere/beans` y entender su distribución de clases y calidad de imagen.
- Generación de material didáctico sobre limitaciones de modelos: el propio autor lo presenta como ejemplo de modelo no apto para decisiones reales, útil para enseñar buenas prácticas de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la precisión de validación reportada en la model card.

| Métrica | Valor | Contexto |
|---|---|---|
| Precisión de validación | 0,977 | Entrenamiento `baseline`, 3 épocas, lr 0,0003 |

No se proporcionan métricas por clase, matriz de confusión ni resultados en conjuntos de test independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (2,26 M de parámetros); aún menor en ONNX cuantizado o en FP16.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en dispositivos móviles o embebidos.
- Opciones de despliegue: ONNX Runtime, TensorFlow Lite (si se convierte), PyTorch, Hugging Face Transformers (con el procesador de imagen correspondiente).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, se espera latencia de milisegundos en CPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MK-NM/leaf-classifier | 2,26 M | no aplica | 0,977 acc. validación (dataset beans) | MIT | Hugging Face |
| google/mobilenet_v2_1.0_224 | ~3,5 M | no aplica | Preentrenado en ImageNet | Apache 2.0 | TF Hub / Hugging Face |
| ResNet-50 | ~25,6 M | no aplica | Preentrenado en ImageNet | BSD-3 | Amplia disponibilidad |
| EfficientNet-B0 | ~5,3 M | no aplica | Preentrenado en ImageNet | Apache 2.0 | Amplia disponibilidad |

La comparativa se limita a arquitecturas de clasificación de imágenes ligeras; no hay modelos directamente comparables en la misma tarea (clasificación de hojas de judía) en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no debe usarse para decisiones reales sobre cultivos.
- Entrenado únicamente con fotografías bien iluminadas de un único dataset; no se ha probado con imágenes oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación y falsos positivos/negativos en condiciones fuera de distribución; no hay métricas por clase ni evaluación en test independiente.
- No se documentan sesgos específicos, pero la dependencia de un dataset único implica sesgo hacia las condiciones de captura de ese dataset.
- Licencia MIT: permite uso comercial, pero la naturaleza docente y las limitaciones declaradas desaconsejan su uso en producción agrícola.
- No dispone de información multilingüe ni de capacidades de texto; cualquier aplicación debe limitarse a clasificación de imagen.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o el modelo es meramente ilustrativo.

## Enlaces

- Hugging Face: https://huggingface.co/MK-NM/leaf-classifier
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
