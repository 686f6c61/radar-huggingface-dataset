# arthurrichards93/leaf-classifier

## Resumen

`arthurrichards93/leaf-classifier` es un modelo de clasificación de imágenes basado en MobileNetV2, desarrollado por el usuario `arthurrichards93` y publicado en Hugging Face. Se trata de un ajuste fino (transfer learning) de `google/mobilenet_v2_1.0_224` sobre el dataset `AI-Lab-Makerere/beans`, orientado a distinguir tres clases de hojas de judía: `angular_leaf_spot`, `bean_rust` y `healthy`. El modelo se presenta explícitamente como material docente para el programa MK:U *AI for Strategic Impact*, no como una herramienta para decisiones agrícolas reales.

Su relevancia es limitada fuera del ámbito educativo: cuenta con 0 descargas y 0 likes, un tamaño de repositorio de 0,0 GB y una arquitectura CNN ligera con aproximadamente 2,26 millones de parámetros. Es útil como ejemplo reproducible de transfer learning con fine-tuning corto (3 épocas, learning rate 0,0003) y como caso de despliegue en formato ONNX para inferencia en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN), base `google/mobilenet_v2_1.0_224` con fine-tuning |
| Parametros totales | 2.261.827 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible explícitamente; se distribuye en ONNX y safetensors |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional MobileNetV2 de factor de anchura 1,0 y resolución de entrada 224x224, partiendo de los pesos preentrenados de `google/mobilenet_v2_1.0_224`. Se ha realizado transfer learning con fine-tuning sobre el dataset `AI-Lab-Makerere/beans`, que contiene fotografías de hojas de judía etiquetadas en tres clases: `angular_leaf_spot` (mancha angular), `bean_rust` (roya) y `healthy` (sana).

El entrenamiento corresponde a una ejecución denominada `baseline`, con 3 épocas y una tasa de aprendizaje de 0,0003. La precisión de validación reportada por el autor es de 0,977. No se especifican en la información disponible el número de tokens (no aplica), la composición detallada del dataset, ni si se emplearon técnicas de aumento de datos o regularización adicionales.

## Capacidades

- Clasificación de imágenes en tres clases discretas: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Inferencia sobre imágenes de entrada de 224x224 píxeles (resolución estándar de MobileNetV2).
- Despliegue en formato ONNX, apto para ejecución en CPU y dispositivos de borde.
- Pesos también disponibles en safetensors.
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión más allá de la clasificación de imágenes.

## Casos de uso

- Docencia y demostración de transfer learning: el modelo sirve como ejemplo práctico en cursos de IA aplicada (MK:U *AI for Strategic Impact*) para ilustrar el ajuste fino de una CNN preentrenada sobre un dataset pequeño.
- Prototipado rápido de clasificadores de imagen: con 2,26 millones de parámetros y formato ONNX, es adecuado para validar pipelines de inferencia en CPU antes de escalar a modelos mayores.
- Clasificación de hojas en aplicaciones de borde: puede integrarse en dispositivos con poca memoria (móviles, Raspberry Pi) para experimentos de detección de enfermedades foliares en condiciones controladas de iluminación.
- Benchmark educativo de métricas: permite comparar la precisión de validación (0,977) frente a otras configuraciones de fine-tuning (más épocas, distinta tasa de aprendizaje) en ejercicios de laboratorio.
- Ejemplo de conversión a ONNX: útil para demostrar el flujo de exportación de un modelo de Hugging Face a ONNX y su carga con ONNX Runtime.
- Base para experimentos de aumento de datos: el propio autor advierte que el modelo no se ha probado con fotos oscuras o borrosas, por lo que puede emplearse como punto de partida para evaluar técnicas de robustez.
- Filtro preliminar en investigación agronómica: en entornos controlados y con fotos bien iluminadas, puede usarse como clasificador inicial para triaje de imágenes antes de revisión experta, siempre sin valor de decisión real.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precisión de validación | 0,977 | Reportada por el autor en la model card |
| Épocas de entrenamiento | 3 | Ejecución `baseline` |
| Tasa de aprendizaje | 0,0003 | Ejecución `baseline` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, matrices de confusión, F1 por clase o comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB; con 2,26 millones de parámetros en fp32 los pesos ocupan aproximadamente 9 MB, y en formatos cuantizados o ONNX optimizado, menos.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente y probablemente esté sobredimensionada.
- Cabe en cualquier GPU consumer y en dispositivos de borde (Raspberry Pi, móviles) gracias a su tamaño reducido y al formato ONNX.
- Opciones de despliegue: ONNX Runtime, Transformers (con `AutoModelForImageClassification`), y cualquier runtime compatible con ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño y la arquitectura MobileNetV2, se espera una inferencia en el orden de milisegundos en CPU moderna, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arthurrichards93/leaf-classifier | 2.261.827 | Clasificación de hojas (3 clases) | Imagen 224x224 | MIT | Hugging Face (0 descargas) |
| google/mobilenet_v2_1.0_224 | ~3,5 M (según variante estándar) | Clasificación de imágenes ImageNet (1000 clases) | Imagen 224x224 | Apache 2.0 (según modelo base) | Hugging Face / TF Hub |
| Modelos de clasificación de enfermedades foliares en PlantVillage (varios autores) | Variable, típicamente CNN pequeñas | Clasificación multi-clase de enfermedades de plantas | Imagen variable | Variable (MIT, CC, etc.) | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- El propio autor indica explícitamente que el modelo es docente y "no apto para decisiones reales sobre cultivos".
- Entrenado únicamente con fotografías bien iluminadas de un solo dataset (`AI-Lab-Makerere/beans`); no se ha probado con fotos oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación y falsos positivos fuera de dominio: al ser un clasificador de 3 clases, cualquier imagen que no sea una hoja de judía en condiciones similares se forzará a una de las tres etiquetas.
- Sesgo de dominio: la precisión de 0,977 corresponde al conjunto de validación del dataset de entrenamiento y no garantiza generalización a condiciones de campo reales.
- Licencia MIT: permite uso comercial, pero el autor desaconseja su uso en producción agrícola.
- Sin soporte multilingüe ni de texto; no es un modelo de lenguaje.
- Sin datos publicados sobre cuantización, latencia o rendimiento en producción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthurrichards93/leaf-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
