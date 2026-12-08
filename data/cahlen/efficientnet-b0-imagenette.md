# cahlen/efficientnet-b0-imagenette

## Resumen

EfficientNet-B0 fine-tuned on ImageNette es un modelo de clasificación de imágenes publicado por el usuario cahlen en Hugging Face, generado de forma automatizada por un agente dentro de la red Enfuse Physical AI. Se trata de un ajuste fino completo (full fine-tune) del modelo `timm/efficientnet_b0.ra_in1k`, un EfficientNet-B0 preentrenado con RandAugment sobre ImageNet-1k, reentrenado sobre el conjunto de diez clases de ImageNette a resolución de 160 píxeles.

El modelo resuelve una tarea muy acotada: clasificar fotografías en las diez categorías gruesas de ImageNette (una versión reducida de ImageNet). Con 4,06 millones de parámetros y un peso de safetensors de 16,3 MB, está pensado para despliegue en dispositivos de borde, concretamente en una Jetson AGX Orin, donde el autor reporta una latencia batch-1 en fp32 de 21,4 ms y una precisión de validación de 0,9694.

Su relevancia es limitada y muy específica: sirve como ejemplo reproducible de un pipeline de fine-tuning automatizado por agentes y como clasificador ligero de diez clases para prototipos en hardware Jetson. No es un modelo de propósito general ni compite con clasificadores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN con compound scaling, bloques MBConv) |
| Parametros totales | 4.062.374 (safetensors); la model card indica 4.020.358 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 160 px) |
| Tipos de cuantizacion | no disponible (solo se reporta fp32; sin int8 ni TensorRT) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16.282.584 bytes) |

## Arquitectura y entrenamiento

La arquitectura es EfficientNet-B0, una red neuronal convolucional que aplica escalado compuesto (compound scaling) de profundidad, anchura y resolución, con bloques MBConv y conexiones residuales. El modelo parte de los pesos de `timm/efficientnet_b0.ra_in1k` (revisión `1b5383e5f79cc0f7fc067e372f8f26a5fa73f26a`), preentrenado en ImageNet-1k con RandAugment, y se somete a un ajuste fino completo sobre el dataset ImageNette2-320, reduciendo la resolución de entrada a 160 píxeles.

El entrenamiento se realizó con una única semilla y el autor no detalla el número de épocas, la composición exacta del dataset más allá de las diez clases de ImageNette, ni si hubo aumento de datos adicional. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de imágenes. La innovación destacable no está en la arquitectura, sino en el proceso: la receta está publicada y es reproducible mediante un agente en la red Enfuse Physical AI, con el comando `python3 train_efficientnet_b0_imagenette.py --data ./imagenette2-320`.

## Capacidades

- Clasificación de imágenes en las diez clases de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia en fp32 a 160 px de resolución de entrada.
- Despliegue en hardware de borde tipo Jetson AGX Orin.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en prototipos de robótica de borde: el modelo cabe en 16 MB y se ejecuta en una Jetson AGX Orin con 21,4 ms de latencia batch-1, lo que permite clasificar fotogramas en tiempo casi real en un robot o dron con recursos limitados.
- Filtrado previo en pipelines de visión: usar el clasificador para descartar o etiquetar imágenes de diez categorías concretas antes de pasarlas a un modelo mayor, reduciendo coste computacional.
- Demostración reproducible de fine-tuning automatizado: sirve para validar el flujo de la red Enfuse Physical AI ejecutando la receta y comparando la precisión reportada (0,9694) con la obtenida en hardware propio.
- Docencia y experimentación con EfficientNet: al ser un fine-tune pequeño y con licencia Apache 2.0, es útil para prácticas de transfer learning y evaluación de clasificadores en ImageNette.
- Benchmark de latencia en dispositivos Jetson: el modelo y su medición de latencia permiten comparar el rendimiento de distintas versiones de JetPack o configuraciones de inferencia en el mismo hardware.
- Clasificador auxiliar en aplicaciones de inventario o inspección visual: para las diez categorías cubiertas, puede integrarse como componente de un sistema mayor de etiquetado automático de imágenes.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,969427 | score | jetson | 3925 |
| val_macro_f1 | 0,969327 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 21,4357 | ms | jetson | 1 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado el tamaño de 16,3 MB de pesos y una entrada de 160 px.
- GPU recomendadas: Jetson AGX Orin (hardware medido por el autor); cualquier GPU con al menos 1 GB de memoria debería ser suficiente, aunque no se han probado otras.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 4090, etc.), aunque no hay mediciones publicadas en ellas.
- Opciones de despliegue: la librería indicada es timm; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes). Tampoco se reporta soporte de TensorRT ni int8.
- Latencia y throughput: 21,4 ms de latencia p50 batch-1 en fp32 sobre Jetson AGX Orin; no se reporta throughput agregado ni latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/efficientnet-b0-imagenette | 4,06 M | 160 px | 10 (ImageNette) | apache-2.0 | Hugging Face |
| timm/efficientnet_b0.ra_in1k | ~5,3 M | 224 px | 1000 (ImageNet-1k) | apache-2.0 | Hugging Face (timm) |
| timm/efficientnet_b0.ra_in1k (fine-tune genérico) | ~5,3 M | 224 px | 1000 | apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría es limitada: el modelo es un fine-tune de diez clases, por lo que no es directamente comparable en precisión con clasificadores de ImageNet-1k. No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre las diez clases gruesas de ImageNette; cualquier imagen fuera de esas categorías se clasificará erróneamente en una de ellas.
- Entrenado con una única semilla; no hay estimación de varianza ni de robustez.
- No existe un conjunto de test sellado más allá de la validación pública de ImageNette, por lo que la precisión reportada puede estar optimizada sobre ese split.
- Solo se midió a 160 px de entrada y en fp32 batch-1; no hay datos de int8, TensorRT ni otras resoluciones.
- Las mediciones se hicieron únicamente en Jetson; el rendimiento en otras GPUs no está probado.
- Los números son reportados por el agente y no verificados por Enfuse; conviene reproducirlos antes de usarlos en producción.
- Posibles sesgos heredados del preentrenamiento en ImageNet-1k y de la composición de ImageNette; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos confiados en clases no representadas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del dataset ImageNette y los términos de la receta.
- El modelo no procesa texto ni otras modalidades; no debe emplearse fuera de la clasificación de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/efficientnet-b0-imagenette
- Modelo base: https://huggingface.co/timm/efficientnet_b0.ra_in1k
- Receta de entrenamiento: https://physicalai.enfuse.ai/recipes/36be2511c9a7d6586c2eaf625f56a7d7
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
