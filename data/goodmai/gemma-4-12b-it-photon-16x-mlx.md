# goodmai/gemma-4-12b-it-PHOTON-16x-MLX

## Resumen

`goodmai/gemma-4-12b-it-PHOTON-16x-MLX` es un checkpoint experimental de generacion de texto derivado de `google/gemma-4-12b-it` mediante el metodo PHOTON (compresion jerarquica 16x, `arXiv:2512.20687`) y destilado contra `google/gemma-4-31B-it` como profesor. Lo publica el usuario `goodmai` y esta pensado para ejecutarse en Apple Silicon mediante MLX a traves del runtime Basalt. El modelo no es multimodal: es un checkpoint text-only.

El checkpoint aplica una arquitectura jerarquica de dos niveles (`levels=2`, `chunk_factors=[4, 4]`) en la que el tronco principal de 48 capas de Gemma-4-12B-IT solo se ejecuta una vez cada 16 tokens, mientras que decodificadores ligeros procesan el resto. El resultado son 14.9225B parametros totales en bfloat16 (27.795 GiB en 7 shards de safetensors), con un bypass SparseCopy de 2.95M parametros para copiar tokens literalmente.

Su relevancia actual es metodologica: demuestra una via de compresion de contexto y reduccion de coste computacional por token sobre un modelo base de 12B, pero el propio autor lo marca explicitamente como **en entrenamiento activo (Stage 3) y no listo para produccion**. Las metricas publicadas muestran buena perplejidad en modo teacher-forced, pero fallos graves en generacion autoregresiva, tool calling y recuperacion de passkey en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTON (`PHOTONForCausalLM`), transformer jerarquico de 2 niveles con bypass SparseCopy; tronco Gemma-4 (`gemma4_unified_text`) |
| Parametros totales | 14.922.516.416 (14.9225B) |
| Parametros activos | No es MoE; el tronco de 48 capas (10.90B, 73.05%) se ejecuta 1 vez cada 16 tokens, el decoder de nivel 1 (0.47B) 1 vez cada 4 tokens y el decoder de nivel 0 (0.91B) por token |
| Longitud de contexto | No disponible (el tronco usa `sliding_window=1024`; no se declara ventana efectiva del checkpoint) |
| Tipos de cuantizacion | bfloat16 en el repo; el autor documenta conversion a MLX `affine:4:64` (4 bits, ~7.5-8.5 GiB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (hereda los terminos de `google/gemma-4-12b-it`, enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (7 shards, 802 tensores, 29.845.032.848 bytes / 27.795 GiB), bfloat16; sin claves LoRA/DoRA guardadas (fusionadas al guardar) |

Datos adicionales de geometria del tronco donante: `hidden_size=3840`, `intermediate_dim=15360`, `vocab_size=262144`, `num_heads=16`, `num_kv_heads=8`, `num_global_key_value_heads=1`, `head_dim=256`, `global_head_dim=512`, `attention_k_eq_v=true`, `qk_norm=true`, `v_norm=true`, `layer_scalar=true`, `gelu_pytorch_tanh`, `final_logit_softcapping=30.0`, RoPE con bases 10000 / 1000000 (`full_partial_rotary_factor=0.25`).

## Arquitectura y entrenamiento

La arquitectura es un transformer jerarquico con dos niveles de compresion (`levels=2`, `chunk_factors=[4, 4]`, 16x total), `conditioning_lengths=[2, 2]`, `chunker_type=linear`, `converter_type=conv1d`, `layout=full_trunk` y `decoding_mode=hier_gen`. El reparto de parametros es: `levels.1.encoder` (tronco de 48 capas, 10.90B, 73.05%), `decoder_embed_tokens` (1.01B, atado con `lm_head`), `encoder_embed_tokens` (1.01B), `levels.0.decoder` (4 capas, 0.91B, por token), `levels.1.decoder` (2 capas, 0.47B, 1 vez cada 4 tokens), `levels.0.encoder` (2 capas, 0.45B), dos pares chunker+converter (0.18B, 8 tensores) y el bypass SparseCopy (2.95M, 0.02%, 10 tensores). El bypass SparseCopy usa 4 cabezas Q, 2 cabezas KV, `head_dim=64`, `conv_kernel=4`, `block_size=8`, `top_k_blocks=16`, `local_window=32`, `use_rope=false`, `min_copy_distance=4`, `has_sink=true` y `per_head_gate=true`.

El entrenamiento combina destilacion contra `google/gemma-4-31B-it` como profesor (cache de profesor publicada en `goodmai/gemma-4-photon-teacher-cache`), DoRA con `r=128`, planificador WSD, On-Policy GKD (SRKL/JSD/UL) y JEPA/SIGReg. La fase documentada es la Phase 126 (commit `ff9deab382bc`, 2026-12-22), entrenada en una NVIDIA RTX PRO 6000 Blackwell de 96 GB. El estado declarado es Stage-3 Training: la perplejidad y la divergencia KL en teacher-forced son razonables, pero la repeticion autoregresiva, la terminacion de tool calls y el recuerdo de passkey en contexto largo siguen en entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en modo `hier_gen` con compresion jerarquica 16x.
- Razonamiento y matematicas: existe validacion especifica sobre OpenR1-Math, aunque el rendimiento en generacion libre no esta verificado.
- Codigo y matematicas como parte del mix de replay de Stage 3 (no hay evaluacion publicada de HumanEval ni similares).
- Copia literal de tokens mediante el bypass SparseCopy, pensado para tareas de copia y citas exactas.
- Tool calling / function calling: soportado a nivel de formato, pero con `tool_unparseable_rate=0.2941` y `tool_pass_rate=0.00` en la ultima medicion.
- Modo agente y razonamiento multi-paso: no verificado; el propio autor indica que la terminacion de tool calls esta en entrenamiento.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no hay vision ni audio (checkpoint text-only); no se declara modo thinking.

## Casos de uso

- **Investigacion sobre compresion jerarquica de contexto**: el checkpoint sirve como referencia reproducible para estudiar el metodo PHOTON (`arXiv:2512.20687`) con scripts y cache de profesor publicados, comparando perplejidad teacher-forced frente a generacion libre.
- **Prototipado en Apple Silicon con MLX**: la conversion documentada a `affine:4:64` deja el modelo en ~7.5-8.5 GiB, lo que permite experimentar en un Mac con memoria unificada de 16-32 GB usando el servidor REST de Basalt compatible con OpenAI/Anthropic/MCP.
- **Tareas de copia y extraccion literal**: el bypass SparseCopy (`top_k_blocks=16`, `local_window=32`, `min_copy_distance=4`) esta disenado para copiar fragmentos exactos del contexto, util en resumenes extractivos y reescritura con citas.
- **Destilacion y ajuste fino de modelos jerarquicos**: al estar el tronco congelado en gran parte y el checkpoint en entrenamiento activo, es un punto de partida para experimentos de DoRA (`r=128`) y GKD on-policy sobre arquitecturas comprimidas.
- **Evaluacion de tool calling en condiciones controladas**: aunque `tool_pass_rate=0.00` en la ultima medicion, el checkpoint incluye el andamiaje de tool/MCP y sirve para medir la brecha entre formato parseable (70.6%) y ejecucion correcta.
- **Banco de pruebas de fallos de generacion**: con `ar_repeat_3gram_rate=0.7258` y `ar_distinct_4=0.4426`, es util para estudiar bucles de repeticion y disenar mitigaciones (penalizaciones, decodificacion especulativa, muestreo) antes de aplicar mejoras a modelos en produccion.
- **Despliegue local de bajo coste por token**: al ejecutar el tronco de 48 capas solo una vez cada 16 tokens, el coste por token es inferior al de un Gemma-4-12B denso, lo que interesa para prototipos de inferencia local aunque la calidad aun no sea de produccion.

## Benchmarks y rendimiento

Metricas publicadas por el autor en `metrics.json` (2026-12-22T04:05:22Z, Phase 126, commit `ff9deab382bc`):

| Metrica | Valor | Notas |
|---|---:|---|
| `mix_val_ppl` | 17.5517 | Validacion balanceada de 64 secuencias (`teacher_val_ppl=19.5672` de referencia) |
| `mix_val_kl` | 2.0664 | KL forward frente a `google/gemma-4-31B-it` top-64 (`ema_won=true`) |
| `val_rev_kl` | 5.5787 | KL reverse |
| `val_ce` | 2.8651 | Entropia cruzada |
| `boundary_gap_4` / `boundary_gap_16` | +0.1627 / +0.2502 | Diferencia de CE entre frontera e interior de chunk |
| `top1_agree_b4` / `b16` / `intra` | 0.5122 / 0.5037 / 0.5069 | Acuerdo top-1 con el profesor |
| `math_val_ppl` / `math_val_kl` | 9.0216 / 1.5838 | Validacion OpenR1-Math de 32 secuencias (`math_gap_16=+0.4838`) |
| `passkey_acc` (8 probes) | 0.500 | Desglose por fase `[1.0, 0.5, 0.0, 0.5]` |
| `long_passkey_acc` (8 probes) | 0.000 | Desglose `[0.0, 0.0, 0.0, 0.0]` |
| `tool_unparseable_rate` | 0.2941 | 70.6% de llamadas parseables; aun se filtra contenido en el cuerpo de tool_response |
| `tool_pass_rate` / `probe_pass_rate` | 0.00 / 0.00 | Objetivo activo de Stage-3 Wave 7 |
| `ar_distinct_4` / `ar_repeat_3gram_rate` | 0.4426 / 0.7258 | Objetivo activo de On-Policy GKD + Wave 7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada en BF16**: 27.795 GiB de pesos (7 shards, 802 tensores) mas overhead de activaciones y KV cache; no cabe en GPU de consumo de 24 GB en precision completa.
- **VRAM estimada en 4 bits (MLX `affine:4:64`)**: ~7.5-8.5 GiB segun el propio autor, lo que permite ejecucion en Apple Silicon con memoria unificada de 16 GB o superior.
- **GPU recomendadas**: el entrenamiento documentado se hizo en NVIDIA RTX PRO 6000 Blackwell de 96 GB. Para inferencia en BF16 se necesita al menos una GPU de 40-48 GB (A100 40GB, A6000/L40S 48GB, H100 80GB); no hay datos de rendimiento en RTX 4090.
- **Consumer GPU**: en BF16 no cabe en RTX 4090 (24 GB). En cuantizacion 4 bits, el tamano (~8 GiB) es compatible con GPUs de 12-16 GB, pero el runtime documentado es MLX en Apple Silicon; para CUDA no se documenta soporte.
- **Opciones de despliegue**: runtime Basalt (`basalt models convert` y `basalt serve --rest`, con servidor REST compatible con OpenAI/Anthropic/MCP) sobre Metal/MLX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El diseno reduce el coste por token al ejecutar el tronco de 48 capas una vez cada 16 tokens, pero no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` | 14.9225B (tronco 10.90B ejecutado 1/16 tokens) | No disponible (`sliding_window=1024` en el tronco) | `mix_val_ppl=17.5517`, `long_passkey_acc=0.000`, `tool_pass_rate=0.00`; en entrenamiento | apache-2.0 (terminos Gemma 4) | Hugging Face, 946 descargas, 0 likes |
| `google/gemma-4-12b-it` (modelo base) | ~12B | No disponible en la informacion | No disponible en la informacion | Terminos de Gemma 4 | Hugging Face |
| `google/gemma-4-31B-it` (profesor) | ~31B | No disponible en la informacion | No disponible en la informacion | Terminos de Gemma 4 | Hugging Face |

La comparacion cuantitativa con el base y el profesor no es posible con los datos disponibles: el checkpoint solo publica metricas de destilacion (perplejidad, KL, acuerdo top-1) frente al profesor, no evaluaciones estandar de ambos.

## Limitaciones y advertencias

- **No listo para produccion**: el autor lo declara explicitamente "Active Training (NOT production-ready yet)" en Stage 3.
- **Repeticion autoregresiva grave**: `ar_repeat_3gram_rate=0.7258` y `ar_distinct_4=0.4426` indican bucles de repeticion frecuentes en generacion libre.
- **Tool calling no funcional**: `tool_pass_rate=0.00`, `probe_pass_rate=0.00` y 29.41% de llamadas no parseables; ademas el contenido se filtra en el cuerpo de `<|tool_response>` antes de la mascara de Wave 7.
- **Recuerdo en contexto largo nulo**: `long_passkey_acc=0.000` en las cuatro fases; `passkey_acc` global de 0.500 con fases en 0.0.
- **Brecha frontera-interior de chunk**: `boundary_gap_16=+0.2502` y `math_gap_16=+0.4838` muestran perdida de calidad en los limites de chunk de 16 tokens.
- **Riesgo de alucinacion**: no hay evaluacion de factualidad; con perplejidad de validacion de 17.55 y fallos de copia en contexto largo, el riesgo es alto en tareas de recuperacion.
- **Idiomas**: no se declaran idiomas soportados; no se puede asumir multilingue.
- **Restricciones de licencia**: aunque la etiqueta es apache-2.0, el `license_link` apunta a los terminos de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`), que pueden imponer condiciones adicionales al uso comercial; conviene revisarlos antes de desplegar.
- **Dependencia de runtime**: el checkpoint usa la arquitectura `photon` (`PHOTONForCausalLM`) implementada en Basalt; no hay soporte documentado en transformers estandar, vLLM ni llama.cpp.
- **Sesgos**: no disponibles; no se han publicado analisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MLX
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Profesor de destilacion: https://huggingface.co/google/gemma-4-31B-it
- Paper del metodo PHOTON: https://arxiv.org/abs/2512.20687
- Runtime Basalt: https://github.com/goodmai/basalt
- Issue de seguimiento del entrenamiento: https://github.com/goodmai/basalt/issues/1492
- Cache de profesor y scripts: https://huggingface.co/datasets/goodmai/gemma-4-photon-teacher-cache
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
