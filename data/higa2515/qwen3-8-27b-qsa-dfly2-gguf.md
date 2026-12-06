# higa2515/Qwen3.8-27B-QSA-DFly2-GGUF

## Resumen

Qwen3.8-27B-QSA-DFly2-GGUF es un paquete de artefactos auxiliares (sidecars) en formato GGUF para el modelo denso Qwen3.8-27B, publicado por el usuario higa2515. No se trata de una cuantizacion completa del modelo base, sino de un conjunto de tres ficheros que se cargan junto a cualquier GGUF denso de Qwen3.8-27B para anadir dos capacidades: atencion dispersa de contexto largo (Qwen Sparse Attention v2, QSA v2) y decodificacion especulativa mediante un drafter DFly2 derivado del trabajo de Tencent (arXiv:2611.34776).

El repositorio incluye un indexador QSA v2 de 200 MiB en F32 que se acopla en tiempo de carga con el flag `--qsa-indexer`, y tres variantes de cuantizacion del drafter DFly2 (Q4_K_M, Q8_0 y BF16). El objetivo es acelerar la decodificacion y preservar la calidad en contextos largos sin necesidad de reempaquetar el modelo base, usando exclusivamente operaciones `ggml` universales sobre CUDA, Vulkan, Metal y CPU.

La relevancia actual del artefacto radica en que combina dos tecnicas de inferencia eficiente (sparse attention y speculative decoding con MTP) sobre un modelo denso de ~2.150 millones de parametros segun safetensors, con licencia Apache-2.0 y compatibilidad con `llama.cpp` b13004 mediante parches externos. El repo ocupa 8,1 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con sidecars QSA v2 (sparse attention) y DFly2 (speculative decoding) |
| Parametros totales | 2.149.995.905 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en ejemplo QSA; 40.960 tokens en ejemplos con MTP/DFly2; recall validado hasta 120k |
| Tipos de cuantizacion | Drafter: Q4_K_M (1,20 GiB), Q8_0 (2,18 GiB), BF16 (4,10 GiB); indexador QSA v2 en F32 (200 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen3.8-27B (checkpoint Step 3100 en BF16). Sobre el se anaden dos componentes. El primero es QSA v2, un indexador de atencion dispersa que selecciona bloques de contexto con un presupuesto de 2048 tokens; se adjunta al modelo denso en carga y, segun el autor, produce logits y seleccion de bloques identicos bit a bit a los GGUFs QSA fusionados. El segundo es DFly2, un drafter de 5 capas con `splits = 1` y comparticion de KV `q8_0` con Hadamard, que implementa decodificacion especulativa en bloque paralelo; el autor reporta 4,5-5,7 ms por draft en V100.

El entrenamiento del modelo base no se detalla en la informacion disponible (tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica destacable es la co-existencia de dos vias de aceleracion: MTP nativo del modelo (multi-token prediction) y el drafter DFly2 externo, ambos con parada temprana adaptativa mediante modelo de coste (patch 0008) y compatibles con operaciones `ggml` universales, sin kernels CUDA especificos.

## Capacidades

- Generacion de texto con el modelo base Qwen3.8-27B (matematicas, codigo, japones en los benchmarks del autor).
- Atencion dispersa de contexto largo mediante QSA v2, con recall validado 9/9 en rejillas de 32k, 64k y 120k.
- Decodificacion especulativa con drafter DFly2 (auto-deteccion de `--spec-type draft-dfly2`, sin KV cache de draft).
- Decodificacion especulativa con MTP nativo (`--spec-type draft-mtp`).
- Parada temprana adaptativa por modelo de coste para ambas vias de especulacion.
- Compatibilidad con `llama-server` y endpoints compatibles (tag `endpoints_compatible`).
- Soporte multi-backend: CUDA (Volta-Blackwell), Vulkan, Metal y CPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: cargar un GGUF denso de Qwen3.8-27B con `--qsa-indexer qsa-indexer-v2.gguf` y `-c 65536` permite procesar contratos, informes o codebases extensas manteniendo recall alto (100% en la rejilla del autor hasta 120k).
- Servicio de chat de baja latencia: usar `--spec-type draft-mtp --spec-draft-n-max 3` eleva el throughput a 62 t/s en contexto corto en V100, adecuado para atencion al cliente multi-turno.
- Generacion de codigo en pipelines: el modelo base cubre tareas de codigo y el drafter DFly2 acelera la decodificacion en un 33-43% en el benchmark del autor, util en asistentes IDE o generacion batch.
- RAG sobre corpus extensos: QSA v2 con presupuesto de 2048 tokens permite inyectar muchos fragmentos recuperados sin degradar la velocidad de decode a 64k (+22,7% frente a denso en V100).
- Despliegue en hardware heterogeneo: al usar solo operaciones `ggml` universales, el mismo paquete funciona en estaciones con GPU consumer (Vulkan/Metal) y en servidores CUDA sin kernels especificos.
- Evaluacion comparativa de tecnicas de inferencia: el repo incluye tres cuantizaciones del drafter (Q4_K_M, Q8_0, BF16) para medir el compromiso entre velocidad y fidelidad de la especulacion.
- Sustitucion de MTP por drafter externo: cuando el GGUF base no expone MTP, el drafter DFly2 sidecar anade aceleracion sin reempaquetar el modelo.

## Benchmarks y rendimiento

Datos del autor en Tesla V100-PCIE-32GB, `Q4_K_M`, solo operaciones `ggml` universales.

Contexto corto (`-c 8192`, greedy, media de 3 prompts):

| Configuracion | Media (t/s) | Aceleracion |
|---|---:|---:|
| QSA v2 baseline | 37,83 | 1,00x |
| QSA v2 + DFly2 (Q4_K_M, n_max=3, adaptive) | 53,47 | 1,41x |
| QSA v2 + DFly2 (Q4_K_M, n_max=2) | 54,17 | 1,43x |
| QSA v2 + MTP (n_max=3) | 62,04 | 1,64x |

Contexto largo (27,4k tokens, `-c 40960 -ctk q8_0 -ctv q8_0`):

| Configuracion | Prefill | Eval (t/s) | tau | Needle |
|---|---:|---:|---:|:---:|
| QSA v2 baseline | ~37,9 s | 33,22 | 1,00 | PASS |
| QSA v2 + DFly2 (Q4_K_M, n_max=3, adaptive) | 37,9 s | 44,03 (1,33x) | 2,34 | PASS |
| QSA v2 + MTP (n_max=3) | 37,87 s | 52,02 (1,57x) | 3,05 | PASS |

QSA v2 frente a atencion densa (decode de token unico, V100): 34,52 vs 33,04 t/s a 32k (+4,5%); 33,56 vs 27,36 t/s a 64k (+22,7%). Recall 9/9 (100%) en rejillas 32k/64k/120k.

## Requisitos de hardware

- VRAM del paquete auxiliar: indexador QSA v2 ~200 MiB (F32) mas drafter de 1,20 GiB (Q4_K_M), 2,18 GiB (Q8_0) o 4,10 GiB (BF16); a esto se suma la VRAM del GGUF denso Qwen3.8-27B elegido.
- GPU validadas por el autor: Tesla V100-PCIE-32GB (unica referencia de benchmark). El soporte declarado abarca CUDA Volta-Blackwell, Vulkan, Metal y CPU.
- GPU consumer: el paquete es compatible via Vulkan/Metal, pero el modelo base de 27B en Q4_K_M requiere aproximadamente 16-20 GB de VRAM, por lo que encaja en RTX 4090 (24 GB) y queda ajustado en GPUs de 16 GB.
- Despliegue: `llama.cpp` b13004 con parches 0001-0009 de kuraneko1/llama.cpp-qsa-sidecar; `llama-server` con flags `--qsa-indexer`, `-md`, `--spec-type draft-mtp|draft-dfly2`, `-ngl`, `-fa 1`, `-ctk q8_0 -ctv q8_0`.
- Latencia y throughput: 4,5-5,7 ms por draft DFly2 en V100; hasta 62 t/s en contexto corto y 52 t/s a 27k con MTP; 33-44 t/s con DFly2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-QSA-DFly2-GGUF (este) | ~2,15 B (sidecars) sobre base 27B | 65k (QSA), recall hasta 120k | 1,33-1,64x segun via | Apache-2.0 | HF, requiere parches |
| Qwen3.8-27B-QSA-GGUF (base del autor) | 27B denso | no disponible | sin drafter DFly2 | Apache-2.0 | HF |
| Tencent AngelSpec / DFly2 (referencia) | drafter DFly2 | no disponible | decodificacion especulativa | Apache-2.0 | GitHub |
| MTP nativo del modelo base | integrado en Qwen3.8-27B | no disponible | 1,57-1,64x | Apache-2.0 | integrado en `llama.cpp` |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un GGUF denso de Qwen3.8-27B aparte; el repo solo contiene sidecars.
- Requiere compilar `llama.cpp` b13004 con los parches 0001-0009 del repositorio de kuraneko1; no funciona con builds oficiales sin parchear.
- Los benchmarks provienen de una unica GPU (V100-PCIE-32GB) y tres prompts; no hay validacion en otras GPUs ni en produccion.
- El numero de parametros reportado por safetensors (~2,15 B) corresponde a los artefactos del repo, no al modelo base de 27B; conviene no confundirlos.
- Idiomas soportados no documentados; el unico prompt no ingles en benchmarks es japones.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- El recall del 100% se limita a la rejilla del autor (32k/64k/120k, 10/50/90%); no hay garantia fuera de esos puntos.
- La parada temprana adaptativa esta activa por defecto; desactivarla (`LLAMA_SPEC_ADAPTIVE=0`) puede alterar el equilibrio velocidad/calidad.
- Sin descargas registradas ni validacion de la comunidad en el momento de la consulta; tratar como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2-GGUF
- Modelo base (checkpoint): https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2
- GGUF base QSA: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
- BF16 QSA: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Parches llama.cpp: https://github.com/kuraneko1/llama.cpp-qsa-sidecar
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Tencent AngelSpec: https://github.com/Tencent/AngelSpec
- Tencent Hunyuan Hy4-Flash: https://github.com/Tencent-Hunyuan/Hy4-flash
