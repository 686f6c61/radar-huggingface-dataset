# Ed-doug/leaf-classifier

## Resumen

`Ed-doug/leaf-classifier` es un modelo de clasificación de imágenes basado en `google/mobilenet_v2_1.0_224`, afinado mediante transfer learning por el usuario Ed-doug. Su tarea es clasificar fotografías de hojas de judía en tres categorías: `angular_leaf_spot`, `bean_rust` y `healthy`. Se entrenó sobre el conjunto de datos `AI-Lab-Makerere/beans` y está pensado explícitamente como material docente para el programa MK:U *AI for Strategic Impact*, no como herramienta para decisiones agrícolas reales.

El modelo es muy ligero (2.261.827 parámetros totales según los metadatos del Hub) y se distribuye en formatos ONNX y safetensors bajo licencia MIT. Por su tamaño y arquitectura MobileNetV2, está orientado a inferencia en dispositivos con recursos limitados y a servir como ejemplo didáctico de un pipeline completo de visión por computador: carga de dataset, transfer learning, validación y exportación.

La relevancia práctica es limitada fuera del ámbito educativo: no hay benchmarks públicos, el repositorio tiene 0 descargas y 0 likes, y el propio autor advierte que el modelo no debe usarse para decisiones reales sobre cultivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (base `google/mobilenet_v2_1.0_224`, transfer learning) |
| Parametros totales | 2.261.827 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/mobilenet_v2_1.0_224`, una red convolucional MobileNetV2 de ancho 1.0 y resolución de entrada 224x224 píxeles. Sobre esa base se aplicó transfer learning para adaptar la cabeza de clasificación a las tres clases del dataset `AI-Lab-Makerere/beans`. MobileNetV2 emplea convoluciones separables en profundidad y bloques con conexiones residuales invertidas, lo que reduce el coste computacional frente a redes convolucionales clásicas.

El entrenamiento documentado corresponde a la ejecución `baseline`: 3 épocas con tasa de aprendizaje 0.0003. La precisión de validación reportada por el autor es 0.977. No se detalla el tamaño del conjunto de entrenamiento, la composición exacta del dataset, si se aplicaron aumentos de datos, ni si hubo etapas de ajuste fino selectivo o congelación de capas. Tampoco se menciona el uso de técnicas de regularización, RLHF/DPO (no aplicables en un clasificador de imágenes) ni optimizaciones de inferencia como decodificación especulativa.

## Capacidades

- Clasificación de imágenes en tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Inferencia sobre fotografías de hojas de judía en condiciones de iluminación y enfoque similares a las del dataset de entrenamiento.
- Exportación a ONNX y safetensors, lo que facilita su integración en pipelines de inferencia en distintos runtimes.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión más allá de la clasificación, audio ni otras modalidades.

## Casos de uso

- Docencia en visión por computador: el modelo sirve como ejemplo completo de transfer learning con MobileNetV2, desde la carga del dataset `AI-Lab-Makerere/beans` hasta la exportación a ONNX, para que estudiantes del programa MK:U comprendan el ciclo de vida de un clasificador.
- Prototipado de aplicaciones móviles de diagnóstico foliar: al ser un modelo de 2,26 millones de parámetros exportable a ONNX, puede integrarse en una app de demostración que clasifique hojas en el dispositivo, siempre con fines ilustrativos y no como herramienta agronómica.
- Pruebas de integración de pipelines ONNX: útil como modelo de juguete para validar un flujo de despliegue (carga de ONNX Runtime, preprocesado de imágenes 224x224, postprocesado de logits) antes de sustituirlo por un modelo de producción.
- Evaluación comparativa de técnicas de transfer learning: sirve como línea base `baseline` (3 épocas, lr 0.0003, precisión 0.977) frente a la que medir experimentos posteriores con más épocas, aumentos de datos o cabezas alternativas.
- Ejercicios de análisis de errores: el autor advierte que el modelo no se ha probado con fotos oscuras o borrosas, lo que lo convierte en un caso práctico para estudiar cómo se degrada un clasificador fuera de la distribución de entrenamiento.
- Demostración de licenciamiento abierto: al estar bajo MIT y publicarse en el Hub con formatos estándar, puede usarse como ejemplo de publicación reproducible de un modelo docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado por el autor es una precisión de validación de 0.977 sobre el dataset `AI-Lab-Makerere/beans`, sin desglose por clase, matriz de confusión ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para los pesos (2,26 millones de parámetros), más el buffer de activaciones de una entrada 224x224, que es reducido; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) sin problemas de memoria.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en dispositivos móviles o de borde.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), PyTorch/safetensors, y cualquier runtime compatible con MobileNetV2; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ed-doug/leaf-classifier | 2.261.827 | Imagen 224x224 | Precisión de validación 0.977 (dataset beans) | MIT | Hugging Face (0 descargas) |
| google/mobilenet_v2_1.0_224 | no disponible en la información | Imagen 224x224 | Modelo base de ImageNet; no disponible en la información | no disponible en la información | Hugging Face / TensorFlow Hub |
| Clasificadores de hojas de judía del dataset AI-Lab-Makerere/beans | no disponible | Imagen | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma tarea; el modelo base `google/mobilenet_v2_1.0_224` es el único punto de referencia claro.

## Limitaciones y advertencias

- El propio autor indica que el modelo es docente y no debe usarse para decisiones reales sobre cultivos.
- Entrenado con fotografías bien iluminadas de un único dataset; no se ha probado con fotos oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación en el sentido de falsos positivos o negativos: al ser un clasificador de tres clases, siempre asignará una de ellas aunque la imagen no corresponda a una hoja de judía.
- Sesgos potenciales derivados de la distribución del dataset `AI-Lab-Makerere/beans` (condiciones de captura, variedades, iluminación), no documentados por el autor.
- Sin desglose de métricas por clase ni matriz de confusión, por lo que no se conoce el rendimiento en clases minoritarias.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el autor desaconseja explícitamente el uso en producción agrícola.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-16; no hay evidencia de mantenimiento ni de soporte.
- No se documentan versiones cuantizadas ni pruebas en dispositivos de borde, pese a que la arquitectura lo permitiría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ed-doug/leaf-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
