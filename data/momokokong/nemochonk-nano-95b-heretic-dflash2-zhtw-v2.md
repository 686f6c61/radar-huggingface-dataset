# momokokong/NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2

## Resumen

NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2 es un modelo borrador (drafter) de decodificacion especulativa basada en difusion por bloques, desarrollado por el usuario momokokong y publicado en Hugging Face. No es un modelo de lenguaje autonomo: se trata de un drafter de 5 capas que acelera la generacion de `NemoChonk-Nano-95B-A7B-Heretic` mediante decodificacion especulativa DFlash2, un mecanismo de difusion de bloques que propone varios tokens simultaneamente antes de que el modelo principal los verifique.

El modelo esta afinado especificamente para el runtime `spark.cu v12.0.0-zhtw` sobre hardware DGX Spark (GB10, arquitectura sm_121a) y para generar texto en chino tradicional (zh-TW). El repo pesa 1,1 GB y los metadatos del Hub reportan 559.838.464 parametros, coherentes con un drafter pequeno en lugar de un modelo base de 95B: el "95B-A7B" del nombre describe el modelo principal para el que fue entrenado, no el tamano del drafter.

Su relevancia practica esta en dos detalles tecnicos: entreno con cuantizacion NVFP4 en tiempo de entrenamiento (QAT con STE fake-quant) replicando exactamente la cuantizacion del runtime, y segun la model card consigue eliminar la brecha de cuantizacion (gap de +0,0013 frente a BF16), ademas de reportar cifras de rendimiento en maquina real de hasta ~104,96 tok/s de media en generacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas, drafter de difusion por bloques DFlash2 para decodificacion especulativa |
| Parametros totales | 559.838.464 (metadatos del Hub, safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible para el drafter; ventana interna `window=2048` |
| Tipos de cuantizacion | NVFP4 (QAT con STE fake-quant y WHT16), BF16 (referencia de entrenamiento) |
| Idiomas soportados | chino tradicional (zh-TW) y mezcla con ingles segun los datos de entrenamiento; no disponible detallado |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 1.119.685.712 bytes / 1,04 GiB) |

Otros parametros del `config.json` del drafter: `block_size=16`, `window=2048`, `q=16`, `kv=2`, `inter=6144`. SHA-256 de `model.safetensors`: `168c81e52797d5767dd138f5bc964854397579f59af313d1ff74f04ebe3c0fa8`.

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2 de 5 capas con difusion por bloques (`block_size=16`): propone bloques de tokens que el modelo principal verifica en paralelo. La ventana interna es de 2048, con `q=16`, `kv=2` y dimension intermedia de 6144; los parametros `alpha_T0[0..4]` registrados en `train_history.json` (Ep 6 Live QAT) son `[0.6480, 0.4804, 0.3897, 0.3311, 0.2800]`.

El entrenamiento se realizo con DDP en dos nodos DGX Spark (GB10, sm_121a): 6 epochs, 1.740 steps y ~2h30m15s de duracion, sobre un split de `shard0.df5` con 4.655 secuencias repartidas en 2.327 por nodo (`gx10-65a9` y `gx10-5f79`). Las tecnicas destacadas son: QAT NVFP4 con STE fake-quant y WHT16 alineado 1:1 con la ruta de carga `src/model.cu::load_dflash2()` del runtime; una perdida con `early_boost` que pondera x1,75 los primeros 4 tokens del bloque (posiciones 0..3) con gamma=0,85; y EMA FP32 en Rank 0 con factor 0,995, evaluando en cada epoch tanto QAT en vivo como EMA QAT y quedandose con la mejor. El ganador final fue `live_ep6`.

En `val.df5` (7.840 bloques), Step 0 en BF16 obtiene `AL_K15_T0 = 2.5992`, `AL_K15_T1 = 2.2260` (media 2,4126); Step 0 QAT mejora ligeramente a 2,5869 / 2,2157 (media 2,4013, con `nvfp4_gap = -0,0113`). `live_ep6` alcanza 2,7437 / 2,3701 (media 2,5569, +0,1556 sobre el punto de partida), frente a la referencia BF16 del ganador (2,7408 / 2,3704 / 2,5556), con una brecha NVFP4 de +0,0013.

## Capacidades

- Generacion de propuestas especulativas para el modelo principal `NemoChonk-Nano-95B-A7B-Heretic` mediante decodificacion por difusion de bloques DFlash2.
- No es un modelo generativo autonomo: no se debe usar como modelo principal de chat, razonamiento o codigo sin el modelo objetivo.
- Alineado con la cuantizacion NVFP4 del runtime `spark.cu` (WHT16 + STE fake-quant) para reducir la perdida de calidad frente a BF16.
- Especializacion en chino tradicional (zh-TW), con mezcla de ingles en los datos de entrenamiento y soporte del flag `--zh-tw-bias -3.0` del runtime.
- Integracion con el modo EAGLE (`SPARK_V12_START_EAGLE=1`) y el preset `v12-crown` de `spark.cu v12.0.0-zhtw`.
- En las pruebas de maquina reportadas por el autor, el conjunto principal + drafter pasa comprobaciones de calidad de vision (`all_vision_passed = True`), herramientas (`Tools = 3/3`), pureza de idioma (`Purity = 0/0`, `cn_it = 2`) y `tb32_980 = True`; estas capacidades corresponden al sistema completo, no al drafter aislado.

## Casos de uso

- Servicio de generacion de texto en chino tradicional sobre DGX Spark: cargando el drafter con `--dflash` y `SPARK_V12_START_EAGLE=1`, el sistema acelera la decodificacion de `NemoChonk-Nano-95B-A7B-Heretic`; el autor reporta ~104,96 tok/s de media en diagnostico (`zh_tw_prose_t1 = 93,08 tok/s`).
- Generacion de JSON estructurado en servicios de API: las pruebas reportan 153,42 tok/s en `struct_json_en_t0` y 125,86 / 118,01 tok/s en `struct_json_zhtw_t0` / `t1`, utiles para endpoints con salida estructurada.
- Atencion al cliente en zh-TW con concurrencia moderada: el drafter mantiene el rendimiento en concurrencia (`conc_4_zh = 180,46 tok/s`) y soporta el sesgo de idioma `--zh-tw-bias -3.0`.
- Prellenado de prompts largos en pipelines RAG: las cifras reportadas de prefill son 9.509,4 / 10.769,6 / 10.673,4 tok/s para 8k / 32k / 64k, lo que ayuda en cargas con contextos extensos.
- Integracion en proxies de inferencia que sirvan el modelo principal en GB10 con `spark.cu`: el drafter es un componente desplegable que no requiere GPU adicional respecto al modelo objetivo, al ocupar ~1,04 GiB.
- Investigacion en decodificacion especulativa: el repo incluye el script `train_dflash2_zhtw_v2_ddp.py` y `train_history.json`, utiles para reproducir la receta QAT + EMA y estudiar el impacto de la cuantizacion en drafters.
- Evaluacion comparativa de calidad de drafter bajo cuantizacion: la metrica `val.df5` sobre 7.840 bloques sirve como referencia para medir si otros drafters eliminan la brecha NVFP4.

## Benchmarks y rendimiento

Validacion en `val.df5` (7.840 bloques; valores de la model card):

| Etapa | AL_K15_T0 | AL_K15_T1 | Media (T0+T1)/2 | nvfp4_gap |
|---|---:|---:|---:|---:|
| Step 0 (BF16) | 2,5992 | 2,2260 | 2,4126 | no aplica |
| Step 0 (QAT / NVFP4) | 2,5869 | 2,2157 | 2,4013 | -0,0113 |
| Ep 1 Live / EMA QAT | 2,5829 / 2,6202 | 2,2285 / 2,2501 | 2,4057 / 2,4352 | no disponible |
| Ep 2 Live / EMA QAT | 2,6143 / 2,6482 | 2,2692 / 2,2863 | 2,4417 / 2,4672 | no disponible |
| Ep 3 Live / EMA QAT | 2,6643 / 2,6792 | 2,3203 / 2,3194 | 2,4923 / 2,4993 | no disponible |
| Ep 4 Live / EMA QAT | 2,7136 / 2,7097 | 2,3420 / 2,3448 | 2,5278 / 2,5273 | no disponible |
| Ep 5 Live / EMA QAT | 2,7287 / 2,7324 | 2,3619 / 2,3603 | 2,5453 / 2,5464 | no disponible |
| Ep 6 Live QAT (ganador) | 2,7437 (+0,1568) | 2,3701 (+0,1544) | 2,5569 (+0,1556) | +0,0013 |
| Referencia BF16 del ganador | 2,7408 | 2,3704 | 2,5556 | no aplica |

Rendimiento en maquina real (`spark.cu v12.0.0-zhtw`, `SPARK_V12_START_EAGLE=1`, segun la model card):

| Metrica | Valor |
|---|---:|
| diag_mean | 104,96 tok/s |
| zh_tw_prose_t1 | 93,08 tok/s |
| struct_json_en_t0 | 153,42 tok/s |
| struct_json_zhtw_t0 / t1 | 125,86 / 118,01 tok/s |
| conc_4_zh | 180,46 tok/s |
| Tech2Wild C1 | 141,02 / 128,40 |
| Tech2Wild C2 / C3 / C4 | 169,84 / 205,54 / 229,03 |
| Prefill 8k / 32k / 64k | 9.509,4 / 10.769,6 / 10.673,4 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores miden el drafter dentro del sistema y su calidad de prediccion de bloques, no capacidades del modelo base.

## Requisitos de hardware

- Peso del repo: 1,1 GB; el drafter ocupa ~1,04 GiB, por lo que se suma al modelo principal que se sirva.
- Entrenado y probado en DGX Spark con GB10 (sm_121a); el runtime referenciado es `spark.cu v12.0.0-zhtw`.
- El despliegue documentado usa `spark-cu` con `SPARK_V12_START_EAGLE=1`, `--preset v12-crown`, `--zh-tw-bias -3.0`, `--eagle3-mtp` y `--dflash`.
- VRAM estimada para el drafter: ~1 GiB adicional a la del modelo `NemoChonk-Nano-95B-A7B-Heretic`; la VRAM total del sistema no esta disponible en la informacion proporcionada.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI; el unico runtime referenciado es `spark.cu`.
- Cabe en GPU de consumo por tamano del drafter, pero su utilidad depende de ejecutar el modelo principal y el runtime `spark.cu`; no se documentan pruebas en RTX 4090 u otras GPU consumer.
- Latencia y throughput: los valores reportados en el apartado de benchmarks (~105 tok/s de media, prefill ~10k tok/s hasta 64k) corresponden al conjunto principal + drafter en GB10.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2 | Drafter DFlash2 | 559,8 M | `window=2048` | val.df5 media 2,5569; diag 104,96 tok/s | MIT | Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Nano-95B-A7B-Heretic | Modelo base | 95B (no confirmado en la informacion) | no disponible | Referencia BF16 val.df5 2,5556 | no disponible | Hugging Face (`synthetic0x`) |
| NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark | Runtime/artefacto relacionado | no disponible | no disponible | no disponible | MIT | Hugging Face (`momokokong`) |
| Otros drafters EAGLE3 / MTP | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros drafters comparables en la informacion proporcionada; la comparacion con el modelo base es la mas relevante porque el drafter solo tiene sentido dentro de ese sistema.

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo sin `NemoChonk-Nano-95B-A7B-Heretic` y sin `spark.cu v12.0.0-zhtw` carece de sentido y puede dar resultados degenerados.
- Altamente especializado en chino tradicional (zh-TW) y en los datos de `shard0.df5`; el soporte para otros idiomas y dominios no esta documentado.
- Depende de hardware GB10/sm_121a y del runtime `spark.cu`; no hay conversiones a GGUF ni integraciones con vLLM, llama.cpp o TGI.
- La evaluacion se apoya en metricas propias (`AL_K15_T0`, `AL_K15_T1`, `val.df5`) y en pruebas de maquina del autor; no hay benchmarks estandar ni evaluacion independiente.
- El repo no tiene descargas ni likes en el Hub en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar la cadena de licencias del modelo base `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` antes de produccion.
- Como drafter, sus errores se manifiestan como rechazos de verificacion (menor velocidad), no como salida incorrecta directa; sin embargo, un emparejamiento incorrecto de checkpoint o de flags (`--eagle3-mtp`, `--dflash`) puede degradar la calidad o provocar fallos de carga.
- Riesgo de alucinacion del sistema completo: no hay evaluacion de seguridad ni de sesgos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2
- Runtime spark.cu (repo HF): https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark
- Fork de GitHub (rama `v12.0.0-heretic-visfix-cjk`): https://github.com/momokokong/spark.cu/tree/v12.0.0-heretic-visfix-cjk
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
