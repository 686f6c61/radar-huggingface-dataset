# InterpreticAI/GALA-6-W4A16-GPTQ

## Resumen

GALA-6-W4A16-GPTQ es una edición de contexto largo del modelo multimodal Inkling 2 Mini, desarrollada por Thinking Machines Lab y reimplementada por INTERPRETIC AI. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de imagen-texto a texto, cuantizado en W4A16 GPTQ para su despliegue en GPUs de 24 GB. Su principal innovación es la compresión del KV cache de atención completa de 18 KiB a 2,75 KiB por token, una reducción de 6,55x, lo que permite servir contextos de hasta 1.048.576 tokens en una única RTX 3090.

El modelo incorpora un layout de KV propio denominado `pure_mla_512` con cuantización INT4, basado en la línea de trabajo GALA (Global Amortized Latent Attention for KV Cache Compression). Además, incluye un modelo draft DSpark para decodificación especulativa, empaquetado en el fichero `mtp.safetensors`. Los pesos de los expertos enrutados se almacenan en W4A16 GPTQ con tamaño de grupo 128.

Este build es relevante porque demuestra que es posible servir contextos de un millón de tokens con entrada de imagen en hardware de consumo, algo que normalmente requiere GPUs de centro de datos. Sin embargo, su uso está condicionado a un parche de runtime de vLLM de INTERPRETIC AI que aún no se ha publicado, por lo que no es cargable en vLLM estándar, llama.cpp ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención latente `pure_mla_512` y KV cache INT4 |
| Parametros totales | 26.848.441.856 (26,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | W4A16 GPTQ (group size 128) para expertos enrutados; KV cache en INT4; existe variante NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (25 shards, 16,72 GB totales, incluyendo visión; `mtp.safetensors` de 0,64 GB para el draft DSpark) |

## Arquitectura y entrenamiento

GALA-6 se basa en Inkling 2 Mini, un modelo MoE multimodal de Thinking Machines Lab. La reimplementación de INTERPRETIC AI introduce un layout de KV cache propio: cada visita de atención completa almacena un latente de 512 dimensiones (1.024 para dos visitas), cuantizado a INT4. Esto reduce el KV cache por token de 18 KiB a 2,75 KiB, un factor de 6,55x, siguiendo el trabajo GALA sobre compresión de KV cache mediante atención latente global amortizada.

El modelo incluye un draft model DSpark (`mtp.safetensors`) para decodificación especulativa, lo que acelera la generación. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La cuantización W4A16 GPTQ se aplica a los expertos enrutados, mientras que el resto de componentes mantienen mayor precisión.

## Capacidades

- Generación de texto y conversación multi-turno con contexto extremadamente largo (hasta 1.048.576 tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo entrada de imágenes junto a texto.
- Recuperación de información en contextos largos (needle retrieval verificado a 57K, 228K y 455K tokens).
- Razonamiento matemático básico (verificado con GSM8K).
- Decodificación especulativa mediante el draft model DSpark para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede ingerir hasta un millón de tokens en una sola pasada, lo que permite procesar libros completos, expedientes o bases de código sin fragmentación, gracias a su ventana de contexto y al KV cache comprimido.
- Procesamiento de imágenes con contexto largo: al aceptar entrada image-text-to-text, puede analizar capturas de pantalla, diagramas o documentos escaneados junto a instrucciones textuales extensas en una misma petición.
- Recuperación de información en corpus masivos: la verificación de needle retrieval a 57K, 228K y 455K tokens lo hace adecuado para sistemas de preguntas y respuestas sobre grandes volúmenes de texto.
- Despliegue en hardware de consumo: al caber en una RTX 3090 de 24 GB con contexto de un millón de tokens, permite prototipar aplicaciones de contexto largo sin GPUs de centro de datos.
- Investigación en compresión de KV cache: sirve como referencia práctica para estudiar el impacto de layouts latentes INT4 en la calidad y el rendimiento.
- Evaluación de decodificación especulativa: el draft DSpark integrado permite medir ganancias de throughput en entornos con contexto largo.
- Atención al cliente con historial extenso: conversaciones multi-turno con contexto muy largo sin perder información previa, aunque requiere el runtime parcheado.

## Benchmarks y rendimiento

Resultados medidos en una RTX 3090 (24 GB, GPU unlock activado, límite de 420 W) con longitud máxima de 1.048.576 tokens y DSpark activado:

| Prueba | Resultado |
|---|---:|
| Pool de KV en GPU | 2.382.484 tokens |
| Needle retrieval a 57K / 228K / 455K tokens | 3/3 |
| GSM8K spot check | 19/20 |

Velocidad con una sola petición y caché fría:

| Tokens de entrada | Procesamiento de prompt | Generación |
|---:|---:|---:|
| 56.967 | 5.724 tokens/s | 146,5 tokens/s |
| 227.607 | 3.853 tokens/s | 72,5 tokens/s |
| 455.175 | 2.739 tokens/s | 46,6 tokens/s |

Los resultados completos de benchmarks de GALA-6 están en la model card de la variante NVFP4. No se han publicado comparaciones con MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,4 GB de pesos (16,72 GB de shards más 0,64 GB del draft), dejando espacio para el KV cache en una GPU de 24 GB.
- GPU recomendada: RTX 3090 (24 GB) validada por el autor; probablemente también RTX 4090 (24 GB) y GPUs profesionales con 24 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 con 24 GB.
- Opciones de despliegue: exclusivamente vLLM con el parche de runtime de INTERPRETIC AI (no publicado). vLLM estándar, HyperInkling, llama.cpp y MLX no pueden cargarlo.
- Latencia y throughput: ver tabla de benchmarks; la generación cae de 146,5 a 46,6 tokens/s al pasar de 57K a 455K tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GALA-6-W4A16-GPTQ | 26,85 mil millones (MoE) | 1.048.576 | Apache 2.0 | Requiere runtime parcheado no publicado |
| Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Disponible en Hugging Face |
| GALA-6-NVFP4 | 26,85 mil millones (MoE) | 1.048.576 | Apache 2.0 | Variante NVFP4 del mismo modelo |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere un parche de runtime de vLLM de INTERPRETIC AI que aún no se ha publicado; sin él, el modelo no es cargable en vLLM estándar, HyperInkling, llama.cpp ni MLX.
- El rendimiento medido corresponde a una única petición con caché fría; el throughput en concurrencia no está documentado.
- Los idiomas soportados no están especificados, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de sesgo.
- La licencia Apache 2.0 está sujeta a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- El GSM8K spot check de 19/20 es una muestra reducida y no constituye una evaluación exhaustiva de razonamiento matemático.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- [Hugging Face: InterpreticAI/GALA-6-W4A16-GPTQ](https://huggingface.co/InterpreticAI/GALA-6-W4A16-GPTQ)
- [Variante NVFP4](https://huggingface.co/InterpreticAI/GALA-6-NVFP4)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Paper GALA: Global Amortized Latent Attention for KV Cache Compression](https://arxiv.org/abs/2612.10105)
- [Política de uso aceptable de Thinking Machines Lab](https://thinkingmachines.ai/model-acceptable-use-policy/)
- [Sitio web de INTERPRETIC AI](https://interpretic.ai)
