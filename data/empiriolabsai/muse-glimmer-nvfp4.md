# empiriolabsai/Muse-Glimmer-NVFP4

## Resumen

Muse-Glimmer-NVFP4 es un checkpoint cuantizado del modelo Muse Glimmer de 30B (export bf16), empaquetado por RadixArk para su servicio con SGLang y replicado sin modificaciones por empiriolabsai en este repositorio mirror. Se trata de una receta de precisión mixta del propio fabricante (`fp_awq`): NVFP4 (E2M1, grupo 16) en la mayoría de las proyecciones y MXFP8 (E4M3, grupo 32) en el conjunto de mayor sensibilidad (`v_proj`, `down_proj`, `lm_head`), con las normas en bf16. El resultado ocupa 18,34 GiB frente a los 52 GiB del export bf16, lo que permite servirlo en una única GPU consumer de 32 GB.

El modelo base es un transformer denso de 52 capas con hidden size 6656, 32 cabezas de consulta y 2 de clave/valor, y un vocabulario de 202.048 tokens. Aunque el pipeline declarado es image-text-to-text, la torre de visión no está incluida en este checkpoint cuantizado: el autor recomienda explícitamente el servicio solo de texto con `--language-model-only`. Los safetensors reales suman 18.100.386.304 parámetros, coherente con el export bf16 de 30B tras la cuantización.

Su relevancia es práctica: demuestra que un modelo de ~30B puede servirse en hardware de consumo (RTX 5090 de 32 GB, DGX Spark) con una aceleración de decodificación de aproximadamente 2,6-2,7× respecto a bf16, y hasta 30× con decodificación especulativa DFlash. Es una pieza de infraestructura más que un modelo nuevo: la receta, el formato y el fork de SGLang son el valor principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, hidden 6656, 32 Q / 2 KV heads, vocab 202.048) |
| Parametros totales | 18.100.386.304 (checkpoint cuantizado; export bf16 de ~30B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, grupo 16) + MXFP8 (E4M3, grupo 32) en `v_proj`, `down_proj`, `lm_head`; normas en bf16; `quant_algo: MIXED_PRECISION` |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la informacion proporcionada (el mirror conserva el LICENSE original) |
| Formato de pesos | Safetensors, 5 shards, 18,34 GiB; config en `hf_quant_config.json` |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Repositorio original | RadixArk/Muse-Glimmer-NVFP4 (commit 3f7428b) |
| Libreria | transformers (inferencia recomendada via SGLang) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso decoder-only con 52 capas, dimensión oculta 6656, 32 cabezas de consulta y solo 2 cabezas de clave/valor (GQA agresivo), y vocabulario de 202.048 tokens. El checkpoint incluye una torre de visión en el export base, pero no en esta versión cuantizada; el pipeline `image-text-to-text` del repo refleja el modelo original, no las capacidades efectivas del checkpoint servido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La innovación técnica destacable es la receta de cuantización mixta del fabricante (`fp_awq`), empaquetada con `convert_fp_awq_to_hf.py` del fork de SGLang con flags por defecto, y el soporte de decodificación especulativa DFlash con block size 5, que multiplica el throughput en decodificación.

## Capacidades

- Generación de texto y razonamiento: el checkpoint incluye un parser de razonamiento (`--reasoning-parser muse`), lo que sugiere modo de razonamiento con etiquetas think.
- Tool calling / function calling: soportado mediante `--tool-call-parser muse`; el autor advierte que añadir `<|eom|>` (200007) como EOS rompe el tool calling paralelo.
- Agentes y razonamiento multi-paso: el soporte de parsers de razonamiento y herramientas en SGLang está orientado a flujos agénticos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no incluida en este checkpoint cuantizado (la torre de visión solo está en el export base).
- Decodificación especulativa: compatible con el draft model Muse-Glimmer-DFLASH.
- Servicio solo de texto recomendado (`--language-model-only`).

## Casos de uso

- Servicio de inferencia en GPU consumer: desplegar el modelo en una RTX 5090 de 32 GB con SGLang y `--tp-size 1`, aprovechando que el checkpoint de 18,34 GiB cabe holgadamente donde el bf16 de 52 GiB no.
- Asistentes conversacionales multi-turno: usar el parser de razonamiento y el sampling recomendado (temperatura 0.95, top_p 1.0) para diálogos con modo de pensamiento.
- Pipelines agénticos con herramientas: integrar el `--tool-call-parser muse` en orquestadores que necesiten function calling paralelo, evitando añadir `<|eom|>` como EOS.
- Despliegue en DGX Spark / GB10: servir con `--mem-fraction-static 0.40` (0.38 con DFlash) para evitar OOM en memoria unificada durante la carga.
- Cargas de trabajo dominadas por decodificación: escenarios de generación larga donde la reducción de pesos de 52 a 18 GiB se traduce en 2,6-2,7× de aceleración.
- Evaluación de recetas de cuantización: usar el checkpoint como referencia para comparar NVFP4/MXFP8 frente a bf16 en precisión y throughput antes de adoptar la receta en producción.
- Aceleración con decodificación especulativa: combinar con Muse-Glimmer-DFLASH (block size 5) para alcanzar hasta 36,4 tok/s a batch 1 y 300,7 tok/s a batch 8 en GB10.

## Benchmarks y rendimiento

Medido en 1× DGX Spark (GB10), SGLang, 1024 tokens de entrada / 1024 de salida, greedy:

| Batch size | Salida (tok/s) | vs objetivo bf16 | Con draft DFlash (sim acc=5) |
|---:|---:|---:|---:|
| 1 | 12,1 | 2,7× | 36,4 |
| 4 | 47,7 | 2,7× | 156,2 |
| 8 | 92,2 | 2,6× | 300,7 |

Notas del autor: la decodificación está limitada por memoria, por lo que la aceleración sigue la reducción de pesos de 52 a 18 GiB. En GB10, el prefill cuantizado es más lento que bf16 con batch ≥ 4 (~650 frente a ~1500 tok/s de entrada); las cargas dominadas por prefill deben medirse. La corrección se verificó con pruebas de humo (aritmética greedy y generación con stop tokens correctos); la suite completa de precisión está pendiente. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,34 GiB de pesos; con `--mem-fraction-static 0.85` el pool de KV ocupa el resto hasta el 85% de la memoria.
- GPU recomendadas: RTX 5090 de 32 GB (cabe), DGX Spark / GB10 con memoria unificada (usar `--mem-fraction-static 0.40`, o 0.38 con DFlash).
- GPU consumer: sí, en RTX 5090; el export bf16 no cabe en 32 GB.
- Despliegue: SGLang con el fork que incluye soporte de Muse Glimmer (PR sgl-project/sglang#34262) hasta que se fusione upstream; `--tp-size 1`.
- Decodificación especulativa: opcional con RadixArk/Muse-Glimmer-DFLASH y `--speculative-dflash-block-size 5`.
- Throughput: 12,1 tok/s (BS 1) hasta 92,2 tok/s (BS 8) en GB10; con DFlash, 36,4 a 300,7 tok/s.
- Prefill: ~650 tok/s de entrada en GB10 con batch ≥ 4, inferior a bf16 (~1500 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-NVFP4 (este) | 18,1B en checkpoint (base ~30B) | no disponible | NVFP4 + MXFP8 mixta | no disponible | Hugging Face (mirror de RadixArk) |
| Muse-Glimmer-30B (bf16) | ~30B | no disponible | bf16 | no disponible | Hugging Face (meta-models) |
| Muse-Glimmer-DFLASH | no disponible (draft model) | no disponible | no disponible | no disponible | Hugging Face (RadixArk) |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no está incluida: el pipeline image-text-to-text del repo no refleja las capacidades del checkpoint; servir solo texto con `--language-model-only`.
- Prefill más lento que bf16 en GB10 con batch ≥ 4 (~650 frente a ~1500 tok/s); no apto para cargas dominadas por prefill sin medir.
- La suite completa de precisión está pendiente; solo hay verificación de humo (aritmética greedy y stop tokens).
- No añadir `<|eom|>` (200007) como EOS: rompe el tool calling paralelo. Usar los stops de `generation_config.json`.
- En DGX Spark / GB10, fracciones de memoria altas pueden provocar OOM durante la carga; usar 0.40 (0.38 con DFlash).
- Requiere un fork de SGLang no fusionado upstream (PR #34262); dependencia de una rama no estable.
- Licencia no disponible en la información proporcionada; verificar el LICENSE original antes de uso comercial.
- Idiomas soportados no disponibles; riesgo de alucinación y sesgos no evaluados en la información proporcionada.
- Repositorio mirror con 0 descargas y 0 likes: sin validación comunitaria independiente.

## Enlaces

- Repositorio mirror: https://huggingface.co/empiriolabsai/Muse-Glimmer-NVFP4
- Repositorio original: https://huggingface.co/RadixArk/Muse-Glimmer-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Draft model para decodificación especulativa: https://huggingface.co/RadixArk/Muse-Glimmer-DFLASH
- PR de soporte en SGLang: https://github.com/sgl-project/sglang/pull/34262
