# Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW

## Resumen

Swift1.5-Qwen3.8-Flash-Next-3.55BPW es una cuantización de precisión mixta en formato AutoRound/GPTQ del modelo ukisai/Swift1.5-Qwen3.8-Flash-Next, publicada por el usuario Beling86. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura híbrida que combina capas de atención lineal GatedDeltaNet con mecanismos QSA (self_attn), e incluye un componente PLE (per-layer embedding) que se mantiene en FP8 y puede descargarse a SSD.

La cuantización emplea AutoRound 0.16.1 con los algoritmos SignRoundV2 y NeUQI, en formato simétrico auto_gptq compatible con Marlin, con un presupuesto medio de 3.5475 bits por peso. El resultado son 52.003 GiB de pesos GPU no-PLE más 47.7 GiB de shards PLE en FP8, diseñados para GPUs de 64 GiB (SM80/SM89/SM90) con capacidad de caché KV FP8 superior a 3×262k tokens en vLLM.

El interés de esta ficha reside en que documenta una receta de cuantización agresiva (W3/W4 en expertos MoE, W8 en atención y expertos compartidos) con métricas de divergencia KL frente al profesor BF16, lo que permite evaluar la pérdida de calidad introducida por la compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con GatedDeltaNet (linear_attn), QSA (self_attn) y PLE (per-layer embedding) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona capacidad de caché KV FP8 para más de 3×262k tokens en vLLM) |
| Tipos de cuantizacion | W4 g128, W3 g64, W3 g128, W8 g128; BF16/FP8 preservados en embed_tokens, lm_head, norms, routers, hyper-connections y PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AutoRound/GPTQ, compatible con Marlin) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 512 expertos enrutados y una arquitectura híbrida que alterna capas de atención lineal GatedDeltaNet con capas QSA. Incluye además un componente PLE (per-layer embedding) con IDs de capa [2] que se mantiene en FP8 oficial y ocupa 47.7 GiB, descargable a SSD mediante la opción `ple_ssd_offload` de vLLM. La cuantización elimina el componente MTP (multi-token prediction) y aplica "Zero W2", es decir, ningún módulo se cuantiza a 2 bits.

La receta de cuantización usa AutoRound 0.16.1 con SignRoundV2 y NeUQI, formato simétrico `auto_round:auto_gptq` compatible con Marlin, 500 iteraciones, 256 muestras de calibración empaquetadas de 2048 tokens, tamaño de batch 8 y un wrapper nativo 3D `WrapperGroupedMoE`. El calendario de precisión asigna W4 g128 a las capas 45–47, W3 g64 a las capas 1, 3 y 42–44, y W3 g128 a las 40 capas restantes; los expertos compartidos, GatedDeltaNet y QSA se mantienen en W8 g128. Las compuertas estáticas G1–G6 pasaron con 74.040 módulos cuantizados, 0 bloques NaN, 0 bloques sin mejora y una cobertura de gradiente de expertos con mínimo 0.979 y media 0.998.

## Capacidades

- Generación de texto y razonamiento en dominios de código, matemáticas, chat y prosa, según las métricas de divergencia KL reportadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: cuantización de precisión mixta con PLE en FP8 descargable a SSD y caché KV FP8 para contextos de más de 3×262k tokens en vLLM.
- Compatibilidad con vLLM (tag `vllm` en la model card) y con kernels Marlin.

## Casos de uso

- Despliegue en GPUs de 64 GiB con contexto largo: el modelo está diseñado para GPUs SM80/SM89/SM90 de 64 GiB con más de 3×262k tokens de caché KV FP8 en vLLM, lo que permite atender conversaciones o documentos muy extensos sin fragmentar el contexto.
- Inferencia de un MoE de gran tamaño en hardware de gama profesional: la cuantización a 3.55 BPW reduce los pesos no-PLE a 52.003 GiB, lo que hace viable cargar el modelo en una única GPU de 64 GiB en lugar de requerir múltiples aceleradores.
- Servicio de generación de código con vLLM: el dominio Code obtiene la mayor tasa de acuerdo top-1 (96.23%) frente al profesor BF16, por lo que es el escenario con menor pérdida de calidad tras la cuantización.
- Razonamiento matemático en producción: el dominio Math mantiene un acuerdo top-1 del 95.03% y una KL media de 0.05175, adecuado para pipelines de resolución de problemas con verificación posterior.
- Evaluación comparativa de recetas de cuantización: las métricas de divergencia KL por dominio permiten usar este checkpoint como referencia para medir el impacto de distintas recetas AutoRound sobre el mismo modelo base.
- Despliegue con offload de PLE a SSD: en entornos donde la VRAM es limitada, la opción `ple_ssd_offload` permite mantener los shards PLE en disco y liberar memoria para la caché KV.

## Benchmarks y rendimiento

Divergencia KL en FP32 sobre vocabulario completo frente al profesor BF16 (PLE activo, 24×1024):

| Dominio | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL (BF16 → cuantizado) |
|---|---:|---:|---:|---:|---:|
| Overall | 0.08698 ± 0.00228 | 0.00541 | 1.4743 | 92.71% | 3.331 → 3.469 |
| Code | 0.07157 | 0.00012 | 1.3962 | 96.23% | 1.691 → 1.738 |
| Math | 0.05175 | 0.00162 | 0.9873 | 95.03% | 2.280 → 2.307 |
| Chat | 0.07858 | 0.01654 | 1.0801 | 90.46% | 7.122 → 7.543 |
| Prose | 0.17127 | 0.00441 | 2.4889 | 91.06% | 1.869 → 1.966 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 52.003 GiB de pesos GPU no-PLE más 47.7 GiB de shards PLE en FP8 (descargables a SSD), más la caché KV FP8. El tamaño total del repo es de 107.1 GB.
- GPU recomendadas: SM80, SM89 y SM90 de 64 GiB (por ejemplo, A100 80 GB, H100 80 GB, L40S 48 GB no cumple el requisito de 64 GiB).
- Cabe en GPU consumer: no disponible; el diseño apunta a GPUs de 64 GiB, por encima de las RTX 4090 de 24 GB.
- Opciones de despliegue: vLLM con `--additional-config '{"ple_ssd_offload":true}'` para descargar PLE a SSD; kernels Marlin para los pesos GPTQ/AutoRound.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW | no disponible (52.003 GiB no-PLE + 47.7 GiB PLE) | no disponible (>3×262k tokens de caché KV FP8) | KL overall 0.08698, top-1 92.71% frente a BF16 | Apache 2.0 | Hugging Face |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base BF16) | no disponible | no disponible | Profesor de referencia | no disponible | Hugging Face |
| Otras cuantizaciones AutoRound/GPTQ del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: la perplejidad overall pasa de 3.331 a 3.469 y el dominio Prose es el más afectado (KL media 0.17127, PPL de 1.869 a 1.966).
- El dominio Chat presenta la menor tasa de acuerdo top-1 (90.46%) y la mayor PPL absoluta (7.543 tras cuantizar), por lo que conviene validar respuestas conversacionales antes de usarlo en producción.
- El componente MTP se ha eliminado en esta cuantización, por lo que no se dispone de decodificación especulativa nativa del modelo base.
- El requisito de 64 GiB de VRAM (más 47.7 GiB de PLE si no se descarga a SSD) limita el despliegue a hardware profesional; no es viable en GPUs consumer.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales más allá de la licencia Apache 2.0.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repo.
- La model card no documenta evaluación en benchmarks estándar, solo divergencia KL frente al profesor BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
