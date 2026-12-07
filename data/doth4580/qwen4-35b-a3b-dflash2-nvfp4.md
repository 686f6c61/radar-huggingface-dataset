# doth4580/Qwen4-35B-A3B-Dflash2-NVFP4

## Resumen

`doth4580/Qwen4-35B-A3B-Dflash2-NVFP4` es una cuantización NVFP4 del borrador especulativo `RadixArk/Qwen4-35B-A3B-Dflash2`, un modelo auxiliar (drafter) de decodificación especulativa diseñado para acelerar la inferencia del modelo base `Qwen/Qwen4-35B-A3B` en hardware NVIDIA Blackwell (sm_121a / DGX Spark GB10). No es un modelo generativo autónomo: es un componente de aceleración que se carga con `--draft-dir` en el motor `veloGB10` (`gb10_inference`) y propone tokens que el modelo objetivo verifica de forma exacta.

El borrador emplea una arquitectura `DFlash2DraftModel` de 5 capas GQA causales con ventana deslizante de 2048, hidden de 2048, 16 cabezas de consulta y 2 de clave/valor, SwiGLU con intermedio 6144 y `block_size = 8` (1 token ancla más 7 propuestas). Toma lecturas de 5 capas intermedias del modelo objetivo ([19, 23, 27, 31, 35]) y reutiliza sus embeddings y `lm_head` (vocabulario de 248.320 tokens).

La cuantización `nvfp4-46mse-weight-only` empaqueta 46 proyecciones lineales en `nvfp4.safetensors` (144 MiB, reducción de 3,5× frente a BF16) con formato E2M1 por bloque de 16, escalado F8_E4M3 y escala global FP32; otras 46 tensiones (RMSNorms, selectores, proyecciones de alta precisión y gemelos de prefill) se conservan en BF16 exacto. El resultado ocupa 438 MiB en disco frente a 754 MiB del original BF16. La ventaja clave es que el drafter cuantizado mantiene la garantía de decodificación sin pérdida: la distribución de salida del modelo objetivo no cambia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas GQA causales, sliding_window 2048, hidden 2048, 16 Q / 2 KV heads (hd=128), NeoX RoPE (theta=1e7), SwiGLU (inter=6144), block_size=8 |
| Parametros totales | 153.986.304 (repo safetensors); 395.158.784 en el drafter BF16 de origen |
| Parametros activos | no disponible (no es MoE el drafter; el modelo objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | ventana deslizante de 2048 en el drafter; mediciones a ctx=8192 sobre el modelo objetivo |
| Tipos de cuantizacion | NVFP4 weight-only (`4/6-MSE` per-block-16 E2M1 + F8_E4M3 scaling + FP32 global scale) en 46 proyecciones; 46 tensores en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`nvfp4.safetensors` + `model.safetensors`), librería `custom` |
| Modelo objetivo | Qwen/Qwen4-35B-A3B (compatible con packs Asym-TFQ5 4.00/3.33/3.00/2.67/2.33 bpw, RadixArk-NVFP4 y BF16) |
| Hardware soportado | NVIDIA Blackwell sm_121a / DGX Spark GB10 vía veloGB10 |
| Tamano en disco | 0,46 GB (438 MiB) frente a 0,79 GB (754 MiB) BF16 |
| Token de máscara | 248077 (`<|MASK|>`) |
| Vocabulario | 248.320 (compartido con el modelo objetivo) |

## Arquitectura y entrenamiento

El drafter es un transformer causal ligero de 5 capas con atención GQA (16 cabezas de consulta, 2 de clave/valor, dimensión de cabeza 128), ventana deslizante de 2048 tokens y RoPE NeoX con theta 1e7. En cada paso propone un bloque de 8 tokens (1 ancla más 7 propuestas) que el modelo objetivo verifica mediante muestreo de rechazo de Leviathan. Para condicionar las propuestas, el drafter lee las activaciones de 5 capas del modelo objetivo ([19, 23, 27, 31, 35]) mediante taps de lectura mixta `HC-4` que concatenan 10240 dimensiones y las proyectan a 2048. Reutiliza `embed_tokens` y `lm_head` del tronco objetivo, por lo que no duplica el vocabulario.

La cuantización se aplica solo a los pesos del drafter, no al modelo objetivo, de modo que la verificación exacta del target preserva la distribución de salida original tanto en `T > 0` (muestreo de rechazo exacto) como en `T = 0` (greedy). El esquema `4/6-MSE` selecciona por bloque de 16 el modo de cuantización E2M1 que minimiza el error cuadrático medio, con escalas F8_E4M3 y una escala global FP32. La model card no documenta el proceso de entrenamiento del drafter original (número de tokens, composición del dataset ni si hubo RLHF/DPO); esa información corresponde al repo `RadixArk/Qwen4-35B-A3B-Dflash2`.

## Capacidades

- Aceleración de decodificación especulativa: propone bloques de 8 tokens verificados de forma exacta por el modelo objetivo, sin alterar su distribución de salida.
- Decodificación sin pérdida en `T > 0` (muestreo de rechazo de Leviathan) y en `T = 0` (greedy exacto).
- Compatibilidad con múltiples cuantizaciones del objetivo: packs Asym-TFQ5 de 4.00, 3.33, 3.00, 2.67 y 2.33 bpw, RadixArk-NVFP4 y BF16.
- Funcionamiento en topologías TP=1, TP=2 y TP=4 sobre nodos GB10.
- Soporte de prefix caching (`--prefix-cache on`) y batching concurrente (`--max-batch 4`, `c=4`).
- Integración directa con `--draft-dir` sin paso local de conversión `--df2-bake-nvfp4`.
- No es un modelo generativo autónomo: no responde prompts por sí mismo, solo acelera al objetivo.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en DGX Spark GB10 con latencia reducida: cargar el drafter con `--draft-dir` en veloGB10 para obtener hasta 190,6 tok/s en TP=4 con pack Asym-TFQ5-3.00bpw, frente a los 162,5 tok/s de referencia greedy sin drafter.
- Servicio de código en producción: en modo Think-OFF con pack 3.33bpw se midieron 129,0 tok/s (frente a 72,9 tok/s del MTP.0 nativo), adecuado para autocompletado y generación en IDE.
- Razonamiento matemático con modo Think-ON: 110,3 tok/s con pack 3.33bpw en TP=1, útil para pipelines de verificación y resolución de problemas.
- Atención al cliente multi-turno: el prefix cache y el contexto de 8192 tokens medido permiten conversaciones largas con throughput agregado de 122,7 tok/s en `c=4`.
- Tool calling y agentes: la decodificación sin pérdida garantiza que las llamadas estructuradas no se degraden por la cuantización del drafter.
- Investigación en decodificación especulativa: base reproducible para comparar recetas de cuantización NVFP4 (4/6-MSE) sobre drafters en Blackwell.
- Evaluación de cuantizaciones del objetivo: el mismo drafter sirve para comparar los cinco packs Asym-TFQ5 y RadixArk-NVFP4 bajo idénticas condiciones.

## Benchmarks y rendimiento

Rendimiento medido en vivo sobre NVIDIA GB10 con veloGB10, ctx=8192, `--max-batch 4`, `--prefix-cache on`, `T=1.0` (top_p=0.95, top_k=20) y `c=4` concurrente, salvo indicación. Valores en tok/s.

| Topologia y pack objetivo | Drafter | T=1.0 Think-ON (Math) | T=1.0 Think-OFF (Code/Math) | T=1.0 c=4 agregado | T=0.0 greedy |
|---|---|---|---|---|---|
| TP=1 · Asym-TFQ5-3.00bpw | MTP.0 nativo (baseline) | 61,8 (73,7) | 69,5 (72,9 / 73,8) | 119,5 | 77,9 |
| TP=1 · Asym-TFQ5-3.00bpw | DFlash2 BF16 sin hornear | 78,0 (118,2) | 97,3 (121,4 / 116,4) | 120,6 | 133,1 |
| TP=1 · Asym-TFQ5-3.00bpw | DFlash2-NVFP4 (este repo) | 74,0 (104,6) | 108,4 (121,2 / 144,7) | 122,7 | 132,2 |
| TP=1 · Asym-TFQ5-4.00bpw | DFlash2-NVFP4 | 68,6 (87,2) | 102,7 (102,0 / 151,2) | 121,2 | 132,2 |
| TP=1 · Asym-TFQ5-3.33bpw | DFlash2-NVFP4 | 77,5 (110,3) | 113,5 (129,0 / 142,6) | 121,0 | 131,2 |
| TP=1 · Asym-TFQ5-2.67bpw | DFlash2-NVFP4 | 73,3 (105,9) | 106,0 (127,5 / 135,4) | 121,8 | 122,5 |
| TP=1 · Asym-TFQ5-2.33bpw | DFlash2-NVFP4 | 75,2 (101,0) | 99,6 (124,2 / 121,6) | 111,8 | 129,0 |
| TP=1 · RadixArk-NVFP4 | DFlash2-NVFP4 | 57,2 (78,3) | 82,4 (97,3 / 97,3) | 112,9 | 92,3 |
| TP=2 · Asym-TFQ5-3.00bpw | DFlash2-NVFP4 | 114,3 (132,7) | 115,0 (134,9 / 135,9) | 160,8 | 180,4 |
| TP=2 · RadixArk-NVFP4 | DFlash2-NVFP4 | 86,1 (99,3) | 116,1 (141,3 / 129,0) | 154,8 | 140,8 |
| TP=4 · Asym-TFQ5-3.00bpw | DFlash2-NVFP4 | 113,4 (145,6) | 159,3 (182,3 / 190,6) | 190,3 | 162,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son exclusivamente de throughput.

## Requisitos de hardware

- GPU: NVIDIA Blackwell con sm_121a; validado en DGX Spark GB10 mediante el motor veloGB10 (`gb10_inference`).
- VRAM del drafter: 438 MiB en disco; en memoria, los 46 tensores NVFP4 (144 MiB) más los 46 tensores BF16 (294 MiB) y buffers de ejecución.
- El modelo objetivo Qwen4-35B-A3B requiere su propia VRAM: el pack RadixArk-NVFP4 ocupa 46,9 GB; los packs Asym-TFQ5 van de 2,33 a 4,00 bpw.
- Topologías soportadas: TP=1 (un nodo GB10), TP=2 y TP=4 (varios nodos).
- Despliegue: exclusivamente veloGB10 con `--draft-dir`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el mejor resultado medido es 190,6 tok/s (TP=4, pack 3.00bpw, Think-OFF, matemáticas).
- `--dense-dtype auto` equivale a `fp8-gdn` en las mediciones de la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput medido (TP=1, 3.00bpw) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2-NVFP4 (este repo) | Drafter especulativo NVFP4 | 153,9 M (repo) | ventana 2048 | 108,4 tok/s Think-OFF | apache-2.0 | Hugging Face |
| DFlash2 BF16 (RadixArk) | Drafter especulativo BF16 | 395,2 M | ventana 2048 | 97,3 tok/s Think-OFF | no disponible en la información | Hugging Face |
| MTP.0 nativo (Qwen4-35B-A3B) | Cabeza MTP integrada | no disponible | no disponible | 69,5 tok/s Think-OFF | apache-2.0 (modelo base) | integrado en el objetivo |
| DotH-DWarp-v2-NVFP4 (doth4580) | Drafter sucesor NVFP4 | no disponible | no disponible | +12 % a +29 % frente a este repo en T=1.0 | apache-2.0 | Hugging Face (448 MiB) |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma, requiere el modelo objetivo Qwen4-35B-A3B y el motor veloGB10.
- Dependencia de hardware: solo funciona en NVIDIA Blackwell sm_121a / GB10; no hay soporte documentado para Ampere, Hopper ni GPUs de consumo.
- Dependencia de software: la librería es `custom` (veloGB10); no hay integración con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La ventana deslizante del drafter es de 2048 tokens; el rendimiento en contextos muy largos puede degradarse aunque el objetivo soporte más.
- La model card no documenta sesgos, riesgos de alucinación ni evaluación multilingüe del drafter; al no generar texto de forma autónoma, esos riesgos recaen en el modelo objetivo.
- El autor recomienda migrar a `doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4`, con mejoras del 12 % al 29 % en decodificación T=1.0; este repo es funcional pero no el más rápido de la familia.
- Las cifras de throughput dependen de la topología, el pack del objetivo y la configuración de muestreo; no son extrapolables a otros entornos.
- El repo tiene 690 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Modelo base del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 del objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Sucesor recomendado: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Sucesor en BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Packs Asym-TFQ5: https://huggingface.co/doth4580 (colección Qwen4-35B-A3B-Asym-TFQ5-*)
