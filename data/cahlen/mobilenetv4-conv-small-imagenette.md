# cahlen/mobilenetv4-conv-small-imagenette

## Resumen

MobileNetV4-Conv-Small fine-tuned on ImageNette es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo del modelo `mobilenetv4_conv_small.e2400_r224_in1k` de la librería timm, publicado por el usuario cahlen en Hugging Face y generado por un agente dentro de la red Enfuse Physical AI. El modelo resuelve una tarea acotada: clasificar fotografías en las diez clases gruesas del conjunto ImageNette (variante reducida de ImageNet), con una resolución de entrada de 160 píxeles y orientado a despliegue en dispositivos edge como la Jetson AGX Orin.

La arquitectura subyacente es MobileNetV4 en su variante convolucional pequeña, una red neuronal convolucional diseñada para eficiencia computacional en hardware móvil y embebido. El modelo ajustado contiene 2.505.834 parámetros según la model card (2.530.922 según los metadatos de safetensors), lo que lo sitúa en la gama ultraligera y permite inferencia en tiempo real en GPUs de consumo e incluso en CPU.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de ajuste fino de clasificación de imágenes ejecutado por un agente, con métricas declaradas (val_accuracy 0.9348, val_macro_f1 0.9347, latencia p50 de 12,639 ms en Jetson AGX Orin) y una receta pública para reproducir el entrenamiento. No es un modelo de propósito general ni compite con los grandes modelos multimodales; su interés está en el despliegue edge y en la trazabilidad del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 convolucional (variante small, `mobilenetv4_conv_small.e2400_r224_in1k`) |
| Parametros totales | 2.505.834 (model card) / 2.530.922 (metadatos safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo se reporta fp32; sin int8 ni TensorRT) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10.150.248 bytes) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional MobileNetV4 en su variante small, una familia presentada por Danfeng Qin et al. que combina bloques convolucionales con operaciones de agregación tipo Universal Inverted Bottleneck para maximizar la eficiencia en hardware móvil. El ajuste fino parte del checkpoint `timm/mobilenetv4_conv_small.e2400_r224_in1k` (revisión `331fb803779522b685cf942e15f914fb6741c1eb`) y se realizó de forma completa sobre el conjunto ImageNette2-320, con entrada redimensionada a 160 píxeles.

El entrenamiento se ejecutó mediante un agente de la red Enfuse Physical AI siguiendo una receta pública y reproducible (`physicalai.enfuse.ai/recipes/3931a4a0a2e3fe241937b89689605584`). No se documenta el número de tokens ni la composición detallada del dataset más allá de las diez clases de ImageNette, ni se menciona uso de RLHF, DPO u otras técnicas de alineación, que no aplican a un clasificador de imágenes. La evaluación se realizó sobre el split de validación público de ImageNette (3.925 muestras) con una única semilla, sin split de test sellado adicional.

## Capacidades

- Clasificación de imágenes en diez clases gruesas de ImageNette (variante reducida de ImageNet).
- Inferencia en resolución de 160 píxeles con pesos en fp32.
- Despliegue en dispositivos edge (medido en Jetson AGX Orin).
- Integración con la librería timm para carga y ejecución del modelo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el modelo cabe holgadamente en la memoria de una Jetson AGX Orin y ofrece latencias p50 de 12,639 ms en fp32 batch-1, adecuado para pipelines de visión en tiempo real embebidos.
- Prototipado rápido de clasificadores de diez clases: sirve como punto de partida para experimentos académicos o demos que necesiten una red convolucional ultraligera ya ajustada a ImageNette.
- Reproducción de pipelines de ajuste fino por agentes: la receta pública permite replicar el entrenamiento y verificar las métricas declaradas, útil para investigación sobre automatización de ML.
- Benchmark de eficiencia en hardware edge: al estar medido en Jetson AGX Orin, puede usarse como referencia para comparar latencias de modelos convolucionales pequeños en ese dispositivo.
- Educación y docencia: ejemplo sencillo de ajuste fino completo de un modelo timm sobre un dataset pequeño, con código de entrenamiento publicado.
- Filtrado y etiquetado de imágenes en aplicaciones de bajo consumo: para escenarios donde solo se necesitan las diez categorías de ImageNette y se prioriza el consumo energético sobre la precisión de un modelo grande.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,934777 | score | jetson | 3925 |
| val_macro_f1 | 0,934687 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 12,639 | ms | jetson | 1 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (10,15 MB de safetensors) más activaciones; cabe en cualquier GPU de consumo.
- GPU recomendadas: Jetson AGX Orin (medido), así como cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en la mayoría de sistemas embebidos.
- Opciones de despliegue: timm (carga directa), ONNX Runtime, TensorRT (no probado en este modelo), PyTorch.
- Latencia y throughput estimados: latencia p50 de 12,639 ms en Jetson AGX Orin con fp32 batch-1; no se reportan datos de throughput ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/mobilenetv4-conv-small-imagenette | 2.505.834 | no aplica | val_accuracy 0,9348 en ImageNette | Apache 2.0 | Hugging Face |
| timm/mobilenetv4_conv_small.e2400_r224_in1k | no disponible | no aplica | no disponible en la información | Apache 2.0 | Hugging Face (timm) |
| Otros clasificadores ImageNette | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Solo clasifica las diez clases gruesas de ImageNette; no generaliza a otras categorías.
- Entrenado con una única semilla; no hay split de test sellado más allá de la validación pública de ImageNette.
- Solo se ha evaluado con entrada de 160 píxeles y fp32 batch-1; no se probaron int8 ni TensorRT.
- Las métricas solo se midieron en Jetson AGX Orin; otros hardware no han sido probados.
- Los números son reportados por el agente y no han sido verificados por Enfuse.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí puede producir clasificaciones erróneas fuera de la distribución de ImageNette.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del ajuste fino y las condiciones de la receta.
- Sin capacidades lingüísticas ni multimodales más allá de la clasificación de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/mobilenetv4-conv-small-imagenette
- Modelo base: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Receta de entrenamiento: https://physicalai.enfuse.ai/recipes/3931a4a0a2e3fe241937b89689605584
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
