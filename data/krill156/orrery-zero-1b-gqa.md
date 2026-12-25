# krill156/orrery-zero-1b-gqa

## Resumen

Orrery Zero 1B es un modelo de lenguaje causal de tipo denso desarrollado por el proyecto Orrery (autor krill156), pensado como asistente local de programación. Fue entrenado desde cero sobre 21,82B de tokens en datos permisivos descontaminados mediante n-gramas de 13 elementos, y combina una arquitectura trunk GQA (`968,97M` de parámetros, embeddings y lm_head atados) con un head auxiliar de decodificación especulativa MTP-D de `51,4M` añadido a posteriori, para un total de `1,02B`.

El modelo destaca por incorporar ResFormer value residuals, tool calling en formato Hermes/JSON, relleno de código en modo fill-in-the-middle (`/infill`) y separación de razonamiento mediante etiquetas think. Su contexto nominal es de 32.768 tokens, aunque el entrenamiento y la validación se realizaron hasta 8K, con `18/18` en la prueba needle-in-a-haystack. Se distribuye bajo licencia MIT en safetensors y GGUF.

Su relevancia reciente radica en que ofrece un asistente de código cuantizado entre `664` y `984 MB`, capaz de ejecutarse incluso en CPU y de alcanzar centenares de tokens por segundo en GPU de consumo y de gama media, con decodificación especulativa pérdida nula y pesos GGUF protegidos por el parche ResFormer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso GQA (`OrreryForCausalLM`, `zero-core-1b-gqa`) con ResFormer value residuals y head MTP-D auxiliar |
| Parametros totales | 1,02B (`968,97M` trunk + `51,4M` head MTP-D) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nominales (`max_position_embeddings=32768`), entrenado y validado hasta 8.192 tokens |
| Tipos de cuantizacion | GGUF cuantizado (`Q5_K_M` y `Q6_K` documentados; pesos cuantizados de `664` a `984 MB`; usa imatrix) |
| Idiomas soportados | Ingles y codigo |
| Licencia | MIT (pesos y codigo; atribuciones en `NOTICE.md`) |
| Formato de pesos | Safetensors (transformers, `custom_code`) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea un trunk denso de 20 capas con 16 cabezas de consulta y 4 cabezas KV (`head_dim=128`), `hidden_size=2048`, SwiGLU con `intermediate_size=5632` y tokenizador ByteLevel BPE de 32.768 tokens (`tok32k_ml_v2r2_release`). Incluye QK-RMSNorm previo a RoPE, multiplicación-suma rotatoria en FP32 y ResFormer value residuals (`v_l = lam_l * v_l + (1 - lam_l) * v_0`), con `value_lam` negativos en capas superiores de hasta `-3,28` y amplificación de varianza de `18,29×` sobre `v_0`. El RoPE usa `rope_theta=150.000`.

El entrenamiento se escalonó en etapas con un acumulado de 21,82B de tokens y descontaminación canónica de 13-gramas en 24 suites (`blocked_hits: 0`). La Stage 1 añadió `13,70B` tokens con contexto de 2K; la Stage 2 sumó `6,305B` con DiLoCo en 2 GPU y un 4K; la Stage 2.5 añadió `1,500B` para extender a 8K (`val_loss 1.0233 → 0.9998`). La Stage 3A realizó SFT en BF16 con 15% de replay; las Stages 3C y 3B incluyeron reparación on-policy y DPO (`val_loss 0.6931 → 0.0497`, exactitud de pares 100%). La Stage 3D añadió el head MTP-D autodestilado de `51,4M` sin alterar el trunk (SHA-256 idéntico). La decodificación especulativa MTP-D ofrece aceleraciones de `1,21×` en HF y hasta `1,39×` con `ngram-mod` en llama.cpp.

## Capacidades

- Generación de texto y código con relleno fill-in-the-middle (PSM con `<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>` y `<|file_sep|>`).
- Tool calling / function calling en formato Hermes (`<tools>`, `<tool_call>`, `<tool_response>`) y ChatML v1.
- Razonamiento multi-paso con separación mediante etiquetas think y renderizado estructurado de `reasoning_content`.
- Decodificación especulativa MTP-D pérdida nula y soporte de `ngram-mod`.
- Capacidades multilingües limitadas a inglés y código.
- Integración nativa con pipeline de transformers (`custom_code`) y runtime GGUF (Sonder-Inference, parche llama.cpp).

## Casos de uso

- Autocompletado de código en IDE: el modelo soporta FIM PSM y puede integrarse vía `/infill` para completar funciones o bloques entre prefijo y sufijo.
- Asistente de programación local en portátil: con pesos entre `664` y `984 MB`, se despliega en hardware de escritorio, portátil o edge sin GPU dedicada.
- Generación de código en producción: el soporte de tool calling Hermes permite integrarlo en pipelines de CI/CD como generador de parches y llamadas a herramientas.
- Agentes de código multi-paso: las etiquetas think más el formato estructurado de historial permiten cadenas de razonamiento y planeación en tareas de programación.
- Copiloto en CPU: hasta `101 tok/s` en CPU solo, suficiente para asistencia interactiva en entornos sin GPU.
- Despliegue en GPU de consumo: `682 tok/s` (`Q5_K_M`) en RTX 5070 Ti y `288 tok/s` en AMD RX 9060 XT, apto para generación interactiva de código.
- Evaluaciones de agente con tool use: el formato Hermes/MSML compatible con endpoints permite probar flujos de function calling en frameworks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de entrenamiento y validación (BPB, needle-in-a-haystack, pérdidas de DPO y MTP-D):

| Metrica | Valor |
|---|---|
| Clean BPB held-out 25 lang (<=2K), Stage 2.5 | `0.4144` |
| Capped clean BPB, Stage 2.5 | `0.4564` |
| Needle-in-a-haystack 8K | `18/18` (`100%`) |
| DPO val loss | `0.6931 → 0.0497` |
| DPO exactitud de pares | `100%` (`685/685`) |
| MTP-D loss | `23.86 → 1.95` |
| Throughput RTX 5070 Ti (`Q5_K_M`) | `682 tok/s` |
| Throughput AMD RX 9060 XT (`Q5_K_M`) | `288 tok/s` |
| Throughput CPU | hasta `101 tok/s` |

No hay datos comparativos con MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre `664` y `984 MB` según cuantización GGUF (`Q5_K_M` / `Q6_K`). El repo total pesa 40,2 GB por incluir pesos sin cuantizar y artefactos.
- Cabe en GPU de consumo de gama media y baja (RTX 5070 Ti, RX 9060 XT) y en CPU sola (hasta `101 tok/s`).
- Rendimiento documented: `682 tok/s` (`Q5_K_M`) y `632 tok/s` (`Q6_K`) en RTX 5070 Ti; `288 / 266 tok/s` en RX 9060 XT; `101 tok/s` en CPU.
- Opciones de despliegue: transformers con `custom_code`, GGUF en Sonder-Inference y llama.cpp con parche ResFormer (`0004-qwen3-value-residual.patch`) y soporte `ngram-mod`.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks comparativos con otros modelos. Para 1B denso, alternativas de la misma categoría serían Qwen2.5-Coder-1.5B, Llama 3.2 1B o Gemma 2 2B, pero no hay contrastes numéricos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Orrery Zero 1B | 1,02B (dense trunk 968,97M + MTP-D 51,4M) | 32.768 nominal, 8.192 validado | MIT | Hugging Face, GGUF |
| Qwen2.5-Coder 1.5B | No disponible en fuentes | No disponible | No disponible | No disponible |
| Llama 3.2 1B | No disponible en fuentes | No disponible | No disponible | No disponible |
| Gemma 2 2B | No disponible en fuentes | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y código; no hay soporte documentado de castellano.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no hay benchmarks públicos de HumanEval/MBPP que cuantifiquen despliegue.
- Contexto nominal de 32K pero entrenamiento/validación hasta 8K: rendimiento por encima de 8K no está validado.
- Licencia MIT es permisiva, pero las atribuciones de datos de entrenamiento requieren revisar `NOTICE.md`.
- Depende de `custom_code` (transformers) y del parche específico de llama.cpp para ResFormer; la cuantización debe ser compatible con `value_residual`.
- El head MTP-D es «HF-only»; su aceleración depende del runtime (`1,21×` en HF, `1,39×` en llama.cpp con `ngram-mod`).
- El recuento de parámetros y el tamaño del repo (40,2 GB) no deben tomarse como base para inferir VRAM sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/krill156/orrery-zero-1b-gqa
- Orrery-Coder (código de entrenamiento y evaluación): https://github.com/Krilliac/Orrery-Coder
- Sonder-Inference (runtime GGUF): https://github.com/Krilliac/Sonder-Inference
- Parche llama.cpp ResFormer: https://github.com/Krilliac/Sonder-Inference/blob/main/third_party/ggml-patches/0004-qwen3-value-residual.patch
- EQ-Bench Creative Writing v3: 18.35 / 4.17
