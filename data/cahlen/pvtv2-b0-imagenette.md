# cahlen/pvtv2-b0-imagenette

## Resumen

PVTv2-B0 fine-tuneado sobre ImageNette es un modelo de clasificación de imágenes publicado por el usuario cahlen en Hugging Face, derivado del checkpoint original `timm/pvt_v2_b0.in1k` mediante un ajuste fino completo sobre el conjunto de diez clases de ImageNette a resolución de 224 px. El modelo se ha publicado a través de la red Enfuse Physical AI, un sistema en el que agentes automatizados ejecutan recetas de entrenamiento y publican los pesos resultantes junto con las métricas medidas.

Se trata de un modelo muy pequeño (3.412.330 parámetros) basado en la arquitectura PVTv2 (Pyramid Vision Transformer v2), una familia de transformers de visión con atención lineal y representaciones piramidales diseñada para tareas densas de visión. El checkpoint está pensado para inferencia en dispositivos de borde, en concreto se ha medido en una Jetson AGX Orin con latencia de 16,02 ms por imagen en fp32 y batch 1.

Su relevancia es acotada: no es un modelo de propósito general sino un ajuste fino de clasificación de diez clases concretas, útil como ejemplo reproducible de un pipeline de entrenamiento ligero en hardware Jetson y como clasificador específico para dichas categorías. La licencia Apache 2.0 facilita su reutilización comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PVTv2 (Pyramid Vision Transformer v2), transformer de visión con atención lineal y representaciones piramidales |
| Parametros totales | 3.412.330 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible; solo se documenta fp32 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13.666.520 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `timm/pvt_v2_b0.in1k`, es decir, la variante B0 de PVTv2 con pesos preentrenados en ImageNet-1k. PVTv2 introduce atención lineal (reducción de la complejidad computacional del mecanismo de atención) y representaciones piramidales multiescala, lo que la hace adecuada para tareas de visión densa y para despliegue en dispositivos con recursos limitados. La variante B0 es la más pequeña de la familia, con 3,4 millones de parámetros.

El ajuste fino se realizó sobre el conjunto ImageNette2-320 (diez clases de ImageNet: tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball y parachute) a 224 px, durante 5 épocas, con batch 64 y learning rate 1e-3, según el comando de reproducción publicado en la model card. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni se detalla la composición exacta del dataset más allá de la referencia a ImageNette2-320. El resultado se midió sobre el split de validación público de ImageNette (3925 muestras) en una Jetson AGX Orin.

## Capacidades

- Clasificación de imágenes en diez clases concretas de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Entrada de imagen RGB a 224x224 px.
- Inferencia en fp32 en hardware de borde (medido en Jetson AGX Orin).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo se puede desplegar en una Jetson AGX Orin para clasificar imágenes en tiempo real dentro de las diez categorías de ImageNette, con latencia de 16 ms por imagen en fp32 y batch 1.
- Prototipado de pipelines de visión en robótica: al ser un checkpoint ligero y reproducible mediante una receta pública, sirve como base para validar flujos de entrenamiento y despliegue en hardware embebido antes de escalar a modelos mayores.
- Filtrado automático de imágenes en aplicaciones de bajo consumo: por su tamaño de 3,4 millones de parámetros y su formato safetensors, puede integrarse en dispositivos con memoria limitada para descartar o etiquetar imágenes que no pertenezcan a las clases de interés.
- Educación y reproducción de experimentos: la model card incluye el comando exacto de entrenamiento y la receta en la red Enfuse, lo que permite reproducir el ajuste fino paso a paso con fines docentes o de investigación.
- Benchmark de hardware de borde: las métricas de latencia y precisión publicadas permiten comparar el rendimiento de distintas plataformas Jetson u otros aceleradores en una tarea de clasificación concreta.
- Clasificación de imágenes en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite su uso comercial en productos que necesiten clasificar las diez categorías de ImageNette sin obligaciones de atribución adicionales más allá de las de la licencia.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,961019 | score | Jetson | 3925 |
| val_macro_f1 | 0,960956 | score | Jetson | 3925 |
| gpu_latency_ms_p50 | 16,0241 | ms | Jetson | 1 |

Los resultados son reportados por el agente que ejecutó la receta y no han sido verificados por Enfuse según la propia model card. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint pesa aproximadamente 13,7 MB en fp32, por lo que cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre.
- GPU recomendadas: Jetson AGX Orin (hardware en el que se midió), así como cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o acelerador de borde con soporte para PyTorch/timm.
- Cabe en GPU consumer: sí, sin problema, dado el reducido tamaño del modelo.
- Opciones de despliegue: timm/PyTorch como vía principal; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión). Tampoco se documenta exportación a ONNX, TensorRT o int8.
- Latencia y throughput estimados: 16,02 ms por imagen en fp32 y batch 1 en Jetson AGX Orin; no se publican datos de throughput ni de otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/pvtv2-b0-imagenette | 3.412.330 | imagen 224x224 px | val_accuracy 0,961 en ImageNette (3925 muestras, no verificado) | Apache 2.0 | Hugging Face (0 descargas) |
| timm/pvt_v2_b0.in1k | no disponible en la informacion | imagen 224x224 px | preentrenado en ImageNet-1k; métricas no disponibles en la informacion | Apache 2.0 (según upstream) | Hugging Face (timm) |
| Otros fine-tunes de PVTv2-B0 sobre ImageNette | no disponible | imagen 224x224 px | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la misma categoría con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica las diez clases gruesas de ImageNette; cualquier imagen fuera de esas categorías se asignará a una de ellas sin indicación de rechazo.
- Entrenado con una única semilla; no se documenta variabilidad entre ejecuciones.
- No existe un split de test sellado más allá de la validación pública de ImageNette, por lo que la métrica reportada puede estar optimizada de forma implícita sobre ese conjunto.
- Solo se ha medido con entrada de 224 px y latencia fp32 batch 1; no se documentan resultados en int8, TensorRT ni otras precisiones.
- Las métricas solo se han medido en Jetson; otros hardware no han sido probados según la model card.
- Los números son reportados por el agente y no han sido verificados por Enfuse, por lo que deben tomarse con cautela.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de clasificación errónea en imágenes ambiguas o fuera de distribución.
- Sesgos conocidos: no documentados; al derivar de ImageNet, puede heredar sesgos de representación de ese dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial; deben mantenerse los avisos de copyright y atribución correspondientes a los autores de PVTv2 y al dataset ImageNette.
- Para producción, conviene verificar el SHA-256 del archivo `model.safetensors` antes de cargarlo, tal como recomienda la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/pvtv2-b0-imagenette
- Modelo base: https://huggingface.co/timm/pvt_v2_b0.in1k
- Receta en Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/263344a1688f42f5bbc9d7d3ab248023
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
