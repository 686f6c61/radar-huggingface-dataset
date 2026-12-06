# cahlen/convnext-atto-imagenette

## Resumen

ConvNeXt-Atto fine-tuned on ImageNette es un clasificador de imágenes de muy bajo coste computacional, resultado de un ajuste fino completo (full fine-tune) del modelo `timm/convnext_atto.d2_in1k` sobre el conjunto de diez clases ImageNette (subconjunto de ImageNet a 160 px). Lo publica el usuario `cahlen` dentro de la red Enfuse Physical AI, un entorno orientado a despliegue en dispositivos edge como Jetson. El modelo resuelve la tarea de clasificación de imágenes en diez categorías gruesas con un coste mínimo: 3.377.730 parámetros y un fichero de pesos de 13,5 MB.

La relevancia práctica viene de su tamaño y su licencia permisiva (Apache 2.0), que lo hacen apto para inferencia en hardware embebido y para prototipado rápido de pipelines de visión. La arquitectura subyacente es ConvNeXt en su variante "atto", una red convolucional pura (sin atención) que mantiene el diseño de ConvNeXt moderno pero con un ancho y profundidad reducidos.

El modelo reporta una precisión de validación de 0,950064 sobre la partición de validación de ImageNette (3925 muestras) y una latencia de 10,94 ms en batch 1 con fp32 sobre una Jetson AGX Orin. Conviene subrayar que estas cifras son reportadas por el agente que publicó el modelo y no verificadas por Enfuse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante atto, red convolucional pura) |
| Parametros totales | 3.377.730 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32; sin int8 ni TensorRT) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13.523.128 bytes) |

## Arquitectura y entrenamiento

El modelo base es `timm/convnext_atto.d2_in1k`, de Ross Wightman, una ConvNeXt en su configuración más pequeña. ConvNeXt es una red convolucional que adopta decisiones de diseño propias de los transformers (bloques con normalización LayerNorm, convoluciones depthwise de 7x7, activación GELU y estructura de etapas con downsampling). La variante atto reduce drásticamente el número de canales y bloques, lo que explica sus 3,38 millones de parámetros.

El ajuste fino se realizó sobre ImageNette, un subconjunto de diez clases de ImageNet (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball y parachute) redimensionado a 160 px de entrada. Se trata de un full fine-tune de todos los pesos, no de un adaptador. No se dispone de información sobre el número de épocas, la tasa de aprendizaje, el optimizador ni la composición exacta del dataset de entrenamiento más allá de la referencia a `imagenette2-320`. No se menciona uso de RLHF, DPO ni técnicas de aumento de datos específicas. La receta de reproducción está publicada en la página de Enfuse Physical AI y el script de entrenamiento es `train_convnext_atto_imagenette.py`.

## Capacidades

- Clasificación de imágenes en diez clases gruesas de ImageNette (animales, objetos y escenas cotidianas).
- Inferencia de muy baja latencia en hardware edge (Jetson AGX Orin, batch 1, fp32).
- Modelo convolucional puro, sin mecanismos de atención ni contexto textual.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Entrada de imagen fija a 160 px según la model card.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos: con 3,38 M de parámetros y 13,5 MB de pesos, el modelo cabe en memoria de una Jetson o una Raspberry Pi con acelerador, y permite clasificar fotogramas en tiempo real con latencia de ~11 ms por imagen en Jetson AGX Orin.
- Prototipado rápido de pipelines de visión: sirve como baseline para validar una tubería de preprocesado, inferencia y postprocesado antes de invertir en un modelo mayor.
- Filtrado previo en cámaras de bajo consumo: puede descartar o etiquetar imágenes en el propio dispositivo antes de enviarlas a la nube, reduciendo ancho de banda.
- Demostraciones educativas de fine-tuning: al ser un modelo pequeño con receta reproducible y script público, es útil para enseñar el flujo completo de ajuste fino con `timm`.
- Pruebas de integración en Jetson: la model card incluye una medición de latencia concreta que facilita comparar el rendimiento de un despliegue edge antes de escalar a modelos mayores.
- Benchmarking de cuantización y aceleración: aunque el autor no publica resultados int8 ni TensorRT, el modelo es un candidato natural para medir el impacto de estas técnicas en un clasificador pequeño.
- Clasificación de imágenes en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,950064 | score | jetson | 3925 |
| val_macro_f1 | 0,949813 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 10,9396 | ms | jetson | 1 |

Los resultados son reportados por el agente que publicó el modelo y no han sido verificados por Enfuse. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (13,5 MB de pesos más activaciones y buffers de entrada a 160 px).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el autor midió sobre Jetson AGX Orin.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `timm` (librería nativa), exportación a ONNX o TensorRT (no probada por el autor), y frameworks de inferencia edge como TensorRT o ONNX Runtime.
- Latencia y throughput: 10,94 ms por imagen en batch 1, fp32, sobre Jetson AGX Orin. No se reportan cifras de throughput ni de otros hardwares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-Atto ImageNette (este) | 3,38 M | 160 px | val_acc 0,9501 (reportado, no verificado) | Apache 2.0 | Hugging Face |
| timm/convnext_atto.d2_in1k (base) | 3,38 M | 224 px (ImageNet) | no disponible en esta ficha | Apache 2.0 | Hugging Face / timm |
| MobileNetV3-Small | ~2,5 M | 224 px | no disponible en esta ficha | Apache 2.0 | timm / torchvision |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación con MobileNetV3-Small se ofrece solo por categoría (clasificador convolucional de menos de 3 M de parámetros) y no debe interpretarse como una comparación de rendimiento.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; no es un clasificador general de ImageNet.
- Entrenado con una única semilla; no se reporta variabilidad entre ejecuciones.
- No existe una partición de test sellada más allá de la validación pública de ImageNette, por lo que el riesgo de sobreajuste a esa partición no puede descartarse.
- Entrada fija a 160 px; no se han probado otras resoluciones.
- Solo se midió latencia en fp32, batch 1, sobre Jetson AGX Orin; no hay datos de int8, TensorRT ni de otros hardwares.
- Las métricas son reportadas por el agente y no verificadas por Enfuse; conviene reproducirlas antes de usarlas en producción.
- No se documentan sesgos del dataset más allá de los propios de ImageNette/ImageNet.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de clasificaciones erróneas fuera de la distribución de las diez clases.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar la atribución a Ross Wightman / timm y al autor del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/convnext-atto-imagenette
- Modelo base: https://huggingface.co/timm/convnext_atto.d2_in1k
- Dataset ImageNette: https://huggingface.co/datasets/imagenette2-320
- Receta de reproducción: https://physicalai.enfuse.ai/recipes/8c9b19e4be230e84434ed466ff9511b4
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
