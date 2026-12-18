# kurodil/leaf-classifier

## Resumen

`kurodil/leaf-classifier` es un modelo de clasificación de imágenes basado en MobileNetV2 (`google/mobilenet_v2_1.0_224`) afinado mediante transfer learning por el usuario kurodil. Su tarea es clasificar fotografías de hojas de alubia en tres categorías: `angular_leaf_spot`, `bean_rust` y `healthy`. El modelo se entrenó sobre el dataset `AI-Lab-Makerere/beans` con una ejecución de tipo `baseline` de 3 épocas y tasa de aprendizaje 0.0003, alcanzando una precisión de validación de 0.977.

El propio autor lo describe como un modelo didáctico para el programa MK:U *AI for Strategic Impact*, y advierte explícitamente de que no debe usarse para decisiones reales sobre cultivos. Su relevancia es, por tanto, formativa y de demostración de un flujo completo de transfer learning y despliegue en formatos ligeros (ONNX y safetensors), no de producción agrícola.

Con 2.261.827 parámetros y un tamaño de repositorio de 0.1 GB, es un modelo muy pequeño, pensado para ejecutarse en CPU o en dispositivos de borde, con licencia MIT y pipeline de `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (base `google/mobilenet_v2_1.0_224`, transfer learning) |
| Parametros totales | 2.261.827 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224 según la base) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una red convolucional ligera con bloques residuales invertidos y convoluciones separables en profundidad, optimizada para inferencia en dispositivos con recursos limitados. Se partió del checkpoint preentrenado `google/mobilenet_v2_1.0_224` y se aplicó transfer learning para resolver una clasificación de tres clases sobre el dataset `AI-Lab-Makerere/beans`.

El entrenamiento documentado corresponde a una ejecución `baseline` de 3 épocas con tasa de aprendizaje 0.0003, alcanzando una precisión de validación de 0.977. No se documentan en la información disponible detalles sobre aumento de datos, función de pérdida, optimizador, tamaño de lote ni si hubo fases adicionales de ajuste fino. Tampoco se menciona ningún tipo de alineación por preferencias (RLHF/DPO), algo esperable en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes de hojas de alubia en tres clases: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Inferencia ligera apta para CPU y dispositivos de borde gracias a la arquitectura MobileNetV2 y a la disponibilidad de pesos en ONNX.
- Exportación a ONNX para integración en runtimes como ONNX Runtime.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (`thinking`) ni de entrada de audio o vídeo.

## Casos de uso

- Docencia y formación en visión por computador: el modelo sirve como ejemplo completo de transfer learning con MobileNetV2, desde la carga del dataset hasta la exportación a ONNX, tal y como declara el autor para el programa MK:U *AI for Strategic Impact*.
- Prácticas de despliegue en el borde: al tener 2,26 millones de parámetros y pesos ONNX, se puede ejecutar en Raspberry Pi o en un móvil para demostrar inferencia local sin GPU.
- Prototipado de pipelines de clasificación de imágenes: permite montar un servicio mínimo con ONNX Runtime o FastAPI para ilustrar el ciclo de vida de un modelo de clasificación.
- Evaluación comparativa de técnicas de transfer learning: sirve como línea base (`baseline`) frente a experimentos con más épocas, aumento de datos o backbone distinto.
- Demostraciones de interfaz de usuario: puede alimentar una pequeña web o app que suba una foto y muestre la clase predicha, útil en talleres y charlas.
- Pruebas de integración de formatos: útil para validar flujos de conversión entre safetensors y ONNX y comprobar la coherencia de salidas entre ambos formatos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion | 0.977 |
| Epocas de entrenamiento | 3 |
| Tasa de aprendizaje | 0.0003 |
| Dataset | AI-Lab-Makerere/beans |

No se han publicado resultados de benchmarks adicionales (por ejemplo, matrices de confusión, F1 por clase o comparación con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo tiene 2,26 millones de parámetros, por lo que los pesos ocupan del orden de 9 MB en FP32 y menos en FP16 o INT8.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobrada. En CPU moderna la inferencia es de milisegundos por imagen.
- Cabe en cualquier GPU consumer y también en CPU, Raspberry Pi o móvil.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), PyTorch/safetensors, y servidores de inferencia genéricos compatibles con ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kurodil/leaf-classifier | 2.261.827 | Imagen 224x224 (base MobileNetV2) | 0.977 accuracy en validación (3 clases) | MIT | Hugging Face (ONNX y safetensors) |
| google/mobilenet_v2_1.0_224 | ~3,5 M (aproximado, no confirmado en la información) | Imagen 224x224 | Preentrenado en ImageNet-1k | Apache 2.0 (según el repositorio original, no confirmado aquí) | Hugging Face / TF Hub |
| Modelos de clasificación de hojas de alubia en el dataset beans | no disponible | Imagen | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas específicas de la misma tarea.

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo didáctico y que no debe usarse para decisiones reales sobre cultivos.
- Entrenado con fotografías bien iluminadas de un único dataset (`AI-Lab-Makerere/beans`); no se ha probado con fotos oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación en sentido amplio: al ser un clasificador, siempre asignará una de las tres clases aunque la imagen no corresponda a ninguna, sin mecanismo de rechazo documentado.
- Sesgo potencial hacia las condiciones de captura del dataset de entrenamiento (iluminación, fondo, ángulo).
- Solo tres clases; no cubre otras enfermedades ni estados de la planta.
- Licencia MIT: permite uso comercial, pero el propio autor desaconseja su uso en producción agrícola real.
- No se documentan métricas por clase ni matriz de confusión, por lo que el rendimiento en clases minoritarias es desconocido.
- El modelo no procesa texto ni otros idiomas; la ausencia de metadatos de idioma no es una limitación relevante en su tarea.

## Enlaces

- Hugging Face: https://huggingface.co/kurodil/leaf-classifier
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
