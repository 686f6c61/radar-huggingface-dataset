# bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit

## Resumen

ThinkingCap-Qwen4-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tuning de Qwen4-35B-A3B (Qwen Team, 2026) desarrollado por bottlecapai. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, disenado para generacion de texto e imagen-texto con un modo de razonamiento eficiente en tokens ("efficient-thinking").

Esta variante concreta esta empaquetada en formato nativo MLX safetensors con cuantizacion afin de 4 bits y un plan de bits por capa: los expertos enrutados `gate_proj` y `up_proj` a 4 bits, `down_proj` a 5 bits, la tabla de embeddings n-gram a 4 bits y el resto de pesos del modelo de lenguaje (atencion, atencion lineal, mezcladores de hiperconexion, experto compartido, gates del router, embeddings de tokens y cabeza de salida) a 8 bits. Los norms y la torre de vision permanecen en BF16.

Es relevante porque ofrece una version cuantizada de un modelo MoE grande que cabe en hardware de Apple Silicon con MLX, manteniendo una fidelidad alta respecto al modelo bf16 de referencia (KL de 0,0318 y 94,9% de acuerdo top-1 en 60 rollouts propios), e incluye la cabeza MTP para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, mezcladores de hiperconexion y torre de vision |
| Parametros totales | 35B (32,2B en expertos enrutados + ~2,8B en capas compartidas) |
| Parametros activos | 3B (usa 8 de 256 expertos enrutados por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine (group size 64) con plan de bits por capa; pesos clave a 8 bits; norms y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, 36,60 GB); tambien disponible en GGUF y otros formatos en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion lineal y mezcladores de hiperconexion, con 35B parametros totales y 3B activos (8 de 256 expertos enrutados por token). ThinkingCap es un fine-tuning de ese modelo base realizado por bottlecapai; la model card de esta variante cuantizada remite a la model card principal para los detalles de entrenamiento, evaluacion y ajustes de muestreo recomendados, que no se incluyen en la informacion disponible.

La cuantizacion MLX 4-bit se genero con `mlx_vlm.convert` (mlx-vlm 0.8.5) usando redondeo al vecino mas cercano sin datos de calibracion, siguiendo el layout de `unsloth/Qwen4-35B-A3B-MLX-4bit`. Se incluye la cabeza MTP actualizada (publicada el 2026-12-07) en BF16 sin cuantizar, como 31 tensores `mtp.*` en el ultimo shard, para runtimes que hacen decodificacion especulativa MTP. Con 2 tokens redactados (`--draft-block-size 3`) la decodificacion es 1,21x mas rapida en razonamiento, 1,22x en codigo y 1,03x en prosa (medido en el build de 8 bits sobre NVIDIA GB10 con backend CUDA de MLX, no en Apple Silicon). La torre de vision MLX esta incluida en los pesos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens ("efficient-thinking").
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision incluida en los pesos.
- Generacion de codigo y resolucion de problemas de ingenieria (la evaluacion de fidelidad usa prompts de SWE, GPQA, tau2 y Terminal-bench).
- Soporte de razonamiento multi-paso y agentes (los rollouts de evaluacion incluyen tau2 y Terminal-bench).
- Decodificacion especulativa MTP mediante la cabeza MTP incluida en BF16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento y resolucion de problemas complejos en local: el modelo puede ejecutarse en Apple Silicon con MLX 4-bit (36,60 GB de checkpoint), lo que permite usar un MoE de 35B en un portatil o estacion Mac con memoria unificada suficiente, con modo de razonamiento eficiente en tokens.
- Asistentes de codigo en IDE locales: la evaluacion incluye prompts de SWE y Terminal-bench; el modelo puede integrarse en flujos de edicion de codigo y tareas de terminal ejecutadas localmente sin depender de la nube.
- Analisis de imagenes y documentos: al tener torre de vision y pipeline image-text-to-text, puede describir imagenes, extraer informacion de capturas o documentos y responder preguntas sobre contenido visual.
- Agentes autonomos multi-paso: los prompts de tau2 (herramientas y agentes) y Terminal-bench sugieren capacidad para tareas agenticas; la decodificacion especulativa MTP acelera la generacion en esos flujos largos.
- Prototipado rapido en Mac: con `mlx-vlm` y el checkpoint de 36,60 GB, un desarrollador puede probar un MoE de 35B en local para experimentos de investigacion sin aprovisionar GPUs.
- Evaluacion y comparacion de cuantizaciones: el repositorio proporciona metricas KL y acuerdo top-1 frente a bf16, util para decidir entre esta version de 4 bits y la de 8 bits segun la tolerancia a perdida de fidelidad.
- Despliegue en entornos con memoria limitada: la cuantizacion 4-bit reduce el peso del checkpoint frente a bf16, permitiendo servir el modelo en hardware con menos memoria que el modelo completo.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al modelo bf16 (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | MLX 4-bit (este repo) | MLX 8-bit |
|---|---:|---:|
| KL de finalizacion (bf16 ∥ archivo) | 0,0318 | 0,0159 |
| Acuerdo top-1 | 94,9% | 96,4% |

Medido sobre 60 rollouts propios de ThinkingCap (prompts de GPQA, SWE, tau2 y Terminal-bench a esfuerzos low, high y xhigh), 14.678 tokens de finalizacion. En el conjunto completo de 358 rollouts (186.347 tokens), el archivo de 8 bits obtiene 0,0162; los GGUF calibrados obtienen Q8_0 0,0135, Q6_K 0,0171, Q4_K_M 0,0213 y Q4_K_XL 0,0205 (comparacion aproximada, con referencia bf16 propia del scorer GGUF).

Una exportacion 4-bit anterior no publicada, con todas las capas a 4 bits, era 2,74 GB mas pequena (33,85 GB) y tenia KL 0,1608 en los mismos 60 rollouts.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 36,60 GB en 7 shards; se necesita memoria unificada o VRAM suficiente para cargar los pesos mas la cache KV. La model card no proporciona una cifra de memoria de inferencia.
- Hardware objetivo: MLX esta disenado para Apple Silicon (Mac con memoria unificada); la model card menciona mediciones en NVIDIA GB10 con backend CUDA de MLX, no en Apple Silicon.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (el tamano de 36,60 GB supera la VRAM de GPUs consumer tipicas de 24 GB).
- Opciones de despliegue: `mlx-vlm` 0.8.5 (probado), con `tiktoken` y `xgrammar` instalados y `--trust-remote-code`; existe un directorio `tokenizer-compat/` con tokenizer estandar de Hugging Face para runtimes que no pueden ejecutar el codigo tiktoken. Para llama.cpp existe el proyector `mmproj-ThinkingCap-Qwen4-35B-A3B-f16.gguf` y repos GGUF hermanos.
- Latencia y throughput: no disponibles para este build; para el build de 8 bits en GB10 con MTP se midio 1,21x de aceleracion en razonamiento, 1,22x en codigo y 1,03x en prosa con 2 tokens redactados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | KL 0,0318, top-1 94,9% vs bf16 | Apache 2.0 | MLX safetensors, 36,60 GB |
| ThinkingCap-Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | KL 0,0159, top-1 96,4% vs bf16 | Apache 2.0 | MLX safetensors |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 35B totales / 3B activos | no disponible | referencia bf16 | Apache 2.0 | safetensors bf16 |
| ThinkingCap-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Q4_K_M KL 0,0213, Q8_0 KL 0,0135 (358 rollouts) | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad frente a bf16: KL de 0,0318 y 94,9% de acuerdo top-1, peor que la version de 8 bits (0,0159 y 96,4%).
- Con decodificacion especulativa MTP, el texto greedy no siempre es identico al obtenido sin MTP.
- El tokenizer raiz es el tiktoken de Qwen 4, que ejecuta codigo incluido en el repositorio; requiere instalar `tiktoken` y `xgrammar` y permitir codigo remoto, lo que implica riesgos de seguridad en entornos de produccion.
- La cuantizacion se hizo con redondeo al vecino mas cercano sin datos de calibracion, no con calibracion.
- Los datos de idiomas soportados no estan disponibles; no se puede garantizar cobertura multilingue.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El rendimiento medido con MTP corresponde al build de 8 bits en NVIDIA GB10 con backend CUDA de MLX, no a este build de 4 bits ni a Apple Silicon.
- Los benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) no se han publicado en la informacion disponible; solo hay metricas de fidelidad de cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es derivado de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud) y se deben respetar las condiciones de la licencia Apache 2.0.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit
- Modelo base (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Build NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Build GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Build RCO GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF
- Build MLX 8-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit
- Build Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Layout de cuantizacion de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Web del autor: https://www.bottlecapai.com/
