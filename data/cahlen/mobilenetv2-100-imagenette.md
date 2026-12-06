# cahlen/mobilenetv2-100-imagenette

## Resumen

MobileNetV2-1.0 fine-tuneado sobre ImageNette es un clasificador de imágenes ligero publicado por el usuario cahlen a través de la red Enfuse Physical AI. Se trata de un ajuste fino completo del modelo base `timm/mobilenetv2_100.ra_in1k` sobre el conjunto de diez clases de ImageNette (subconjunto de Imagenette2-320), orientado a despliegue en dispositivos de borde como la Jetson AGX Orin. El modelo resuelve el problema de clasificación de imágenes de grano grueso con un coste computacional mínimo, siendo adecuado para prototipado rápido y pipelines de visión en hardware embebido.

La arquitectura es una MobileNetV2 estándar con factor de anchura 1.0, preentrenada con recetas de aumento de datos de `timm` (ra_in1k) y posteriormente ajustada a 160 píxeles de entrada. El modelo tiene 2.236.682 parámetros según la model card (2.270.794 según los metadatos de safetensors), lo que lo sitúa en la categoría de modelos ultra-ligeros. Su relevancia actual radica en que demuestra un flujo de trabajo reproducible y medido en hardware Jetson, con métricas de validación reportadas por un agente (no verificadas por Enfuse).

El contexto de este modelo es limitado: solo clasifica diez clases de ImageNette, fue entrenado con una única semilla y no dispone de partición de test sellada más allá de la validación pública. No obstante, su licencia Apache 2.0 y su formato safetensors lo hacen directamente utilizable en producción con `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (factor de anchura 1.0), CNN con bloques residuales invertidos y conexiones lineales de cuello de botella |
| Parametros totales | 2.236.682 (model card) / 2.270.794 (safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 160x160 px) |
| Tipos de cuantizacion | no disponible (solo se reporta fp32 en la model card) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (9.111.376 bytes) |

## Arquitectura y entrenamiento

MobileNetV2 es una red neuronal convolucional diseñada para eficiencia computacional en dispositivos móviles y embebidos. Introduce bloques residuales invertidos con conexiones lineales de cuello de botella, que reducen el coste de memoria y cómputo frente a convoluciones estándar. El modelo base `timm/mobilenetv2_100.ra_in1k` fue preentrenado en ImageNet-1k con recetas de aumento de datos de `timm` (ra_in1k), y este fine-tune parte de esa revisión `5afa12513b048c79b9147a5d210e9bdc50035481`.

El ajuste fino se realizó sobre el conjunto ImageNette a 160 píxeles de resolución, con las diez clases de ImageNette (que corresponden a subconjuntos de clases de ImageNet). No se especifican en la información disponible el número de épocas, la composición exacta del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplica a un clasificador de imágenes). Tampoco se documentan técnicas de destilación, poda o decodificación especulativa. La model card indica que el entrenamiento se ejecutó mediante un agente en la red Enfuse Physical AI, con una receta reproducible que fija los pasos y el benchmark.

## Capacidades

- Clasificación de imágenes en diez clases de grano grueso correspondientes a ImageNette (tenis, pez, perro, etc., según la taxonomía de ImageNette).
- Entrada de imagen a 160x160 píxeles, con inferencia en fp32.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general (solo clasificación), audio ni otras modalidades.
- Diseñado para despliegue en hardware Jetson (AGX Orin) con latencia batch-1 medida de 14,1821 ms p50 en fp32.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo cabe en una Jetson AGX Orin y permite clasificar fotos en tiempo real con una latencia de aproximadamente 14 ms por imagen en fp32, adecuado para prototipos de visión embebida.
- Prototipado rápido de pipelines de visión: al ser un fine-tune reproducible con receta pública, sirve como punto de partida para validar flujos de entrenamiento y evaluación en ImageNette antes de escalar a datasets mayores.
- Educación y demostraciones: su tamaño reducido (2,2 M de parámetros) y licencia Apache 2.0 lo hacen idóneo para talleres y tutoriales sobre fine-tuning con `timm`.
- Clasificación de imágenes de bajo coste en producción: para aplicaciones que solo necesiten distinguir entre las diez clases de ImageNette (por ejemplo, filtrado preliminar de fotos), el modelo ofrece un coste computacional mínimo.
- Benchmark de hardware: la receta incluye una medición de latencia batch-1 en Jetson, por lo que puede usarse como referencia para comparar el rendimiento de distintos dispositivos de borde.
- Integración en pipelines de CI/CD de visión: al estar en formato safetensors y ser cargable con `timm`, se puede incluir en tests automatizados de regresión de modelos de clasificación.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,964586 | score | jetson | 3925 |
| val_macro_f1 | 0,964538 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 14,1821 | ms | jetson | 1 |

Los resultados son reportados por el agente y no verificados por Enfuse. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (2,2 M de parámetros, aproximadamente 9 MB de pesos), aunque no se dispone de una cifra oficial de VRAM.
- GPU recomendadas: Jetson AGX Orin (medido), y por tamaño cualquier GPU consumer moderna (RTX 4090, RTX 3060, etc.) puede ejecutarlo sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU.
- Opciones de despliegue: `timm` (librería nativa), y potencialmente ONNX Runtime o TensorRT si se exporta, aunque la model card indica que no se ha probado int8 ni TensorRT.
- Latencia y throughput estimados: 14,1821 ms p50 en batch-1 fp32 en Jetson AGX Orin; no se reportan datos de throughput ni de otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/mobilenetv2-100-imagenette | 2,2 M | 160x160 px | val_accuracy 0,9646 (ImageNette) | apache-2.0 | Hugging Face |
| timm/mobilenetv2_100.ra_in1k (base) | 2,2 M | 224x224 px | no disponible en la información | apache-2.0 | Hugging Face |
| Otros fine-tunes de MobileNetV2 en ImageNette | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de datos de terceros.

## Limitaciones y advertencias

- Solo clasifica las diez clases de ImageNette; no generaliza a otras categorías.
- Entrenado con una única semilla, lo que limita la robustez estadística de las métricas.
- No hay partición de test sellada más allá de la validación pública de ImageNette, por lo que el riesgo de sobreajuste a la validación no puede descartarse.
- Solo se ha medido a 160 px y fp32 batch-1; no se han probado int8 ni TensorRT, por lo que el rendimiento en producción con cuantización es desconocido.
- Las métricas son reportadas por un agente y no verificadas por Enfuse; deben tomarse con cautela.
- Solo se ha medido en Jetson AGX Orin; otros hardware no están probados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo.
- Riesgo de sesgos y alucinación no aplica en el sentido habitual (no genera texto), pero puede fallar en clases ambiguas o imágenes fuera de distribución.

## Enlaces

- [Hugging Face: cahlen/mobilenetv2-100-imagenette](https://huggingface.co/cahlen/mobilenetv2-100-imagenette)
- [Receta Enfuse Physical AI](https://physicalai.enfuse.ai/recipes/66d05a8896aa98a910c2c0b819a32eb9)
- [Modelo base: timm/mobilenetv2_100.ra_in1k](https://huggingface.co/timm/mobilenetv2_100.ra_in1k)
- [Dataset: imagenette2-320](https://huggingface.co/datasets/imagenette2-320)
- [Enfuse Physical AI](https://physicalai.enfuse.ai)
