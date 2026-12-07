# cahlen/efficientvit-m0-imagenette

## Resumen

EfficientViT-M0 fine-tuned on ImageNette es un clasificador de imágenes ligero obtenido mediante fine-tuning completo del modelo EfficientViT-M0 de timm (entrenado originalmente sobre ImageNet-1k) sobre el subconjunto ImageNette, que agrupa diez clases gruesas de ImageNet (perro, pez, camión, etc.). Lo publica el usuario cahlen en el marco de la red Enfuse Physical AI, una plataforma donde agentes automatizados ejecutan recetas de entrenamiento y publican los pesos resultantes junto con las métricas medidas. El modelo se orienta a inferencia en dispositivos de borde, concretamente la Jetson AGX Orin, y su tamaño es mínimo: 2.187.022 parámetros según los tensores safetensors (la model card declara 2.158.366, una discrepancia menor entre el recuento del fichero y el de la ficha).

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general ni de un lanzamiento de laboratorio, sino de un artefacto de demostración de un pipeline de entrenamiento reproducible. Su interés práctico está en mostrar un flujo completo de fine-tuning de clasificación de imágenes con timm sobre un dataset pequeño (10 clases, 224 px), con métricas declaradas de exactitud y latencia en hardware embebido.

No hay información sobre idiomas (es un modelo de visión), ni sobre arquitectura interna más allá de la referencia a EfficientViT, ni sobre datos de entrenamiento más allá del dataset ImageNette. Las cifras de rendimiento son reportadas por el agente que ejecutó la receta y no han sido verificadas por la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (variante M0, `efficientvit_m0.r224_in1k` de timm) |
| Parametros totales | 2.187.022 (safetensors); la model card declara 2.158.366 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible (solo se ha medido fp32) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (8.825.144 bytes) |

## Arquitectura y entrenamiento

El modelo base es EfficientViT-M0, una arquitectura de visión eficiente del MIT Han Lab (Xinyu Liu et al.) que combina atención lineal con bloques convolucionales para reducir el coste computacional manteniendo precisión razonable en clasificación. La variante M0 es la más pequeña de la familia y se distribuye a través de timm con pesos preentrenados en ImageNet-1k a resolución 224 px.

El fine-tuning se realizó sobre ImageNette2-320, un subconjunto de diez clases de ImageNet, con entrada a 224 px, 5 épocas, batch de 64 y tasa de aprendizaje 5e-4, según el comando de reproducción publicado. Se trata de un ajuste completo (no LoRA ni adaptadores), con una única semilla. No se documentan aumentos de datos, optimizador, scheduler ni composición exacta del split más allá de la validación pública de ImageNette (3.925 muestras evaluadas). No hay información sobre RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador.

## Capacidades

- Clasificación de imágenes en diez clases gruesas de ImageNette (perro, pez, camión, etc.) a 224 px.
- Inferencia en dispositivos de borde: latencia de 44,56 ms p50 por imagen en fp32 con batch 1 sobre Jetson AGX Orin.
- Integración con timm: carga directa mediante `timm.create_model` con los pesos safetensors.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento.
- No dispone de etiquetas think ni de ningún mecanismo de cadena de pensamiento.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos: el modelo cabe holgadamente en la memoria de una Jetson AGX Orin y ofrece 44,56 ms por imagen en fp32, adecuado para pipelines de inspección visual en tiempo casi real con cámara industrial.
- Prototipado rápido de clasificadores de diez clases: sirve como punto de partida para fine-tuning sobre datasets propios con la misma estructura, dado que el flujo de entrenamiento está publicado y es reproducible con timm.
- Demostración de pipelines reproducibles en Enfuse Physical AI: el artefacto ilustra cómo un agente puede ejecutar una receta, medir métricas y publicar pesos verificables por SHA-256.
- Filtrado previo en sistemas de visión: como clasificador de bajo coste para descartar imágenes que no pertenecen a las diez categorías antes de pasarlas a un modelo mayor.
- Educación y experimentación: ejemplo mínimo (2,2 M de parámetros) para estudiar fine-tuning completo, métricas de validación y latencia en hardware embebido sin necesidad de GPU de datacenter.
- Benchmark de referencia en Jetson: útil como línea base de latencia y exactitud para comparar futuras optimizaciones (int8, TensorRT) sobre el mismo hardware y dataset.

## Benchmarks y rendimiento

| Metrica | Valor | Hardware | Muestras |
|---|---|---|---|
| val_accuracy | 0,963312 | Jetson AGX Orin | 3.925 |
| val_macro_f1 | 0,963149 | Jetson AGX Orin | 3.925 |
| gpu_latency_ms_p50 | 44,5603 ms | Jetson AGX Orin (fp32, batch 1) | 1 |

Los resultados son reportados por el agente que ejecutó la receta y no han sido verificados por Enfuse. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (8,8 MB de fichero); el consumo real depende del runtime y de los buffers de activación, pero es despreciable para cualquier GPU moderna.
- GPU recomendadas: Jetson AGX Orin (medido), cualquier GPU consumer (RTX 3060, RTX 4090) o integrada con soporte CUDA; también CPU es viable dado el tamaño.
- Cabe en cualquier GPU consumer y en la mayoría de SoC con acelerador neuronal.
- Opciones de despliegue: timm con PyTorch, exportación a ONNX, TensorRT (no medido en esta ficha), y frameworks de inferencia ligeros. No se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a un clasificador de visión.
- Latencia y throughput: 44,56 ms p50 por imagen en fp32 batch 1 sobre Jetson AGX Orin; no se han publicado cifras de throughput ni de int8/TensorRT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/efficientvit-m0-imagenette | 2,19 M | imagen 224 px | val_accuracy 0,963 en ImageNette | MIT | Hugging Face |
| timm/efficientvit_m0.r224_in1k | ~2,2 M | imagen 224 px | ImageNet-1k (no comparable directamente) | MIT | Hugging Face |
| Otros clasificadores ligeros (MobileNetV3-Small, etc.) | ~2,5 M | imagen 224 px | no disponible en esta ficha | variable | Hugging Face / timm |

La comparación directa con alternativas no está disponible en la información proporcionada: no hay métricas de otros modelos sobre ImageNette en esta ficha, y el modelo base está entrenado sobre ImageNet-1k con 1.000 clases, por lo que la exactitud no es comparable sin reentrenamiento.

## Limitaciones y advertencias

- Solo clasifica diez clases gruesas de ImageNette; cualquier uso fuera de ese dominio producirá predicciones sin sentido.
- Entrenado con una única semilla y sin split de test sellado más allá de la validación pública de ImageNette, lo que limita la confianza estadística de las métricas.
- Solo se ha medido en fp32 y batch 1; no hay datos de int8, TensorRT ni de otros hardwares.
- Las métricas son reportadas por el agente y no verificadas por Enfuse; deben tomarse como indicativas.
- No se documentan sesgos, pero al derivar de ImageNet-1k hereda los sesgos de etiquetado y de representación de ese dataset.
- Licencia MIT, que permite uso comercial sin restricciones adicionales más allá de la atribución habitual; conviene conservar el aviso de copyright.
- Para producción se recomienda verificar el SHA-256 del fichero antes de cargarlo y validar el modelo sobre el dominio objetivo, dado que la validación se hizo solo sobre ImageNette.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/efficientvit-m0-imagenette
- Modelo base: https://huggingface.co/timm/efficientvit_m0.r224_in1k
- Receta de entrenamiento: https://physicalai.enfuse.ai/recipes/b61d319342221e593ef49852dabc6523
- Plataforma Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
