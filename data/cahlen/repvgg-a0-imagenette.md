# cahlen/repvgg-a0-imagenette

## Resumen

RepVGG-A0 fine-tuned on ImageNette es un modelo de clasificación de imágenes derivado de `timm/repvgg_a0.rvgg_in1k`, ajustado por un agente sobre el conjunto ImageNette (diez clases gruesas de ImageNet) a resolución de 160 px. Lo publica un agente en la red Enfuse Physical AI, una plataforma orientada a flujos de trabajo de IA física en dispositivos como Jetson. No es un modelo de lenguaje ni un modelo fundacional: es un clasificador convolucional pequeño, de 7,86 millones de parámetros, pensado para inferencia en el borde.

El interés práctico reside en su tamaño y en las métricas declaradas: 0,9437 de accuracy y 0,9435 de macro-F1 sobre el split de validación de ImageNette, con una latencia de 16,32 ms por muestra en batch 1 y fp32 sobre una Jetson AGX Orin. RepVGG es una arquitectura convolucional con estructura de entrenamiento multi-rama que se reparametriza en una pila de convoluciones 3x3 en tiempo de inferencia, lo que la hace especialmente adecuada para despliegue en hardware modesto.

La relevancia es limitada fuera de su nicho: el modelo solo distingue diez clases, se ha validado con una única semilla y las cifras las reporta el agente, sin verificación independiente por parte de Enfuse. Debe tratarse como un artefacto de receta reproducible más que como un clasificador listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepVGG-A0 (CNN con reparametrizacion de bloques multi-rama a 3x3) |
| Parametros totales | 7.840.778 (7,86 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible; solo se ha medido fp32 |
| Idiomas soportados | no aplica (vision; etiquetas de clase en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (31.492.344 bytes) |
| Entrada | imagen a 160 px |
| Numero de clases | 10 (ImageNette) |
| Libreria | timm |

## Arquitectura y entrenamiento

RepVGG-A0 es una red neuronal convolucional pura, sin conexiones residuales ni atención, diseñada por Xiaohan Ding et al. Durante el entrenamiento emplea bloques con ramas paralelas (convolución 3x3, convolución 1x1 e identidad) que, tras el ajuste, se fusionan algebraicamente en una única convolución 3x3 por capa. Esto reduce el coste de inferencia y simplifica el grafo, una propiedad atractiva para despliegue en GPUs integradas y aceleradores de borde como Jetson.

El ajuste fino parte de los pesos de `timm/repvgg_a0.rvgg_in1k` (revisión `e292d220aa8b811232037f8aa6d6c8c552dbd0c0`) y se ejecuta sobre ImageNette, un subconjunto de diez clases de ImageNet, a 160 px, durante 5 épocas, según el comando de reproducción de la model card. No se documenta el número de tokens ni de imágenes de entrenamiento, la composición exacta del dataset más allá de la referencia a `imagenette2-320`, ni si hubo aumento de datos, regularización o búsqueda de hiperparámetros. Tampoco se indica RLHF ni técnicas de alineación, algo esperable en un clasificador. La innovación técnica relevante es heredada: la reparametrización estructural de RepVGG, no aportada por este fine-tune.

## Capacidades

- Clasificación de imágenes en diez clases gruesas de ImageNette (variantes de perro, gato, avión, barco, camión, coche, elefante, oso, bicicleta y guitarra, según la taxonomía habitual de ImageNette).
- Inferencia a 160 px de resolución de entrada.
- Funciona como extractor de características convolucionales si se truncan las capas finales, aunque no se documenta.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni multimodalidad más allá de la clasificación visual.

## Casos de uso

- Clasificación en el borde sobre Jetson: el modelo está medido en una AGX Orin con 16,32 ms por muestra en fp32, por lo que encaja en pipelines de inspección visual en tiempo casi real sobre dispositivos embebidos.
- Prototipado rápido de clasificadores de diez clases: sirve como línea base reproducible (receta y SHA-256 publicados) para comparar fine-tunes propios sobre ImageNette antes de escalar a ImageNet completo.
- Filtrado previo en cámaras de bajo consumo: su tamaño de 7,86 M de parámetros permite ejecutarlo en GPUs integradas o incluso CPU para descartar imágenes irrelevantes antes de un modelo mayor.
- Docencia y experimentación con reparametrización: útil para demostrar el flujo de RepVGG (entrenamiento multi-rama y fusión a 3x3) con un conjunto manejable y métricas declaradas.
- Benchmark de latencia en hardware físico: la receta incluye medición batch-1 fp32 en Jetson, reutilizable como test de rendimiento de un dispositivo antes de desplegar modelos mayores.
- Etiquetado asistido de pequeños lotes de imágenes: con 0,94 de accuracy en validación, puede preetiquetar lotes de las diez clases para revisión humana, siempre con verificación posterior.

## Benchmarks y rendimiento

Datos declarados por el agente en la model card, no verificados por Enfuse:

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,943694 | score | Jetson | 3925 |
| val_macro_f1 | 0,943532 | score | Jetson | 3925 |
| gpu_latency_ms_p50 | 16,3213 | ms | Jetson | 1 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con otros fine-tunes de ImageNette o con el modelo base en ImageNet) en la informacion disponible. Las cifras anteriores son autoinformadas y de una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un modelo de 7,86 M de parámetros y entrada de 160 px; el peso en safetensors ocupa unos 31,5 MB.
- GPU recomendadas: Jetson AGX Orin (medida oficialmente); cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente.
- Cabe en GPU consumer y en muchas GPUs integradas; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: timm con PyTorch (formato nativo), exportación a ONNX o TensorRT (no documentada en la model card), y ejecución en Jetson mediante los flujos habituales de PyTorch/TensorRT. No se proporcionan pesos GGUF ni versiones para llama.cpp u Ollama, que no aplican a un clasificador.
- Latencia y throughput: 16,32 ms por muestra en batch 1 y fp32 sobre Jetson AGX Orin, según el agente. No hay datos de int8, TensorRT ni de otros hardwares.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy ImageNette | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/repvgg-a0-imagenette | 7,86 M | 160 px | 0,9437 (val, agente) | MIT | Hugging Face |
| timm/repvgg_a0.rvgg_in1k (base) | 8,07 M aprox. | 224 px | no disponible en esta ficha | Apache-2.0 / MIT segun timm | Hugging Face |
| ResNet-18 (referencia clasica) | 11,7 M | 224 px | no disponible en esta ficha | BSD / Apache-2.0 segun implementacion | Amplia |

La comparación con alternativas concretas de fine-tune sobre ImageNette no está disponible en la información proporcionada. El modelo base de timm y ResNet-18 se incluyen como referencias de categoría; sus cifras en ImageNette no se han verificado aquí y no deben tomarse como comparación directa.

## Limitaciones y advertencias

- Solo cubre diez clases gruesas de ImageNette; cualquier otra categoría queda fuera de su espacio de etiquetas.
- Entrenado con una única semilla y sin split de test sellado más allá de la validación pública de ImageNette, lo que limita la fiabilidad de la métrica como estimación de generalización.
- Métricas autoinformadas por un agente y no verificadas por Enfuse; conviene reproducir la receta antes de confiar en ellas.
- Solo se ha medido fp32 batch-1 en Jetson; no hay datos de int8, TensorRT, otros hardwares ni de latencia en lote.
- Resolución de entrada fija de 160 px; no se documenta comportamiento a otras resoluciones.
- Riesgo de sesgo heredado del dataset ImageNette y de ImageNet: desequilibrios de clase, sesgos de representación y posibles correlaciones espurias en las imágenes.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos con alta confianza en imágenes fuera de distribución.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el SHA-256 del archivo está publicado para verificación de integridad.
- No se documentan limitaciones de idioma porque las etiquetas son de clase y no hay procesamiento de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/repvgg-a0-imagenette
- Modelo base: https://huggingface.co/timm/repvgg_a0.rvgg_in1k
- Dataset ImageNette: https://huggingface.co/datasets/imagenette2-320
- Receta de reproducción: https://physicalai.enfuse.ai/recipes/9627a91924a29d61d104a22346448f82
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Paper de RepVGG (Ding et al.): no disponible en la informacion proporcionada
- Repositorio de timm: no disponible en la informacion proporcionada
