# cahlen/fasternet-t0-imagenette

## Resumen

FasterNet-T0 fine-tuned on ImageNette es un modelo de clasificación de imágenes derivado de `timm/fasternet_t0.in1k`, ajustado por un agente en la red Enfuse Physical AI sobre el conjunto de diez clases ImageNette (derivado de ImageNet) a una resolución de 160 px. El modelo resuelve la tarea concreta de clasificar fotografías en esas diez categorías gruesas con un coste computacional muy reducido, lo que lo hace apto para despliegue en dispositivos de borde como la Jetson AGX Orin.

La arquitectura subyacente es FasterNet, una red neuronal convolucional (CNN) diseñada por Jierun Chen et al. que introduce la operación PConv (partial convolution) para reducir el coste de memoria y el número de accesos a memoria, manteniendo una velocidad de inferencia superior a la de otras CNN de tamaño comparable. El modelo tiene 2.646.990 parámetros totales según los pesos en safetensors (la model card indica 2.637.310, una discrepancia menor probablemente atribuible a cómo se cuentan los buffers), y el repositorio ocupa menos de 0,1 GB.

Es relevante ahora porque ejemplifica un flujo de trabajo de "receta reproducible" en el que un agente entrena, evalúa y publica un modelo de visión de bajo coste con métricas declaradas explícitamente y un comando de reproducción. Su utilidad práctica es acotada: clasificación de diez clases, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN FasterNet (partial convolution, PConv) |
| Parametros totales | 2.646.990 (safetensors); la model card indica 2.637.310 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 160 px) |
| Tipos de cuantizacion | no disponible; solo se reporta fp32 batch-1 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10.601.384 bytes) |

## Arquitectura y entrenamiento

FasterNet es una red convolucional pura (no transformer, no SSM) que sustituye parte de las convoluciones estándar por PConv, una operación que aplica la convolución solo sobre un subconjunto de canales y deja el resto intactos, reduciendo las operaciones de memoria (FLOPs efectivos y accesos a memoria) sin degradar la precisión de forma significativa. El modelo base `fasternet_t0.in1k` fue preentrenado en ImageNet-1k por el equipo de timm; esta variante es un ajuste fino completo (full fine-tune) sobre ImageNette, el subconjunto de diez clases de ImageNet, a resolución de 160 px.

El entrenamiento se realizó con un único seed y se evaluó sobre el split de validación público de ImageNette (3.925 muestras). No hay información sobre el número de épocas, la composición exacta del dataset más allá de ImageNette, ni sobre el uso de RLHF/DPO (no aplica a un clasificador de imágenes). La model card indica que los resultados son "agent-reported" y no verificados por Enfuse; el flujo de reproducción se documenta en una receta con comandos concretos (`python3 train_fasternet_t0_imagenette.py --data ./imagenette2-320`).

## Capacidades

- Clasificación de imágenes en diez clases gruesas de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia de baja latencia en hardware de borde (Jetson AGX Orin, batch-1 fp32).
- Entrada de imagen a 160 px (según la model card).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Clasificación en el borde para robótica o IoT: el modelo cabe en una Jetson AGX Orin con latencia de ~10 ms por imagen en fp32 batch-1, adecuado para bucles de percepción que necesitan decidir entre diez categorías a alta frecuencia.
- Filtrado rápido de imágenes en pipelines de datos: usar el clasificador como primera etapa para descartar o etiquetar imágenes en diez clases antes de un modelo más pesado, reduciendo coste computacional.
- Prototipado de recetas reproducibles: sirve como ejemplo de flujo agente-entrena-publica con métricas declaradas y comando de reproducción, útil para equipos que quieran montar su propio pipeline de fine-tuning en timm.
- Docencia y experimentación con CNN ligeras: con menos de 3 M de parámetros y licencia Apache-2.0, es un punto de partida barato para estudiar PConv y ajuste fino en datasets pequeños.
- Clasificación de imágenes en entornos con restricciones de memoria: el tamaño del repo (<0,1 GB) y los 2,6 M de parámetros permiten cargarlo en dispositivos con poca RAM/VRAM.
- Benchmark de latencia en Jetson: útil como referencia de latencia fp32 batch-1 (~10,07 ms p50) para comparar con variantes cuantizadas o con TensorRT en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,972484 | score | jetson | 3925 |
| val_macro_f1 | 0,972321 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 10,0716 | ms | jetson | 1 |

Los resultados son declarados por el agente y no verificados por Enfuse. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (2,6 M de parámetros más activaciones a 160 px); no se reporta cifra exacta.
- GPU recomendadas: Jetson AGX Orin (medido); cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM; también en CPU.
- Opciones de despliegue: timm (carga directa con `timm.create_model`), PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: ~10,07 ms p50 en Jetson AGX Orin, fp32, batch-1; no se reportan datos de throughput ni de int8/TensorRT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| cahlen/fasternet-t0-imagenette | ~2,65 M | imagen 160 px | apache-2.0 | Hugging Face |
| timm/fasternet_t0.in1k (base) | ~2,6 M | imagen 224 px (ImageNet-1k) | apache-2.0 | Hugging Face |
| Otras CNN ligeras tipo MobileNetV3-Small | ~2,5 M | imagen variable | variable | Hugging Face / timm |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad. El modelo base `timm/fasternet_t0.in1k` es la alternativa natural para clasificación general en 1000 clases, mientras que esta variante está especializada en diez clases.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; no generaliza a otras categorías.
- Entrenado con un único seed y sin split de test sellado más allá de la validación pública de ImageNette.
- Solo se midió a 160 px y en fp32 batch-1; no hay datos de int8, TensorRT ni de otras resoluciones.
- Solo se evaluó en Jetson; otros hardware no están probados según la model card.
- Los números son declarados por el agente y no verificados por Enfuse; deben tratarse como indicativos hasta su reproducción.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del dataset ImageNette y del modelo base antes de producción.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificación errónea fuera de la distribución de ImageNette.
- No hay información sobre sesgos del dataset más allá de los inherentes a ImageNette/ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/fasternet-t0-imagenette
- Modelo base: https://huggingface.co/timm/fasternet_t0.in1k
- Receta de reproducción: https://physicalai.enfuse.ai/recipes/736930250faab571d3dbd6a7ff2357ba
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette: https://huggingface.co/datasets/imagenette2-320
