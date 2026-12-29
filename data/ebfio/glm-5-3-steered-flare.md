# ebfio/GLM-5.3-Steered-FLARE

## Resumen
GLM-5.3-Steered-FLARE es un runtime core propietario para el modelo GLM-5.3, publicado por el usuario ebfio sobre Hugging Face el 21 de diciembre de 2026. Se trata de un formato "Flare" que empaqueta los pesos preparados, kernels CUDA compilados específicamente para la arquitectura SM103 (Blackwell Ultra) y grafos de ejecución CUDA capturados, con el objetivo de ejecutar el modelo completo de 753B parámetros en una única GPU NVIDIA GB300 (250,7 GiB HBM3e) sobre DGX Station. No es un modelo de propósito general distribuible en `safetensors` o `GGUF`: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.

El modelo base es `zai-org/GLM-5.3` (`GlmMoeDsaForCausalLM`), una arquitectura MoE de 78 capas con 256 expertos enrutados top-8 más un experto compartido, atención MLA pura con índice compartido DSA, y 202.752 tokens de contexto nativo. El autor toma la cuantización NVFP4 de `AxionML/GLM-5.3-NVFP4` y aplica cambio dinámico de precisión "4-over-6", un head `lm_head` en BF16, y un drafter de decodificación especulativa DFlash2 (`incoai/GLM-5.3-DFlash2`, 6 capas, aceptación depth-1 del 84,05%).

La peculiaridad más destacable es la inclusión de un *steering* de activaciones conmutable en tiempo de ejecución (`steering_scale` entre 0,0 y 1,0), que permite servir el modelo original sin modificar (0,0) o una versión "abliterated" con guardrails `L77` (1,0) en el mismo proceso, sin recargar pesos y con aislamiento de caché de prefijo por petición. El repo ocupa 411,9 GB y declara licencia `zai-model-license`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con MLA (Multi-head Latent Attention) y DSA (shared-indexer), 78 capas, `GlmMoeDsaForCausalLM` |
| Parámetros totales | 753B (según model card) |
| Parámetros activos | top-8 de 256 expertos enrutados + 1 experto compartido; total activo no disponible |
| Longitud de contexto | 202.752 tokens nativos; KV cache configurada hasta 1.048.576 tokens (46,7 GiB HBM3e, 603 slots) |
| Tipos de cuantización | NVFP4 dinámico "4-over-6" en MoE; MXFP8 en atención y proyecciones de experto compartido; `lm_head` en BF16 |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | `zai-model-license` (categoría `other`, archivo `LICENSE` en el repo) |
| Formato de pesos | Formato propietario Flare `.core` (pesos preparados + kernels CUDA + grafos capturados) |

Otras características técnicas: dependencia de SM103, arquitectura `aarch64`, binario `flare` standalone (`sha256: afd05090c7bde30c58ca42b1bb1a3bd4ca992df61b8ebc0e6130f1065811deba`), construido sobre `NVIDIA/hyperflare-inference@v0.7.10` con PRs #1406, #1388 y #1393. Repo: 411,9 GB.

## Arquitectura y entrenamiento
El modelo subyacente es GLM-5.3, un transformer MoE de 78 capas con 256 expertos enrutados (top-8) más un experto compartido, atención MLA (Multi-head Latent Attention) y un índice compartido DSA (DeepSeek Sparse Attention), con 202.752 tokens de contexto nativo. Esta runtime core no entrena el modelo: lo adapta y cuantiza a partir de la versión NVFP4 publicada por AxionML.

Sobre esa base, el autor aplica varias optimizaciones de inferencia: cuantización dinámica "4-over-6" NVFP4 en el MoE implementada en CuTe-DSL con kernel `csf_tma_v2`; táctica MoE multicast `512×16_2×1` de 2 CTA (coseno de 0,999992 a M=8); un stager de prefill TMA de 8 SM (86 filas) que alcanza 9,00 ms/capa frente a 14,65 ms/capa de la variante DMA de 2 streams; lookahead shadow de 2 capas solapado en un stream compartido (`shared_shadow_stream`) con hit rate HBM del 83,41%; y un grupo global de HBM de 8.192 slots sin uso de disco. Además incorpora un drafter de decodificación especulativa DFlash2 de 6 capas en MXFP8 con aceptación depth-1 del 84,05% y grafos `SCORED_PREFILL` con cálculo de logprobs de prompt. No se indica información sobre datos de entrenamiento originales, RLHF/DPO ni composición del dataset de GLM-5.3: no disponible.

El componente "steered" es un vector de dirección de activaciones (`v3.5` dual-mode) aplicado en una capa concreta (posiblemente L77, dado el nombre de los guardrails), con un sidecar de guardrails `L77` que induce salida anticipada en tiempo de ejecución. Se conmuta por petición con `steering_scale` en `[0.0, 1.0]`, sin coste adicional de VRAM (0 B de HBM persistente) y con aislamiento automático de caché de prefijo por valores de `core_parameters`.

## Capacidades
- Generación de texto en modo single-turn y multi-turno con ventana de contexto nativa de 202.752 tokens.
- Razonamiento y código: los benchmarks internos del autor evalúan dominios `code`, `chat`, `agentic` y `tool` (sin puntuaciones de MMLU/HumanEval publicadas en la model card).
- Soporte de tool calling y function calling: aparece como dominio de benchmark (`decode-tool-c1`, `decode-tool-c4`).
- Modo agente multi-paso: el autor reporta benchmarks `decode-agentic-c1/c2/c4`.
- Decodificación especulativa integrada con DFlash2 (6 capas MXFP8, `k = 7`, aceptación depth-1 del 83,6%–84,1%).
- Modo abliterated conmutable en tiempo de ejecución (`steering_scale = 1.0`) con guardrails opcionales `L77` (salida temprana).
- Cálculo de logprobs del prompt mediante grafos `SCORED_PREFILL` (opción `--prompt-logprobs`).
- KV cache 100% en VRAM: 1.048.576 tokens activos en 46,7 GiB, 603 slots compartidos, 0 evictions.
- No se mencionan capacidades multimodales (visión, audio) ni multilingüismo explícito.

## Casos de uso
- Inferencia on-premise de un modelo de 753B en un único nodo DGX Station GB300: el formato Flare permite servir el modelo completo sin repartir entre múltiples GPUs ni depender de disco, ideal para entornos con GPU aislada y alta confidencialidad de datos.
- Agentes autónomos de larga duración: la KV cache de 1M tokens residente al 100% en HBM3e permite mantener sesiones de agente con historial muy extendido y sin eviction, manteniendo coherencia a lo largo de miles de pasos.
- Enrutado de código y agentes coding en producción: la táctica MoE multicast `512×16_2×1` y DFlash2 elevan el throughput en escenarios `decode-code-c4` a ~101 tok/s, adecuado para asistentes de programación en IDE con latencia interactiva.
- Atención al cliente automatizada multi-turno: el modo `tool` y la ventana extendida permiten gestionar conversaciones con integración de herramientas sin truncar el contexto del cliente.
- Despliegue con guardrails regulados: el modo `steering_scale = 1.0` con sidecar `L77` permite render un modelo abliterated con salida temprana sobre respuestas problemáticas, alternando por petición con el modo base sin recargar pesos.
- Investigación en seguridad de modelos: el *steering* continuo en `[0.0, 1.0]` con aislamiento de caché de prefijo facilita estudios de ablación por petición sin reinstanciar el modelo ni recompilar grafos.
- Evaluación y monitorización con logprobs: los grafos `SCORED_PREFILL` (`--prompt-logprobs`) permiten servir puntuaciones de verosimilitud del prompt para filtrado, detección de alucinaciones en agentes o clasificación probabilística.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de rendimiento de inferencia del propio runtime sobre GB300:

| Métrica | Antes (`v3`) | Después (`v4`) | Delta |
|---|---|---|---|
| `decode-agentic-c1` | 70,02 tok/s | 75,01 tok/s | +7,1% |
| `decode-agentic-c2` | 83,90 tok/s | 89,19 tok/s | +6,3% |
| `decode-agentic-c2` (scale = 1.0) | 83,40 tok/s | 92,09 tok/s | +10,4% |
| `decode-code-c4` | 94,39 tok/s | 101,58 tok/s | +7,6% |
| `decode-chat-c4` | 90,34 tok/s | 95,09 tok/s | +5,3% |
| `decode-agentic-c4` | no disponible | 107,14 tok/s | — |
| `decode-tool-c1` (scale = 1.0) | 60,59 tok/s | 70,07 tok/s | +15,6% |
| `decode-tool-c4` (scale = 1.0) | 91,79 tok/s | 102,38 tok/s | +11,5% |
| Prefill TMA 8 SM (M=8192, capa 10) | 14,65 ms/capa (DMA) | 9,00 ms/capa | 1,63× |
| Coste prefill completo 75 capas dinámicas | — | 0,675 s | — |

Otras métricas: hit rate HBM del mover persistente 8-SM = 83,41%; aceptación DFlash2 depth-1 = 84,05% (rango 83,6%–84,1%); coseno de similitud del MoE multicast = 0,999992 a M=8; coseno del stager TMA = 0,999990; 0 NaNs.

## Requisitos de hardware
- VRAM: kernels y buffers de runtime + 46,7 GiB de KV cache HBM3e; el autor reporta 383,55 GiB de presupuesto total en GB300 (pesos + KV + grafos + pool global), siendo la GPU GB300 de 250,7 GiB HBM3e la única opción viable documentada.
- GPU: NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB HBM3e). Arquitectura host `aarch64` (Grace LPDDR5X por NVLink-C2C). No hay mención de soporte para H100, A100, RTX 4090 ni otras GPUs consumidoras.
- GPU de consumidor: no cabe en ninguna consumer GPU. No es compatible con RTX 4090, 3090, etc.; incluso las GPUs de datacenter Hopper/Ampere no son soportadas porque los kernels están compilados para SM103.
- Despliegue: exclusivamente mediante el binario `flare` standalone (`aarch64`) incluido en `main/bin/linux-aarch64/flare`. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato; para ello existe `AxionML/GLM-5.3-NVFP4` en safetensors estándar.
- Latencia y throughput: ver tabla de benchmarks (75–107 tok/s en decode según configuración y concurrencia `C`; 101,58 tok/s en `code-c4`).
- Requisitos de disco/estado: pool global de 8.192 slots HBM sin disco; 0 evictions; 0 spill de KV a host RAM.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye benchmarks estándar ni modelos comparables de la misma categoría (753B MoE con contexto largo y runtime core SM103). En el ecosistema Flare solo se mencionan los predecesores internos del propio autor (`v3` y `v4` dinámicos), no alternativas de terceros.

## Limitaciones y advertencias
- Repo de 411,9 GB y 0 descargas/0 likes en el momento de la ficha: proyecto experimental, de un único autor (`ebfio`), sin validación comunitaria ni histórico de uso.
- El formato Flare `.core` no es interoperable con prácticamente ninguna herramienta estándar de inferencia. El autor lo reconoce explícitamente en la model card.
- Requiere hardware muy específico y de difícil acceso: NVIDIA GB300 + host Grace aarch64. No se ha validado en otras GPUs y no se documenta soporte multiproceso/multinodo.
- Licencia `zai-model-license` (propietaria): no es una licencia permisiva y puede imponer restricciones para uso comercial y redistribución. Consultar el archivo `LICENSE` antes de producción.
- La model card no enumera los idiomas soportados ni incluye benchmarks estándar de calidad (MMLU, HumanEval, GSM8K); la evaluación del usuario debe apoyarse en pruebas propias.
- El modo "abliterated" está explícitamente etiquetado como tal: elimina mecanismos de rechazo del modelo base. El propio autor añade guardrails `L77` como mitigación, pero estos son opcionales y su eficacia no está cuantificada con métricas de seguridad.
- El modo abliterated puede introducir sesgos, aumentar el riesgo de alucinación o degradar el rendimiento fuera de los dominios de benchmark. `steering_scale = 1.0` debe tratarse como cambio de comportamiento del modelo, no como degeneración segura.
- La model card reporta únicamente benchmarks internos denominados `decode-*-cN`, sin equivalentes públicos ni descripción de metodología; el coseno reportado (0,99999+) es una similitud frente a la implementación de referencia, no una medida de calidad.
- Reproducción difícil: el binario `flare` depende de versiones exactas (`v0.7.10`) y PRs concretos de `hyperflare-inference`, con un hash de integridad `afd05090...`; cualquier actualización del stack puede invalidar el core.
- El modelo base es de terceros (`zai-org/GLM-5.3`) y esta core no documenta métricas de rendimiento base: si se necesita, hay que consultar la model card del autor original.

## Enlaces
- Repo en Hugging Face: https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE
- Rama de producción `--revision gb300`: https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE/tree/gb300
- Binario `flare` aarch64: https://huggingface.co/ebfio/GLM-5.3-Steered-FLARE/tree/main/bin/linux-aarch64
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3
- Cuantización NVFP4 base: https://huggingface.co/AxionML/GLM-5.3-NVFP4
- Cuantización NVFP4 alternativa: https://huggingface.co/RadixArk/GLM-5.3-NVFP4
- Drafter DFlash2: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Proyecto de inferencia `hyperflare-inference`: https://github.com/NVIDIA/hyperflare-inference
- PRs upstream referenciados: https://github.com/NVIDIA/hyperflare-inference/pull/1406 , https://github.com/NVIDIA/hyperflare-inference/pull/1388 , https://github.com/NVIDIA/hyperflare-inference/pull/1393
- `hyperflare-recipes`: https://github.com/local-inference-lab/hyperflare-recipes
