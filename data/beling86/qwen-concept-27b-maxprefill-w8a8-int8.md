# Beling86/Qwen-Concept-27B-MaxPrefill-W8A8-INT8

## Resumen

Qwen-Concept-27B-MaxPrefill-W8A8-INT8 es una cuantización mixta W8A8 en INT8 del modelo ConceptCountry/qwen-concept-27b, publicada por el usuario Beling86. El modelo base emplea la arquitectura Qwen3_5ForCausalLM (texto únicamente, con la torre de visión eliminada y una cabeza MTP en BF16 sin tocar en `model-mtp.safetensors`). La cuantización está optimizada específicamente para maximizar el rendimiento de prefill en GPUs Ampere (sm_80), un perfil poco habitual en recetas estándar de cuantización.

El punto diferencial de esta ficha es su enfoque "MaxPrefill": en lugar de aplicar W8A8 a todas las capas lineales, selecciona empíricamente 26 módulos atípicos (9 `mlp.down_proj` y 17 `linear_attn.out_proj`) y los mantiene en W8A16 con `group_size=128` (Marlin), permitiendo que el 94,5% de los FLOPs de prefill (374 de 400 módulos) se ejecuten en Tensor Cores INT8. El resultado declarado es un +24,2% de velocidad media de prefill en single-stream y +13,0% en batch de N=5 frente a una receta W8A8 estándar, con una penalización mínima de fidelidad (+0,00143 de KLD media).

Es relevante porque demuestra que la cuantización selectiva por módulo puede dar ganancias sustanciales de rendimiento en hardware Ampere sin degradar la calidad, y porque incluye una evaluación de fidelidad end-to-end detallada por dominio (reasoning, chat, long, code, agentic_code, prose_mix) con divergencia KL de vocabulario completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer con capas de atención lineal, texto únicamente) |
| Parámetros totales | no disponible (el recuento de parámetros del repo está sin verificar y no debe usarse para inferir tamaño) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según el comando de servicio con `--max-model-len 262144`) |
| Tipos de cuantización | W8A8 INT8 (374 módulos) + W8A16 group_size=128 Marlin (26 módulos); SmoothQuant + GPTQ con compressed-tensors; cabeza MTP en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15 shards de backbone + `model-mtp.safetensors` de 849 MB en BF16) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3_5ForCausalLM de solo texto, con la torre de visión eliminada y una cabeza MTP (multi-token prediction) preservada en BF16. La arquitectura combina capas de atención lineal (`linear_attn.out_proj`) con capas MLP (`mlp.down_proj`), lo que explica la selección de módulos atípicos en la cuantización. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La cuantización se realizó con `compressed-tensors` y `llm-compressor` de Neural Magic: escalas de activación SmoothQuant plegadas en los pesos de las capas precedentes, seguido de GPTQ secuencial activation-aware calibrado con 384×2048 = 786K tokens de un corpus nativo que cubre chat, código agéntico, código, razonamiento con etiquetas think, contexto largo y prosa. La innovación clave es la selección empírica de 26 módulos "outlier sink" que se protegen en W8A16 (Marlin) para evitar pérdida de calidad, mientras el resto (374/400, 94,5% de los FLOPs de prefill) corre en INT8 con `CutlassInt8ScaledMM`. Incluye soporte verificado para decodificación especulativa DFlash2 con K=7 (longitud media de aceptación 5,10 tokens, 58,51% de aceptación sobre 34.320 borradores).

## Capacidades

- Generación de texto conversacional y de razonamiento (modo think con etiquetas think, parser `qwen3`).
- Generación de código y código agéntico (evaluado en dominios `code` y `agentic_code`).
- Soporte de tool calling / function calling mediante parser `qwen3_xml` y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso (el modo think y el parser de razonamiento están integrados en el despliegue vLLM).
- Contexto largo de hasta 262.144 tokens con prefix caching y chunked prefill habilitados.
- Decodificación especulativa con DFlash2 (K=7) para acelerar la generación.
- Capacidades multilingües: no disponibles (el campo de idiomas no está declarado).
- Capacidades de visión: no disponibles (la torre de visión fue eliminada; el modelo es solo texto).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- Generación de código en producción: el soporte de tool calling (parser `qwen3_xml`) y el modo agéntico permiten integrarlo en pipelines de CI/CD para revisión, generación de parches o ejecución de herramientas.
- Agentes autónomos multi-paso: el modo think y el parser de razonamiento `qwen3` habilitan cadenas de razonamiento explícitas, adecuadas para tareas de planificación y ejecución de herramientas.
- Procesamiento de documentos largos: con 262K de contexto y chunked prefill, es apto para resumen y extracción sobre contratos, informes o bases de código extensas.
- Despliegue en hardware Ampere con presupuesto de VRAM ajustado: la cuantización W8A8 reduce el footprint a 28,26 GiB en disco y ~31,25 GiB en VRAM con DFlash2, permitiendo servir en GPUs de 64 GB como la CMP 170HX.
- Servicio de alto throughput en batch: el +13,0% de prefill en batch N=5 y el +2,6% de decode en batch lo hacen adecuado para cargas concurrentes de 5 prompts de hasta 66K tokens.
- Evaluación de fidelidad de cuantizaciones: la metodología y las métricas KLD por dominio sirven como referencia para equipos que comparan recetas de cuantización.

## Benchmarks y rendimiento

Rendimiento declarado frente a un checkpoint W8A8 estándar (288/400, 8,88 BPW) en 1× NVIDIA CMP 170HX 64GB (GA100 sm_80), vLLM v0.32.0 y DFlash2 K=7:

| Métrica | W8A8 estándar (288/400) | MaxPrefill (374/400) | Ganancia |
|---|---:|---:|---:|
| Prefill single, media (3,9K–65,9K) | 2.619,1 tok/s | 3.252,9 tok/s | +24,2% |
| Prefill single @ ~3,9K / ~8,0K | 2.936,5 / 2.950,3 | 3.729,7 / 3.734,1 | +27,0% / +26,6% |
| Prefill single @ ~16,3K / ~32,9K / ~65,9K | 2.764,8 / 2.453,3 / 1.990,8 | 3.457,7 / 2.992,8 / 2.350,1 | +25,1% / +22,0% / +18,0% |
| Prefill batch (N=5) 3,9K–32,9K | 2.559,3 tok/s | 2.892,6 tok/s | +13,0% |
| Decode single (4×4096 tok) | 97,8 tok/s | 87,8 tok/s | -10,2% |
| Decode batch (N=5) | 336,4 tok/s | 345,1 tok/s | +2,6% |
| DFlash2 (K=7) longitud media de aceptación | — | 5,10 tok/step (58,51%) | Verificado |

Fidelidad end-to-end (KLD de vocabulario completo, 48×512 = 24.528 posiciones, 5 dominios, vocab 248.320, cuantización dinámica por token en los 374 módulos W8A8):

| Dominio | Ventanas | KLD media | KLD mediana | Top-1 agree |
|---|---:|---:|---:|---:|
| reasoning (think) | 8 | 0,00983 | 0,00050 | 98,09% |
| chat | 8 | 0,02699 | 0,00047 | 97,85% |
| long | 8 | 0,03343 | 0,00199 | 96,80% |
| code | 4 | 0,04986 | 0,00096 | 96,58% |
| agentic_code | 4 | 0,01553 | 0,00310 | 96,28% |
| prose_mix | 16 | 0,01381 | 0,00506 | 95,10% |

Global W8A8 end-to-end: top-1 agreement 96,56%, KLD media 0,02176, KLD mediana 0,00208, P99 KLD 0,21069, PPL 48,6788 → 48,7582 (+0,001631). Componente weight-only (hooks de activación desactivados): top-1 96,55%, KLD media 0,02033, PPL 48,6788 → 48,6101 (-0,001413). Penalización media de activación INT8: +0,00143 KLD, -0,00002 KLD mediana, 0,00% de caída de top-1.

## Requisitos de hardware

- VRAM estimada: ~31,25 GiB de pesos con DFlash2 (3,58 GiB); footprint en disco de 28,26 GiB (15 shards de backbone + 849 MB de `model-mtp.safetensors` en BF16).
- GPU objetivo: Ampere (GA100 sm_80), validado en 1× NVIDIA CMP 170HX 64GB. La receta INT8 con `CutlassInt8ScaledMM` está pensada para Tensor Cores INT8 de Ampere.
- Cabe en GPU de consumo: no disponible (no se han publicado pruebas en RTX 4090 ni similares; el tamaño de pesos de ~31 GiB supera la VRAM de GPUs de consumo de 24 GB).
- Despliegue: vLLM v0.32.0 con `--dtype bfloat16`, `--language-model-only`, `--max-model-len 262144`, `--kv-cache-dtype fp8`, `--mamba-cache-mode align`, `--enable-prefix-caching`, `--enable-chunked-prefill`, configuración especulativa DFlash2 y `--trust-remote-code`.
- Nota de VRAM para 64 GB: con DFlash2, dejar ~30,5 GB para KV cache (`--kv-cache-memory-bytes 30500000000`) al servir 5 prompts concurrentes de 66K.
- Latencia y throughput: prefill single medio de 3.252,9 tok/s (rango 3,9K–65,9K); decode single 87,8 tok/s; decode batch N=5 345,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Concept-27B-MaxPrefill-W8A8-INT8 | no disponible (base 27B por nombre) | 262.144 | Prefill 3.252,9 tok/s; decode single 87,8 tok/s | apache-2.0 | Hugging Face (98 descargas) |
| W8A8 estándar 288/400 (8,88 BPW) | no disponible | 262.144 | Prefill 2.619,1 tok/s; decode single 97,8 tok/s | no disponible | checkpoint de referencia citado por el autor |
| ConceptCountry/qwen-concept-27b (BF16) | no disponible | no disponible | referencia de fidelidad (PPL 48,6788) | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repo está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM; el tamaño "27B" proviene del nombre del modelo base, no de una medición confirmada.
- La cuantización introduce una pérdida de fidelidad medible: top-1 agreement global del 96,56% y KLD media de 0,02176 frente a BF16; el dominio `code` presenta la mayor KLD media (0,04986).
- El decode single empeora un 10,2% frente a la receta W8A8 estándar (87,8 vs 97,8 tok/s); la ganancia se concentra en prefill.
- La receta está optimizada para Ampere (sm_80); el rendimiento en otras arquitecturas (Hopper, Ada, Blackwell) no está documentado.
- Requiere `--trust-remote-code` y vLLM v0.32.0 o superior para el soporte de DFlash2 y los parsers `qwen3`/`qwen3_xml`.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe.
- El modelo es solo texto (torre de visión eliminada); no admite entradas de imagen.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: apache-2.0, sin restricciones comerciales conocidas, pero la licencia del modelo base no está confirmada en la información proporcionada.
- El checkpoint tiene 98 descargas y 0 likes; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Qwen-Concept-27B-MaxPrefill-W8A8-INT8
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Modelo de borrador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
