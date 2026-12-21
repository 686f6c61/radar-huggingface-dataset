# Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4

## Resumen

Ergo-1.1T-Cleaved-50pct-MXFP4 es una derivacion podada fisicamente del modelo `Amazon-FMR/Ergo` de Amazon Frontier Model Research, publicada por Atlas3D. Se trata de un modelo de lenguaje de arquitectura MoE (`ErgoForCausalLM`) con 64 capas (1 densa y 63 MoE) en el que se han eliminado la mitad de los expertos enrutados: de 256 a 128 expertos por capa MoE, lo que supone recortar 8.064 expertos y unos 541,2B de parametros enrutados. El resultado son 564,25B de parametros totales logicos y 56,85B activos con `top_k = 8`.

El modelo conserva la cuantizacion MXFP4 nativa del original (pesos empaquetados en `uint8` E2M1 con escalas UE8M0) y los pesos densos y del experto compartido en BF16, sin dequantizacion ni fine-tuning posterior. El repositorio ocupa 338,1 GB repartidos en 65 shards de safetensors, una reduccion del 45,99% respecto al payload MXFP4 del modelo base. Esta pensado para despliegue multi-GPU con vLLM o SGLang en configuraciones TP4/EP4 o TP8/EP8.

Su relevancia radica en que demuestra una via de compresion de modelos MoE de gran escala mediante poda de expertos guiada por criterios de ortogonalidad (`low_orth_cm`), manteniendo el 62,61% de la precision next-token en Code+Math frente al 63,43% del base, con una KLD de 0,08776. No obstante, el propio autor advierte de que la evaluacion completa de las 64 capas y el arranque real en clusters vLLM/SGLang no se han probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM, transformer MoE (64 capas: 1 densa + 63 MoE) |
| Parametros totales | 564,25B (logicos) |
| Parametros activos | 56,85B (`top_k = 8`) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | MXFP4 nativo (E2M1 + escalas UE8M0) en expertos enrutados; BF16 en densas y experto compartido |
| Idiomas soportados | Ingles (`en`) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (65 shards, 314,88 GiB / 338,10 GB) |

Otros datos tecnicos: `hidden_size = 8192`, `vocab_size = 262144`, `num_experts = 128`, `num_experts_per_tok = 8`. Modelo base: `Amazon-FMR/Ergo` (revision `5700ec7df58ec686f71aff5705e640c03aa530f9`). Tamano del repo: 338,1 GB. Descargas: 325. Likes: 1.

## Arquitectura y entrenamiento

El modelo parte de `Amazon-FMR/Ergo`, un transformer MoE de 64 capas con una capa densa inicial (L0) y 63 capas MoE (L1..L63), cada una con 256 expertos enrutados y `top_k = 8`. Atlas3D aplica una poda fisica capa por capa, reduciendo los expertos enrutados a 128 por capa MoE en orden estrictamente ascendente, mediante el script `repack_ergo_cleave.py` y el manifiesto `expert_cleave_atlas.json` (estrategia `low_orth_cm`), sin dequantizacion ni fine-tuning de recuperacion. Se eliminan 8.064 expertos y unos 541,2B de parametros enrutados, manteniendo intactos la capa densa L0, la atencion, los embeddings, la cabeza LM, el experto compartido y la cuantizacion MXFP4.

El `config.json` resultante es identico al del modelo base salvo por `"num_experts": 128`. Los indices exactos de expertos conservados y descartados se registran en `cleave_manifest.json`. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, la composicion del corpus ni si hubo RLHF o DPO en el modelo base; la model card no lo detalla. La innovacion tecnica destacable es el metodo de poda de expertos por ortogonalidad baja, que permite recortar casi la mitad del payload MXFP4 (de 583,00 GiB a 314,88 GiB, un 45,99% menos) con una degradacion medida relativamente contenida en tareas de codigo y matematicas.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational`, `text-generation`).
- Razonamiento y generacion de codigo (etiqueta `coding`; evaluado en Code+Math next-token accuracy).
- Matematicas (incluida en la evaluacion Code+Math).
- Modelo MoE con enrutamiento disperso: 128 expertos por capa, 8 activos por token.
- Ventana de contexto larga declarada de hasta 1.048.576 tokens (no evaluada en la practica segun el autor).
- Compatible con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo en pipelines de desarrollo: el modelo esta etiquetado como `coding` y mantiene el 62,61% de precision next-token en Code+Math, por lo que puede emplearse como asistente de autocompletado o generacion de funciones en entornos con infraestructura multi-GPU.
- Servicio de inferencia conversacional en ingles a gran escala: con 56,85B de parametros activos y ventana declarada de 1M tokens, es adecuado para despliegues con vLLM o SGLang en clusters TP4/EP4 o TP8/EP8.
- Investigacion sobre poda de modelos MoE: sirve como referencia reproducible para estudiar el impacto de reducir expertos enrutados a la mitad con criterios de ortogonalidad, dado que se publican manifiestos, checksums y scripts de repack.
- Evaluacion comparativa de cuantizacion MXFP4: al conservar la cuantizacion nativa sin dequantizacion, permite medir el rendimiento de MXFP4 en hardware Blackwell (SM100+) con SGLang o con vLLM Marlin W4A16 en H100.
- Despliegue en nodos de 8 GPU H100 80GB: con 39,36 GiB de pesos por GPU en TP8/EP8, encaja en configuraciones de 8x H100 con margen para KV cache y runtime.
- Experimentacion en entornos de 4 GPU H200/B200/B300: con 78,72 GiB de pesos por GPU en TP4/EP4, permite servir el modelo en nodos de 4 aceleradores de gran memoria.
- Base para fine-tuning posterior en dominios de codigo y matematicas: al degradarse menos en Code+Math que en prosa, es un punto de partida razonable para ajuste especifico en tareas tecnicas.

## Benchmarks y rendimiento

| Metrica | Ergo-1.1T-Cleaved-50pct-MXFP4 | Amazon-FMR/Ergo (base) |
|---|---|---|
| Precision next-token Code+Math (held-out) | 62,61% | 63,43% |
| KLD (Code+Math, `mask_router`) | 0,08776 | referencia |
| Precision next-token Prose | 43,59% | 66,23% |
| KLD Prose | 1,30393 | referencia |
| Reduccion de payload MXFP4 | 45,99% (583,00 GiB -> 314,88 GiB) | referencia |
| Paridad `max_abs_diff` en capa L31 | 0,0 | no aplica |

Las metricas de Code+Math y Prose provienen de una evaluacion con `mask_router` al 50% de cleaving sobre 240 anclas en ingles y un micro-eval greedy de 24 prompts. La paridad de pesos reales con `max_abs_diff = 0.0` se midio en la capa MoE L31 (`model-00033-of-00065.safetensors`, 16 tokens, 69/128 expertos activos) mas tests sinteticos multi-shard. No se han publicado resultados de MMLU, HumanEval, GSM8K, SWE-bench ni Terminal-Bench en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: nodo Linux multi-GPU CUDA con al menos 338,14 GB (314,92 GiB) de disco rapido para los 65 shards de safetensors mas 13 archivos de metadatos, documentacion y licencia.
- VRAM de pesos en TP4/EP4: 78,72 GiB por GPU; dimensionado para 4x H200 141GB, 4x B200 180GB o 4x B300.
- VRAM de pesos en TP8/EP8: 39,36 GiB por GPU; dimensionado para 8x H100 80GB (vLLM Marlin W4A16 MXFP4) o 8x H200/B200.
- No cabe en GPU de consumo (RTX 4090, etc.): el modelo requiere al menos 4 aceleradores de centro de datos de gran memoria.
- La VRAM de runtime y KV cache no esta cuantificada en la informacion disponible; las cifras anteriores son solo de pesos.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:amazon-fmr-ergo`, PR #71117; requiere `--enable-expert-parallel` cuando `--tensor-parallel-size > 1`) y SGLang (PR #54467, Blackwell SM100+ con MXFP4 estatico, TP4/EP4).
- Latencia y throughput: no disponibles. El arranque real en clusters vLLM/SGLang no se ha probado segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergo-1.1T-Cleaved-50pct-MXFP4 | 564,25B / 56,85B | 1.048.576 | amazon-ergo-open-weight-license | Derivado podado de Ergo; solo ingles; MXFP4 nativo |
| Amazon-FMR/Ergo (base) | no disponible en la informacion (256 expertos por capa MoE) | 1.048.576 | amazon-ergo-open-weight-license | Modelo original; payload MXFP4 de 583,00 GiB |
| Alternativas de terceros | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion |

La unica comparacion documentada es frente al modelo base `Amazon-FMR/Ergo`: el derivado reduce el payload un 45,99% a costa de bajar la precision next-token en Code+Math del 63,43% al 62,61% y en Prose del 66,23% al 43,59%. No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion completa de las 64 capas sobre el checkpoint repackeado de 65 shards no se ha probado; la paridad de pesos reales solo se verifico en la capa L31 y con tests sinteticos multi-shard.
- El arranque y servicio real en clusters multi-GPU con vLLM o SGLang no se ha probado en este repositorio.
- Degradacion notable en prosa: la precision next-token cae del 66,23% al 43,59% y la KLD sube a 1,30393, por lo que no es recomendable para generacion de texto general sin fine-tuning.
- No evaluado en SWE-bench, Terminal-Bench, contexto largo de 1M tokens, tareas no inglesas ni el Frontier Model Safety Framework de Amazon.
- La poda de expertos puede alterar los mecanismos de rechazo y las salvaguardas agenticas; los desplegadores deben validar seguridad y sandboxing antes de produccion.
- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- Licencia `amazon-ergo-open-weight-license` (categoria `other`): es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El autor declara `certifies_zero_unknowns: false`, es decir, no certifica ausencia total de incognitas sobre el comportamiento del modelo podado.
- La verificacion de checksums con `SHA256SUMS.txt` incluye un digest antiguo de `README.md`; hay que excluir ese archivo de la comprobacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Ergo-1.1T-Cleaved-50pct-MXFP4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio de la herramienta de poda: https://huggingface.co/Atlas3D/ergo-1t-cleave-atlas
- Licencia: `LICENSE.md` dentro del repositorio del modelo
- vLLM PR #71117 y SGLang PR #54467: referenciados en la model card (sin URL directa en la informacion disponible)
