# BlivionIaG/Qwen3.8-Flash-Next-HI2-3.9bpw

## Resumen

Qwen3.8-Flash-Next-HI2-3.9bpw es una cuantización de 3,9 bits del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario BlivionIaG. Se trata de un checkpoint W4A8 producido con la herramienta hi2 v6.1 (formato `u24_trellis` con escalado por sub-bloques `blk_k = 128`) y orientado al servicio en GPUs AMD RDNA mediante el fork vllm-rdna. El objetivo es reducir el peso del modelo original (335,28 GiB en BF16) hasta 112,94 GiB, un 2,97× menos, manteniendo una fidelidad alta respecto al profesor original.

El modelo base es un transformer disperso de tipo MoE con atención híbrida (atención lineal, QSA sparse attention con indexadores y mezcladores hyper-connection), 48 capas, 512 expertos enrutados por capa con 10 activos por token, torre de visión y cabezas MTP. La cuantización cubre 74.029 tensores lineales lógicos (124,34 B de pesos) y añade 129 tablas de embeddings `int8row`, incluidas las 128 particiones de embeddings n-gram PLE que se sirven en memoria host vía UVA.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (trellis con codebooks y QAD ligero por capas) aplicada a un modelo multimodal grande; por otro, permite evaluar si un checkpoint de ~113 GiB puede desplegarse en hardware AMD de consumo o profesional sin perder calidad apreciable. Los datos de evaluación publicados por el autor muestran una divergencia KL agrupada de 0,1658 nats/token y una tasa de aceptación esperada de tokens del 89,0 % frente al BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención híbrida (atención lineal, QSA sparse attention con indexadores, hyper-connection mixers), torre de visión y cabezas MTP |
| Parámetros totales | 72.116.042.624 (según safetensors del checkpoint cuantizado); el modelo base declara 359.999.963.128 B en safetensors BF16 |
| Parámetros activos | 10 expertos enrutados por token sobre 512 por capa (48 capas); total de parámetros activos no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8: pesos en 3,9343 bpw efectivos (`u24_trellis`, mezcla `u24_p4sum_k3p25` 56,67 %, `u24_p3sum_k3p75` 36,43 %, `plain8` 2,85 %, `u24_p4sum_f3` 2,71 %, `u24_tri_f2_k4p25_d2` 1,34 %); activaciones INT8 simétricas por token (`pertok_sym_int8`); embeddings en `int8row` a 8,006–8,100 bpw |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | safetensors (31 shards, 121,27 GB), librería vllm |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE multimodal con 48 capas y 512 expertos enrutados por capa, de los que 10 se activan por token. Incorpora atención lineal, QSA sparse attention con indexadores dedicados, shared experts, mezcladores hyper-connection, proyecciones de estado conv/GDN, torre de visión y cabezas MTP (multi-token prediction). El checkpoint cuantizado conserva 1.132 tensores sin cuantizar (norms, routers, mezcladores, proyecciones de estado, torre de visión y MTP) en `float16`.

La cuantización se realizó con hi2 v6.1 sobre 74.029 tensores lineales lógicos agrupados en 96 stacks MoE. Se aplicó una transformación FWHT-128 en la entrada (`col_seed = 0x12345678`), rotación externa `outer_svh` con `row_seed = 0x9E3779B9` y 24.720 overrides de capa con `rot_in = 128` y `rot_out = 128`. La calibración usó 131.072 tokens balanceados de 6 dominios con perfil `quality`, seguida de un QAD ligero por capas (`a8_pertok_rfs_act`, 64 secuencias × 4 pasos, batch 8, 4 secuencias de validación), con mejora reportada en las 48 capas. Los pesos se empaquetaron con codebooks `u24_trellis`, redondeo `gptaq_a8` y tiles de 16×16. No se dispone de información sobre el dataset de preentrenamiento del modelo base ni sobre etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en formato `image-text-to-text` y `text-generation`.
- Procesamiento de imagen y texto conjuntamente (torre de visión incluida en el checkpoint).
- Razonamiento y resolución de problemas en dominios evaluados por el autor: `chat_reasoning`, `deep_research`, `agentic_coding`, `tool_use`, `long_tail` y `wikitext2`.
- Generación de código en contextos agénticos (`agentic_coding`).
- Uso de herramientas y function calling (`tool_use`).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.
- Soporte de decodificación especulativa vía cabezas MTP del modelo base (las métricas de aceptación esperada publicadas apuntan a este uso).

## Casos de uso

- Despliegue en GPUs AMD RDNA: el checkpoint está empaquetado específicamente para el fork vllm-rdna, lo que permite servir un modelo multimodal de gran tamaño en hardware AMD sin recurrir a CUDA. Es el caso de uso principal declarado por el autor.
- Atención al cliente multimodal: la torre de visión y el pipeline `image-text-to-text` permiten gestionar conversaciones con capturas, documentos escaneados o imágenes adjuntas, manteniendo contexto multi-turno.
- Asistentes de investigación profunda: el dominio `deep_research` muestra una ratio de perplejidad de 1,0525 frente al BF16, lo que lo hace viable para resumen y síntesis de documentación extensa.
- Generación de código en pipelines agénticos: el dominio `agentic_coding` presenta incluso una perplejidad ligeramente inferior a la del BF16 (ratio 0,99179), por lo que es adecuado para tareas de edición y generación de código con tool calling.
- Automatización de flujos con function calling: el dominio `tool_use` mantiene una ratio de 1,0911 y una aceptación esperada del 89,5 %, suficiente para orquestación de herramientas en producción con validación adicional.
- Inferencia en clústeres con VRAM limitada: al reducir el peso a 112,94 GiB, el modelo puede servirse en configuraciones de 2×80 GB o 4×48 GB, frente a los 335,28 GiB del BF16 original.
- Evaluación comparativa de técnicas de cuantización: el checkpoint incluye informes (`hi2v6_report.json`, `tensor_sha256_manifest.json`) y métricas KLD/JSD que permiten reproducir la comparación con AWQ W4A16.

## Benchmarks y rendimiento

Evaluación end-to-end frente al checkpoint BF16 original sobre 18 ventanas de 2048 tokens (36.846 tokens, 6 dominios), con activaciones INT8 simétricas por token y logits FP32 completos de 248.320 vías:

| Split | Ventanas | KLD vs BF16 (nats/tok) | Desacuerdo Top-1 | Acuerdo Top-5 | Aceptación esperada | PPL (BF16 → HI2) | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| wikitext2 | 3 | 0,250690 | 10,568 % | 98,486 % | 88,447 % | 1,5982 → 1,7435 | 1,09094 |
| chat_reasoning | 3 | 0,045175 | 8,044 % | 99,837 % | 92,809 % | 3,5825 → 3,5748 | 0,99784 |
| agentic_coding | 3 | 0,326910 | 12,848 % | 97,541 % | 87,018 % | 2,5690 → 2,5479 | 0,99179 |
| tool_use | 3 | 0,130757 | 10,796 % | 99,088 % | 89,543 % | 3,3077 → 3,6090 | 1,09110 |
| deep_research | 3 | 0,135841 | 12,115 % | 98,958 % | 88,510 % | 4,9486 → 5,2086 | 1,05253 |
| long_tail | 3 | 0,105330 | 13,369 % | 99,544 % | 87,727 % | 4,1287 → 3,9028 | 0,94528 |
| **Agrupado** | **18** | **0,165784** | **11,290 %** | **98,909 %** | **89,009 %** | **3,1591 → 3,2438** | **1,02681** |

Comparativa de referencia sobre las mismas 18 ventanas:

| Checkpoint | Formato y huella | KLD vs BF16 | JSD | Desacuerdo Top-1 | Acuerdo Top-5 | Aceptación esperada | PPL (ratio) |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-Flash-Next | BF16 (335,28 GiB / 360,00 GB) | 0,000000 | 0,000000 | 0,000 % | 100,000 % | 100,000 % | 3,1591 (1,00000) |
| BlivionIaG/Qwen3.8-Flash-Next-HI2-3.9bpw | HI2 v6.1 W4A8 + int8row PLE (112,94 GiB / 121,27 GB) | 0,165784 | 0,030144 | 11,290 % | 98,909 % | 89,009 % | 3,2438 (1,02681) |
| wtdcode/Qwen3.8-Flash-Next-AWQ-W4A16 | AWQ W4A16 (168,31 GiB / 180,73 GB) | 0,097996 | 0,018205 | 7,713 % | 99,406 % | 92,284 % | 3,1827 (1,00745) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 112,94 GiB (121,27 GB) en safetensors; con overhead de activaciones y caché KV, se recomienda un mínimo de 128 GB de VRAM para servicio en una sola máquina o repartir entre varias GPUs.
- GPUs recomendadas: el autor apunta explícitamente a AMD RDNA mediante vllm-rdna; en el ecosistema AMD, GPUs con 48 GB o más por tarjeta permiten sharding. En NVIDIA, el equivalente sería A100 80 GB o H100 80 GB en configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RX 7900 XTX (24 GB) en una sola tarjeta. Sería necesario sharding en 4–6 GPUs de 24 GB, con las limitaciones de ancho de banda correspondientes.
- Opciones de despliegue: vLLM (librería declarada, con el fork opengfx1030/vllm-rdna para AMD RDNA); llama.cpp, Ollama y TGI no están soportados explícitamente por el formato hi2 v6.1.
- Latencia y throughput: no disponibles. Las 128 particiones PLE se sirven en memoria host vía UVA, lo que añade dependencia del ancho de banda PCIe y del tamaño de la memoria del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Huella |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-Flash-Next (BF16) | 359.999.963.128 B en safetensors | no disponible | safetensors BF16 | qwen-community-1.0 | 335,28 GiB |
| BlivionIaG/Qwen3.8-Flash-Next-HI2-3.9bpw | 72.116.042.624 (checkpoint cuantizado) | no disponible | safetensors hi2 v6.1 W4A8 | qwen-community-1.0 | 112,94 GiB |
| wtdcode/Qwen3.8-Flash-Next-AWQ-W4A16 | no disponible | no disponible | safetensors AWQ W4A16 | no disponible | 168,31 GiB |

Frente al AWQ W4A16, el HI2 3.9bpw ocupa un 32,9 % menos de disco (112,94 GiB frente a 168,31 GiB) pero pierde fidelidad: KLD 0,1658 frente a 0,0980, y desacuerdo Top-1 del 11,29 % frente al 7,71 %. La ventaja del HI2 es el soporte específico para AMD RDNA y el menor footprint; la del AWQ, mayor fidelidad y compatibilidad con el ecosistema CUDA estándar.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: KLD agrupada de 0,1658 nats/token, desacuerdo Top-1 del 11,29 % y ratio de perplejidad de 1,0268 frente al BF16. En `wikitext2` y `tool_use` la perplejidad empeora más del 9 %, lo que puede afectar a tareas de conocimiento factual y de uso de herramientas.
- Licencia `qwen-community-1.0` con etiqueta `license: other`: es imprescindible revisar los términos del modelo base antes de uso comercial. La licencia del checkpoint cuantizado hereda las restricciones del modelo original.
- Hardware restringido: el formato hi2 v6.1 solo está soportado por vllm-rdna según la información del autor. No es portable a llama.cpp, Ollama ni TGI sin conversión adicional.
- Dependencia de memoria host: las 128 particiones PLE (48,28 GiB) se sirven vía UVA, lo que exige RAM del sistema suficiente y añade latencia dependiente del bus PCIe.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni sobre rendimiento en castellano.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en ventanas largas sin verificación empírica.
- Riesgo de alucinación: inherente al modelo base y potencialmente amplificado por la cuantización en dominios de conocimiento factual (ver `wikitext2`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas publicadas.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8K): las únicas métricas disponibles son de divergencia respecto al BF16, no de rendimiento absoluto en tareas.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Qwen3.8-Flash-Next-HI2-3.9bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de la herramienta de cuantización: https://github.com/BlivionIaG/hi2
- Fork de vLLM para AMD RDNA: https://github.com/opengfx1030/vllm-rdna
- Checkpoint de referencia AWQ W4A16: https://huggingface.co/wtdcode/Qwen3.8-Flash-Next-AWQ-W4A16
