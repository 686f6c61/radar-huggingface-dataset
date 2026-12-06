# Aitherium/AitherZeal-35B-v2-LB2-v2

## Resumen

AitherZeal-35B-v2-LB2-v2 es una cuantización extrema de tipo sub-1-bit del modelo Qwen/Qwen4-35B-A3B, desarrollada por Aitherium. Comprime los pesos de los expertos enrutados de una arquitectura MoE de 35B parámetros totales (32,21B en expertos enrutados, 40 capas × 256 expertos) en un único fichero GGUF de 5,207 GiB (5.591.492.480 bytes) mediante una cuantización de rango mixto con importancia ponderada, etiquetada como `TYPE_LB2_BIN` (tipo GGUF 150) a 0,787 bits por parámetro.

El objetivo del proyecto es ejecutar un modelo de 35B parámetros íntegramente dentro de una pestaña de navegador Chromium con WebGPU sobre una GPU de portátil de 12 GB, sin instalación. Para ello combina el streaming por rangos de bytes desde Cloudflare R2 con un servicio Edge PLE (Per-Layer Embedding) que sirve las incrustaciones por capa a razón de 1.408 bytes por token. El resultado declarado es de 20,88 tok/s en decodificación con PLE cacheado y entre 3,31 y 4,03 tok/s con PLE remoto por WAN.

Es relevante porque demuestra una vía práctica para llevar modelos MoE de gran tamaño a entornos de borde (navegador, GPU de consumo) mediante cuantización agresiva más streaming selectivo, manteniendo una paridad exacta de tokens codiciosos (44/44) frente a la implementación nativa en CUDA del propio motor `awzeal`. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), 40 capas × 256 expertos enrutados |
| Parametros totales | 35B (32,21B en pesos de expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `TYPE_LB2_BIN` (tipo GGUF 150), sub-1-bit, 0,787 bpp / 0,7866 bpp en expertos enrutados; PLE en `Q5_0` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (5.591.492.480 bytes / 5,2075 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa, sumando 32,21B parámetros en pesos de expertos. AitherZeal-35B-v2-LB2-v2 no reentrena el modelo: aplica una cuantización post-entrenamiento de "importancia ponderada con rango mixto" de sala limpia (clean-room), que asigna distinto rango a distintos tensores según su importancia. El fichero contiene 841 tensores no pertenecientes al PLE y 83 entradas de KV.

La innovación técnica principal es la separación del módulo de incrustaciones por capa (PLE) del fichero de pesos: las incrustaciones se sirven por streaming desde un servicio Edge (`ple.a30.services`) en filas `Q5_0` (160.003.584 filas, 161 fragmentos en R2), consumiendo 1.408 bytes por token. Esto permite que el cuerpo del modelo quepa en memoria de GPU de consumo mientras las incrustaciones se resuelven por red o caché local. El proyecto incluye además un motor propio (`awzeal`), una variante WASM SIMD128 de 31,2 KB para el modelo compañero de 4B, y decodificación especulativa MTP (multi-token prediction) en el checkpoint flagship. No se documentan en la información disponible los datos de entrenamiento originales ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Razonamiento de múltiples pasos en bucle de agente dentro del navegador (la demo `/os` ejecuta un bucle agéntico de escritorio).
- Ejecución local en WebGPU sin instalación, con paridad exacta de tokens frente a CUDA.
- Inferencia con streaming de pesos por rangos HTTP 206 desde R2 y streaming de PLE por WAN.
- Soporte de decodificación especulativa MTP en el checkpoint flagship asociado (168–179 tok/s, pérdida de 0,2467 GiB).
- Capacidad de visión en el checkpoint flagship asociado (57 tok/s con `mmproj`); no confirmada para este checkpoint LB2.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Demostración de IA en navegador sin instalación: el modelo se carga en una pestaña de Chromium con WebGPU y sirve como escaparate técnico de inferencia de un MoE de 35B en una GPU de portátil de 12 GB, con 20,88 tok/s en decodificación con PLE cacheado.
- Agente de escritorio local en el borde: la demo `/os` ejecuta un bucle agéntico multi-paso íntegramente en el navegador, adecuado para prototipos de asistentes que no pueden enviar datos a un servidor central.
- Evaluación de cuantización sub-1-bit: sirve como referencia reproducible (checksum SHA-256 verificado, paridad 44/44) para investigadores que estudian los límites de la cuantización extrema en MoE.
- Investigación de streaming de pesos: el par GGUF + servicio PLE permite experimentar con arquitecturas de serving que separan pesos e incrustaciones y las sirven por red, útil para estudiar latencia y throughput en escenarios WAN.
- Despliegue en entornos con GPU de consumo: con 5,836 GiB residentes y 6,876 GiB de pico en búferes WebGPU, encaja en portátiles gaming de 12 GB para pruebas de concepto de inferencia local.
- Reproducibilidad y auditoría de artefactos: los comandos `curl` con verificación de checksum permiten validar la integridad del stream R2 y del manifiesto PLE en pipelines de CI, útil para equipos que necesitan cadena de custodia del modelo.

## Benchmarks y rendimiento

Medidos en una NVIDIA GeForce RTX 5070 Laptop GPU (12.231 MiB GDDR7) con Chromium Dawn/Vulkan WebGPU y, de forma nativa, en DGX Spark GB10, con B=1 y temperatura 0:

| Métrica | Valor |
|---|---|
| Carga en frío (globals / 40L completo) | 3.261,1 ms / 20.241,2 ms |
| Carga en caliente desde IndexedDB (globals / 40L completo) | 2.352,3 ms / 9.325,3 ms |
| Búferes WebGPU residentes / pico | 5,836 GiB / 6,876 GiB |
| Delta VRAM en `nvidia-smi` (frío / pico) | +6,024 GiB / +7,169 GiB |
| Decodificación WebGPU con PLE cacheado (paso 40L) | 20,88 tok/s (47,9 ms/paso mediano, 76 pasos) |
| Decodificación WebGPU con PLE remoto WAN | 3,31–4,03 tok/s (mediana) |
| Paridad codiciosa 40 capas vs CUDA `awzeal` | 44/44 (100,0% de coincidencia exacta) |

El checkpoint flagship asociado reporta 250/345 (73,2%) en AitherBench, 168–179 tok/s con MTP sin pérdida y 57 tok/s con visión `mmproj`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,836 GiB residentes y 6,876 GiB de pico en búferes WebGPU; +7,169 GiB de pico medidos en `nvidia-smi`.
- GPU recomendadas: NVIDIA RTX 5070 Laptop GPU (12 GB) verificada; DGX Spark GB10 para ejecución nativa CUDA.
- Cabe en GPU de consumo de 12 GB; no se documentan pruebas en GPUs de 8 GB.
- Despliegue: navegador Chromium con WebGPU (Dawn/Vulkan), motor nativo `awzeal` en CUDA, streaming por rangos HTTP 206 desde Cloudflare R2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,9 ms por paso (20,88 tok/s) con PLE cacheado; 3,31–4,03 tok/s con PLE remoto; carga en caliente de 9,3 s para las 40 capas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-LB2-v2 | 35B (MoE) | no disponible | sub-1-bit (0,787 bpp) | Apache-2.0 | GGUF + streaming R2 |
| AitherZeal-35B-v2-PTQ1_0-MoTE (mismo autor) | 35B (MoE) | no disponible | 1,75 bpw, 8,81 GiB | Apache-2.0 | GGUF |
| AitherBits-4B-v2-PTQ1_0 (mismo autor) | 4B | no disponible | ternario, 2,39 GiB | Apache-2.0 | GGUF + WASM |

No se dispone de datos de benchmarks comparables frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La cuantización sub-1-bit (0,787 bpp) implica una degradación de calidad no cuantificada en la información disponible; la paridad 44/44 se refiere a coincidencia de tokens con el propio motor, no a calidad frente al modelo base en FP16.
- El modo con PLE remoto depende de la red: cae a 3,31–4,03 tok/s y añade dependencia de un servicio externo (`ple.a30.services`) y de Cloudflare R2.
- Requiere navegador Chromium con WebGPU y una GPU de al menos 12 GB para la experiencia verificada; no se documenta comportamiento en hardware inferior.
- Riesgo de alucinación inherente al modelo base; no se reportan evaluaciones de sesgo.
- Aunque la licencia es Apache-2.0, el uso comercial del modelo base Qwen4-35B-A3B debe verificarse contra los términos del modelo original.
- El ecosistema de herramientas es propietario (`awzeal`, servicio PLE, manifiestos R2); la portabilidad a otros runners no está documentada.
- La fecha de creación del repositorio (2026-12-06) y el recuento de descargas y likes (0) indican un artefacto muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint flagship PTQ1_0-MoTE: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Checkpoint compañero 4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Demo en navegador: https://aitherium.com/os
- Demo en navegador (app): https://app.aitherium.com
- Demo en navegador (live): https://live.agentvs.ai
- Portal de artefactos: https://artifacts.aitherium.com
- Manifiesto: https://artifact.aitherium.com/manifest.json
- Stream R2 del GGUF: https://weights.aitherium.com/AitherZeal-35B-v2-LB2-v2.gguf
- Stream R2 del 4B: https://weights.aitherium.com/AitherBits-4B-v2-Qwen35-PTQ1_0.gguf
- Servicio Edge PLE: https://ple.a30.services
- GitHub: https://github.com/Aitherium/aitherkvcache
- Release: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-lb2-v2
- Blog (35B MoE en navegador): https://blog.aitherium.com/blog/running-35b-moe-in-browser-webgpu-awzeal-vs-prismml-bonsai
- Blog (familia AitherZeal): https://blog.aitherium.com/blog/aitherzeal-35b-v2-and-aitherbits-4b-capstone-release
- Blog (awzeal.wasm): https://blog.aitherium.com/blog/awzeal-wasm-4b-ternary-in-31kb-wasm-simd128
