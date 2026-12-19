# Grawnch/Qwen4-35B-A3B-3.95bpw-Weave

## Resumen

Grawnch/Qwen4-35B-A3B-3.95bpw-Weave es una cuantizacion vectorial de pila completa, denominada Weave WV-v6.6, del modelo MoE multimodal Qwen/Qwen4-35B-A3B (56,82B parametros totales, de los cuales 20,5B corresponden a una tabla Per-Layer Embedding). El objetivo es conseguir que el modelo completo, incluida la torre de vision, el drafter DFlash2 y la cabeza MTP de una capa, quepa de forma 100% residente en VRAM de GPU de 24 GB o mas, con 18,55 GiB de pesos activos.

El autor combina cuantizacion vectorial (VQ4096 + SVD-8) en los expertos enrutados del MoE a 3,955 bpw, cuantizacion escalar SWZ8 a 8,5 bpw en el nucleo denso, la torre de vision y los embeddings, y desplaza la tabla PLE de 20,5B parametros a RAM del host o NVMe en formato Q8_0, de modo que no consume VRAM. La evaluacion publicada reporta 0,04823 de KLD ciego en cuatro dominios frente a logits BF16 puros (92,27% Top-1) y 29/30 en MathArena/aime_2025 con esfuerzo de razonamiento xhigh.

Es relevante ahora porque demuestra que un MoE multimodal de ~57B parametros totales puede servirse en GPUs de consumo de gama alta (24 GB) con perdida de calidad medida y acotada, algo que las cuantizaciones tradicionales de este tamano no logran sin salida a disco o descarga parcial de capas. El autor marca este checkpoint como superado por WV-v8.0 y lo mantiene por reproducibilidad de benchmarks y compatibilidad con wv_runtime <= v1.5.32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B), con torre de vision de 27 bloques, drafter DFlash2 y MTP de 1 capa |
| Parametros totales | 56,82B (incluye tabla Per-Layer Embedding de 20,5B) |
| Parametros activos | 3B (según el sufijo A3B del modelo base; no se detalla en la informacion disponible) |
| Longitud de contexto | 128k evaluado en el tier de 3,95 bpw (180k en el tier de 2,32 bpw) |
| Tipos de cuantizacion | Cuantizacion vectorial 3,955 bpw (4B38 / VQ4096 + SVD-8) en MoE enrutado; SWZ8 (8,5 bpw) en denso, vision, embeddings y MTP; SWZ4 en el drafter; PLE en Q8_0 (compatible Q4_0) |
| Idiomas soportados | No disponible en la model card; la evaluacion OOD cubre zh, ja, de, es, fr, rust, C++, TS/JS/SQL/Go y JSON |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards en disco; tabla PLE en `ple_q8_0.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen con 56,82B parametros totales, de los que 20,5B pertenecen a una tabla Per-Layer Embedding (PLE) que se consulta por capa. Sobre esa base, el autor aplica una cuantizacion por componentes: los expertos enrutados usan cuantizacion vectorial de codigo libro VQ4096 con 4B38 y una correccion SVD-8, quedando en 14,83 GiB; el nucleo denso, la torre de vision (27 bloques, coseno 0,9997 frente al original) y los embeddings de tokens se cuantizan con SWZ8 a 8,5 bpw; la cabeza MTP de una capa (version del 7 de diciembre) usa 4B38/VQ4096 mas SWZ8; y el drafter DFlash2 usa SWZ4 con b_draft=8. La tabla PLE se mantiene en Q8_0 (20,27 GiB) y se sirve desde RAM del host con UVA zero-copy o desde NVMe con O_DIRECT, sin ocupar VRAM.

No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica destacable de esta ficha es el esquema de cuantizacion hibrida con residencia dividida: 18,55 GiB de VRAM activa en GPU de 24 GB y el resto en memoria del host, mas el uso conjunto de decodificacion especulativa (DFlash2 SWZ4) y MTP de una capa para acelerar la generacion. El runtime asociado es `wv_runtime` (v1.5.12 o superior para este checkpoint; v1.5.33 para el sucesor WV-v8.0).

## Capacidades

- Generacion de texto conversacional y de proposito general en modo base/finetune.
- Razonamiento extendido con modo de esfuerzo configurable (`reasoning_effort="xhigh"`), evaluado en AIME 2025.
- Capacidades multimodales de vision: la torre de vision de 27 bloques se incluye cuantizada en SWZ8 y se verifico con una prueba de humo VQA (100 tokens visuales, logits finitos, respuestas coherentes).
- Codigo en multiples lenguajes: la auditoria OOD cubre Rust, C++, TypeScript/JavaScript, SQL y Go.
- Soporte multilingue: evaluado en chino, japones, aleman, espanol y frances.
- Tool calling y JSON estructurado: dominio `json_toolcall` incluido en la evaluacion OOD.
- Decodificacion especulativa integrada mediante drafter DFlash2 y cabeza MTP de una capa.
- No se documentan capacidades de audio ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo de 24 GB: el modelo completo cabe en una RTX 4090 o similar con 18,55 GiB de VRAM activa y la tabla PLE en RAM del host (~20,3 GiB en Q8_0 o ~10,1 GiB en Q4_0), lo que permite servir un MoE de ~57B en hardware de escritorio.
- Razonamiento matematico de alta dificultad: con esfuerzo xhigh alcanza 29/30 en AIME 2025, adecuado para tutoria avanzada, verificacion de demostraciones o generacion de problemas con solucion.
- Asistente de codigo poliglota: la evaluacion OOD muestra KLD bajo en Rust (0,0508), C++ (0,0289) y TS/SQL (0,0154), por lo que es apto para autocompletado, revision y generacion en pipelines de CI/CD con tool calling y salida JSON.
- Analisis de documentos con imagenes: la torre de vision cuantizada permite VQA y extraccion de informacion de capturas, diagramas o formularios en flujos de atencion al cliente o back-office.
- Servicio de chat multilingue: cobertura evaluada en zh, ja, de, es y fr, con contexto de hasta 128k tokens para conversaciones largas o resumen de documentos extensos.
- Inferencia por lotes de alto rendimiento: con batching continuo B=30 y KV paginado en q8, el tier de 3,95 bpw reporta 537,6 tok/s en AIME 2025, util para generacion masiva de datos sinteticos o evaluacion automatizada.
- Entornos con RAM limitada: la tabla PLE puede residir en NVMe con O_DIRECT y un anillo LRU de <= 1 GiB en RAM, habilitando despliegue en maquinas con poca memoria del host a costa de latencia.

## Benchmarks y rendimiento

Evaluacion ciega en cuatro dominios frente a logits BF16 puros (49.120 tokens puntuados, 0 solapamientos exactos de 12-gramas):

| Modelo / tier | VRAM | KLD ↓ | Top-1 ↑ | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| ISTA IQ3_S (Q8_0) | 16,31 GiB | 0,08979 | 89,26% | 0,1148 | 0,0739 | 0,0869 | 0,0745 |
| RadixArk NVFP4 (FP8) | 25,32 GiB | 0,07762 | 90,24% | 0,1012 | 0,0649 | 0,0716 | 0,0618 |
| EXL3 3,65bpw | 16,69 GiB | 0,05524 | 91,47% | 0,0710 | 0,0461 | 0,0554 | 0,0419 |
| Unsloth UD-Q3_K_XL (IQ4_NL) | 18,87 GiB | 0,05116 | 91,54% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| Weave 3,95bpw (Q4_0) | 18,55 GiB | 0,05063 | 92,05% | — | — | — | — |
| Unsloth UD-Q3_K_XL (Q8_0) | 18,87 GiB | 0,04952 | 91,77% | 0,0662 | 0,0417 | 0,0465 | 0,0347 |
| Weave 3,95bpw (Q8_0) | 18,55 GiB | 0,04823 | 92,27% | 0,0615 | 0,0388 | 0,0500 | 0,0388 |
| EXL3 4,17bpw | 18,83 GiB | 0,04083 | 92,46% | 0,0519 | 0,0338 | 0,0439 | 0,0296 |

Con PLE en Q8_0: Top-5 = 99,72% y KLD macro por dominio = 0,04727.

Auditoria OOD multilingue, codigo poliglota y JSON (32.744 tokens, 6 dominios sin fuga):

| Modelo / tier | OOD KLD ↓ | Top-1 ↑ | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2,87bpw (Q8_0) | 0,17400 | 86,46% | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| Weave 2,32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

AIME 2025 completo (30 problemas, xhigh, B=30, KV q8 paginado, DFlash2 + MTP):

| Modelo / tier | Score | Precision | AIME I | AIME II | Tokens medios / max | Tiempo | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (128k) | 29/30 | 96,67% | 14/15 | 15/15 | 13.246 / 130.048 | 12m 19s | 537,6 |
| Weave 2,87bpw (128k) | 28/30 | 93,33% | 14/15 | 14/15 | 15.874 / 117.926 | 19m 35s | 405,4 |
| Weave 2,32bpw (180k) | 27/30 | 90,00% | — | — | — | — | — |

El autor indica ademas 246-815 tok/s en Blackwell para el sucesor WV-v8.0 (no para este checkpoint) y 20,09 GiB de VRAM activa en ese sucesor.

## Requisitos de hardware

- VRAM: 18,55 GiB de pesos activos en GPU; el modelo esta disenado para GPUs de 24 GB o mas. El tier de 2,87 bpw y el de 2,32 bpw no tienen VRAM publicada en la informacion disponible.
- RAM del host: ~20,3 GiB para la tabla PLE en Q8_0; ~10,1 GiB si se usa Q4_0 (KLD 0,05063 en vez de 0,04823).
- Almacenamiento: 42,7 GB de repositorio; la tabla PLE puede residir en NVMe con O_DIRECT y un anillo LRU de <= 1 GiB de RAM.
- GPU recomendadas: RTX 4090 (24 GB) o GPUs de 24 GB o mas; el autor menciona sm120 (Blackwell) entre los tags, y el sucesor WV-v8.0 reporta 246-815 tok/s en Blackwell.
- Despliegue: runtime propio `wv-serve` / `wv_runtime` (v1.5.12 o superior para este checkpoint). No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Throughput: 537,6 tok/s con B=30 en AIME 2025 para el tier de 3,95 bpw; 405,4 tok/s para el de 2,87 bpw.

## Comparativa con modelos similares

| Modelo | VRAM | KLD 4 dominios ↓ | Top-1 ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Weave 3,95bpw (Q8_0) | 18,55 GiB | 0,04823 | 92,27% | Apache 2.0 | Hugging Face, runtime wv_runtime |
| Unsloth UD-Q3_K_XL (Q8_0) | 18,87 GiB | 0,04952 | 91,77% | Apache 2.0 (heredada) | Hugging Face, llama.cpp |
| EXL3 4,17bpw | 18,83 GiB | 0,04083 | 92,46% | Apache 2.0 (heredada) | Hugging Face, ExLlamaV3 |
| RadixArk NVFP4 (FP8) | 25,32 GiB | 0,07762 | 90,24% | Apache 2.0 (heredada) | Hugging Face |
| ISTA IQ3_S (Q8_0) | 16,31 GiB | 0,08979 | 89,26% | Apache 2.0 (heredada) | Hugging Face, llama.cpp |
| Weave WV-v8.0 (sucesor) | 20,09 GiB | 0,03836 (ALL-10) | — | Apache 2.0 | Hugging Face, wv_runtime >= v1.5.33 |

Weave 3,95bpw ofrece el mejor equilibrio KLD/VRAM entre las alternativas de ~18-19 GiB, con la ventaja de incluir vision y drafter especulativo en el mismo paquete; EXL3 4,17bpw obtiene mejor KLD con VRAM similar pero no documenta soporte multimodal ni runtime integrado con PLE fuera de GPU.

## Limitaciones y advertencias

- Checkpoint superado: el autor recomienda WV-v8.0 (0,03836 ALL-10 KLD frente a 0,06796 de WV-v6.6 Ultra); este se mantiene solo por reproducibilidad y compatibilidad con wv_runtime <= v1.5.32.
- Dependencia de runtime propio: no hay soporte documentado en llama.cpp, vLLM, TGI u Ollama; el despliegue requiere `wv-serve`/`wv_runtime`.
- La tabla PLE fuera de GPU implica acceso a RAM del host o NVMe; con NVMe y poca RAM la latencia puede degradarse.
- Riesgo de alucinacion inherente al modelo base; no se publican tasas de alucinacion especificas.
- El rendimiento OOD en chino es el mas debil de la auditoria (KLD 0,1200 en Q8_0), y los tiers de 2,87 y 2,32 bpw degradan notablemente el multilingue (0,3419 y 0,4148 en zh).
- La evaluacion se hace contra logits BF16 del propio modelo base, no contra benchmarks independientes de terceros; no hay datos de MMLU, HumanEval o GSM8K en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base: uso comercial permitido con las obligaciones de atribucion habituales; verificar los terminos del modelo base Qwen4-35B-A3B.
- El tag de vision y la prueba de humo VQA son limitados (100 tokens visuales); no hay evaluacion exhaustiva de calidad multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-Weave
- Sucesor recomendado (WV-v8.0): https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
