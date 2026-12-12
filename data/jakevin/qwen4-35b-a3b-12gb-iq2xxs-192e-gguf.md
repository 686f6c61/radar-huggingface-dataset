# Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF

## Resumen

Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF es una cuantización extrema del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Jakevin. El objetivo es empaquetar un modelo de arquitectura MoE con 47.459.759.232 parámetros totales en un único fichero GGUF de 11,03 GB (10,27 GiB), de forma que todos los pesos —incluida la tabla PLE de n-gramas de 20B en Q1_0— quepan en una GPU de 12 GB de VRAM sin offload a CPU.

Para lograrlo, el autor aplica una poda de expertos del 25 % (de 256 a 192 expertos por capa) guiada por una matriz de importancia multidominio (inglés, chino y código Python), combinada con cuantización mixta: IQ2_XXS para expertos enrutados, Q4_K para DeltaNet/QSA/shared expert/token_embd, Q5_K para lm_head y Q8_0 para las conexiones Hyper-Connections y ssm_beta_alpha. El resultado es un modelo solo texto, con 40 capas (se elimina la capa MTP blk.40) y sin proyector de visión.

Es relevante porque demuestra que es posible ejecutar un MoE de casi 50B parámetros en hardware de consumo de gama alta (RTX 4090, 4080 Super, etc.) manteniendo un rendimiento razonable en inglés y chino, a costa de una degradación notable en tareas de razonamiento complejo y recuperación factual. El repositorio incluye además un filtro de caracteres simplificados para forzar la salida en chino tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet/QSA, Hyper-Connections y tabla PLE de n-gramas |
| Parametros totales | 47.459.759.232 (modelo base); 56,38B según model card; empaquetado final 11,032 GB |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q4_K (DeltaNet/QSA/shared expert/token_embd), Q5_K (lm_head), Q8_0 (Hyper-Connections, ssm_beta_alpha), Q1_0 (tabla PLE) |
| Idiomas soportados | Inglés, chino (tradicional y simplificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros shard) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos por capa, capas de atención DeltaNet y QSA, conexiones Hyper-Connections y una tabla PLE (per-layer token embedding) de n-gramas de 20B parámetros. Esta cuantización reduce los expertos a 192 por capa mediante una selección top-192 guiada por una matriz de importancia combinada de tres dominios (inglés, Wikipedia en chino tradicional/simplificado y código Python), con la fórmula `max(p_en, p_zh, p_code) + 0.25 * mean`. Se reemplazan 1.616 slots de expertos respecto a una selección solo en inglés y se retiene el 97,23 % (EN), 96,11 % (ZH) y 97,28 % (CODE) de la energía de activación.

El proceso de cuantización usa `llama-imatrix` con tres pasadas de calibración (inglés 230 KB, chino 495 KB, Python 261 KB) fusionadas en `imatrix_multi.gguf`. Los pesos sensibles (Hyper-Connections, ssm_beta_alpha) se mantienen en Q8_0; los expertos enrutados usan IQ2_XXS (2,06 bpw); DeltaNet, QSA, shared expert y token_embd usan Q4_K; lm_head usa Q5_K; y la tabla PLE de 20B se comprime a Q1_0 (1,125 bpw). Se elimina la capa MTP (blk.40) y el proyector de visión, resultando en un modelo solo texto con `block_count=40`. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino (tradicional y simplificado).
- Razonamiento matemático básico: resuelve problemas verbales sencillos (p. ej., "7 manzanas + 7 naranjas = 35 $").
- Generación de código Python: supera pruebas unitarias vía `exec()` en funciones como `is_prime` (8/8 aserciones) y `two_sum` con hash-map O(n) (2/2 aserciones).
- Explicaciones técnicas fluidas en chino tradicional.
- Soporte de modo thinking (etiquetas think) en el modelo base; en las pruebas se usa `enable_thinking=false`.
- Filtro opcional `tw_filter/` que enmascara 2.492 caracteres estrictamente simplificados para forzar salida en chino tradicional, con una tasa de simplificados del 0,00 % en 16 prompts en chino y sin penalización de velocidad (-0,07 %).
- No incluye capacidades de visión (proyector mmproj omitido).
- No se dispone de información sobre tool calling o function calling en la model card.

## Casos de uso

- Asistente conversacional local en GPU de 12 GB: el modelo cabe íntegramente en VRAM (10,27 GiB de pesos + ~1,5 GiB de margen para KV cache), lo que permite desplegar un chatbot multi-turno sin offload a CPU en tarjetas como RTX 4090 o RTX 4080 Super.
- Generación de código Python en entornos con recursos limitados: las pruebas de humo con `exec()` muestran que produce funciones correctas para tareas algorítmicas comunes, adecuado para autocompletado o generación de scripts en un IDE local.
- Soporte bilingüe inglés-chino en atención al cliente: el modelo mantiene capacidades en chino tradicional y simplificado gracias a la poda multidominio, con el filtro `tw_filter/` para garantizar variante tradicional en respuestas a usuarios de Taiwán.
- Prototipado rápido de aplicaciones LLM en estaciones de trabajo con una sola GPU consumer: al requerir solo llama.cpp b12973 o superior y un fichero GGUF de 11 GB, se puede iterar sin infraestructura cloud.
- Evaluación de técnicas de compresión extrema: el repositorio incluye `keep192_multidomain.json` y `tensor_types.txt`, útiles para investigadores que quieran reproducir o extender la metodología de poda multidominio.
- Educación y experimentación con modelos MoE: permite estudiar el comportamiento de un MoE de ~47B parámetros en hardware asequible, comparando PPL en WikiText-2 y chino tradicional frente a variantes de mayor precisión.
- Generación de documentación técnica en chino tradicional: las pruebas muestran explicaciones técnicas fluidas, adecuado para redacción de manuales o artículos con el filtro de simplificados activado.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro con llama.cpp b12973, WikiText-2 test chunks 0–19 (`-c 512`, referencia Q8_0 PPL 7,2608) y un conjunto disjunto de 10 chunks de Wikipedia en chino tradicional:

| Variante | Tamano (GB / GiB) | WT-2 PPL (EN) | Mean KL | Same Top-1 | ZH held-out PPL (10c) | pp512 / tg128 |
|---|---|---|---|---|---|---|
| SpeedD3-Q1PLE (256E + MTP, ref) | 19,52 / 18,18 | 7,8069 | 0,2433 | 82,43 % | — | 587,26 / 48,23 tok/s |
| Pure IQ1_S (256E, sin poda) | 11,12 / 10,35 | 13,1275 | 0,9540 | 62,33 % | 23,8766 | 611,56 / 52,12 tok/s |
| IQ2_XXS + poda 192E solo EN | 11,03 / 10,27 | 9,1834 | 0,5390 | 72,59 % | 21,4112 | 623,44 / 53,22 tok/s |
| Este modelo (2B-Multi, IQ2_XXS + 192E 3 dominios) | 11,03 / 10,27 | 9,8891 | 0,6197 | 70,18 % | 12,7581 (-40,4 %) | 617,86 / 53,22 tok/s |

Pruebas de humo ejecutables (temp=0, `enable_thinking=false`, max_tokens=384): supera pruebas unitarias de `is_prime` (8/8) y `two_sum` (2/2), resuelve un problema verbal matemático y genera explicaciones técnicas fluidas en chino tradicional.

## Requisitos de hardware

- VRAM estimada: 10,27 GiB de pesos + ~1,5 GiB de margen para KV cache; máximo RSS medido de 11,773 GiB durante evaluación WT-2 de 20 chunks.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 Super (16 GB), RTX 4070 Ti Super (16 GB); cualquier GPU con ≥12 GB de VRAM.
- Cabe en GPU consumer de 12 GB (RTX 4070, RTX 3060 12 GB) con contexto reducido (`-c 4096` en el ejemplo).
- Despliegue: llama.cpp b12973 o superior (soporte `qwen4exp`); ejemplo: `llama-server -m Qwen4-35B-A3B-12GB-IQ2XXS-192E-Multi-00001-of-00002.gguf -ngl 99 -c 4096`.
- Throughput medido en Apple M4 Pro: 617,86 tok/s en pp512 y 53,22 tok/s en tg128.
- Alternativa de mayor precisión: Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF (19,52 GB, 256 expertos + MTP nativo + mmproj-BF16) para ≥20 GB de VRAM o 16+ GB de RAM con offload de CPU para PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WT-2 PPL (EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (192E, IQ2_XXS, 12 GB) | 47,46B totales (3B activos) | No disponible | 9,8891 | Apache-2.0 | GGUF, 11,03 GB |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 56,38B (256E + MTP) | No disponible | 7,8069 | Apache-2.0 | GGUF, 19,52 GB |
| Pure IQ1_S (256E, sin poda) | 56,38B | No disponible | 13,1275 | Apache-2.0 | GGUF, 11,12 GB |
| IQ2_XXS + poda 192E solo EN | 47,46B (192E) | No disponible | 9,1834 | Apache-2.0 | GGUF, 11,03 GB |

## Limitaciones y advertencias

- La combinación de poda del 25 % de expertos con IQ2_XXS (2,06 bpw) es una compresión extrema: el chat general, el chino tradicional y tareas comunes de Python funcionan bien, pero el código algorítmico complejo y la recuperación factual de nicho pueden sufrir degradación por los 2 bits.
- El modelo base tiende a derivar hacia chino simplificado en prompts técnicos o en chino, especialmente a bajos bit-widths; se mitiga con el filtro `tw_filter/` (2.492 caracteres simplificados enmascarados), pero no se elimina por completo sin él.
- Solo texto: el proyector de visión (mmproj) se ha omitido, por lo que no hay capacidades multimodales.
- Se elimina la capa MTP (blk.40), lo que puede afectar a la decodificación especulativa nativa del modelo base.
- Requiere llama.cpp b12973 o superior con soporte `qwen4exp`; versiones anteriores no cargarán el modelo.
- El contexto de ejemplo es 4096 tokens; no se especifica la longitud máxima soportada, y aumentarla reduce el margen de VRAM disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la cuantización de 2 bits en los expertos.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda validar el comportamiento en el dominio concreto antes de producción.
- No se han publicado datos sobre sesgos específicos del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de mayor precisión: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Colección Speed-D3 & Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
