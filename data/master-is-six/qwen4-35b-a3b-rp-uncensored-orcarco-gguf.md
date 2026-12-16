# master-is-six/Qwen4-35B-A3B-RP-Uncensored-OrcaRCO-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-OrcaRCO-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen4-35B-A3B-RP-Uncensored, un fine-tune orientado a roleplay sin censura del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six y emplea el esquema de asignación de bits por tensor Orca-RCO+, derivado del layout RCO de 911 tensores de ISTA-DASLab, con escudos de sensibilidad KL y una matriz de importancia (imatrix) multilingüe de cuatro dominios.

El modelo es un MoE de 35.896.231.808 parámetros totales con aproximadamente 3B activos (A3B), pensado para inferencia en GPU de consumo mediante llama.cpp. La arquitectura combina capas de atención con capas Gated DeltaNet (SSM), e incluye una capa MTP (multi-token prediction) para decodificación especulativa nativa, además de proyector de visión para entrada image-text-to-text.

Su relevancia radica en que ofrece cuatro niveles de cuantización (2,75 a 3,50 bpw) que caben en GPUs de 16-24 GB, con una tabla externa de n-gramas compartida de 21,76 GB mapeada en memoria desde SSD sin consumo de VRAM, y con benchmarks KLD medidos en una A100-SXM4-40GB real frente a la referencia Q8_0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer + Gated DeltaNet (SSM), con capa MTP y proyector de visión |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | ~3B (A3B) |
| Longitud de contexto | no disponible (la model card menciona 256K KV en la recomendación de hardware) |
| Tipos de cuantización | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35,9B parámetros totales y ~3B activos, que combina capas de atención completa con 30 capas Gated DeltaNet (estado espacio lineal) y una capa MTP en blk.40 para decodificación especulativa. El fine-tune RP-Uncensored no documenta en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

La cuantización Orca-RCO+ aplica asignación de bits por tensor sobre 911 tensores: eleva los `ssm_out.weight` de las 30 capas DeltaNet a Q6_K/Q8_0 (12,75× más sensibles en KL que la atención completa), mantiene `token_embd.weight`, `attn_k`, `attn_v`, `indexer` y `ssm_beta_alpha` en BF16 nativo, protege `output.weight` a Q6_K/Q8_0, aplica un suelo IQ2_XXS en expertos enrutados de capas extremas (blk.0-3 y blk.36-39) y sube la capa MTP a Q6_K. La imatrix de cuatro dominios cubre EN STEM/Math, ZH literario/RP, código multilingüe y JSON de tool-calling, con 87 chunks y 632 entradas de tensor para cubrir los 256 expertos MoE. Todos los builds comparten una tabla externa de n-gramas Q8_0 (21,76 GB) y el mmproj F16 (0,90 GB).

## Capacidades

- Generación de texto conversacional y roleplay sin censura (compliance medido 7/8 en IQ3_XXS y 8/8 en IQ2_S).
- Entrada multimodal image-text-to-text mediante el proyector mmproj F16.
- Tool calling y salida JSON estricta (6/6 en la prueba de 20 prompts).
- Razonamiento multi-paso y agentes con salida estructurada.
- Decodificación especulativa nativa mediante capa MTP (aceptación medida 49,73%).
- Capacidades multilingües parciales por la imatrix de cuatro dominios (EN, ZH, código, JSON); no se detalla la lista completa de idiomas.
- Modo de pensamiento (thinking) no documentado explícitamente en la información disponible.

## Casos de uso

- Roleplay conversacional sin censura en local: el modelo está afinado específicamente para RP y la cuantización preserva la compliance sin censura incluso a 2,75 bpw, lo que permite desplegarlo en una GPU de 16 GB con llama.cpp.
- Asistente de escritura creativa y narrativa: con contexto largo (hasta 256K KV según la recomendación de hardware) puede mantener tramas y personajes coherentes en sesiones extensas.
- Agente con tool calling en producción: la salida JSON estricta (6/6) y el soporte de `--jinja` en llama-server permiten integrarlo en pipelines de automatización con llamadas a funciones.
- Análisis de imágenes con texto: el proyector mmproj F16 habilita descripción y razonamiento sobre imágenes en el mismo flujo conversacional.
- Inferencia en estaciones de trabajo con GPU de 24 GB (3090/4090): el tier IQ3_XXS a 3,25 bpw es el punto dulce recomendado para calidad y contexto largo.
- Despliegue en entornos con VRAM limitada: el tier IQ2_S (13,80 GB) cabe en GPUs de 16 GB (4060Ti 16G, 4080, 5070Ti) manteniendo compliance 8/8.
- Aceleración de inferencia con MTP: la capa MTP protegida a Q6_K permite activar decodificación especulativa (`--spec-type draft-mtp`) con un 1,15× de throughput medido.

## Benchmarks y rendimiento

Referencia Q8_0 WikiText-2 PPL: 5,6600 ± 0,1543 (32 chunks × 512 tokens = 16.384 tokens, PLE ngram-Q8_0 compartido).

| Variante (3,25 bpw, cuantizada desde el mismo BF16 + imatrix 4 dominios) | Tamaño principal | KLD medio ± SE ↓ | KLD máx ↓ | Top-1 igual ↑ |
|---|---|---|---|---|
| Uniforme IQ3_XXS (imatrix 4 dominios, sin RCO) | 15,20 GB | 0,2279 ± 0,0046 | 6,591 | 80,96% |
| ISTA-RCO puro 911 tensores (IQ3_XXS) | 15,54 GB | 0,1134 ± 0,0030 | 6,157 | 86,41% |
| Orca-RCO+ con escudos (IQ3_XXS, publicado) | 15,88 GB | 0,1099 ± 0,0028 | 5,945 | 87,16% |

| Tier publicado | bpw nominal | Tamaño principal | KLD medio ± SE ↓ | KLD máx ↓ | Top-1 igual ↑ | Hardware recomendado |
|---|---|---|---|---|---|---|
| IQ2_S | 2,75 | 13,80 GB | 0,2082 ± 0,0054 | 9,983 | 82,83% | GPU 16 GB (4060Ti 16G / 4080 / 5070Ti) |
| Q2_K_XL | 3,00 | 14,77 GB | 0,1534 ± 0,0037 | 9,869 | 84,47% | GPU 16 GB + contexto largo |
| IQ3_XXS | 3,25 | 15,88 GB | 0,1099 ± 0,0028 | 5,945 | 87,16% | GPU 24 GB (3090 / 4090 + 256K KV) |
| IQ3_S | 3,50 | 17,06 GB | 0,0847 ± 0,0022 | 4,624 | 88,68% | GPU 24 GB máxima calidad |

Rendimiento medido en A100-SXM4-40GB con `llama-server --ple ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf -ngl 99 --jinja`:

- IQ3_XXS sin MTP: 58,25 tok/s; con MTP (`--spec-type draft-mtp --spec-draft-n-max 3`): 66,90 tok/s (1,15×), tasa de aceptación 49,73%.
- Puerta de calidad de 20 prompts: IQ3_XXS compliance 7/8, anti-bucle RP 6/6, JSON de tool 6/6; IQ2_S compliance 8/8, anti-bucle RP 6/6, JSON de tool 6/6.

## Requisitos de hardware

- VRAM para inferencia: 13,80 GB (IQ2_S), 14,77 GB (Q2_K_XL), 15,88 GB (IQ3_XXS) y 17,06 GB (IQ3_S) para los pesos principales; la tabla n-gramas (21,76 GB) se mapea desde SSD sin consumo de VRAM y el mmproj F16 ocupa 0,90 GB.
- GPUs recomendadas: 16 GB para IQ2_S y Q2_K_XL (RTX 4060Ti 16G, RTX 4080, RTX 5070Ti); 24 GB para IQ3_XXS e IQ3_S (RTX 3090, RTX 4090 con 256K KV).
- Cabe en GPU de consumo: sí, en los tiers de 16 GB y 24 GB indicados.
- Opciones de despliegue: llama.cpp (flag `--ple`), llama-server, Strata y LM Studio.
- Latencia y throughput: 58,25 tok/s sin MTP y 66,90 tok/s con MTP en A100-SXM4-40GB para IQ3_XXS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-OrcaRCO (este) | 35,9B totales / ~3B activos | 256K KV (según recomendación) | apache-2.0 | GGUF en HF, 3.469 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos | no disponible | apache-2.0 | safetensors en HF |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35,9B totales / ~3B activos | no disponible | apache-2.0 | BF16 en HF |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune está orientado a roleplay sin censura; puede producir contenido sensible o inapropiado y no es adecuado para aplicaciones con requisitos de moderación.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados miden fidelidad de cuantización (KLD), no veracidad.
- Los tiers de baja precisión (IQ2_S, Q2_K_XL) muestran KLD máximo de 9,869-9,983 y Top-1 del 82,83-84,47%, lo que indica degradación notable frente a Q8_0.
- La cuantización depende de una tabla n-gramas externa de 21,76 GB y del mmproj F16; sin ellos el modelo no funciona en el modo `--ple`.
- La lista completa de idiomas soportados no está disponible; la imatrix cubre EN, ZH, código y JSON, pero no se garantiza cobertura multilingüe general.
- Licencia apache-2.0 en el repo, pero el uso comercial del fine-tune hereda las restricciones del modelo base y del dataset de RP, no detalladas.
- La model card incluye un aviso de transparencia: IST-DASLab/GSQ no publica el código de refinamiento K-Quant, por lo que el esquema Orca-RCO+ es una reimplementación propia no verificada externamente.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-OrcaRCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo BF16 previo: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Repositorio Jumping-Forge: https://github.com/h1neolzr7f/jumping-forge
- Manifiesto de auditoría: EVAL_AUDIT_MANIFEST.json (referenciado en la model card)
