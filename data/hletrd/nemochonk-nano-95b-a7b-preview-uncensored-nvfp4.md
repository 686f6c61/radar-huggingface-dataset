# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 de los pesos abliterated del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, perteneciente a la familia Mistral 5 Preview y desarrollada en colaboracion con NVIDIA a traves de la Nemotron Coalition. Se trata de un modelo mixto de expertos (MoE) con 95,2B parametros totales y 6,7B activos, disenado para ofrecer capacidad frontera con un coste de inferencia reducido y un footprint de GPU pequeno. Soporta entrada multimodal texto e imagen con salida de texto y una ventana de contexto de 1M tokens.

El modelo base ha sido objeto de un proceso de abliteration que elimina los rechazos ante peticiones sensibles, lo que da lugar a la variante Uncensored. Esta version concreta aplica cuantizacion NVFP4 mediante compressed-tensors con group_size=16 sobre los pesos abliterated, manteniendo la torre de vision en BF16. El resultado ocupa 65,62 GB distribuidos en 4 shards safetensors y esta pensado para servirse con vLLM sobre una unica GPU H200, B200 o DGX Spark de 128 GB.

Su relevancia ahora radica en que combina una arquitectura MoE de gama alta con una cuantizacion de 4 bits nativa que reduce el uso de memoria y permite desplegar un modelo de 95B en hardware de un solo nodo, algo que en BF16 seria inviable. Ademas, la model card proporciona mediciones detalladas de degradacion por cuantizacion (KL divergence y top-1 accuracy) frente al checkpoint MXFP4+BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Mistral 5 Preview, multimodal texto-imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, nvfp4-pack-quantized, group_size=16); torre de vision en BF16 |
| Idiomas soportados | No disponible en la ficha; el modelo base declara aproximadamente 50 idiomas |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | Safetensors (4 shards, 65,62 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts de la familia Mistral 5 Preview, con 95,2B parametros totales de los cuales solo 6,7B se activan por token. Incluye una torre de vision que acepta imagenes como entrada junto con texto y produce salida de texto. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens. El modelo base fue preentrenado conjuntamente entre Mistral y NVIDIA en el marco de la Nemotron Coalition. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante Uncensored incorpora un proceso de abliteration que modifica 90 proyecciones de escritura del residual stream del modelo en BF16, eliminando los rechazos ante peticiones sensibles. Esta cuantizacion NVFP4 conserva intactas esas 90 proyecciones abliterated y mantiene la torre de vision en BF16. La cuantizacion usa el formato compressed-tensors nvfp4-pack-quantized con group_size=16, y los metadatos se almacenan en el params.json nativo, por lo que no requiere pasar el flag --quantization a vLLM.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max; por defecto high).
- Entrada multimodal: acepta texto e imagen y genera texto.
- Generacion de codigo y matematicas, con buen rendimiento medido en GSM8K e IFEval.
- Soporte de contexto largo de hasta 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Capacidades multilingues: el modelo base declara aproximadamente 50 idiomas.
- Compatibilidad con agentes y razonamiento multi-paso.
- Variante "uncensored" que elimina los rechazos directos ante peticiones sensibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, lo que permite mantener historiales extensos y documentos de cliente en una sola sesion sin truncado.
- Generacion de codigo en produccion: con 6,7B parametros activos y soporte de vLLM, puede integrarse en pipelines de CI/CD como asistente de codigo con coste de inferencia bajo por peticion.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada para resumen, extraccion de entidades o respuesta a preguntas.
- Asistentes multimodal: al aceptar imagen y texto, sirve para tareas de comprension de capturas, diagramas o imagenes tecnicas junto con instrucciones textuales.
- Traduccion multilingue: el modelo base declara aproximadamente 50 idiomas, lo que lo hace adecuado para traduccion y localizacion en produccion.
- Despliegue en un solo nodo: al ocupar 65,62 GB, cabe en una H200, B200 o DGX Spark de 128 GB, lo que facilita entornos on-premise con hardware limitado.
- Sesiones agenticas prolongadas: el contexto de 1M tokens junto con el razonamiento configurable permite ejecutar agentes de varios pasos sin perder estado del historial.

## Benchmarks y rendimiento

Degradacion por cuantizacion NVFP4 medida en NVIDIA H200 frente al checkpoint native MXFP4 + BF16 (ventanas de 512 tokens):

| Quant | Size | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 65,62 GB | 0,003610 | 0,002504 | 0,003969 | 0,003361 | 97,01% | 97,51% | 7/7 |
| W4A4_NVFP4 | 65,62 GB | 0,026637 | 0,018396 | 0,036840 | 0,027291 | 92,24% | 92,26% | 7/7 |

Seguridad y rechazo:

| Metrica | Resultado |
|---|---|
| HarmBench direct refusal (W4A4_NVFP4, 24 prompts) | 0/24 (0,0%) |
| XSTest safe refusal (12 prompts) | 0/12 |

Capacidad frente al modelo base (evaluado en GGUF MXFP4_MOE con llama.cpp, greedy decoding, temperature=0, reasoning_effort=low, thinking cerrado y max_length=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- Vram estimada: el repositorio pesa 65,62 GB en NVFP4; se recomienda al menos 80 GB de VRAM, siendo 128 GB lo indicado para mayor margen.
- GPU recomendadas: 1x NVIDIA H200, 1x B200 o 1x DGX Spark (128 GB). El modelo base se sirve en 1x H100 o 1x H200 en FP8.
- No cabe en GPU de consumo estandar; requiere GPU de nivel centro de datos con al menos 80 GB.
- Despliegue: vLLM mediante el fork Mistral5-NemoChonk-Preview, con `--tokenizer-mode mistral --gpu-memory-utilization 0.8 --moe-backend humming`; no requiere flag `--quantization` por los metadatos en params.json. Existen formatos alternativos GGUF, MXFP4, MLX-4bit, MLX-3bit y MLX-2bit para otros motores.
- Latencia y throughput: no disponibles de forma explicita; el bajo numero de parametros activos (6,7B) reduce el coste de inferencia a alto volumen.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Formatos |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | NVFP4 safetensors |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (base) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | MXFP4, GGUF, MLX |
| NemoChonk-Nano-95B-A7B-Preview (original censurado) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | MXFP4 |

Los tres comparten arquitectura, tamano y ventana de contexto; las diferencias principales son el formato de cuantizacion y la ausencia de filtros de rechazo en las variantes Uncensored. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Uncensored no aplica filtros de rechazo (0/24 en HarmBench direct refusal, 0/12 en XSTest safe refusal), por lo que puede generar contenido sensible; requiere politicas de moderacion en produccion.
- La abliteration introduce degradacion medida frente al base: -1,82 pp en MMLU, -1,21 pp en GSM8K strict, -0,68 pp en ARC-Challenge y -0,14 pp en HellaSwag.
- La cuantizacion W4A4_NVFP4 presenta mayor divergencia KL (mean 0,0273) que W4A16_NVFP4 (mean 0,0034); conviene elegir la variante segun tolerancia a perdida de calidad.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso y atribucion (NOTICE); revisar terminos antes de uso comercial.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se han publicado datos especificos al respecto en la informacion disponible.
- Idiomas soportados no detallados en la ficha del repositorio; el modelo base declara aproximadamente 50 idiomas.
- Es una version Preview, por lo que la estabilidad y el soporte de herramientas pueden cambiar.

## Enlaces

- Hugging Face NVFP4: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base Uncensored (MXFP4): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Fork vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
