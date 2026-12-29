# Inferrax/DeepSeek-V4.1-Flash-1.4bit-rax

## Resumen

DeepSeek-V4.1-Flash-1.4bit-rax es un checkpoint pre-empaquetado en formato `.rax` v1 del modelo DeepSeek-V4.1-Flash, un transformer MoE de 763.000 millones de parametros con 384 expertos enrutados por capa, todos ellos activos. Lo publica el usuario Inferrax como reempaquetado optimizado para Apple Silicon (Metal) mediante su propio runtime Inferrax, no como un modelo entrenado desde cero por ese autor.

El punto clave es la compresion: cuantizacion mixta JANGHT a 1,43 bits por peso (expertos enrutados entre 1,0 y 2,5 bits por capa, pesos compartidos en 6 bits afines o MXFP8), lo que reduce el backbone a 94,60 GiB y permite ejecutar un modelo de 763B en un Mac de 64 GiB de memoria unificada con 0 B de swap. Las tablas Engram en FP8 (189,13 GiB) se sirven desde SSD mediante `pread()` sin mapeo en memoria.

Incluye ademas DSpark MTP de 3 etapas plegado en los shards (decodificacion especulativa con cabeza de confianza) y una arquitectura `deepseek_v41_text` de 40 capas, `hidden_size=5120`, vocabulario de 129.280 tokens, MLA y un indexador DSA de dos niveles. Es relevante porque demuestra inferencia de un MoE fronterizo en hardware de consumo Apple con throughput utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `deepseek_v41` / `deepseek_v41_text`, 40 capas, MLA + indexador DSA de 2 niveles, 4-stream mHC |
| Parametros totales | 763B |
| Parametros activos | 384 expertos enrutados por capa, todos activos en este checkpoint (no disponible el numero de parametros activos por token) |
| Longitud de contexto | 131.000 tokens (`--max-model-len 131k` recomendado); benchmark de prefill hasta 32K |
| Tipos de cuantizacion | JANGHT `jangtq2` a 1,43 bpw: expertos `jt1`/`jt1.5`/`jt2`/`jt2.5` (1,0-2,5 bits por capa) + pesos compartidos 6-bit affine / MXFP8; Engram en FP8 E4M3/E8M0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rax` v1 (256-byte aligned, SHA-256 por shard), 26 shards `model-00001-of-00026.rax` … `model-00026-of-00026.rax` + `manifest.rax.json`; sidecar `engram/` en safetensors |
| Tamano del repositorio | 283,72 GiB (94,60 GiB backbone + DSpark, 189,13 GiB Engram en SSD) |
| Libreria / runtime | Inferrax (Apple Silicon, Metal 4.1 NAX) |

## Arquitectura y entrenamiento

Arquitectura MoE con 40 capas, `hidden_size=5120`, vocabulario de 129.280 tokens, atencion MLA (Multi-head Latent Attention), indexador DSA de dos niveles y 4-stream mHC. Cada capa dispone de 384 expertos enrutados. El checkpoint integra DSpark MTP de 3 etapas (`mtp.0..2.*` con `confidence_head`, ~1,92 GiB residentes) que actua como decodificacion especulativa adaptativa con ~66 % de aceptacion y recorte dinamico de colas de baja confianza. Las tablas Engram, de 189,13 GiB en FP8, se almacenan aparte y se transmiten por `pread()` desde SSD sin mmap.

No hay informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. El trabajo de Inferrax se centra en la cuantizacion JANGHT, el plegado de DSpark MTP y la integracion de Engram como sidecar. Se reporta paridad bit-exacta entre precisiones y versiones de Metal: 64/64 tokens greedy identicos entre `Metal 4.1 L0 == Metal 4.1 adaptive == Metal 3.2 L0 == Metal 3.2 adaptive`, y 256/256 identicos entre KV FP16 y KV INT8.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento y matematicas: el ejemplo de la model card propone demostrar que todo dominio de integridad finito es un cuerpo.
- Codigo y agentes: lanzadores de un comando para Claude, OpenCode, Codex, Xerxes y Hermes via `inferrax launch`.
- Tool calling / function calling: no se detalla explicitamente, pero la integracion con CLIs de agentes implica soporte conversacional multi-turno.
- Contexto largo: ventana configurable hasta 131K tokens, con benchmark Needle-in-a-Haystack a 32K con 100 % de recall.
- Decodificacion especulativa integrada (DSpark MTP) activada automaticamente.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles.
- Modo thinking: no disponible (los tags no lo mencionan).

## Casos de uso

- Agentes de codigo locales en Mac: usar `inferrax launch codex` o `claude` con `--cc 1 --kv-cache int8 --max-model-len 131k` permite ejecutar un MoE de 763B como backend de un CLI de agente en un Mac de 64 GiB, con ~29,8 tok/s en servidor caliente.
- Asistente conversacional de contexto largo: la ventana de 131K tokens y el cache de prefijo en SSD (25.330 tokens pasan de 71,97 s en frio a 3,72 s tras reinicio, 19,3x mas rapido) lo hacen adecuado para sesiones con documentos extensos reutilizados entre peticiones.
- Analisis de documentos y RAG local: el benchmark Needle-in-a-Haystack a 32K con 100 % de recall y ~33 GiB de RAM permite responder preguntas sobre corpus largos sin salir del equipo.
- Servidor de inferencia privado en macOS: `inferrax serve` expone una API compatible con `/v1/chat/completions`, util para entornos donde los datos no pueden salir de la maquina.
- Evaluacion de cuantizacion extrema: el checkpoint sirve como referencia para estudiar el impacto de 1,43 bpw en calidad, dado que la model card reporta paridad bit-exacta entre configuraciones de KV y Metal.
- Prototipado de decodificacion especulativa: DSpark MTP con ~66 % de aceptacion y `confidence_head` es un caso de estudio para medir ganancias de MTP en MoE cuantizados.
- Investigacion sobre memoria y streaming: la combinacion de Engram FP8 en SSD por `pread()` y cache de prefijo persistente sin RAM es un patron replicable para modelos que exceden la memoria unificada.

## Benchmarks y rendimiento

Medidos en Apple M5 Max (GPU de 40 nucleos, CPU de 18 nucleos, 64 GiB de memoria unificada, macOS 27.3, Metal 4.1 NAX), build release, 384 expertos activos, decodificacion greedy, memoria pico `phys_footprint`, 0 B de swap.

| Metrica | Valor |
|---|---|
| Decode (`bench-decode`) | 36,7 tok/s (35,4 tok/s con KV FP16) |
| Servidor en vivo (`inferrax serve`) | 29,8 tok/s caliente / 24,9 tok/s frio |
| Prefill single-pass Metal 4.1 NAX @ 4K | 351,5 tok/s |
| Prefill @ 16K | 361,5 tok/s |
| Prefill @ 32K (Needle-in-a-Haystack) | 459,9 tok/s, 100 % recall |
| Memoria pico | 28,8-33,4 GiB, 0 B swap |
| TTFT con cache de prefijo en SSD (25.330 tokens) | 3,72 s tras reinicio vs 71,97 s en frio (19,3x) |
| Aceptacion MTP (DSpark) | ~66 % |
| Paridad greedy | 64/64 tokens entre variantes Metal; 256/256 entre KV FP16 e INT8 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 28,8-33,4 GiB de pico en un Mac de 64 GiB con `--cc 1 --kv-cache int8 --max-model-len 131k --prefix-cache-entries 0 --prefix-cache-disk-size 32g`; 48,0-96,0 GiB en Mac de 96-192 GiB con slab SLRU mayor.
- GPU recomendadas: Apple Silicon M1-M5 Max de 64 GiB o superior; M5 Max es la plataforma de referencia de los benchmarks.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 64 GiB o mas; no hay soporte documentado para GPU NVIDIA o AMD en esta ficha.
- Almacenamiento: ~305 GB libres en NVMe para el repositorio completo, mas 32 GB recomendados para el cache de prefijo en SSD.
- Opciones de despliegue: runtime Inferrax (`inferrax serve`, `inferrax chat`, `inferrax launch`, `inferrax inspect --verify`), compilado con `cargo build --release --locked`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decode de 36,7 tok/s y prefill de 351,5-459,9 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1.4bit-rax (este) | 763B MoE, 384 expertos | 131K | 1,43 bpw JANGHT | MIT | Apple Silicon (Metal) |
| DeepSeek-V4.1-Flash (base) | 763B MoE | no disponible | no disponible | no disponible | no disponible |
| Alternativas de otros reempaquetados 1-bit | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria (MoE de ~700B cuantizado a ~1,5 bits para hardware de consumo) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MIT: permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash puede tener condiciones propias no reflejadas en la model card; conviene verificar antes de produccion.
- Cuantizacion extrema (1,43 bpw): aunque se reporta paridad bit-exacta entre configuraciones, no hay benchmarks de calidad (MMLU, HumanEval) que cuantifiquen la degradacion frente al modelo en precision completa.
- Dependencia de SSD: 189,13 GiB de Engram se sirven por `pread()`; el rendimiento depende del ancho de banda NVMe y el espacio libre (~305 GB + 32 GB de cache).
- Exclusivo de Apple Silicon con Metal 4.1 NAX; sin soporte documentado en CUDA, ROCm ni CPU.
- Contexto maximo de 131K tokens; el benchmark de recall solo llega a 32K, por lo que el comportamiento en el extremo de la ventana no esta verificado.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de runtime (`inferrax`) poco extendido, lo que implica menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Inferrax/DeepSeek-V4.1-Flash-1.4bit-rax
- Repositorio Inferrax: https://github.com/erfanzar/inferrax
- Logo del proyecto: https://huggingface.co/Inferrax/DeepSeek-V4.1-Flash-1.4bit-rax/resolve/main/assets/logo-dark.png
- Animacion de benchmarks: https://huggingface.co/Inferrax/DeepSeek-V4.1-Flash-1.4bit-rax/resolve/main/assets/bench-deepseek.gif
