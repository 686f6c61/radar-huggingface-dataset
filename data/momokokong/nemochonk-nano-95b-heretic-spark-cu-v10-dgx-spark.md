# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark es un repositorio de artefactos de inferencia para un modelo de 95.000 millones de parámetros (con arquitectura MoE de 7B activos, segun la nomenclatura "A7B" y "NemoChonk" del autor) del ecosistema Mistral 5. Lo publica el usuario momokokong y no contiene pesos: distribuye un binario precompilado de `spark.cu` v10.0.2 y los parches de código fuente asociados, orientados a ejecutar el modelo en una única NVIDIA DGX Spark (GB10, `sm_121a`, 128 GB de LPDDR5X unificada).

El artefacto incorpora correcciones locales sobre el motor upstream `andginja/spark.cu`: resize `INTER_CUBIC` para la visión Pixtral, el PR #6 de caché de prefijos de imagen multi-turno, un límite de 65.536 tokens para multi-imagen y la propagación del Tier-1 CJK/emoji en las cabezas de drafting especulativo (EAGLE3). La motivación declarada es el servicio multilingüe (especialmente zh-TW) con soporte de visión y tool calling en hardware de un solo nodo, sin dependencias de cuantización adicionales.

La relevancia del repo es acotada y muy específica: no es un modelo nuevo, sino un build de motor optimizado para un acelerador concreto. Los benchmarks del autor muestran incrementos de hasta el 22,6 % en decodificación y del 27,1 % tras procesar imagen respecto al build v9, pero todos los datos proceden del propio autor, con 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de red (el autor etiqueta la familia como "mistral5" y el modelo como MoE A7B; se asume transformer MoE) |
| Parametros totales | 95B (segun el nombre del repo; el peso lo descarga el usuario por separado) |
| Parametros activos | Aprox. 7B (segun el sufijo "A7B" del nombre del checkpoint `NemoChonk-Nano-95B-A7B-Heretic`) |
| Longitud de contexto | Hasta 262.144 tokens en la configuracion de benchmark (`max_seq=262144`, `kv_tokens=2097152`) |
| Tipos de cuantizacion | No disponible de forma detallada; la configuracion de prueba usa `fp8=1` para visión y `inp=0` para W1 |
| Idiomas soportados | Ingles, chino (simplificado y tradicional, con correcciones de Tier-1 CJK), japones y coreano en fallback a Tier completo; soporte de latino, CJK y emoji en Tier-1; el autor declara fallback a 262K completo para japones, coreano, cirilico y arabe |
| Licencia | MIT para el codigo del motor y los parches; los pesos han de adquirirse aparte bajo la Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors (los pesos y el drafter EAGLE3 se descargan por separado); el artefacto del repo es un binario `aarch64` CUDA 13.1.115 `sm_121a` y un parche de fuente |

## Arquitectura y entrenamiento

El repositorio no entrena ni redistribuye el modelo: se limita a un binario `spark-cu-v10-visfix-cjk-aarch64-sm121a-cu131` (sha256 `80c39b40cfcade716f767a94093ec9b461074fa13d33f644f760e5eac241787c`) y a los parches aplicados sobre `andginja/spark.cu` v10.0.2 (commit `dd84c5de4e`). Las modificaciones se concentran en cuatro puntos: el resize `INTER_CUBIC` de la torre de visión Pixtral en `src/image_decode.hpp`; el límite de 65.536 tokens multi-imagen en `src/model.hpp` y `src/model.cu`; la integración FR-Spec 32K con tres niveles (`Tier0=32768`, `Tier1-Latin+CJK+Emoji=63488`, `Band0=156125`, con fallback completo a 262K y KL del trunk 0.000); y la corrección de la propagación de `slot_use_latin_tier_` en las cabezas de draft estocasticas y batcheadas.

El motor soporta decodificacion especulativa con un drafter EAGLE3 de 3 taps publicado por el mismo autor (`NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW`), detectado en el PR #6 como caché de prefijos de imagen multi-turno. El autor advierte explicitamente de que no se active `--w1-bitplane-inplace` (debe mantenerse `inp=0`), porque el unpack/repack en prefill corrompe pesos y produce OCR ilegible y texto japones alucinado. No hay datos sobre el dataset de entrenamiento, el numero de tokens ni si el modelo subyacente se ajusto con RLHF o DPO.

## Capacidades

- Generacion de texto y codigo en ingles y chino, con soporte de japones como fallback.
- Visión por imagen mediante la torre Pixtral, con OCR de capturas de pantalla anchas gracias al resize `INTER_CUBIC`.
- Caché de prefijos de imagen multi-turno (PR #6), medida en 397 de 505 tokens en las pruebas del autor.
- Tool calling y function calling (el autor reporta PASS en la suite de tool calling).
- Modo no censurado ("Heretic"), con PASS en la prueba correspondiente de la suite del autor.
- Decodificacion especulativa EAGLE3 de 3 taps con drafter dedicado para zh-TW y tool calling.
- Batching concurrente (hasta `max_batch=8` en la configuracion de referencia) con streaming SSE.
- Multi-histograma de tokens en tres niveles (FR-Spec 32K) como mecanismo de enrutado de vocabulario.

## Casos de uso

- Servicio de OCR multilingüe sobre capturas de pantalla: la torre Pixtral con resize cubico y el límite de 65.536 tokens multi-imagen permiten procesar varias imagenes por conversacion; el autor reporta 4/4 aciertos de OCR con `oc` de 2,10 s en el preset `v10-crown`.
- Atencion al cliente en zh-TW con imagenes: la caché de prefijos de imagen multi-turno reutiliza 397 de 505 tokens en turnos posteriores, lo que reduce el coste de prefill en conversaciones que repiten la misma captura.
- Generacion de codigo asistida en produccion: el modelo soporta tool calling y alcanza 114,73 tok/s en `en_code_t0`, con flujo compatible con CLI de agente tipo OpenClaw.
- Agente multi-paso con llamadas a herramientas y memoria larga: la ventana de 262.144 tokens con KV de 2.097.152 tokens permite mantener historiales largos en un solo nodo.
- Razonamiento y redaccion en chino tradicional: el Tier-1 dedicado (63.488 tokens) eleva `zh_code_t1` a 96,19 tok/s y `openclaw_zh_emoji_t1` a 89,11 tok/s.
- Despliegue en hardware ARM con memoria unificada: al ser un binario `aarch64` para `sm_121a`, se ejecuta sin recompilacion en DGX Spark, con 25,1-25,6 GiB de RAM libre durante el benchmark.
- Experimentacion con decodificacion especulativa: el drafter EAGLE3 de 3 taps sirve como banco de pruebas para medir el acierto de draft en batching (`conc_4_zh` reporta 139,33 tok/s agregados).

## Benchmarks y rendimiento

| Metrica | v9-lossless | v10-lossless | v10-crown | vs v9.0 |
|---|---:|---:|---:|---:|
| Tech2Wild C1 mediana | 115,63 tok/s | 131,40 tok/s | 135,74 tok/s | +17,4 % |
| Tech2Wild C1 agregado | 103,53 tok/s | 113,27 tok/s | 119,64 tok/s | +15,6 % |
| `en_code_t0` | 93,60 tok/s | 106,89 tok/s | 114,73 tok/s | +22,6 % |
| `openclaw_zh_emoji_t1` | 78,70 tok/s | 82,78 tok/s | 89,11 tok/s | +13,2 % |
| `zh_code_t1` | 85,58 tok/s | 89,60 tok/s | 96,19 tok/s | +12,4 % |
| `zh_prose_high_t0` | 79,13 tok/s | 91,69 tok/s | 88,48 tok/s | +11,8 % |
| `zh_prose_low_t0` | 103,21 tok/s | 91,12 tok/s | 95,73 tok/s | -7,2 % |
| `ja_fallback_t0` | 69,94 tok/s | 72,09 tok/s | 72,12 tok/s | +3,1 % |
| `conc_4_zh` (4 flujos) | 131,51 agg | 137,63 agg | 139,33 agg | +5,9 % |
| Prefill 8K en frio / en caliente | 1.398 / 56,4 ms | 1.415 / 53,7 ms | 1.424 / 53,2 ms | caliente -5,7 % |
| Caché de prefijos de imagen (PR #6) | no aplica | 397/505 tok | 397/505 tok | verificado |
| OCR Pixtral (`fp8=1`) | 3/4 (truncado) | 4/4, oc 2,56 s | 4/4, oc 2,10 s | OC -39 % |
| Decodificacion tras visión | 75,13 tok/s | 92,05 tok/s | 95,46 tok/s | +27,1 % |
| Tool calling / no censurado | PASS / PASS | PASS / PASS | PASS / PASS | paridad |
| `MemAvailable` en benchmark | 47,4-47,8 GiB | 25,0-25,6 GiB | 25,1-25,6 GiB | seguro |

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Todos los datos anteriores son mediciones de throughput del propio autor con los mismos pesos `NemoChonk-Nano-95B-A7B-Heretic` y el mismo drafter `eagle3_v7_heretic_zhtw_oc.safetensors`, en `max_seq=262144`, `kv_tokens=2097152`, `max_batch=8` e `inp=0`.

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GB10 (`sm_121a`), 128 GB de LPDDR5X unificada y arquitectura ARM `aarch64`. No se documenta compatibilidad con otras GPU.
- VRAM: no se proporciona desglose por cuantizacion. En la configuracion de benchmark el sistema mantiene 25,1-25,6 GiB de memoria disponible (`MemAvailable`) frente a 47,4-47,8 GiB en el build v9, lo que sugiere un consumo aproximado de entre 70 y 102 GB del total de 128 GB segun el build; el dato exacto de uso pico no esta disponible.
- No cabe en GPU de consumo: los pesos de 95B y la ventana de 262.144 tokens quedan fuera de las 24 GB de una RTX 4090 o similar.
- Despliegue: exclusivamente el binario `spark-cu-v10-visfix-cjk-aarch64-sm121a-cu131` con el script `scripts/launch_heretic_v10.sh` y el preset `v10-crown`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- CUDA 13.1.115 y driver compatible con `sm_121a` son requisitos previos segun el encabezado de la model card.
- Latencia de prefill 8K: 1.424 ms en frio y 53,2 ms en caliente en las mediciones del autor. Throughput de decodificacion: hasta 135,74 tok/s medianos en Tech2Wild C1 y 139,33 tok/s agregados en cuatro flujos concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Heretic + spark.cu v10 | 95B totales, ~7B activos | 262.144 tokens | 135,74 tok/s (Tech2Wild C1) en DGX Spark | MIT (motor) + Mistral 5 Ecosystem Open-Weight License (pesos) | Binario y parches publicos; pesos aparte |
| NemoChonk-Nano-95B-Heretic + spark.cu v9 | 95B totales, ~7B activos | 262.144 tokens | 115,63 tok/s (Tech2Wild C1) en DGX Spark | Misma | Binario v9 disponible en el repo hermano |
| Otros backends de Mistral 5 (vLLM, llama.cpp) | Depende del checkpoint | Depende de la implementacion | No disponible | Depende del checkpoint | No evaluado por el autor en este repo |
| Otros modelos MoE de ~95B | 95B totales | No disponible | No disponible | Variable | No disponible |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada; la unica comparacion documentada es la del build v10 frente al v9 del mismo autor sobre los mismos pesos.

## Limitaciones y advertencias

- Los pesos del modelo no se redistribuyen en este repositorio; hay que descargar `NemoChonk-Nano-95B-A7B-Heretic` por separado y aceptar la Mistral 5 Ecosystem Open-Weight License. Esta licencia puede imponer restricciones adicionales al uso comercial no detalladas en la informacion disponible.
- No se debe activar `--w1-bitplane-inplace` (mantener `inp=0`): segun el autor, el unpack/repack en prefill corrompe pesos y provoca OCR ilegible y alucinacion en japones.
- El binario solo cubre `aarch64` CUDA 13.1.115 `sm_121a` (GB10); el port a otras arquitecturas no esta documentado.
- La memoria disponible baja de 47,4-47,8 GiB en v9 a 25,1-25,6 GiB en v10; con batching alto o contextos cercanos a 262K podria no haber margen suficiente.
- La regresion en `zh_prose_low_t0` (-7,2 %) muestra que el preset `v10-crown` no es uniformemente superior al v9 en todos los perfiles de carga.
- Los niveles FR-Spec Tier-0 y Tier-1 cubren latino, CJK y emoji; japones, coreano, cirilico y arabe degradan a Tier completo, con impactos de velocidad no documentados mas alla de `ja_fallback_t0` (72,12 tok/s).
- El modo no censurado y el tool calling pasan las pruebas del autor, pero no hay evaluacion independiente, ni datos de sesgos, alucinacion o robustez en dominios sensibles.
- El repositorio tiene 0 descargas y 0 likes y una ventana de actualizacion de 5 segundos: no hay validacion comunitaria externa.
- Los benchmarks de rendimiento son mediciones del propio autor sobre su hardware; no hay resultados reproducidos por terceros ni benchmarks academicos de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v10-DGX-Spark
- Codigo y parches: https://github.com/momokokong/spark.cu
- Motor upstream: https://github.com/andginja/spark.cu
- Drafter EAGLE3 zh-TW: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Binario v9 (mas memoria libre): https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v9-DGX-Spark
