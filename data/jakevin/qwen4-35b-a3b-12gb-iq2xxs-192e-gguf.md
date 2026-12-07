# Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF

## Resumen

Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF es una cuantizacion extrema del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jakevin bajo licencia Apache-2.0. El objetivo declarado es empaquetar un modelo MoE de gran tamano (47,46 mil millones de parametros reales segun safetensors, aunque el autor cita 56,38B en la model card) en menos de 12 GB de VRAM, sin offload a CPU y manteniendo un rendimiento aceptable en ingles, chino y codigo Python.

Para lograrlo, el autor combina tres tecnicas: poda de expertos de 256 a 192 por capa (un 25% menos) guiada por una matriz de importancia multi-dominio (ingles, chino y codigo), cuantizacion mixta con expertos enrutados en IQ2_XXS (2,06 bpw), backbone sensible en Q8_0, DeltaNet/QSA/Shared Expert en Q4_K y lm_head en Q5_K, y una tabla PLE de embeddings por capa de 20B comprimida a Q1_0 (1,125 bpw) que ocupa 2,88 GB del total.

El resultado es un GGUF de 11,03 GB (10,27 GiB) que cabe en tarjetas de 12 GB con margen para cache KV. Es una build de nicho, orientada a hardware consumer modesto, que prioriza el encaje en VRAM sobre la fidelidad absoluta al modelo base: la perplejidad en WikiText-2 sube de 7,81 (referencia SpeedD3) a 9,89, y la retencion de energia de activacion ronda el 96-97% por dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida (DeltaNet, QSA, Hyper-Connections, Shared Expert, MTP) segun model card |
| Parametros totales | 47.459.759.232 (safetensors); el autor cita 56,38B en la model card |
| Parametros activos | A3B (~3B activos, segun nombre del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q8_0 (Hyper-Connections, ssm_beta_alpha), Q4_K (DeltaNet, QSA, Shared Expert, token_embd), Q5_K (lm_head), Q1_0 (per_layer_token_embd PLE) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con aproximadamente 3B parametros activos por token y 256 expertos por capa. La model card menciona componentes DeltaNet, QSA (atención con compuertas), Hyper-Connections (`hc_*`), Shared Expert y una capa MTP (Multi-Token Prediction) que en esta build se elimina (`block_count=40`, sin `blk.40`). Tambien incorpora una tabla PLE (per-layer token embedding) de tipo n-gram de 20B parametros, que en el original ocupa 2,88 GB y aqui se comprime a Q1_0.

El proceso de cuantizacion lo documenta el autor: tres pasadas de `llama-imatrix` (ingles 230 KB, chino tradicional/simplificado 495 KB, codigo Python 261 KB, 40 chunks cada una) se fusionan en `imatrix_multi.gguf`, y se seleccionan los 192 mejores expertos por capa mediante un criterio "Max-over-Domains" (`max(p_en, p_zh, p_code) + 0.25 * mean`). Esto sustituye 1.616 slots de experto respecto a una seleccion solo-ingles y retiene el 97,23% de energia de activacion en ingles, 96,11% en chino y 97,28% en codigo. El campo `qwen4exp.expert_count` se actualiza nativamente en los metadatos GGUF, de modo que no requiere un fork de llama.cpp; basta con `llama.cpp b12973` o posterior.

No se detalla en la informacion disponible el dataset de entrenamiento del modelo base ni si hubo RLHF/DPO. La model card no aporta informacion sobre el proceso de entrenamiento original de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto conversacional en ingles y chino (tradicional y simplificado).
- Razonamiento basico y resolucion de problemas aritmeticos: la model card reporta exito en un problema de palabras (`7 apples + 7 oranges = $35`).
- Generacion de codigo Python: pasa pruebas unitarias con `exec()` sobre `is_prime` (8/8 aserciones) y un `two_sum` con hash-map O(n) (2/2 aserciones).
- Generacion de explicaciones tecnicas fluidas en chino tradicional.
- Soporte de modo "thinking" desactivable (`enable_thinking=false` en los ejemplos de la model card), aunque no se detalla su comportamiento con la etiqueta activa.
- No incluye vision: el proyector `mmproj` se omite deliberadamente en esta build.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso en la informacion disponible.

## Casos de uso

- Prototipado en GPU consumer de 12 GB: permite ejecutar un MoE de ~47B parametros totales en tarjetas como RTX 3060 12 GB, RTX 4070 Ti o RTX 4080 sin offload, gracias a los 10,27 GiB de pesos y ~1,5 GiB de margen para cache KV.
- Asistente de codigo Python en local: la build retiene el 97,28% de energia de activacion en codigo y pasa pruebas unitarias basicas, por lo que sirve para autocompletado, generacion de funciones y explicaciones en un entorno sin conexion.
- Chat bilingue ingles/chino: la proteccion multi-dominio mantiene la perplejidad en chino tradicional en 12,76 frente a 21,41 de una poda solo-ingles, lo que la hace util para atencion al cliente o traduccion asistida en ambos idiomas.
- Educacion y demostraciones: permite mostrar el comportamiento de un MoE grande en hardware asequible, con velocidad de ~53 tok/s en generacion (M4 Pro) y ~618 tok/s en prefill de 512 tokens.
- Procesamiento por lotes de documentos cortos: con contexto de 4096 tokens y velocidad de decodificacion decente en Apple Silicon, es viable para resumir, clasificar o extraer informacion de textos breves.
- Experimentacion con tecnicas de compresion: el repo incluye `keep192_multidomain.json` y `tensor_types.txt`, utiles para reproducir o auditar la seleccion de expertos y las reglas de cuantizacion por tensor.
- Evaluacion de degradacion a 2 bits: sirve como caso de estudio de hasta donde se puede comprimir un MoE antes de que el recall factual y el codigo algoritmico se resientan.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro con `llama.cpp b12973`, WikiText-2 chunks 0-19 (`-c 512`, referencia Q8_0 PPL 7,2608) y un conjunto held-out de 10 chunks de Wikipedia en chino tradicional:

| Variante | Tamano (GB / GiB) | WT-2 PPL (EN) | KL medio | Top-1 igual | ZH held-out PPL (10c) | pp512 / tg128 |
|---|---|---|---|---|---|---|
| SpeedD3-Q1PLE (256E + MTP, ref) | 19,52 / 18,18 | 7,8069 | 0,2433 | 82,43% | no disponible | 587,26 / 48,23 tok/s |
| IQ1_S puro (256E, sin poda) | 11,12 / 10,35 | 13,1275 | 0,9540 | 62,33% | 23,8766 | 611,56 / 52,12 tok/s |
| IQ2_XXS + poda 192E solo-ingles | 11,03 / 10,27 | 9,1834 | 0,5390 | 72,59% | 21,4112 | 623,44 / 53,22 tok/s |
| Este modelo (2B-Multi, IQ2_XXS + 192E 3 dominios) | 11,03 / 10,27 | 9,8891 | 0,6197 | 70,18% | 12,7581 (-40,4%) | 617,86 / 53,22 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,27 GiB de pesos mas ~1,5 GiB de margen para cache KV; el autor reporta un RSS maximo medido de 11,773 GiB durante la evaluacion de 20 chunks.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). El autor lo valido en Apple M4 Pro mediante Metal.
- Cabe en GPU consumer de 12 GB sin offload a CPU; en tarjetas de 8 GB no cabe.
- Despliegue: `llama.cpp` version b12973 o superior (soporte `qwen4exp`), con `llama-server -m ... -ngl 99 -c 4096`. No se menciona compatibilidad con vLLM, TGI, Ollama ni LM Studio en la informacion disponible.
- Latencia y throughput medidos en M4 Pro: ~618 tok/s en prefill de 512 tokens y ~53 tok/s en generacion de 128 tokens. En GPU dedicada no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WT-2 (EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B 12GB IQ2XXS 192E) | 47,46B reales (MoE ~3B activos) | no disponible | 9,8891 | Apache-2.0 | GGUF, 11,03 GB |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 56,38B (MoE, 256E + MTP) | no disponible | 7,8069 | Apache-2.0 | GGUF, 19,52 GB (+0,90 GB mmproj) |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 56,38B (MoE, 256E + MTP) | no disponible | 7,79 | Apache-2.0 | GGUF, 19,52 GB (+0,90 GB mmproj) |
| IQ1_S puro (256E, sin poda) | 56,38B (MoE) | no disponible | 13,1275 | Apache-2.0 | GGUF, 11,12 GB |

No se dispone de datos de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Compresion agresiva: la combinacion de poda del 25% de expertos con IQ2_XXS (2,06 bpw) degrada el recall factual de nicho y el codigo algoritmico complejo; el propio autor lo advierte.
- Perplejidad superior al modelo base: 9,89 frente a 7,81 de la referencia SpeedD3, y peor KL (0,62 vs 0,24) y Top-1 (70,18% vs 82,43%).
- La poda multi-dominio mejora el chino a costa de empeorar ligeramente el ingles (9,18 en la variante solo-ingles frente a 9,89 en esta).
- Solo ingles y chino: no se documenta soporte de otros idiomas, incluido el castellano.
- Sin vision: el proyector `mmproj` se elimina, por lo que no procesa imagenes.
- Sin capa MTP: `blk.40` se elimina, lo que desactiva la decodificacion especulativa nativa del modelo base y reduce el throughput potencial.
- Requiere `llama.cpp` b12973 o superior; versiones anteriores no reconocen `qwen4exp.expert_count=192`.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion a 2 bits en los expertos enrutados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion de esta build extrema.
- Sin datos publicos de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento mas alla de las pruebas de humo del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante SpeedD3 de referencia (256E + MTP + vision): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante uncensored SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Coleccion Speed-D3 & Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- llama.cpp (requerido b12973 o superior): https://github.com/ggml-org/llama.cpp
