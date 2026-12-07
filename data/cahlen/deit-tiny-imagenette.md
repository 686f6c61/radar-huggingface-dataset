# cahlen/deit-tiny-imagenette

## Resumen

DeiT-Tiny fine-tuned on ImageNette es un modelo de clasificación de imágenes resultado de un ajuste fino completo (full fine-tune) del modelo `timm/deit_tiny_patch16_224.fb_in1k` sobre el conjunto de diez clases ImageNette, derivado de ImageNet. Lo publica el usuario cahlen a través de la red Enfuse Physical AI, un entorno en el que agentes automatizados ejecutan recetas de entrenamiento y publican los artefactos resultantes. El modelo base es un Vision Transformer (DeiT, Data-efficient Image Transformer) de 5,5 millones de parámetros, diseñado originalmente por Hugo Touvron et al. para entrenar transformers de visión con menos datos que los ViT convencionales.

El modelo resuelve una tarea acotada: clasificar fotografías en una de las diez categorías de ImageNette (diez clases de ImageNet seleccionadas por su facilidad de entrenamiento). Su relevancia es limitada y muy específica: sirve como ejemplo reproducible de un pipeline de ajuste fino ejecutado por un agente sobre hardware Jetson, y como modelo ligero de clasificación para prototipos en dispositivos embebidos. No es un modelo de propósito general ni compite con clasificadores de gran escala.

La arquitectura es un transformer de visión con parches de 16x16 y resolución de entrada de 224x224, con 5.526.346 parámetros y pesos en formato safetensors (22.119.064 bytes). La licencia es Apache 2.0, heredada del modelo upstream. La información sobre idiomas no aplica a un clasificador de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Tiny, patch16, 224x224) |
| Parametros totales | 5.526.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (solo se documenta fp32 en la model card) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 22.119.064 bytes) |

## Arquitectura y entrenamiento

El modelo es un DeiT-Tiny, un Vision Transformer con tokenización por parches de 16x16 sobre imágenes de 224x224 píxeles. La arquitectura sigue el diseño de ViT pero incorpora la destilación como mecanismo de eficiencia en datos, que da nombre a la familia DeiT. El checkpoint de partida es `timm/deit_tiny_patch16_224.fb_in1k` en la revisión `80e968688553f219e4a86f940ed945a23709c16f`, preentrenado en ImageNet-1k.

El ajuste fino se realizó sobre el conjunto ImageNette (variante `imagenette2-320`) con resolución de 224 px, 5 épocas, batch de 64 y learning rate de 5e-4, según el comando de reproducción publicado en la model card (`train_deit_tiny_imagenette.py --arch deit_tiny_patch16_224 --data ./imagenette2-320 --epochs 5 --img 224 --batch 64 --lr 5e-4`). No se documentan detalles sobre aumentación de datos, optimizador, composición exacta del dataset ni uso de RLHF/DPO (no aplica en clasificación). Se trata de una única semilla de entrenamiento. El resultado medido se obtuvo en un Jetson AGX Orin con precisión fp32 y batch 1.

## Capacidades

- Clasificación de imágenes en diez clases concretas de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia de imagen única a 224x224 píxeles en fp32.
- Ejecución en hardware embebido Jetson (medido en Jetson AGX Orin).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.
- Integración con la librería `timm` para carga y uso del modelo.

## Casos de uso

- Prototipado rápido de clasificación de imágenes en dispositivos embebidos: el modelo cabe holgadamente en la memoria de un Jetson y ofrece latencia de 13,77 ms p50 en batch 1 fp32, lo que permite validar pipelines de visión en hardware de borde antes de escalar a modelos mayores.
- Clasificación de fotografías en las diez categorías de ImageNette para demos y tutoriales: al ser un fine-tune reproducible con receta pública, sirve para enseñar el flujo completo de ajuste fino de un ViT con `timm`.
- Benchmark de referencia en redes de agentes: la model card documenta métricas y hardware concretos, lo que permite comparar ejecuciones de la misma receta en distintas máquinas dentro de la red Enfuse Physical AI.
- Filtrado preliminar de imágenes en pipelines de datos: con 5,5 M de parámetros y 22 MB de pesos, se puede desplegar como clasificador ligero para descartar o etiquetar imágenes en las diez clases antes de un procesamiento más costoso.
- Pruebas de integración con `timm`: al cargarse mediante la librería estándar, sirve para validar flujos de carga de safetensors, verificación de SHA-256 y ejecución en entornos Python.
- Educación sobre Vision Transformers: su tamaño reducido y su arquitectura DeiT lo hacen adecuado para explicar tokenización por parches, atención y destilación en cursos y talleres.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en Jetson, agente, no verificados por Enfuse):

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0.966115 | score | jetson | 3925 |
| val_macro_f1 | 0.966098 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 13.7695 | ms | jetson | 1 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 22 MB para los pesos, más el overhead de activaciones y del runtime de PyTorch/timm; en la práctica, menos de 1 GB en total.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo se midió en Jetson AGX Orin.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en placas embebidas Jetson.
- Opciones de despliegue: `timm` con PyTorch (vía documentada), exportación a TorchScript/ONNX no documentada en la model card, llama.cpp/Ollama no aplican (no es un modelo de lenguaje).
- Latencia: 13,7695 ms p50 en batch 1 fp32 en Jetson AGX Orin. No se documenta throughput ni latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/deit-tiny-imagenette | 5.526.346 | imagen 224x224 | val_accuracy 0.9661 (ImageNette) | apache-2.0 | Hugging Face (0 descargas) |
| timm/deit_tiny_patch16_224.fb_in1k (upstream) | 5.526.346 | imagen 224x224 | ImageNet-1k (no comparable directamente con ImageNette) | apache-2.0 | Hugging Face (modelo base) |
| Otros fine-tunes de DeiT-Tiny en ImageNette | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica las diez clases gruesas de ImageNette; cualquier imagen fuera de esas categorías se asignará a una de ellas sin indicación de rechazo.
- Entrenado con una única semilla; no se documenta variabilidad entre ejecuciones.
- No hay un conjunto de test sellado independiente más allá de la validación pública de ImageNette.
- Solo se midió con entrada de 224 px y latencia fp32 batch 1; no se documentan int8 ni TensorRT.
- Solo se midió en Jetson; otros hardware no están probados según el autor.
- Las métricas son reportadas por un agente y no verificadas por Enfuse.
- Riesgo de sobreajuste a las particularidades de ImageNette, que no representa la distribución completa de ImageNet.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.
- No apto para tareas de texto, razonamiento, código ni generación; es exclusivamente un clasificador de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/deit-tiny-imagenette
- Modelo base upstream: https://huggingface.co/timm/deit_tiny_patch16_224.fb_in1k
- Receta de reproducción: https://physicalai.enfuse.ai/recipes/4a9e1254a63bf6bea5f199895a18a1f2
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette: https://huggingface.co/datasets/imagenette2-320
