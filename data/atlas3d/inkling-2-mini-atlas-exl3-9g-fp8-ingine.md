# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine

## Resumen

Inkling-2-Mini-atlas-exl3-9g-fp8-ingine es una distribucion cuantizada del modelo base Inkling-2-Mini, publicada por Atlas3D bajo licencia Apache 2.0. Se trata de un checkpoint MoE (mezcla de expertos) multimodal con vision y decodificacion especulativa (DSpark), empaquetado con una combinacion de cuantizaciones EXL3 (exl3_2 y exl3_3), FP8 E4M3, q4_0 y BF16, disenado especificamente para el motor propietario `atlas-ingine`. El repo ocupa 10,3 GB y contiene 16.956.401.920 parametros totales segun los safetensors reales.

La propuesta del autor es comprimir un modelo de ~17 mil millones de parametros y contexto de 1.048.576 tokens en un footprint de pesos de texto inferior a 9 GB (8,97 GB), mas 0,64 GB de vision y 0,64 GB de drafter MTP, para operar en GPUs de consumo con tan solo 6 GB de VRAM mediante flags de KV cache cuantizada (`--kv-q4`, `--kv-paged`, `--atlas-6g`). Es relevante porque apunta a un nicho concreto: inferencia de contexto muy largo en hardware modesto con un motor especializado.

Ahora bien, la propia model card es inusualmente honesta sobre sus limites: no incluye benchmarks de calidad, perplexidad ni recuperacion a 1M tokens, la paridad KL reportada se limita a 129 tokens frente a un unico baseline interno, y el linaje de cuantizacion presenta conflictos de metadatos (el `config.json` conserva `quant_method: modelopt` y `quant_algo: NVFP4`, que contradicen los headers reales de los safetensors). Es, por tanto, un artefacto experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con decodificacion especulativa DSpark (MTP); empaquetado para motor `atlas-ingine` |
| Parametros totales | 16.956.401.920 (~17 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`text_config.model_max_length` y `mtp_config.max_position_embeddings`) |
| Tipos de cuantizacion | EXL3 (exl3_2, exl3_3), FP8 E4M3, q4_0 (embedding), BF16, F32, F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`, `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE multimodal con torre visual (`model.visual.*`, 422 tensores BF16) y un cabezal de decodificacion especulativa DSpark almacenado en `mtp.safetensors` (54 tensores BF16). El checkpoint distribuido por Atlas3D reorganiza los pesos de texto en 967 tensores bajo el prefijo `model.llm.*`, con una mezcla heterogenea de dtypes: 177 tensores F8_E4M3, 49 tensores U8 (20 exl3_2, 28 exl3_3 y 1 embedding q4_0), 394 BF16, 251 F32 y 96 F16. El shard 1 concentra los pesos de texto (8,967 GB) y el shard 2 la torre visual (0,637 GB).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ni en el repo ni en la model card. Tampoco se incluye el script de cuantizacion, el conjunto de calibracion ni un manifiesto de procedencia, lo que impide auditar el linaje exacto de los pesos (el `NOTICE` esta copiado de `satellitedown/Inkling-2-Mini-abliterated-ingine`, lo que plantea dudas sobre si los pesos pre-cuantizacion eran vanilla o abliterated). La innovacion tecnica declarada es el empaquetado "pre-packed FP8 dense" con almacenamiento EXL3, que segun el autor logra 0,000000 de divergencia KL y 129/129 de coincidencia top-1 frente al empaquetado runtime `--dense-fp8` sobre BF16 en disco, medido unicamente sobre 129 tokens en `atlas-ingine` (commit a3513b6).

## Capacidades

- Generacion de texto y razonamiento en contexto muy largo (hasta 1.048.576 tokens declarados).
- Procesamiento de vision: torre visual con 422 tensores BF16 en shard separado.
- Decodificacion especulativa via DSpark (MTP) con umbral configurable (`--spec --spec-threshold 0.8`).
- Soporte de KV cache cuantizada (`--kv-q4`) y paginada (`--kv-paged`) para reducir VRAM.
- Modo de operacion de bajo consumo (`--atlas-6g`) orientado a GPUs con 6 GB.
- Compatibilidad declarada con adaptadores externos `Inkling-2-Mini-Omni-Platos-Keys`.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Etiquetas think / thinking mode: no disponible en la informacion.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto declarados, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola pasada, aunque la calidad de recuperacion a esa longitud no esta medida en el repo.
- Asistente local en GPU de consumo: el footprint de texto de 8,97 GB y el modo `--atlas-6g` permiten desplegar el modelo en tarjetas de 6 a 24 GB para prototipos de chat o resumen, siempre que se use `atlas-ingine` y no `transformers` estandar.
- Procesamiento de imagenes con contexto textual largo: la torre visual permite tareas de VQA o descripcion de documentos escaneados combinadas con historial extenso, aunque la calidad visual no esta evaluada en el repo.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como banco de pruebas para estudiar el impacto de mezclar EXL3, FP8 y q4_0 en un mismo modelo MoE, dado que el autor documenta la distribucion exacta de dtypes por tensor.
- Decodificacion especulativa de bajo coste: el drafter DSpark (0,636 GB) permite experimentar con aceleracion de inferencia mediante `--spec` en entornos `atlas-ingine`.
- Despliegue aislado en hardware modesto para pruebas de concepto: util para validar flujos con contexto de 262.144 a 1.048.576 tokens antes de migrar a un modelo mayor, aceptando que no hay garantias de calidad publicadas.
- Fine-tuning o adaptacion con adaptadores externos: la referencia a `Inkling-2-Mini-Omni-Platos-Keys` sugiere la posibilidad de cargar adaptadores, aunque su comportamiento no esta medido en este repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no incluye benchmarks de calidad, perplexidad ni recuperacion a 1.048.576 tokens, y que no se establece el delta de calidad frente a BF16 o NVFP4. El unico dato numerico reportado es una paridad KL de 0,000000 con 129/129 de coincidencia top-1 frente al empaquetado runtime `--dense-fp8`, medida sobre 129 tokens en `atlas-ingine` (commit a3513b6), sin log de paridad ni conjunto de prompts incluido.

| Metrica | Valor reportado | Alcance |
|---|---|---|
| Divergencia KL (media/p50/p95/max/prefill) | 0,000000 | 129 tokens, vs `--dense-fp8` runtime |
| Coincidencia top-1 | 129/129 | 129 tokens, vs `--dense-fp8` runtime |
| Carga en caliente | 4,4 s | RTX 3090, no verificado en repo |
| VRAM de operacion | 6 GB – 24 GB | Depende de flags `--kv-q4`, `--kv-paged`, `--atlas-6g` |

## Requisitos de hardware

- VRAM estimada: 6 GB – 24 GB segun flags de runtime (`--kv-q4`, `--kv-paged`, `--atlas-6g`); el footprint de pesos de texto es de 8,97 GB y el total del repo de 10,3 GB.
- GPU recomendadas: RTX 3090 (carga en caliente reportada de 4,4 s); no se documentan trazas multi-GPU ni perfiles de VRAM para A100 o H100.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas con 6 GB o mas usando el modo `--atlas-6g`, aunque sin logs de timing ni trazas de VRAM en el repo.
- Opciones de despliegue: exclusivamente `atlas-ingine` (commit a3513b6 o posterior, rama `feat/kvq4-elastic-9g`). No hay compatibilidad drop-in declarada con `transformers`, `vLLM` ni `llama.cpp`.
- Latencia y throughput: no disponibles; el unico dato es la carga en caliente de 4,4 s en RTX 3090, dependiente de velocidad de almacenamiento, page cache del sistema operativo y flags de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-atlas-exl3-9g-fp8-ingine | ~17 B (MoE) | 1.048.576 | Apache 2.0 | safetensors EXL3+FP8, solo `atlas-ingine` | Hugging Face (168 descargas) |
| Inkling-2-Mini (base, BF16/NVFP4) | ~17 B (MoE) | no disponible | no disponible | safetensors, ecosistema estandar | Referenciado como modelo base |
| Inkling-2-Mini-abliterated-ingine | ~17 B (MoE) | no disponible | no disponible | safetensors, `atlas-ingine` | Hugging Face (origen del `NOTICE`) |
| Modelos MoE de ~17 B con contexto largo (familia generica) | ~17 B | 128 K – 1 M | variable | GGUF, safetensors, vLLM | Amplia |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, contexto declarado, licencia y formato.

## Limitaciones y advertencias

- Ausencia total de benchmarks de calidad, perplexidad o recuperacion a contexto largo en el repositorio; el autor lo declara explicitamente.
- La paridad KL reportada (0,000000, 129/129 top-1) se limita a 129 tokens frente a un unico baseline interno y no cubre BF16, NVFP4, contexto largo ni vision.
- Conflicto de metadatos de cuantizacion: `config.json` conserva `quant_method: modelopt` y `quant_algo: NVFP4`, que contradicen `hf_quant_config.json` y los headers reales de safetensors (exl3_2, exl3_3, fp8_e4m3, q4_0).
- Linaje de pesos no auditable: no hay script de cuantizacion, calibracion ni manifiesto de procedencia; el `NOTICE` esta copiado de un modelo abliterated, por lo que no se puede confirmar si los pesos base eran vanilla o abliterated.
- Compatibilidad restringida a `atlas-ingine` (commit a3513b6 o posterior); no funciona con `transformers`, `vLLM` ni `llama.cpp` de serie.
- `SHA256SUMS` incluye 16 entradas frente a 18 archivos del repo (omite `.gitattributes` y el propio `SHA256SUMS`); cualquier commit que solo modifique el README hara fallar `sha256sum -c` hasta regenerarlo.
- La afirmacion del autor de "8,97 GB de pesos de texto" se contradice con la suma de shards (9,604 GB), ya que el shard 2 es vision y no texto; el propio autor marca esa afirmacion como "falsified".
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano ni en otros idiomas.
- Uso comercial: permitido por Apache 2.0, pero las obligaciones de atribucion heredadas del `NOTICE` upstream deben revisarse antes de redistribuir.
- Estado experimental: el modelo se publica como artefacto de investigacion con afirmaciones marcadas como "untested" por el propio autor (contexto largo, operacion en 6-24 GB, DSpark, adaptadores externos).

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine
- Modelo base referenciado: Inkling-2-Mini (sin URL publica en la informacion)
- Repo del motor: `Atlas3DSS/atlas-ingine`, rama `feat/kvq4-elastic-9g`, commit `a3513b6`
- Modelo origen del `NOTICE`: `satellitedown/Inkling-2-Mini-abliterated-ingine`
- Adaptadores externos: `Atlas3D/Inkling-2-Mini-Omni-Platos-Keys`
- Paper, blog o demo oficial: no disponible
