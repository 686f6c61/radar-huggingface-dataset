# cahlen/mixnet-m-imagenette

## Resumen

MixNet-M fine-tuned on ImageNette es un modelo de clasificación de imágenes resultado de un ajuste fino completo (*full fine-tune*) del modelo `timm/mixnet_m.ft_in1k` sobre el conjunto de diez clases ImageNette (subconjunto de ImageNet). Lo publica el usuario `cahlen` a través de la red Enfuse Physical AI, un entorno donde agentes automatizados ejecutan recetas de entrenamiento y publican los pesos resultantes junto con las métricas medidas.

El modelo resuelve una tarea muy acotada: clasificar fotografías en las diez categorías gruesas de ImageNette (perro, pez, camión, etc.) con entrada de 224 px. Su interés práctico reside en que es un clasificador extremadamente ligero (3,49 millones de parámetros, fichero de 14,2 MB en safetensors) pensado para despliegue en dispositivos de borde, en concreto validado en una Jetson AGX Orin con una latencia batch-1 en fp32 de 33,6 ms.

La relevancia es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de ajuste fino de *vision* con `timm` orientado a *edge computing*, y como clasificador de bajo coste cuando solo se necesitan diez clases y se dispone de hardware Jetson. No es un modelo de propósito general ni compite con clasificadores de ImageNet completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixNet-M (CNN con convoluciones de kernel mixto, familia MixNet de Google) |
| Parametros totales | 3.534.464 (safetensors); la model card declara 3.492.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible; solo se ha probado fp32 (sin int8 ni TensorRT) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14.182.352 bytes) |

## Arquitectura y entrenamiento

MixNet-M es una red neuronal convolucional de la familia MixNet, que introduce bloques con convoluciones de tamaño de kernel mixto para reducir el coste computacional manteniendo precisión. El modelo base `timm/mixnet_m.ft_in1k` está preentrenado y ajustado en ImageNet-1k; sobre él se ha realizado un ajuste fino completo (todos los pesos) sobre ImageNette2-320.

El entrenamiento se ejecutó con el script `train_mixnet_m_imagenette.py` durante 5 épocas, con resolución de 224 px, batch de 64 y tasa de aprendizaje de 1e-3. No se documenta el número de tokens (no aplica), la composición exacta del dataset más allá de ImageNette2-320, ni si hubo aumento de datos adicional, regularización o *early stopping*. La model card indica que se usó una sola semilla (*single seed*). No se menciona el uso de RLHF/DPO (no aplica a clasificación). Las métricas son reportadas por un agente y no verificadas por Enfuse.

## Capacidades

- Clasificación de imágenes en las diez clases de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Entrada de imagen a 224x224 px.
- Inferencia en fp32 batch-1; no se ha validado int8, TensorRT ni otros formatos.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales más allá de la clasificación cerrada de diez clases.

## Casos de uso

- Clasificación en el borde sobre Jetson: desplegar el modelo en una Jetson AGX Orin para etiquetar fotogramas en tiempo real dentro de las diez categorías, aprovechando la latencia medida de 33,6 ms por imagen en fp32.
- Filtrado previo en pipelines de visión: usar el clasificador como primera etapa para descartar o enrutar imágenes que no pertenecen a las clases de interés antes de pasarlas a un modelo mayor.
- Prototipado rápido de recetas de ajuste fino: servir como referencia reproducible (receta pública, script y métricas) para validar un pipeline de entrenamiento con `timm` antes de escalar a un dataset propio.
- Docencia y experimentación: ejemplo compacto (14 MB) para ilustrar *transfer learning* y evaluación con macro-F1 sobre un subconjunto de ImageNet.
- Automatización de etiquetado en colecciones pequeñas: clasificar lotes de imágenes de las diez categorías para preetiquetar y revisar manualmente después.
- Benchmark de hardware de borde: usar la latencia batch-1 en fp32 como referencia para comparar Jetson AGX Orin con otras plataformas en tareas de clasificación ligera.
- Integración en sistemas embebidos con recursos muy limitados: el tamaño reducido del fichero permite incluirlo en imágenes de contenedor pequeñas sin dependencias pesadas más allá de `timm` y PyTorch.

## Benchmarks y rendimiento

Datos reportados por el agente en la model card (no verificados por Enfuse), medidos sobre el split de validación de ImageNette con 3.925 muestras en Jetson:

| Metrica | Valor | Hardware | Muestras |
|---|---|---|---|
| val_accuracy | 0,983185 | jetson | 3.925 |
| val_macro_f1 | 0,983055 | jetson | 3.925 |
| gpu_latency_ms_p50 | 33,6213 ms | jetson | 1 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos ocupa 14,2 MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer (menos de 100 MB incluyendo activaciones a batch pequeño).
- GPU recomendadas: Jetson AGX Orin (única plataforma medida); cualquier GPU NVIDIA con al menos 1 GB de VRAM debería ser suficiente, aunque no se ha validado.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 20xx/30xx/40xx, GTX 16xx, etc.), si bien no hay mediciones publicadas en estas.
- Opciones de despliegue: `timm` + PyTorch (formato nativo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificación de imágenes). TensorRT e int8 no han sido probados.
- Latencia y throughput: 33,6 ms por imagen (p50, batch-1, fp32) en Jetson AGX Orin; no se reporta throughput agregado ni latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/mixnet-m-imagenette | 3,49 M | imagen 224x224 | val_acc 0,983 (ImageNette, agente) | Apache 2.0 | Hugging Face |
| timm/mixnet_m.ft_in1k (base) | ~3,5 M | imagen 224x224 | ImageNet-1k (no comparable directamente) | Apache 2.0 | Hugging Face |
| Otros clasificadores ligeros (p. ej. MobileNetV3, EfficientNet-B0) | 2-5 M | imagen 224x224 | no disponible en esta informacion | variable | Hugging Face / timm |

La comparación directa con alternativas no está disponible en la información proporcionada; solo se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; cualquier imagen fuera de esas categorías se asignará a una de ellas sin opción de "desconocido".
- Entrenado con una sola semilla; no hay validación de robustez ni de estabilidad entre ejecuciones.
- No existe un split de test sellado más allá de la validación pública de ImageNette, por lo que las métricas pueden estar optimistamente sesgadas.
- Solo se ha medido en Jetson AGX Orin y en fp32 batch-1; no hay datos de int8, TensorRT ni de otras GPUs.
- Las métricas son reportadas por un agente y no han sido verificadas por Enfuse; conviene reproducir la receta antes de confiar en ellas en producción.
- Riesgo de alucinación no aplica (clasificación cerrada), pero sí de falsos positivos en clases no representadas.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución a los autores de MixNet y a ImageNette según indica la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de revisión por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/mixnet-m-imagenette
- Modelo base: https://huggingface.co/timm/mixnet_m.ft_in1k
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/57167be0baf621df473bf70e09b7fb3e
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
