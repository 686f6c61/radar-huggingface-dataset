# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v11-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic-spark-cu-v11-DGX-Spark es un repositorio publicado por el usuario momokokong que no contiene pesos de un modelo en sentido estricto, sino un binario CUDA precompilado de `spark.cu` (versión v11.0.3-zhtw), un parche unificado y un conjunto de resultados JSON de benchmarks A/B para ejecutar el modelo NemoChonk-Nano-95B-Heretic (familia etiquetada como mistral5) en una única NVIDIA DGX Spark con GPU GB10, 128 GB de LPDDR5X unificada, arquitectura `sm_121a` y CUDA 13.1.

El objetivo del repositorio es doble: por un lado, portar mejoras de inferencia de la versión upstream de `andginja/spark.cu` (gestión de SMEM WAR, reducción de Scratch VRAM de 3,58 GiB, router DFlash2 nativo, prefill de 12,5K+ tokens, cancelación de peticiones al desconectarse TCP) y, por otro, aplicar parches específicos de sesgo y visión para chino tradicional (`--zh-tw-bias`, `Tier-1-zhTW`, `Band-0`, remuestreo `INTER_CUBIC` de Pixtral y `kMaxVisionImgTokens = 65536`). La relevancia actual radica en que demuestra que un modelo híbrido de 95B con visión y drafter EAGLE-3 de 3 taps puede servirse en hardware de escritorio de Nvidia con memoria unificada, con mejoras medidas de hasta un 110,7 % en prefill de 8K.

El repositorio tiene 0 descargas, 0 likes y un tamaño registrado de 0,0 GB, por lo que su utilidad es la de paquete de despliegue y artefactos de validación, no la de distribución de pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas del repo: `mistral5`, `nemochonk`, visión Pixtral, drafter EAGLE-3 de 3 taps) |
| Parametros totales | 95B (deducido del nombre del repositorio; no confirmado en la model card) |
| Parametros activos | No disponible (el modelo base se referencia como `NemoChonk-Nano-95B-A7B-Heretic`, lo que sugiere configuración MoE con 7B activos, sin confirmación oficial) |
| Longitud de contexto | Hasta 2.097.152 tokens en KV observados en benchmarks (`--kv-tokens 2097152`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heurística de sesgo específica para chino tradicional: `Tier-1-zhTW` de 42.752 entradas y `Band-0` de 156.125) |
| Licencia | MIT |
| Formato de pesos | No aplicable: el repositorio distribuye binario CUDA aarch64 `sm_121a`, parche unificado, script de lanzamiento y ficheros JSON; el drafter EAGLE-3 auxiliar está en safetensors (`eagle3_v7_heretic_zhtw_oc.safetensors`) |

## Arquitectura y entrenamiento

La model card no describe los datos de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros) del modelo base NemoChonk-Nano-95B-Heretic. Las etiquetas del repositorio apuntan a una arquitectura de la familia Mistral (`mistral5`) con módulo de visión tipo Pixtral y un drafter EAGLE-3 de tres taps para decodificación especulativa, además de un router renombrado (`renewal-reward DFlash2 router`) gestionado por el runtime `spark.cu`. El repositorio distribuye el binario `spark-cu-v11.0.3-9cfead2-zhtw-visfix-cjk-aarch64-sm121a-cu131` (SHA-256 `d04eecc9…676259`), el parche `spark_cu_v11_0_3_9cfead2_zhtw_visfix_band0.patch` (SHA-256 `51fab2ca…ea108d53`), el script `scripts/launch_heretic_v11.sh` y 28 archivos JSON de resultados A19, A23, A24a, A24b y A24c.

Las innovaciones técnicas documentadas son de runtime, no de entrenamiento: herencia de la rama v11.0.3 (`9cfead2`) con las PR #24 a #36 (métricas vLLM `/metrics`, correcciones de SMEM WAR, reducción de Scratch VRAM en 3,58 GiB, corrección de surrogate UTF-16, corrección de presupuestos de pensamiento nulos o cortos, prefill de 12,5K+ tokens y cancelación inmediata al caer la conexión TCP); por otro lado, los parches de chino tradicional (`--zh-tw-bias` con `d_static_bias` colocado tras el `row_off` de la PR #26, `Tier-1-zhTW`, `Band-0`, `INTER_CUBIC` de Pixtral alineado con `mistral_common` y `kMaxVisionImgTokens = 65536`). Se reportan 11/11 tests de host en PASS y el test CUDA `test_router_bias_fix` en ALL PASS sobre `sm_121a`, con `graph_destroys=0` en todas las ejecuciones.

## Capacidades

- Generación de texto y modo de razonamiento con presupuesto de pensamiento configurable (la model card cita `tb32_980` y la corrección de PR #36 para presupuestos cero o muy cortos; también se contabilizan etiquetas think, reportadas como `0/0` fugas fuera de citas).
- Capacidades de visión documentadas mediante Pixtral: OCR validado con `4/4` en el conjunto de pruebas y soporte hasta 65.536 tokens de imagen.
- Tool calling y function calling: `3/3` casos aprobados en las pruebas del repositorio.
- Decodificación especulativa con drafter EAGLE-3 de tres taps (`eagle3_v7_heretic_zhtw_oc.safetensors`), orientado a chino tradicional.
- Multilingüe: la model card no declara idiomas oficiales, pero se incluyen heurísticas y pruebas específicas de chino tradicional, con `Purity` medida como `0/0` fugas de chino simplificado fuera de citas y contabilización de casos `Vis 簡體` (2 o 3 según la configuración).
- Ejecución en una única DGX Spark GB10 con `sm_121a`, CUDA 13.1 y memoria unificada de 128 GB LPDDR5X, con KV de hasta 2.097.152 tokens, batching máximo de 8 y concurrencia de hasta 8 flujos.
- Cancelación de peticiones al detectar desconexión TCP y router DFlash2 con recompensa de renovación (funcionalidad de runtime, no del modelo).

## Casos de uso

- Despliegue local de un modelo de 95B en una DGX Spark individual: el repositorio incluye binario precompilado, parche y script de arranque (`SPARK_MODEL` y `SPARK_EAGLE3` como variables de entorno), de modo que el equipo no requiere compilar `spark.cu` para poner en marcha una inferencia con ventana de contexto superior a 2M tokens en una máquina de escritorio de Nvidia.
- Procesamiento de documentos en chino tradicional: los parches `--zh-tw-bias`, `Tier-1-zhTW` y `Band-0` reducen el sesgo hacia chino simplificado, con `0/0` fugas fuera de citas medidas en el conjunto de pruebas, lo que resulta adecuado para OCR y resumen de expedientes en Taiwán o Hong Kong combinando el módulo de visión Pixtral.
- Ingeniería de prompts intensiva y prefill masivo: con prefill `cold_8k` de 9.301,8 tok/s y `cold_64k` de 10.534,8 tok/s medidos en `A24a`, el modelo es viable para pipelines RAG que inyectan decenas de miles de tokens de contexto antes de la generación.
- Atención al cliente multiusuario en paralelo: en el escenario de 8 peticiones concurrentes en chino (`c8_zh`) se obtienen 317,10 tok/s con `A24a`, y 180,50 tok/s con cuatro flujos concurrentes (`conc_4_zh` en `A24c`), lo que permite atender varias conversaciones simultáneas en una única máquina.
- Razonamiento con pensamiento controlado: el arreglo de presupuestos de pensamiento (`tb32_980` pasa de `False` a `True` en `A24a` gracias a la PR #36) habilita respuestas con presupuesto de razonamiento corto en tareas donde la latencia prima sobre la profundidad de análisis.
- Integración con herramientas y agentes: con `3/3` pruebas de tool calling aprobadas, el modelo puede usarse como agente que invoca APIs externas en flujos multi-paso, siempre con la advertencia de que las pruebas son internas del autor y no benchmarks estandarizados.
- Servicio con métricas de observabilidad: el binario hereda la PR #24 con endpoint `/metrics` compatible con vLLM, lo que permite monitorizar latencias y throughput en un entorno de inferencia local.

## Benchmarks y rendimiento

Los datos proceden de las pruebas A/B del propio autor y no de benchmarks académicos estandarizados (MMLU, HumanEval o GSM8K no aparecen). Condiciones comunes según la model card: `--preset v11-crown --no-global-sam --zh-tw-bias -3.0 --kv-tokens 2097152 --max-batch 8`, sobre DGX Spark GB10 con CUDA 13.1 (`sm_121a`).

| Metrica | A19 (`81b3420` Heretic) | A23 (`81b3420` ACSI v8) | A24a (`v11.0.3` Heretic) | A24b (`v11.0.3` ACSI v8) | A24c (`v11.0.3` Heretic + DF-zhTW) |
|---|---:|---:|---:|---:|---:|
| `cold_8k` prefill | 4.415,5 tok/s | 4.374,8 tok/s | 9.301,8 tok/s (+110,7 %) | 9.175,6 tok/s | — |
| `cold_32k` prefill | 9.223,4 tok/s | 9.263,3 tok/s | 9.842,7 tok/s (+6,7 %) | 10.378,3 tok/s | — |
| `cold_64k` prefill | 8.136,9 tok/s | 8.116,0 tok/s | 10.534,8 tok/s (+29,5 %) | 10.174,9 tok/s | — |
| TTFT warm 8K / 32K | 54,1 / 56,7 ms | 54,7 / 56,3 ms | 53,6 / 56,0 ms | 53,5 / 55,0 ms | — |
| Diag 10 preguntas, un flujo | 104,42 tok/s | 98,78 tok/s | 107,70 tok/s (+3,1 %) | 100,13 tok/s | 95,46 tok/s |
| `zh_prose_low_t0` | 90,31 tok/s | 87,29 tok/s | 98,10 tok/s (+8,6 %) | 88,69 tok/s | 90,32 tok/s |
| `conc_4_zh` | 169,94 tok/s | 171,29 tok/s | 177,37 tok/s (+4,4 %) | 178,94 tok/s | 180,50 tok/s |
| `c8_zh` | 311,95 tok/s | 287,60 tok/s | 317,10 tok/s (+1,7 %) | 314,70 tok/s | 315,89 tok/s |
| Tech2Wild C1 (mediana / agg) | 133,52 / 121,54 | 125,65 / 113,92 | 141,13 / 125,03 | 130,68 / 121,02 | — |
| Tech2Wild C2 / C3 / C4 | 160,4 / 195,9 / 219,5 | 156,7 / 188,9 / 214,2 | 169,5 / 202,8 / 227,8 | 162,5 / 190,6 / 219,7 | — |
| Purity (etiquetas think / Vis simplificado / `cn_it` / e2e) | 0/0 / 2 / 102,75 | 0/0 / 3 / 103,60 | 0/0 / 3 / 104,71 | 0/0 / 2 / 103,78 | 0/0 / 3 / 106,31 |
| Vision / Tools / `T==64` | 4/4 / 3/3 / PASS | 3/4 / 3/3 / PASS | 4/4 / 3/3 / PASS | 4/4 / 3/3 / PASS | — / — / PASS |
| `tb32_980` presupuesto corto | False | True | True (PR #36) | True | — |
| `mem_end` RAM libre | 16,74 GiB | 19,29 GiB | 21,02 GiB (+4,28 GiB) | 20,87 GiB | 23,60 GiB |

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GB10 y 128 GB de memoria unificada LPDDR5X; el binario está compilado para `aarch64` con arquitectura `sm_121a` y CUDA 13.1 (la etiqueta no indica compatibilidad con otras GPU, por lo que en hardware distinto no está soportado de forma documentada).
- VRAM o memoria unificada dedicada: no se publica un valor de VRAM pico, únicamente la memoria libre al final de la ejecución (`mem_end`), que oscila entre 16,74 GiB en A19 y 23,60 GiB en A24c, lo que indica un consumo de memoria elevado dada la base de 128 GB.
- Opciones de despliegue: el runtime `spark.cu` compilado como binario independiente (`scripts/launch_heretic_v11.sh`); la model card menciona métricas compatibles con vLLM por la PR #24, pero no se da soporte documentado de llama.cpp, Ollama ni TGI.
- Rendimiento esperado: prefill de 9.301,8 tok/s en 8K, 9.842,7 tok/s en 32K y 10.534,8 tok/s en 64K con A24a; decodificación de 107,70 tok/s en un flujo, 177,37 tok/s en 4 concurrentes y 317,10 tok/s en 8 concurrentes; TTFT de serie caliente de 53,6 ms en 8K y 56,0 ms en 32K.
- Decodificación especulativa: se recomienda acompañar con el drafter EAGLE-3 de tres taps `eagle3_v7_heretic_zhtw_oc.safetensors` para los flujos objetivo (chino tradicional), aunque no se cuantifica la mejora de latencia asociada al drafter en las métricas publicadas.
- Concurrencia y contexto: el script usa `--kv-tokens 2097152` y `--max-batch 8`, por lo que la caché KV reservada es muy grande y conviene vigilar la memoria libre disponible antes de aumentar `max-batch`.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de terceros en la información suministrada. Las únicas referencias comparables son las configuraciones del mismo autor sobre el modelo base (A19, A23, A24a, A24b y A24c), resumidas en la tabla de benchmarks anterior.

| Criterio | NemoChonk-Nano-95B-Heretic (este repo) | `andginja/spark.cu` upstream | NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW |
|---|---|---|---|
| Naturaleza | Binario CUDA + parche + resultados | Runtime base `spark.cu` | Drafter EAGLE-3 de 3 taps |
| Versión | v11.0.3-zhtw (base `9cfead2`, commit `4242a58`) | v11.0.3 (`9cfead2`) | `eagle3_v7_heretic_zhtw_oc.safetensors` |
| Licencia | MIT | No disponible en la información suministrada | No disponible en la información suministrada |
| Extras específicos | Sesgo zh-TW, `INTER_CUBIC` Pixtral, `kMaxVisionImgTokens=65536` | Métricas vLLM y correcciones SMEM WAR | Decodificación especulativa para chino tradicional |
| Hardware | DGX Spark GB10 (`sm_121a`, CUDA 13.1) | DGX Spark GB10 | DGX Spark GB10 |

## Limitaciones y advertencias

- El repositorio registra 0 descargas, 0 likes y un tamaño de 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos pueden no estar subidos o que el paquete solo contiene metadatos y scripts.
- Todos los benchmarks son internos del autor y de un único entorno (DGX Spark GB10); no hay evaluaciones independientes ni reproducible por terceros en la información disponible.
- Seguridad y sesgo: las pruebas `0/0` de fuga de chino simplificado se refieren a una métrica propia (`Purity`), no a estudios de sesgo sistemáticos; no se documentan análisis de sesgo sociodemográfico.
- Riesgo de alucinación: no se reportan tasas de factualidad ni evaluaciones de hallucination; el modo de razonamiento con presupuesto corto puede degradar la calidad de las respuestas.
- Idioma: la model card no declara idiomas oficialmente soportados y los ajustes y pruebas están orientados a chino tradicional; otros idiomas, incluido castellano, no están verificados.
- Licencia MIT: aunque permite uso comercial, el modelo base NemoChonk-Nano-95B-Heretic y el runtime `andginja/spark.cu` no tienen licencia confirmada en la información disponible, y deben revisarse antes de un despliegue productivo.
- Compatibilidad de hardware: el binario está compilado para `aarch64`, `sm_121a` y CUDA 13.1; no se documenta funcionamiento en otras GPU ni arquitecturas x86.
- Consumo de memoria: con `--kv-tokens 2097152` la caché KV reservada es muy grande, y aunque `mem_end` ronda los 21-23 GiB libres tras ejecutar las pruebas, el margen real en producción puede ser menor con cargas sostenidas.
- Pruebas de visión y herramientas: se reportan resultados agregados (`4/4` y `3/3`) pero no se detalla qué conjuntos ni qué criterios de corrección se han usado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v11-DGX-Spark
- Fork del runtime `spark.cu` (rama `v11.0.3-heretic-visfix-cjk`): https://github.com/momokokong/spark.cu/tree/v11.0.3-heretic-visfix-cjk
- Drafter EAGLE-3 de 3 taps para zh-TW: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Runtime upstream `andginja/spark.cu`: https://github.com/andginja/spark.cu
