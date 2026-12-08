# cahlen/mobilenetv3-large-imagenette

## Resumen

MobileNetV3-Large fine-tuned on ImageNette es un modelo de clasificación de imágenes publicado por el usuario cahlen en Hugging Face, dentro de la red Enfuse Physical AI. Se trata de un ajuste fino completo del modelo `timm/mobilenetv3_large_100.ra_in1k` sobre el conjunto de fotografías ImageNette (diez clases gruesas derivadas de ImageNet) a una resolución de 160 píxeles. El modelo se distribuye en formato safetensors con 4.239.242 parámetros reales según los metadatos del repositorio.

El interés de esta ficha es limitado pero concreto: es un ejemplo de modelo pequeño de visión entrenado y evaluado en hardware edge (Jetson AGX Orin), lo que lo hace relevante para quienes despliegan clasificadores ligeros en dispositivos embebidos. El autor reporta una precisión de validación de 0,968153 y una latencia batch-1 en fp32 de 16,95 ms en Jetson, aunque estos números son reportados por un agente y no verificados por la plataforma.

No debe confundirse con un modelo de propósito general: está restringido a diez clases y su utilidad práctica fuera de ese dominio es nula. Su valor está en servir como referencia reproducible de un pipeline de fine-tuning ligero en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (CNN con bloques invertidos y atención SE) |
| Parametros totales | 4.239.242 (metadatos safetensors); la model card indica 4.214.842 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 160 px) |
| Tipos de cuantizacion | no disponible (solo se reporta fp32; sin int8 ni TensorRT) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16.985.240 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV3-Large, una red convolucional diseñada para eficiencia en dispositivos móviles. Incorpora bloques de convolución invertida con activaciones h-swish y módulos de atención squeeze-and-excitation, además de una búsqueda de arquitectura asistida por plataforma en su diseño original. El modelo base `timm/mobilenetv3_large_100.ra_in1k` fue preentrenado en ImageNet-1k con receta de augmentación RandAugment.

El ajuste fino se realizó sobre ImageNette2-320, un subconjunto de diez clases de ImageNet, a resolución de 160 píxeles durante seis épocas. La model card indica que el mejor epoch fue el último, lo que sugiere un entrenamiento incompleto (under-trained) y margen de mejora con más épocas. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de imágenes. No se especifica el número de tokens ni la composición exacta del dataset más allá de la referencia a ImageNette2-320. El único dato de innovación técnica destacable es la inclusión de un script de reproducción (`train_mobilenetv3_large_imagenette.py`) y la fijación de la revisión del modelo base (`96f46a1c52932f27492dff66c72378eb99b443a7`).

## Capacidades

- Clasificación de imágenes en diez clases gruesas de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia en fp32 a 160 px de resolución de entrada.
- Ejecución en hardware edge (validado en Jetson AGX Orin).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.
- No se documenta soporte de cuantización ni exportación a TensorRT.

## Casos de uso

- Clasificación de residuos o materiales en entornos controlados: si se reentrena con clases adecuadas, el modelo puede integrarse en un pipeline de visión en un Jetson para separar categorías concretas a baja latencia (17 ms por imagen en fp32).
- Prototipado rápido de clasificadores en el borde: sirve como plantilla reproducible (receta y script incluidos) para validar un flujo de fine-tuning completo en hardware embebido antes de escalar a un dataset propio.
- Docencia y experimentación con fine-tuning: el tamaño reducido (4,2 M de parámetros) y la licencia Apache-2.0 permiten usarlo en cursos y talleres sin restricciones de uso comercial.
- Benchmark de referencia en Jetson: útil para comparar latencias de modelos ligeros en AGX Orin con una métrica publicada (16,95 ms p50, batch-1, fp32).
- Detección de categorías visuales en robótica educativa: las diez clases de ImageNette (objetos cotidianos como camión de basura, bomba de gasolina o paracaídas) permiten demostraciones de percepción visual sin necesidad de GPU de datacenter.
- Verificación de pipelines de despliegue: al incluir SHA-256 del archivo de pesos, puede usarse para probar mecanismos de integridad y carga en sistemas de producción edge.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,968153 | score | jetson | 3925 |
| val_macro_f1 | 0,968136 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 16,9496 | ms | jetson | 1 |

Estos resultados son reportados por un agente y no verificados por Enfuse. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,2 M de parámetros, ~17 MB de pesos); en la práctica, el cuello de botella es la memoria del runtime, no el modelo.
- GPU recomendadas: Jetson AGX Orin (único hardware validado); cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU reciente.
- Opciones de despliegue: timm (librería nativa), PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes). Tampoco se documenta exportación a ONNX o TensorRT.
- Latencia y throughput: 16,95 ms p50 batch-1 en fp32 en Jetson AGX Orin; no se reporta throughput agregado ni latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/mobilenetv3-large-imagenette | 4,24 M | imagen 160 px | val_acc 0,968 (ImageNette) | apache-2.0 | Hugging Face |
| timm/mobilenetv3_large_100.ra_in1k | ~5,48 M | imagen 224 px | ImageNet-1k (no comparable directamente) | apache-2.0 | Hugging Face |
| Otros clasificadores ligeros (EfficientNet-B0, ResNet-18) | 5,3 M / 11,7 M | imagen 224 px | no disponible en esta ficha | variable | Hugging Face |

La comparación directa con los alternativos no es posible porque no se han publicado métricas de estos últimos sobre ImageNette en la información disponible. El modelo base difiere en resolución de entrada y conjunto de evaluación.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; cualquier otra categoría queda fuera de su dominio.
- Entrenado con una única semilla; no hay evaluación de robustez ni de varianza entre ejecuciones.
- No existe un split de test sellado más allá de la validación pública de ImageNette, por lo que el 0,968 puede estar optimista.
- Entrenado solo a 160 px y evaluado solo en fp32 batch-1; sin resultados en int8 ni TensorRT.
- El mejor epoch fue el último, lo que indica infraentrenamiento a seis épocas; más épocas podrían mejorar el resultado.
- Solo se ha medido en Jetson; el rendimiento en otras GPUs no está validado.
- Los números son reportados por un agente y no verificados por Enfuse; deben tomarse con cautela.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de clasificación errónea fuera de distribución.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del despliegue recae en el usuario.
- No se documentan sesgos demográficos ni de otro tipo, pero al derivar de ImageNet puede heredar sesgos de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/mobilenetv3-large-imagenette
- Modelo base: https://huggingface.co/timm/mobilenetv3_large_100.ra_in1k
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
- Receta de reproducción: https://physicalai.enfuse.ai/recipes/979bf99ba3731f5378bc79e153c3d3da
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Paper de MobileNetV3 (Howard et al.): no disponible en la información proporcionada
- Repositorio de ImageNette: no disponible en la información proporcionada (el enlace fue eliminado en la model card)
