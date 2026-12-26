# Cheblan/ThinkingCap-Qwen4-35B-A3B-faf

## Resumen

ThinkingCap-Qwen4-35B-A3B-faf es una release pre-cuantizada del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B (35B parámetros totales, ~3B activos) publicada por Cheblan en formato binario `.faf` v6, un formato propietario asociado al motor de inferencia faf. El modelo base es un transformer híbrido de 40 capas (30 GDN + 10 QSA) con arquitectura MoE de 256 expertos enrutados top-8 más 1 experto compartido, 1M de contexto nativo y módulo MTP (multi-token prediction) para decodificación especulativa.

La release está optimizada específicamente para memoria unificada AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 con 128 GB LPDDR5X-8533) y se distribuye en dos packs de pesos: `weights_speedy.faf` (24.22 GiB, cuantización GPTQ ActOrder de 258k tokens) y `weights_near_native.faf` (36.05 GiB, pack Q8 de alta precisión). Su relevancia radica en que ofrece una evaluación Pareto explícita de KLD frente al BF16 nativo con hardware de consumo AMD, un nicho poco cubierto por las cuantizaciones habituales orientadas a CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (30 capas GDN + 10 capas QSA), MoE con 256 expertos enrutados top-8 + 1 experto compartido, módulo MTP (`mtp.layers.0`) |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 1M nativo |
| Tipos de cuantizacion | GPTQ ActOrder FP64 (q5g64, q6g64), q8g32, q8g64, bf16 (embeddings); packs speedy y near_native |
| Idiomas soportados | No disponible (el corpus de calibración incluye inglés, ruso, CJK y datos estructurados) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.faf` v6 (formato binario del motor faf) y safetensors en el repo |

## Arquitectura y entrenamiento

El modelo base combina 40 capas híbridas: 30 capas de GDN (atención lineal) y 10 capas QSA, con una capa MoE de 256 expertos enrutados top-8 más un experto compartido y un módulo MTP (`mtp.layers.0`) para decodificación especulativa multi-token. El contexto nativo es de 1M de tokens. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización de esta release se realizó con un corpus de calibración de 258.048 tokens en 8 dominios (código, razonamiento agéntico con herramientas, matemáticas/STEM, prosa/wiki, ruso, ficción, CJK multilingüe y datos estructurados), acumulación estricta de Hessian en FP64 con Cholesky, `static_groups=True` y diseño Panel16. Se aplicó shrinkage de Empirical Bayes normalizado para `exp_down` (tau=384.0, damp=0.05) y se eliminó el formato `ht4` moviendo `attn_qkv` a q8g32 y `attn_o` a q6g64. El pack near_native usa `Q8 small_dedup` y `combine_dedup_k512` con 0-ULP, manteniendo greedy AR == MTP-7 == suffix-draft exacto (18/18).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens ("efficient-thinking").
- Procesamiento image-text-to-text (pipeline declarado en el repo).
- Capacidades agénticas con razonamiento multi-paso y token-efficient.
- Decodificación especulativa mediante MTP y suffix-draft.
- Capacidad multilingüe (corpus de calibración con ruso, CJK y otros).
- Licencia Apache 2.0 permisiva.

## Casos de uso

- Asistentes agénticos en local sobre hardware AMD Strix Halo: el modelo es un MoE de ~3B activos que corre en memoria unificada de 128 GB a 104-118 tok/s, adecuado para agentes autónomos donde el coste por token importa.
- Razonamiento en modo thinking con bajo consumo de tokens: el tag "efficient-thinking" y el modo de razonamiento controlado buscan reducir la longitud de las cadenas de pensamiento, útil en pipelines de agentes con presupuesto de contexto.
- Procesamiento de código y sistemas: el corpus de calibración incluye `Code_Systems`, y el pack near_native reporta 97.08% Top-1 en `OOD-8K` (Agentic_Reasoning + Code_Systems), apto para asistencia de programación local.
- Atención al cliente multi-turno con contexto largo: el contexto nativo de 1M tokens permite gestionar conversaciones e historiales extensos sin truncado.
- Investigación y evaluación cuantitativa: los JSON de telemetría y los scripts de cuantización están incluidos, útiles para estudiar trade-offs KLD/precisión en MoE cuantizados.
- Despliegue en infraestructura AMD sin CUDA: al estar optimizado para `gfx1151` RDNA 3.5, sirve para entornos donde no hay GPUs NVIDIA disponibles.

## Benchmarks y rendimiento

Evaluación de calidad frente a BF16 nativo (slice `WT2-4K` y `OOD-8K`, sin solapamiento de 50 caracteres con el corpus de calibración):

| Pack | Tamano | Slice | Mean KLD | Top-1 | Top-5 | PPL (BF16) | ΔPPL |
|---|---|---|---|---|---|---|---|
| `weights_speedy.faf` | 24.22 GiB | WT2-4K | 0.030505 | 92.99% | 99.78% | 6.261 (6.213) | +0.048 |
| `weights_speedy.faf` | 24.22 GiB | OOD-8K | 0.027671 | 96.46% | 99.90% | 2.058 (2.055) | +0.003 |
| `weights_near_native.faf` | 36.05 GiB | WT2-4K | 0.016403 | 94.75% | 99.93% | 6.240 (6.213) | +0.027 |
| `weights_near_native.faf` | 36.05 GiB | OOD-8K | 0.018159 | 97.08% | 99.88% | 2.058 (2.055) | +0.003 |

Rendimiento en AMD Ryzen AI Max+ 395 (40 CUs RDNA 3.5 `gfx1151`, 128 GB LPDDR5X-8533 @ 273 GB/s):

| Pack | AR (P1..P6) | MTP-7 (P1..P6) | MTP-7 + suffix-draft | Prefill |
|---|---|---|---|---|
| `weights_speedy.faf` | no disponible en el extracto | no disponible en el extracto | 117.82 tok/s solo (177.91 tok/s en E1..E11) | 3828.4–3829.2 tok/s |
| `weights_near_native.faf` | no disponible en el extracto | no disponible en el extracto | 104.12 tok/s solo | no disponible en el extracto |

Nota: el extracto de la model card disponible se corta en la tabla de rendimiento, por lo que los valores de AR y MTP-7 individuales no están completos.

## Requisitos de hardware

- VRAM/RAM: 24.22 GiB para `weights_speedy.faf` y 36.05 GiB para `weights_near_native.faf`. En Strix Halo se ejecutan en memoria unificada de 128 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 con `gfx1151` (RDNA 3.5). No hay datos publicados para GPUs NVIDIA o AMD discretas.
- ¿Cabe en consumer GPU? El pack speedy (24.22 GiB) podría caber en GPUs de 24 GB solo con margen mínimo o nulo; no hay confirmación de funcionamiento en RTX 4090 u otras consumer GPUs. No hay datos para GPUs discretas.
- Despliegue: motor faf (https://github.com/Cheblan/faf). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 117.82 tok/s (speedy) y 104.12 tok/s (near_native) con MTP-7 + suffix-draft en Strix Halo; prefill ~3828 tok/s en speedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (base BF16) | 35B totales / ~3B activos | 1M | no disponible | safetensors | Referencia BF16 para la cuantización |
| ThinkingCap-Qwen4-35B-A3B-faf (speedy) | 35B / ~3B activos | 1M | Apache 2.0 | `.faf` | 24.22 GiB, KLD OOD 0.027671 |
| ThinkingCap-Qwen4-35B-A3B-faf (near_native) | 35B / ~3B activos | 1M | Apache 2.0 | `.faf` | 36.05 GiB, KLD OOD 0.018159 |

No se dispone de comparativas con modelos similares de otros proveedores en la información proporcionada. La comparativa relevante es interna entre los dos packs y el BF16 de referencia.

## Limitaciones y advertencias

- El formato `.faf` v6 es específico del motor faf; no es compatible con runtimes habituales (llama.cpp, vLLM, Ollama, TGI) sin conversión.
- La optimización está orientada a AMD Strix Halo (`gfx1151`); el rendimiento en otras plataformas no está documentado.
- Los datos de benchmarks agénticos y de código provienen de slices propios (`Agentic_Reasoning`, `Code_Systems`), no de benchmarks públicos estandarizados (MMLU, HumanEval, GSM8K); no hay números publicados para estos últimos.
- No se dispone de datos sobre sesgos conocidos, alucinación ni evaluación por idiomas.
- El contexto nativo es de 1M tokens, pero no se han publicado medidas de degradación con contextos muy largos.
- El uso comercial está permitido por la licencia Apache 2.0, sujeta a las condiciones de la base BF16 (no verificadas en este extracto).
- Modelo de nicho con solo 5 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/ThinkingCap-Qwen4-35B-A3B-faf
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Repositorio del motor faf: https://github.com/Cheblan/faf
- Colección de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
- Scripts de cuantización citados: `tools/quantize_qwen4moe_pareto_gptq.py`, `tools/convert_qwen4moe.cpp` (en el repositorio Cheblan/faf)
