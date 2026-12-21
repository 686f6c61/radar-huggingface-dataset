# FujitsuPolycom/Gemma-4-E2B-Jetson-Flare

## Resumen

Gemma-4-E2B-Jetson-Flare es una distribucion optimizada de Gemma 4 E2B (variante instruct, con cuantizacion QAT Q4_0) preparada por FujitsuPolycom para ejecutarse en GPUs NVIDIA Jetson Orin (arquitectura SM87 / ga10b) mediante el runtime Hyperflare, escrito en Rust y sobre la CUDA Driver API. El modelo original es multimodal (imagen-texto-a-texto) y esta disenado para despliegue en el borde: en una Jetson Orin Nano Super de 8 GB ocupa 1,86 GiB de VRAM fija y libera 2,19 GiB de embeddings por capa (PLE) a disco NVMe, lo que permite mantener hasta 245,8K tokens de KV cache (por encima del limite de contexto de 131.072 tokens) sin swap.

La relevancia de esta ficha radica en que demuestra una via practica para servir un modelo multimodal de contexto largo en hardware de borde con 8 GB de memoria unificada, combinando kernels INT4 W4A16 group-32 sin spill, decodificacion especulativa MTP (multi-token prediction) con asistente QAT emparejado y un encoder de vision BF16 de 16 capas. No requiere Python, PyTorch, GGUF ni vLLM.

El repositorio principal es solo de metadatos; los pesos reales residen en la rama `ga10b`, que `flare run` selecciona automaticamente en SM87. El frontend de audio esta deshabilitado de forma deliberada para mantener compatibilidad con `flare` upstream sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con encoder de vision BF16 de 16 capas, decodificacion especulativa MTP y PLE (Per-Layer Embeddings) offloadables a disco |
| Parametros totales | no disponible (el identificador E2B sugiere ~2B efectivos, dato no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (limite del modelo); la KV cache provisionada alcanza 245,8K tokens en configuracion `-200M` con `#1272` |
| Tipos de cuantizacion | W4A16 group-32 INT4 (QAT Q4_0) en 276 lineales del decoder; PLE en FP8_E4M3_GLOBAL; encoder de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Hyperflare/Flare (no GGUF, no safetensors estandar); repo de 4,2 GB con pesos en rama `ga10b` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized` y su asistente especulativo `google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant`, ambos Apache 2.0. La adaptacion de FujitsuPolycom introduce kernels INT4 W4A16 group-32 especificos para SM87 con fidelidad numerica declarada de `avg_r = 0.9999975` en 276 lineales del decoder y `r = 0.9999976` en el par `embed_tokens`/`lm_head` atado. El MTP GEMM usa `mma.sync.aligned.m16n8k16` con 40 registros de Tensor Core. El encoder de vision es BF16 exacto de 16 capas con resoluciones `vision630`/`1260`/`2520`.

La innovacion principal es el offload de PLE (Per-Layer Embeddings) mediante `EngramTable` Helios en `FP8_E4M3_GLOBAL`, que mueve 2,19 GiB a NVMe con 0 B de VRAM ocupada. Esto libera memoria para KV cache: en Jetson Orin Nano Super de 8 GB, con `--memory-limit -400M`, se provisionan 217,1K tokens de KV (1,66x el contexto maximo) manteniendo >= 200 MiB de headroom para el sistema operativo y VmSwap = 0 kB. La decodificacion especulativa MTP usa ventanas W=1,2,4 con profundidad D=3 y una tasa de aceptacion del 44,5%. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo instruct (`-it`).
- Capacidades multimodales de imagen-a-texto: el pipeline es `image-text-to-text` y la rama `ga10b` acepta PNG, JPEG y WebP como data URI o URL.
- OCR verificado: 4/4 en prueba 4-Quad OCR con 1,25 s y 48,4 tok/s; `vision_test` en 1,06 s y 54,7 tok/s.
- Contexto largo con recuperacion verificada: NIAH `PASS` a 24,6K y 41,0K tokens.
- Decodificacion especulativa MTP integrada (W=1,2,4, D=3, 44,5% de aceptacion).
- API compatible con OpenAI (`/v1/chat/completions`, modelo servido como `Gemma-4-E2B`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio: deshabilitado intencionalmente para mantener compatibilidad con `flare` upstream.

## Casos de uso

- OCR y transcripcion en el borde: el modelo procesa imagenes PNG/JPEG/WebP y transcribe texto visible con 4/4 en la prueba 4-Quad OCR a 1,25 s. Adecuado para digitalizacion de documentos en dispositivos Jetson sin conectividad a la nube.
- Asistencia visual en robotica o inspeccion industrial: al ejecutarse en Jetson Orin Nano/AGX con 1,86 GiB de VRAM fija, cabe junto a otros procesos de percepcion en el mismo dispositivo y responde consultas sobre imagenes capturadas por camaras locales.
- Analisis de documentos largos con contexto extendido: la KV cache de 245,8K tokens (1,66x el limite de 131.072) permite procesar contratos, informes o logs extensos con recuperacion verificada (NIAH PASS a 41K) en un solo dispositivo de 8 GB.
- Servicio de chat multimodal autoalojado: la API compatible con OpenAI permite integrar el modelo como backend de un asistente conversacional con soporte de imagenes, sin dependencias de Python/PyTorch/vLLM.
- Inferencia en entornos aislados o air-gapped: al ejecutarse con `flare` (binario Rust + CUDA Driver API) y pesos descargados localmente, es desplegable en instalaciones sin acceso a internet, como plantas industriales o vehiculos.
- Prototipado de agentes multimodales en hardware de bajo consumo: la decodificacion especulativa MTP (44,5% de aceptacion) y el throughput de 28,4 tok/s en decode con 8 prompts a T=1,0 permiten iterar en prototipos de agentes visuales sobre Jetson Orin Nano sin necesidad de GPU de datacenter.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del runtime en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, NVMe, `jetson-orin-slim`, `cached_tokens=0`, VmSwap = 0 kB a `-400M`):

| Metrica | Valor |
|---|---|
| VRAM fija / PLE en disco | 1,86 GiB / 2,19 GiB |
| KV cache provisionada (`-200M` / `-400M` / `-200M` `#1272` / `0.95`) | 225,3K / 217,1K / 237,6K / 245,8K tokens |
| Prefill en frio (2,1K / 8,4K / 16,8K, `cached=0`) | 426,6 / 229,2 / 138,1 tok/s |
| Decode con 8 prompts a T=1,0 (`-200M` / `-400M`) | 24,3 (24,8 med) / 28,4 tok/s (29,2 med, pico 40,4) |
| Tiempo de arranque (`-200M` / `-400M`) | 7,0 s / 8,2 s |
| OCR 4-Quad | 4/4, 1,25 s, 48,4 tok/s |
| `vision_test` | 1,06 s, 54,7 tok/s |
| NIAH | PASS a 24,6K y 41,0K tokens |
| Aceptacion especulativa MTP | 44,5% (W=1,2,4, D=3) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,86 GiB fijos en GPU (rama `ga10b`, `--offload-ple`) mas 2,19 GiB de PLE en disco NVMe (o en RAM host en AGX Orin con `--embedding-table-storage ram`).
- GPU recomendadas: NVIDIA Jetson Orin Nano Super 8 GB (SM87, 8 SMs) con imagen `local-inference-lab/jetson-orin-slim` (7.940 MiB MemTotal) para headroom completo de KV; Jetson AGX Orin 32 GB / 64 GB con JetPack estandar.
- Cabe en GPU consumer: no aplica; esta compilado especificamente para SM87 (Jetson Orin / ga10b) y no para GPUs de escritorio.
- Opciones de despliegue: exclusivamente `flare` (v0.5.1+) de `NVIDIA/hyperflare-inference`, binario Rust con CUDA Driver API. No soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill en frio de 426,6 tok/s a 2,1K y 138,1 tok/s a 16,8K; decode de 24,3 a 28,4 tok/s (pico 40,4) con 8 prompts; arranque de 7,0-8,2 s.
- Requisitos de sistema: Ubuntu 24.04 / JetPack 7.2.2, paquetes `libibverbs1` e `ibverbs-providers`, y en 8 GB se recomienda `sudo sh -c 'sync && echo 3 > /proc/sys/vm/drop_caches'` antes del arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime / disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-Jetson-Flare | no disponible (~2B efectivos por nombre) | 131.072 (KV hasta 245,8K) | Apache 2.0 | Hyperflare (`flare`), SM87 exclusivo | Multimodal, PLE en disco, MTP especulativo |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | Apache 2.0 | Pesos base; runtime generico | Modelo origen sin optimizacion Jetson |
| google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant | no disponible | no disponible | Apache 2.0 | Asistente de draft para especulacion | Emparejado con el modelo principal |
| Alternativas de borde comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Exclusividad de hardware: los kernels estan compilados para SM87 (ga10b, Jetson Orin); no funciona en GPUs de escritorio ni en otras arquitecturas sin recompilacion.
- Dependencia de runtime: solo es ejecutable con `flare` v0.5.1+ de NVIDIA/hyperflare-inference; no hay soporte para vLLM, llama.cpp, Ollama, TGI ni GGUF.
- El frontend de audio esta deshabilitado intencionalmente, por lo que el modelo no procesa audio aunque el modelo base pudiera soportarlo.
- En Jetson Orin Nano de 8 GB es necesario el offload de PLE a NVMe y limpiar caches de pagina antes de lanzar; sin ello no hay headroom suficiente para KV cache.
- La rama `main` es solo de metadatos; los pesos reales estan en la rama `ga10b` y el repo pesa 4,2 GB.
- Licencia Apache 2.0 declarada en la model card, pero el modelo base es Gemma 4 de Google; conviene verificar las condiciones de uso del modelo origen antes de produccion.
- Sesgos conocidos, riesgo de alucinacion y limitaciones idiomaticas: no disponibles en la informacion proporcionada.
- El modelo se sirve bajo el nombre `Gemma-4-E2B` en la API; verificar compatibilidad de clientes que validen el nombre del modelo.
- Descargas y likes registrados: 0; el repositorio es reciente (creado 2026-12-20) y no hay evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Gemma-4-E2B-Jetson-Flare
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Asistente especulativo: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Imagen para Jetson Orin Nano 8 GB: https://github.com/local-inference-lab/jetson-orin-slim
