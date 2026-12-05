# allenai/olmicro-450m-base

## Resumen

Olmicro 450M Base es un modelo de lenguaje base de 454 millones de parámetros desarrollado por el Allen Institute for AI (Ai2). Forma parte de la suite Olmicro, compuesta por cinco modelos base (de 275M a 2,7B parámetros) que comparten una única arquitectura, una única mezcla de datos y una única receta de entrenamiento. El objetivo declarado es servir como banco de pruebas abierto y controlado para la investigación en modelado del lenguaje, con todos los checkpoints intermedios y el código de reproducción disponibles.

La arquitectura es híbrida: intercala capas de Gated DeltaNet y capas de atención completa en una proporción 4:1, sin codificación posicional, con una longitud de contexto de 65.536 tokens. El modelo se preentrena sobre 754.000 millones de tokens de Dolma 3, seguido de 100.000 millones de tokens de mid-training y 100.000 millones de tokens de extensión de contexto largo, hasta un total de 954.000 millones de tokens en todas las etapas.

Su relevancia actual reside en la transparencia: se publican 230 checkpoints intermedios de las tres etapas de entrenamiento, tanto como pesos de Hugging Face como en formato Olmo-core con estado del optimizador, además de la receta completa. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención completa (ratio 4:1), sin codificación posicional |
| Parámetros totales | 454.166.976 (454,2M); 377,1M no de embedding |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantización | No disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); checkpoints Olmo-core con estado del optimizador en bucket aparte |
| Capas | 15 (12 Gated DeltaNet + 3 atención completa) |
| Hidden size | 768 |
| Cabeceras query / key-value | 8 / 8 |
| Dimensión de cabecera | 128 |
| Feed-forward hidden size | 6.144 |
| KV cache por token (16 bits) | 12 KiB |
| Tokens de entrenamiento (todas las etapas) | 954.000 millones |
| Cómputo de entrenamiento (6ND) | 2,2 × 10^21 FLOPs |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer híbrida que alterna capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y capas de atención completa en proporción 4:1: de las 15 capas totales, 12 son Gated DeltaNet y 3 son de atención completa. No utiliza codificación posicional. La dimensión de cabecera es de 128 y el modelo tiene 8 cabeceras de query y 8 de key-value. Esta combinación busca reducir el coste del KV cache y del cómputo en contextos largos manteniendo la capacidad de atención global en capas seleccionadas.

El entrenamiento se divide en tres etapas. El preentrenamiento usa Dolma 3 (754.000 millones de tokens, secuencias de 8.192 tokens), seguido de un mid-training con Dolma 3 Dolmino (100.000 millones de tokens, secuencias de 8.192) y una extensión de contexto largo con Dolma 3 Longmino (100.000 millones de tokens, secuencias de 65.536). En total, 954.000 millones de tokens, aproximadamente 2.000 tokens por parámetro no de embedding, unas 100 veces la cantidad óptima según Chinchilla. La model card indica que el modelo rinde de forma competitiva con modelos abiertos de tamaño similar usando menos cómputo de entrenamiento que la mayoría. No se menciona RLHF ni DPO: es un modelo base sin ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en inglés, como modelo base sin ajuste de instrucciones.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre Dolma 3.
- Procesamiento de contextos largos de hasta 65.536 tokens gracias a la etapa de extensión de contexto.
- Eficiencia en inferencia de contexto largo por el bajo coste de KV cache (12 KiB por token en 16 bits) y las capas de atención lineal.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso específico.
- Capacidades multilingües limitadas al inglés según la model card.
- No dispone de modo thinking, visión ni audio.
- Sirve como base para experimentación en investigación: checkpoints intermedios y receta reproducible.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo permite estudiar el comportamiento de la intercalación Gated DeltaNet/atención completa con checkpoints intermedios de las tres etapas, algo poco habitual en modelos abiertos.
- Experimentos de escalado controlado: al compartir arquitectura, datos y receta con las otras cuatro tallas de la suite, permite aislar el efecto del tamaño de parámetros en el rendimiento.
- Fine-tuning para tareas concretas en inglés: con 454M de parámetros y licencia Apache 2.0, es viable ajustarlo en una sola GPU para clasificación, extracción o generación de dominio específico.
- Procesamiento de documentos largos: la ventana de 65.536 tokens y el bajo KV cache permiten resumir o analizar documentos extensos en una sola pasada.
- Evaluación de técnicas de cuantización y despliegue: su tamaño reducido lo hace adecuado para probar pipelines con llama.cpp, vLLM u Ollama antes de escalar a modelos mayores.
- Estudio de seguridad y sesgos en modelos base: la model card publica evaluaciones de seguridad (BBQ, HarmBench, StrongReject, entre otras) que sirven como línea base para investigación posterior.
- Reproducción de entrenamiento: los checkpoints Olmo-core con estado del optimizador y el código permiten reanudar o reproducir el entrenamiento, útil para docencia e investigación en sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones de seguridad del modelo final sobre un subconjunto de la suite de seguridad de Olmo 3 (BBQ, Do-Anything-Now, HarmBench, StrongReject, WildJailbreak, WildGuard, XSTest y WMDP), con puntuaciones de 0 a 100 donde mayor es mejor, pero no se incluyen los valores numéricos en el texto proporcionado. Las evaluaciones completas se enlazan en el bucket `allenai/olmicro-evaluations`. Tampoco se ofrecen resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,9 GB solo para pesos (454M × 2 bytes), más activaciones y KV cache.
- KV cache: 12 KiB por token en 16 bits; para 65.536 tokens de contexto completo, unos 768 MiB adicionales.
- Cabe holgadamente en cualquier GPU de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs con 4-6 GB si se cuantiza.
- GPU recomendadas para producción: A100, H100 o L40S para servir muchas peticiones concurrentes; RTX 4090 para desarrollo y pruebas.
- Despliegue con transformers (requiere `torch==2.11.0`, `transformers>=5.12,<5.16` y `flash-linear-attention==0.5.2` para los kernels rápidos de Gated DeltaNet).
- Soporte de vLLM mediante los plugins del repositorio de código; también permite cargar sin `trust_remote_code`.
- Sin `flash-linear-attention`, el modelo recurre a una ruta PyTorch mucho más lenta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro 450M Base | 454,2M | 65.536 | Híbrida Gated DeltaNet + atención (4:1) | Apache 2.0 | Hugging Face, checkpoints intermedios |
| Olmicro 275M Base | 275,5M | 65.536 | Híbrida Gated DeltaNet + atención (4:1) | Apache 2.0 | Hugging Face, checkpoints intermedios |
| Olmicro 810M Base | 810,4M | 65.536 | Híbrida Gated DeltaNet + atención (4:1) | Apache 2.0 | Hugging Face, checkpoints intermedios |
| Olmicro 1.4B Base | 1,42B | 65.536 | Híbrida Gated DeltaNet + atención (4:1) | Apache 2.0 | Hugging Face, checkpoints intermedios |

La comparativa natural es con las otras tallas de la propia suite Olmicro, que comparten arquitectura, datos y receta, por lo que el 450M se sitúa entre el 275M y el 810M en coste y capacidad. No se dispone de datos de rendimiento para comparar numéricamente con modelos de otras familias de tamaño similar; esa información no está disponible.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de preferencias: no está diseñado para seguir instrucciones ni para uso conversacional directo sin fine-tuning.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- La model card advierte explícitamente de que las evaluaciones de seguridad son una línea base y no una señal de que el modelo sea seguro para desplegar; no hay ajuste de seguridad.
- Sesgos sociales medidos con BBQ como parte de la suite de seguridad, sin valores numéricos en la información disponible; se esperan sesgos derivados de los datos de preentrenamiento.
- Requiere `trust_remote_code` y dependencias específicas (`flash-linear-attention`), lo que añade complejidad de despliegue; sin esos kernels la inferencia es mucho más lenta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base sin ajuste no es apto por sí mismo para aplicaciones de producción orientadas al usuario.
- El tamaño del repositorio (208,9 GB) se debe a los 230 checkpoints intermedios; conviene descargar solo la revisión necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/olmicro-450m-base
- Paper: https://allenai.org/papers/olmicro
- Código: https://github.com/allenai/olmicro
- Colección Olmicro: https://huggingface.co/collections/allenai/olmicro-6afa148b120d5e7cae0286e1
- Checkpoints de entrenamiento: https://huggingface.co/buckets/allenai/olmicro-450m-base
- Evaluaciones: https://huggingface.co/buckets/allenai/olmicro-evaluations
- Dataset Dolma 3: https://huggingface.co/datasets/allenai/dolma3_mix-6T
- Dataset Dolma 3 Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset Dolma 3 Longmino: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
