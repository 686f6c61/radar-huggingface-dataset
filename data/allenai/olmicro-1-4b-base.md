# allenai/olmicro-1.4b-base

## Resumen

Olmicro 1.4B Base es un modelo de lenguaje base desarrollado por Ai2 (Allen Institute for AI) como parte de la familia Olmicro, un conjunto controlado de cinco modelos (275M, 450M, 810M, 1.4B y 2.7B parámetros) que comparten arquitectura, mezcla de datos y receta de entrenamiento. El objetivo es ofrecer un banco de pruebas completamente abierto y reproducible para la investigación en modelado del lenguaje, con checkpoints intermedios y código de entrenamiento disponibles.

La arquitectura es híbrida: intercala capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de atención completa en una proporción 4:1, sin codificación posicional. El modelo tiene 1.422.110.720 parámetros totales, una ventana de contexto de 65.536 tokens y se entrenó sobre aproximadamente 2,79 billones de tokens repartidos en tres fases (pretraining, mid-training y extensión de contexto largo).

Es relevante ahora porque combina un diseño eficiente en cómputo (menos FLOPs que modelos comparables de su tamaño) con una apertura total: pesos finales, 327 checkpoints intermedios, estado del optimizador y el código de reproducción. Está pensado para investigadores que necesitan estudiar dinámicas de entrenamiento y arquitecturas híbridas, no como un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + atención completa en proporción 4:1, sin codificación posicional |
| Parametros totales | 1.422.110.720 (1,42B) |
| Parametros activos | No aplica (no es MoE) |
| Parametros no de embedding | 1,29B |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica cuantizaciones oficiales; el repo contiene pesos en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); checkpoints Olmo-core con estado del optimizador en bucket aparte |
| Capas | 20 (16 Gated DeltaNet + 4 atención completa) |
| Hidden size | 1.280 |
| Cabeceras query / key-value | 16 / 8 |
| Dimensión de cabeza | 128 |
| Feed-forward hidden size | 10.240 |
| KV cache por token (16 bits) | 16 KiB |
| Cómputo de entrenamiento (6ND) | 2,2 × 10^22 FLOPs |
| Tokens de entrenamiento (todas las fases) | 2,79T |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido que alterna capas de Gated DeltaNet —un mecanismo de atención lineal con memoria recurrente y compuertas— con capas de atención completa clásica en una proporción 4:1 (16 capas DeltaNet y 4 de atención completa sobre 20 totales). No emplea codificación posicional; la información de orden la aportan los propios mecanismos recurrentes y de atención. La dimensión de cabeza es 128 y el KV cache es de 16 KiB por token en 16 bits, lo que reduce el coste de memoria en contexto largo frente a un transformer denso equivalente.

El entrenamiento se divide en tres fases: pretraining sobre Dolma 3 (2,59T tokens, secuencias de 8.192), mid-training sobre Dolma 3 Dolmino (100B tokens, secuencias de 8.192) y extensión de contexto largo sobre Dolma 3 Longmino (100B tokens, secuencias de 65.536). En total, unos 2,79T tokens, aproximadamente 2.000 tokens por parámetro no de embedding, cerca de 100 veces la cantidad óptima según Chinchilla. Se publican 327 checkpoints intermedios (310 de pretraining, 12 de mid-training y 5 de extensión de contexto), tanto como pesos de Hugging Face como en formato Olmo-core con estado del optimizador y del cargador de datos para reanudar el entrenamiento.

## Capacidades

- Generación de texto en inglés: modelado autoregresivo estándar de próxima palabra.
- Razonamiento y conocimiento general: capacidades de modelo base, sin ajuste por instrucciones ni RLHF.
- Código y matemáticas: cobertura derivada de la mezcla de datos de Dolma 3, sin evaluación específica publicada en la información disponible.
- Contexto largo: ventana de 65.536 tokens gracias a la fase de extensión de contexto.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible (modelo base sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa (requiere ajuste posterior).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas híbridas: comparar el rendimiento de Gated DeltaNet frente a atención completa en tareas controladas, aprovechando que la familia Olmicro comparte receta y permite aislar el efecto de la arquitectura.
- Estudio de dinámicas de entrenamiento: los 327 checkpoints intermedios permiten analizar la evolución de representaciones, pérdida y capacidades a lo largo de 2,79T tokens sin reentrenar.
- Reproducción de experimentos: el código de Olmo-core y el estado completo del optimizador facilitan reanudar el entrenamiento desde cualquier checkpoint y validar resultados publicados.
- Base para fine-tuning supervisado: punto de partida ligero (1,4B) para ajustar a tareas concretas de clasificación, extracción o generación en inglés con coste de cómputo moderado.
- Procesamiento de documentos largos en inglés: la ventana de 64k tokens y el KV cache reducido (16 KiB/token) permiten resumir o analizar contratos, informes o artículos extensos en una sola pasada.
- Evaluación de seguridad y sesgos: la model card incluye evaluaciones de seguridad sobre la suite de Olmo 3 (BBQ, HarmBench, StrongReject, WildJailbreak, WildGuard, XSTest, WMDP) que sirven como línea base para estudiar alineamiento en modelos pequeños.
- Docencia y prototipado: al ser totalmente abierto y de tamaño contenido, es adecuado para cursos de NLP y para experimentos en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el modelo "rinde de forma competitiva con modelos abiertos de tamaño similar usando menos cómputo de entrenamiento", pero remite al paper y a la colección de evaluaciones para cifras concretas, sin incluirlas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2,8-3 GB solo para pesos; con KV cache de 16 KiB por token, un contexto de 64k requiere aproximadamente 1 GB adicional de caché.
- Cuantización: no hay cuantizaciones oficiales publicadas; en GGUF de 4 bits el modelo ocuparía del orden de 0,8-1 GB, aunque requeriría conversión manual y soporte de las capas Gated DeltaNet.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 en contexto corto (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para contexto completo de 64k y lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para contexto moderado.
- Opciones de despliegue: transformers (con `trust_remote_code=True` y `flash-linear-attention` para kernels rápidos), vLLM mediante los plugins de Olmicro, y el repositorio Olmo-core. Sin `flash-linear-attention`, el modelo cae a una ruta PyTorch mucho más lenta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro 1.4B Base | 1,42B | 65.536 | Híbrido Gated DeltaNet + atención (4:1) | Apache 2.0 | Pesos, checkpoints y código abiertos |
| Olmo 2 1B | No disponible en la información | No disponible | Transformer denso | Apache 2.0 (familia Olmo) | Pesos abiertos |
| Qwen2.5 1.5B | 1,5B | 32.768 (versión base estándar) | Transformer denso | Apache 2.0 | Pesos abiertos |
| SmolLM2 1.7B | 1,7B | 8.192 | Transformer denso | Apache 2.0 | Pesos abiertos |

Los datos de los modelos comparables no provienen de la información proporcionada para este modelo y deben verificarse en sus respectivas model cards; se incluyen como referencia de categoría. La ventaja diferencial de Olmicro 1.4B es su contexto de 64k con KV cache reducido y la publicación de checkpoints intermedios con estado del optimizador, algo poco habitual en modelos de este tamaño.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones, RLHF ni DPO: no sigue instrucciones de forma fiable y no debe usarse directamente como asistente.
- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- La model card advierte explícitamente de que las evaluaciones de seguridad son una línea base, no una garantía: los modelos base no están alineados y pueden generar contenido sesgado o dañino.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin ajuste, la veracidad no está calibrada.
- Requiere `trust_remote_code=True` o los plugins de Olmicro para cargarse; sin `flash-linear-attention` el rendimiento cae drásticamente.
- El repo ocupa 930,1 GB debido a los 327 checkpoints en ramas; descargar el modelo completo es costoso en almacenamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineamiento, el despliegue en producción exige fine-tuning y evaluación de seguridad propias.
- No se publican cuantizaciones oficiales, lo que complica el despliegue en entornos con restricciones de memoria sin trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/olmicro-1.4b-base
- Paper: https://allenai.org/papers/olmicro
- Código: https://github.com/allenai/olmicro
- Colección Olmicro: https://huggingface.co/collections/allenai/olmicro-6afa148b120d5e7cae0286e1
- Checkpoints de entrenamiento: https://huggingface.co/buckets/allenai/olmicro-1.4b-base
- Evaluaciones: https://huggingface.co/buckets/allenai/olmicro-evaluations
- Dataset Dolma 3: https://huggingface.co/datasets/allenai/dolma3_mix-6T
- Dataset Dolma 3 Dolmino: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset Dolma 3 Longmino: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
- Modelos hermanos: https://huggingface.co/allenai/olmicro-275m-base, https://huggingface.co/allenai/olmicro-450m-base, https://huggingface.co/allenai/olmicro-810m-base, https://huggingface.co/allenai/olmicro-2.7b-base
