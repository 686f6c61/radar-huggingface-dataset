# Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120

## Resumen

Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120 es una cuantización vectorial de alta fidelidad (denominada WV-v6.4) del modelo Qwen4-35B-A3B de Alibaba Qwen. El objetivo declarado por el autor es conseguir que los pesos activos del modelo (13,60 GiB) residan íntegramente en una GPU de consumo con 16 GB de VRAM, manteniendo la tabla de embeddings N-gram PLE de 20,5 mil millones de parámetros en RAM de CPU mediante mmap. Se trata, por tanto, de un artefacto de compresión más que de un modelo nuevo: no se ha reentrenado el modelo base, sino que se ha aplicado un pipeline de post-training quantization (PTQ) con destilación de logits del profesor BF16.

El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados y 32 expertos activos por token, con un núcleo denso híbrido compuesto por capas GDN (30) y QSA (10), una torre de visión de 27 bloques ViT y una capa MTP nativa para decodificación especulativa. El total de parámetros asciende a 56,82 mil millones, de los cuales 32,21 mil millones corresponden a los expertos enrutados y 20,5 mil millones a la tabla PLE. La relevancia de esta ficha radica en que demuestra una ruta concreta para servir un MoE multimodal de gran tamaño en hardware consumer, algo poco habitual en el ecosistema open source.

La licencia es Apache 2.0 y el repositorio ocupa 41,8 GB. No hay descargas ni likes registrados en el momento de la consulta, y la model card no documenta idiomas soportados ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo denso híbrido (30 capas GDN + 10 capas QSA), 40 capas, 256 expertos enrutados, torre de visión ViT de 27 bloques, capa MTP nativa |
| Parametros totales | 56,82B (32,21B en expertos enrutados + 20,50B en tabla PLE + 0,51B en embed_tokens + núcleo denso y visión) |
| Parametros activos | 32 expertos por token sobre 256 expertos enrutados (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ-4096 (3,3125 bits), VQ8_4COSET (2,25 bits), SWZ8_G32 (8,5 bits), ple_q4_0 (4,5 bits), BF16 sin pérdida para mHC, routers, norms, indexers QSA y embed_tokens; media de 2,68 bpw en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repackeados en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un cuerpo MoE de 40 capas con 256 expertos enrutados y activación top-32, junto con un núcleo denso híbrido que alterna 30 capas GDN y 10 capas QSA. Incluye una torre de visión de 27 bloques ViT con merger, una tabla de embeddings N-gram PLE de 20,5B parámetros distribuida en 128 shards, y una capa MTP nativa de una sola capa para decodificación especulativa. El autor no detalla en la model card el volumen de tokens de preentrenamiento ni la composición del dataset del modelo original.

El proceso de cuantización WV-v6.4 aplica varias técnicas encadenadas: geometría ortogonal exacta sin sobrecoste (FWHT-2048 y FWHT-512, RandSign SplitMix32, permutación de canales Pure-Act-Snake y Hessianos duales RMT MP-DG-Flat), asignación de tiers de expertos por ganancia marginal exacta tipo Knapsack, GPTQ con distancia de Mahalanobis (WV-v6.3), cuantización sub-2-bit BM-SDP y WhH 8×5, MBCD2 sin sincronización y SVD Rank-8 en dominio rotado sobre down_proj. Sobre esa base se ejecuta una co-destilación global end-to-end de una sola etapa (Arm B3 v3-STE) durante 1,00 época con 524K tokens estratificados sin fuga de datos, usando logits Top-128 del profesor BF16 puro y manteniendo congelados mHC, RMSNorm y ple_q4_0. La validación ciega sobre All_Val_32768 (16 × 2048 tokens disjuntos de WT2-Test y C4-Val) reporta una KLD de 0,13385 y una PPL del estudiante de 8,0294 frente a 8,2476 del profesor BF16, con un 84,83% de acuerdo top-1.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagen y texto mediante la torre de visión de 27 bloques ViT incluida en el paquete cuantizado.
- Decodificación especulativa nativa gracias a la capa MTP de una capa, que acelera la generación autoregresiva.
- Capacidad de ejecución con pesos activos 100% en VRAM de 16 GB y tabla PLE en RAM de CPU vía mmap, lo que permite servir el modelo en una GPU consumer.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; debe verificarse contra el modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en una estación de trabajo con GPU de 16 GB: el paquete deja 13,60 GiB de pesos en VRAM y mantiene la tabla PLE en RAM, lo que permite ejecutar el modelo completo sin offloading de pesos activos a disco.
- Prototipado de asistentes multimodales en entornos sin clúster: la torre de visión cuantizada a 8,5 bits permite procesar imágenes junto con texto en una única GPU consumer.
- Investigación en cuantización: el repositorio documenta con precisión las métricas de KLD, PPL y acuerdo top-1 antes y después del ajuste STE, lo que lo convierte en un caso de estudio reproducible para pipelines PTQ sobre MoE.
- Evaluación de decodificación especulativa: la capa MTP nativa incluida permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en el mismo hardware.
- Servicio de inferencia de baja concurrencia: con 13,60 GiB de pesos en VRAM queda margen para KV-cache, adecuado para cargas de un solo usuario o pocos usuarios concurrentes.
- Benchmarking de fidelidad de cuantización: el conjunto de validación All_Val_32768 y las métricas publicadas permiten comparar esta cuantización con otras variantes del mismo modelo base.

## Benchmarks y rendimiento

| Metrica | PTQ WV-v6.4 (antes de Arm B3) | Post Arm B3 v3-STE | Profesor BF16 puro |
|---|---:|---:|---:|
| KLD validación ciega | 0,14658 | 0,13385 | referencia |
| PPL estudiante | 8,3682 | 8,0294 | 8,2476 |
| Delta PPL | +0,1205 | -0,2182 | referencia |
| Acuerdo top-1 | 84,72% | 84,83% | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La verificación de repackeo reporta una brecha de 0,00e+00 KLD entre la versión en memoria y la recargada desde disco, y el smoke check multimodal (vision_swz8 + ple_q4_0 + 40L) pasa con 100 tokens visuales y logits finitos.

## Requisitos de hardware

- VRAM estimada para pesos: 13,60 GiB (100% de los pesos activos residentes en GPU).
- RAM de CPU: aproximadamente 10,73 GiB para la tabla PLE en mmap más 0,95 GiB para embed_tokens en gather pinned.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM; el sufijo SM120 del nombre apunta a arquitecturas Blackwell (compute capability 12.0).
- Cabe en GPU consumer de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 5070 Ti, RTX 5080) siempre que se respete el margen para KV-cache.
- Opciones de despliegue: no especificadas en la model card; el formato safetensors y la dependencia de mmap para PLE sugieren necesidad de un runtime personalizado o adaptación de vLLM/llama.cpp. No se confirma compatibilidad con Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120 | 56,82B totales (32 expertos activos) | no disponible | Apache 2.0 | Hugging Face | Cuantización VQ a 2,68 bpw medios con destilación STE |
| Qwen/Qwen4-35B-A3B (base) | 56,82B totales | no disponible | Apache 2.0 | Hugging Face | Pesos BF16 originales, requiere hardware de mayor capacidad |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo es una cuantización agresiva (2,68 bpw medios en expertos enrutados, con expertos a 2,25 bits); aunque la PPL mejora respecto al profesor en la validación reportada, la fidelidad en tareas generativas complejas puede degradarse.
- La validación se limita a 32.768 tokens de WT2-Test y C4-Val; no hay evaluación en benchmarks estándar ni en tareas de código, matemáticas o razonamiento.
- El sufijo SM120 indica dependencia de arquitecturas Blackwell; no se garantiza funcionamiento en GPUs Ampere o Ada sin adaptación.
- El despliegue requiere gestionar la tabla PLE por mmap desde CPU, lo que añade complejidad de infraestructura y dependencia de un runtime específico no documentado.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles.
- Riesgo de alucinación heredado del modelo base, no cuantificado en la model card.
- El repositorio no registra descargas ni validación comunitaria; el uso en producción requiere verificación independiente.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen4-35B-A3B.
- No se documenta soporte de tool calling ni de agentes; conviene validarlo antes de integrarlo en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
