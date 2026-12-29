# BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-ora31map-radiance

## Resumen

Muse Glimmer 1.5 30B Uncensored (quantizado GPTQ 3.5 bpw en formato Radiance `.rad`) es una versión cuantizada del modelo base BF16 `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, a su vez derivado de `meta-models/Muse-Glimmer-1.5-30B` (Apache-2.0) mediante ablación direccional sobre 104 tensores `o_proj`/`down_proj` en las capas 0–51. El autor es el usuario de Hugging Face BZHYW, y la cuantización se ha realizado con GPTQ con codificación trellis (TCQ) y calibración RADGRAM2.

El modelo tiene 52 capas de transformer, un tower de visión (`v.*`), un drafter especulativo DFlash2 embebido (`dflash.*`), archivo único de 19.079.098.360 bytes (17,77 GiB) con 1.261 tensores de pesos, tokenizador y plantilla de chat (202.048 tokens) incrustados. La asignación de bits por capa (`ora31map`) replica el mapa del release GGUF de 3.1 bpw de Ora (`oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF`), reexpresado en códigos de Radiance.

Es relevante para quienes trabajan con GPU consumer RDNA4 (gfx1201, RX 9070 XT 16 GB) y necesitan cargar un modelo de ~30 B con contexto largo (131.072 tokens) usando el runtime Radiance, la decodificación especulativa integrada y KV cache i4r. El formato `.rad` no es compatible directamente con `transformers`, vLLM ni llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con tower de visión y drafter especulativo DFlash2 embebido |
| Parámetros totales | ~30 B (según nombre del modelo; no se desglosa en la información disponible) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuración de evaluación del autor, `max-model-len: 131072`) |
| Tipos de cuantización | GPTQ + TCQ: u5 (34 capas `attn_v`), u4 (18 capas `attn_v`, 10 capas `ffn_down`, q/gate/k/output), u3 (`ffn_gate_up`) y drafter; RTN i8 (output y visión), u2 draft_head |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance `.rad` (contenedor RAD2, 1.261 tensores, 17,77 GiB) |

## Arquitectura y entrenamiento

Arquitectura transformer de 52 capas con tower de visión y un drafter especulativo DFlash2 integrado que sirve como modelo asistente para decodificación especulativa (`num-speculative-tokens: 15`, profundidad de árbol 15, sin coupling, TP 1). Los bloques de atención usan proyecciones `attn_q`, `attn_gate`, `attn_k`, `attn_v`, `attn_output`; los bloques de FFN usan `ffn_gate_up` y `ffn_down`. El modelo base hereda de Muse Glimmer 1.5 30B (Apache-2.0) y la versión "Uncensored" aplica ablación direccional sobre 104 tensores `o_proj`/`down_proj` en las capas 0–51. La alpha indicada es 1.0, es decir, sin mezcla con tensores originales de Meta.

La cuantización fue realizada con GPTQ con codificación trellis (`tcq=16`, `tcq_code=mad`, `tcq_order=1`, `damp=0.01`, `block=1x*`), transformada FWHT-128 y escala por fila `scale=f32`. La calibración RADGRAM2 usa gramáticas de activación de `gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration` (un Gram por capa × proyección, TP rank 0) sobre un corpus de 1.243 documentos (~12,9 M caracteres) con `HuggingFaceH4/ultrachat_200k`, `ise-uiuc/Magicoder-OSS-Instruct-75K` y `meta-math/MetaMathQA`, más 10 documentos holdout de trazas largas. El proceso de construcción (Radiance 2.13.0 `rad-convert`) se realizó en dos pasadas: primero los 689 pesos no-trunk (output i8, visión i8, drafter u3/u2) y luego la conversión in-place de las capas del trunk. No se detalla en la información si el entrenamiento original incluyó RLHF o DPO.

## Capacidades

- Generación de texto con `temperature=1.0`, `top_p=0.95`, `top_k=64` según recomendación del modelo base.
- Razonamiento configurable mediante el parámetro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`.
- Capacidad de visión: incluye tower de visión (`v.*`) cuantizado a i8 y opción `vision-tower-placement: ram`.
- Decodificación especulativa integrada mediante el drafter DFlash2 (15 tokens especulativos, árbol de profundidad 15).
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo agente y multi-step reasoning: no disponible de forma explícita; el `reasoning_effort` sugiere cierto nivel de razonamiento controlado.

## Casos de uso

- Inferencia local en GPU consumer RDNA4: con 17,77 GiB de pesos y una RX 9070 XT de 16 GB, la carga usa `embedding-placement: ram` y `vision-tower-placement: ram` para liberar VRAM, pensado para equipos Windows 11 + WSL2 + podman con `/dev/dxg` y `RADIANCE_DXG=1`.
- Conversaciones con contexto muy largo: el límite de 131.072 tokens permite resumir o analizar documentos extensos, con KV cache `i4r` y 2 slots concurrentes (`max-num-seqs: 2`).
- Generación de código: el corpus de calibración incluye `Magicoder-OSS-Instruct-75K`, lo que indica exposición a instrucciones de programación, aunque no se publican resultados específicos de HumanEval.
- Razonamiento matemático: la inclusión de `MetaMathQA` en el corpus de calibración apunta a exposición a problemas matemáticos; no hay benchmarks asociados.
- Evaluación de técnicas de cuantización: comparar la asignación `ora31map` (34 matrices `attn_v` en u5, 10 `ffn_down` en u4) frente a otras recetas de cuantización en el mismo runtime.
- Modelos sin censura para investigación: la versión ablacionada permite estudiar el efecto de la ablación direccional sobre el comportamiento y la calidad de las respuestas frente al base.
- Despliegue en entornos sin soporte de `transformers`/vLLM: el formato `.rad` y el runtime Radiance permiten ejecutar cuantizaciones GPTQ-TCQ que esos backends no cargan de forma nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones propias del autor "no son comparables a las cifras publicadas del modelo base", aunque se menciona una tabla de mediciones que no aparece completa en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 17,77 GiB de pesos; con KV cache `i4r`, `max-model-len: 131072`, `max-num-seqs: 2`, `gpu-headroom-mib: 96`, `mm-max-patches: 4096` y `max-num-batched-tokens: 1024`. No se indica una cifra total de VRAM.
- GPU verificada: AMD RX 9070 XT 16 GB (gfx1201) configurada como objetivo de compilación (`GPU_TARGETS=gfx1201`), con `embedding-placement: ram` y `vision-tower-placement: ram`.
- Compatibilidad con GPU consumer: sí, en GPUs con al menos ~18 GiB de VRAM para pesos más overhead, o en configuraciones que descarguen embeddings y tower de visión a RAM como la del autor.
- Otras GPU (A100, H100, RTX 4090): no disponible; el build está compilado para gfx1201.
- Despliegue: Radiance 2.13.0 (no compatible con vLLM, llama.cpp ni `transformers`). Configuración TP 1, `num-speculative-tokens: 15`, `prefix-cache-mib: 0`.
- Entorno del autor: Ryzen 7 7800X3D, 32 GB RAM, Windows 11 + WSL2 Ubuntu 24.04 + podman (`/dev/dxg`), variables `RADIANCE_DXG=1`, `HSA_ENABLE_DXG_DETECTION=1`, `GLIMMER_RAD_TREE=1`, `GLIMMER_RAD_CHAIN=1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-ora31map-radiance | ~30 B | 131.072 | Radiance `.rad` | Apache-2.0 | Este repositorio |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30 B | No disponible | BF16 | Apache-2.0 | Base del anterior |
| oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF | ~30 B | No disponible | GGUF (3.1 bpw) | No disponible | Fuente del mapa de bits |
| meta-models/Muse-Glimmer-1.5-30B | ~30 B | No disponible | No disponible | Apache-2.0 | Modelo raíz |

Los datos de benchmarks comparativos entre estas variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El formato `.rad` solo es cargable con Radiance 2.13.0 compilado para el objetivo correcto (gfx1201 en este build); no funciona en `transformers`, vLLM ni llama.cpp.
- La ablación direccional aplicada en la versión Uncensored puede degradar capacidades de razonamiento, seguridad y alineación; no hay benchmarks publicados en la información disponible que lo verifiquen.
- El modelo está compilado para RDNA4/gfx1201; usarlo en otra GPU requiere recompilar.
- La cuantización de 3,5 bpw con GPTQ-TCQ introduce pérdida de calidad respecto al BF16 base; el autor solo indica que las mediciones propias no son comparables a las oficiales.
- El proceso de prueba para empujar `blk.0.ffn_gate_up` a u2 fue rechazado por los kernels trellis de Radiance (`no trellis kernel for tcq=16 with 2-bit codes`), lo que ilustra limitaciones de combinaciones soportadas.
- El repositorio se declara no afiliado, no patrocinado ni respaldado por Meta, OpenUncensored ni Ora.
- Riesgo de alucinación: inherente a modelos generativos; no se aportan métricas de fidelidad.
- Idiomas soportados no documentados: impide garantizar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero la versión Uncensored elimina salvaguardas de contenido, lo que puede no cumplir con políticas de contenido en producción.
- Descargas y likes cero en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-ora31map-radiance
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Referencia de asignación (GGUF 3.1 bpw): https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Dataset de calibración: https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Toolkit de compilación en WSL: https://github.com/bruns20/radiance-wsl
