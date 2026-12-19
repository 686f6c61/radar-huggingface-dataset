# mkurman/Inkling-2-Mini-llama-prune-38

## Resumen

Inkling-2-Mini-llama-prune-38 es un checkpoint podado del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicado por el usuario mkurman mediante la herramienta `llama-pruning`. El modelo original es un transformer MoE con arquitectura "looped" (24 capas físicas, de las cuales las capas 6 a 17 se ejecutan tres veces, dando 48 capas lógicas) y un codificador visual ViT de 23 capas. La poda reduce los expertos enrutados de 128 a 80 por capa (-37,5 %), lo que baja el total de parámetros de 26,4B a 17,21B y el tamaño del checkpoint de 19,53 GB a 13,64 GB (-30,1 %).

La innovación principal es que la poda se realiza mediante REAP (Router-weighted Expert Activation Pruning) y corte directo de safetensors, sin dequantización ni requantización: se conservan los formatos nativos NVFP4 (capas 0-19) y MXFP8 (capas 20-23), así como el codificador visual completo (318,3M de parámetros, 422 tensores). Esto permite ejecutar el modelo multimodal en una única GPU de 24 GB, frente a los 32 GB o más que requiere la versión completa.

El modelo está orientado a razonamiento, uso de herramientas y conversación multimodal (imagen + texto), y se sirve con vLLM >= 0.35.0 o con transformers >= 5.23.0. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura looped (24 capas fisicas, capas 6-17 ejecutadas 3 veces = 48 capas logicas) + codificador visual ViT de 23 capas |
| Parametros totales | 17,21B (17.213.043.072); modelo base: 26,4B |
| Parametros activos | ~3,4B por token (top-8 expertos enrutados) |
| Longitud de contexto | No disponible de forma explicita; la configuracion de vLLM del autor usa `--max-model-len 65536` |
| Tipos de cuantizacion | Nativa NVFP4 (capas 0-19) y MXFP8 (capas 20-23); tambien etiquetado como 8-bit / modelopt; transformers dequantiza a BF16 en memoria |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 (con politica de uso aceptable del modelo base) |
| Formato de pesos | safetensors (repo de 13,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con una arquitectura "looped": dispone de 24 capas físicas, pero las capas 6 a 17 se recorren tres veces, lo que da 48 capas lógicas efectivas. Cada capa enruta cada token a los 8 expertos más activos de un banco de expertos. El codificador visual es un ViT de 23 capas con 318,3M de parámetros (422 tensores) y un proyector multimodal que conecta la visión con el decodificador de texto.

La poda se realizó con REAP sobre 40.960 tokens de calibración (80 muestras de 512 tokens, mezcladas de forma uniforme) procedentes del dataset `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k`, que cubre código, matemáticas, razonamiento e inglés. Al pasar por las capas looped se acumularon 122.880 pasos efectivos de token. Cada experto se puntuó por su contribución residual ponderada por el router y se retuvieron los 80 mejores de cada capa (93,42 % de energía REAP media retenida; mínimo del 88,63 % en la peor capa). El corte de `w13_weight`, `w2_weight`, escalas de bloque, `amax` y tensores del router `gate` se hizo directamente sobre el safetensors original (184 tensores cortados), manteniendo sincronizados `config.json` (`n_routed_experts: 80`), `hf_quant_config.json`, `processor_config.json` y `model.safetensors.index.json`. No hubo fine-tuning posterior a la poda.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Razonamiento nativo con modo de pensamiento (el autor recomienda `--reasoning-parser inkling` en vLLM).
- Uso de herramientas y function calling automático (`--enable-auto-tool-choice --tool-call-parser inkling`).
- Capacidad de agente y razonamiento multi-paso, heredada del modelo base.
- Capacidades multilingües (etiquetado como `multilingual`).
- Comprensión de imágenes mediante el codificador visual ViT de 23 capas, conservado íntegro.
- Conversación multi-turno en inglés y otros idiomas.

## Casos de uso

- Asistente multimodal en producción con GPU de 24 GB: el checkpoint cabe en una RTX 4090 o 3090 Ti y puede atender consultas con imagen y texto usando vLLM con KV cache en FP8 y ventanas de hasta 64k tokens.
- Atención al cliente con soporte de imágenes: el modelo puede procesar capturas, documentos escaneados o fotos de producto junto con la consulta de texto, manteniendo conversaciones multi-turno.
- Automatización de agentes con tool calling: integrado en vLLM con el parser de herramientas de Inkling, puede encadenar llamadas a funciones y razonamiento multi-paso en flujos de trabajo automatizados.
- Generación y revisión de código asistida por contexto visual: útil para tareas como explicar diagramas de arquitectura, revisar capturas de errores o analizar interfaces junto a código.
- Razonamiento matemático y técnico: el modo de razonamiento nativo permite resolver problemas paso a paso, con el parser de razonamiento habilitado en el servidor.
- Despliegue en entornos con presupuesto de VRAM ajustado: al reducir el checkpoint un 30,1 % respecto al modelo completo, permite servir el modelo en infraestructura de una sola GPU de 24 GB sin perder la torre de visión.
- Prototipado e investigación en transformers: con `transformers >= 5.23.0` se carga de forma nativa (dequantizando a BF16 en memoria) para experimentación y evaluación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-50 (razonamiento, `max_tokens=1024`) | 91,9 % en 34/37 completados; 68,0 % global | 336-354 tokens/s agregados |
| Energía REAP retenida (24 capas) | 93,42 % media; 88,63 % mínimo | Métrica de la poda, no de calidad |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 13,64 GB en NVFP4/MXFP8; con KV cache en FP8 y `--gpu-memory-utilization 0.94` cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 Ti (24 GB) para inferencia con contexto reducido o KV cache FP8; GPUs de 32 GB o más (A100 40 GB, H100, RTX 5090) permiten KV cache en BF16 por defecto y mayor contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con KV cache FP8 (contexto de 32k-64k según el autor).
- Opciones de despliegue: vLLM >= 0.35.0 (con kernels Humming NVFP4/MXFP8 y `Inkling2LoopForConditionalGeneration`), transformers >= 5.23.0 (dequantiza a BF16 en memoria).
- Latencia y throughput: 336-354 tokens/s agregados en la evaluación MMLU-50 del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-llama-prune-38 (este) | 17,21B totales, ~3,4B activos | Hasta 64k configurado en vLLM | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales, ~3,4B activos | No disponible | Apache 2.0 | Hugging Face |
| mkurman/Inkling-2-Mini-llama-prune-38-text | No disponible (checkpoint de 13,01 GB, sin torre de visión) | No disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dominio de calibración: los expertos se seleccionaron con datos de texto (código, matemáticas, razonamiento e inglés); aunque el codificador visual y el proyector multimodal están intactos, los expertos raros del decodificador de texto no se calibraron específicamente con datos de imágenes.
- Poda zero-shot: no se realizó fine-tuning posterior a la poda, por lo que puede haber degradación en dominios poco representados en la calibración.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad o tasas de alucinación; como todo LLM, puede generar contenido incorrecto.
- Restricciones de licencia: Apache 2.0, pero hereda la política de uso aceptable (Acceptable Use Policy) de thinkingmachines/Inkling-2-Mini, que debe revisarse antes de uso comercial.
- Contexto e idioma: el contexto máximo no está documentado de forma explícita en la model card; el autor recomienda 64k en vLLM con KV cache FP8 en GPU de 24 GB. El soporte multilingüe está etiquetado pero no se detallan los idiomas concretos.
- Dependencias de versión: requiere vLLM >= 0.35.0 o transformers >= 5.23.0; versiones anteriores no cargan el formato `inkling2_loop`.
- El recuento de parámetros del repositorio no está verificado por la plataforma; los datos de tamaño provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/Inkling-2-Mini-llama-prune-38
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante solo texto: https://huggingface.co/mkurman/Inkling-2-Mini-llama-prune-38-text
- Repositorio de la herramienta de poda: https://github.com/MedITSolutionsKurman/llama-pruning
- Dataset de calibración: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
