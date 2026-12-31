# mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF

## Resumen

Qwen4-35B-A3B-OctaQuanta-GGUF es una familia de cuantizaciones experimentales en formato GGUF del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario mhndayesh el 25 de diciembre de 2026 y actualizada el 31 de diciembre de 2026. Emplea el esquema propietario OctaQuanta (tipos de tensor GGML personalizados `GGML_TYPE_ODCE8_*`, códigos 47, 48, 49 y 50) basado en cuantización vectorial y de trellis, con variantes desde 2,0 bpw hasta 4 bits. El objetivo es reducir el peso de un MoE de 35B de parámetros totales (3B activos por token) hasta 12-20 GB por shard para poder ejecutarlo en una única GPU de 16 GB.

El repositorio agrupa 7 variantes verificadas en 11 carpetas, cada una con dos shards: el modelo activo (incluyendo la cabeza MTP en `blk.40`) y una tabla PLE/Engram `Q4_0` de 11,52 GB que se mapea en memoria a través de mmap. El repo completo ocupa 453,2 GB y los metadatos del Hub indican 56.376.690.560 parámetros de pesos totales.

La relevancia de este paquete es práctica: las variantes `qwen4_v5_ultra` (20,26 GB, PPL 7,166) y `qwen4_v5_ultra_lite` (PPL 7,199) superan en perplejidad al FP8 oficial de Qwen (7,206), y `qwen4_v5_fast_mix` alcanza 109,9 t/s con MTP2 en una GPU de 16 GB. La contrapartida es que requiere un fork propio de llama.cpp y que las cifras publicadas solo se han medido en hardware AMD RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP en `blk.40` y tabla PLE/Engram (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; la denominacion del modelo es 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | Verificado hasta 16K tokens (pruebas de 3K, 8K y 16K con Flash Attention KV); limite maximo no disponible |
| Tipos de cuantizacion | 2,0 bpw (`E8P12`, tipo 47); 2,5 bits (`QTIP-2.5` en cabeza MTP); 3 bits (`QTIP-3.0`, tipo 49); 4 bits (`S4_K`, tipo 50); mezclas `E8P12+S4_K` y `E8P12+QTIP-3.0` |
| Idiomas soportados | Ingles y chino (etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por variante), con tipos de tensor `GGML_TYPE_ODCE8_*` propietarios |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Qwen con 35B de parametros totales y 3B activos por token. La cuantizacion no modifica la topologia: se aplican codecs de vector quantization y trellis quantization (`E8P12` a 2,0 bpw, `QTIP-2.5`/`QTIP-3.0` y `S4_K` a 4 bits) sobre los tensores del backbone, manteniendo la cabeza MTP (multi-token prediction) en `blk.40` para decodificacion especulativa. Cada carpeta incluye ademas un segundo shard con la tabla PLE/Engram en `Q4_0` de 11,52 GB, cargada por mmap en RAM del host en lugar de VRAM.

La cuantizacion es de calibracion sobre el modelo original y no hay informacion disponible sobre el entrenamiento del modelo base en los datos proporcionados (numero de tokens, composicion del dataset ni fases de RLHF/DPO). Las variantes `_mtp25` sustituyen la cabeza MTP por una version calibrada en `QTIP-2.5` que ahorra 283 MB. La verificacion de calidad se realizo con perplejidad WT2, pruebas de "agujas enterradas" en 3K/8K/16K y comprobaciones de eco y bucles (105/105 en el barrido `T-026`).

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base, sin metricas publicadas en este repositorio.
- Decodificacion especulativa mediante la cabeza MTP incluida en `blk.40`, con perfiles MTP2 (dos tokens especulados) que practicamente duplican el throughput.
- Contexto largo verificado hasta 16K tokens con Flash Attention KV en 10 combinaciones de tipos (`f16`, `bf16`, `q8_0`, `q4_0`, `q4_1`, `q5_0`, `q5_1` y pares mixtos).
- Multilingue limitado a ingles y chino segun la model card.
- No dispone de vision, audio ni tool calling documentados en la informacion proporcionada.

## Casos de uso

- Despliegue local en una GPU de 16 GB: `qwen4_v5_e8p12_mtp25` ocupa 12,21 GB de shard activo y deja margen para KV cache, permitiendo servir el MoE en tarjetas como RX 9070 XT, RTX 4080 o RTX 4060 Ti de 16 GB.
- Atencion al cliente automatizada con contexto medio: la verificacion de 5/5 agujas enterradas a 3.230 tokens y 105/105 comprobaciones en 8K/16K respalda conversaciones multi-turno con historial largo.
- Servicio de alto rendimiento con MTP2: `qwen4_v5_fast_mix` alcanza 109,9 t/s de generacion y 1.982 t/s de prefill `pp512` en una unica GPU, adecuado para prototipos interactivos y demos.
- Procesado por lotes de documentos en 16K: `Ultra` con KV en `q4_0` alcanza 3.434 t/s de `pp16384`, viable para resumen y extraccion sobre documentos largos.
- Evaluacion de cuantizacion en investigacion: el repo permite comparar 7 variantes (2,0 bpw a 4 bits) con el BF16 y el FP8 oficiales usando perplejidad WT2 como metrica comun.
- Razonamiento agentico y generacion de codigo en entornos sin GPU de datacenter: el modelo hereda las capacidades del Qwen4-35B-A3B base a un coste de VRAM de entre 12 y 20 GB.

## Benchmarks y rendimiento

| Variante | Codec (tipo GGML) | Tamano shard 1 | WT2 PPL | Notas |
|---|---|---:|---:|---|
| `qwen4_v5_e8p12` | E8P12 (47, 2,0 bpw) | 12,49 GB | 7,477 | 1x 16 GB |
| `qwen4_v5_e8p12_mtp25` | E8P12 (47) + MTP QTIP-2.5 | 12,21 GB | 7,477 | Maximo margen KV |
| `qwen4_v5_fast_mix` | E8P12 + S4_K (47+50) | 14,06 GB | 7,374 | 109,9 t/s MTP2; 100,2 t/s sin MTP; 1.982 t/s `pp512` |
| `qwen4_v5_mix_e8p12_qtip30` | Mix (47+49) | 14,34 GB | 7,330 | Todo terreno |
| `qwen4_v5_mix_e8p12_qtip30_mtp25` | Mix (47+49) + MTP QTIP-2.5 | 14,06 GB | 7,330 | Maximo margen KV |
| `qwen4_v5_ultra` | S4_K (50, 4 bits) | 20,26 GB | 7,166 | -0,56% frente a FP8 oficial |
| `qwen4_v5_ultra_lite` | - | no disponible | 7,199 | 87,0 t/s MTP2 con 2 GPU |
| FP8 oficial (referencia) | - | - | 7,206 | Referencia de Qwen |

Otros datos medidos: `pp512` entre 2.027 y 2.429 t/s en las pruebas `T-025`; 21/21 prompts cortos y medios correctos y 7/7 casos de 5/5 agujas en 3.230 tokens; `pp16384` de hasta 3.434 t/s en `Ultra` con KV `q4_0`. El fork Strata nativo (.strata v1.1) reporta hasta 5.548 t/s de `pp512` y 195,8 t/s con MTP en una GPU de 16 GB. Todas las cifras se midieron en AMD RDNA4 (RX 9070 XT, `gfx1201`); no hay mediciones en hardware NVIDIA ni en RDNA1-3/CDNA.

## Requisitos de hardware

- VRAM: entre 12,21 y 20,26 GB para el shard activo segun la variante, mas la KV cache; el shard PLE/Engram de 11,52 GB se mmap'a en RAM del host.
- GPU recomendadas: una GPU de 16 GB (RX 9070 XT, RTX 4080, RTX 4060 Ti 16 GB) cubre las variantes `e8p12`, `fast_mix` y `mix`; `ultra` y `ultra_lite` necesitan 20-24 GB o reparto en dos GPU.
- Segmentos MIAMD declarados compatibles: CDNA (`gfx906`/`gfx90a`/`gfx942`), RDNA1 (`gfx1010`), RDNA2 (`gfx1030`-`gfx1036`) y RDNA3/3.5 (`gfx1100`-`gfx1103`, `gfx1151`), con los mismos ficheros `.gguf` v5.
- Despliegue: obligatorio el fork `mhndayesh/octaquanta-llama.cpp` (rama `octaquanta`) porque los tipos `ODCE8` 47-50 no existen en llama.cpp upstream; tambien existe una ruta nativa con `octaquanta-Strata` v0.4.2.
- Throughput estimado (RX 9070 XT): 100,2-109,9 t/s de generacion en `fast_mix`, 87,0 t/s MTP2 en `ultra_lite` con dos GPU, y prefill de 1.982 t/s (`pp512`) hasta 3.434 t/s (`pp16384` en `Ultra`).
- No hay datos de rendimiento en CPU ni en NVIDIA, ni de latencia por peticion bajo concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OctaQuanta `ultra` | 56,38B totales / 3B activos | 16K verificado | WT2 PPL 7,166 | Apache-2.0 | GGUF + fork propio |
| Qwen/Qwen4-35B-A3B FP8 oficial | 56,38B totales / 3B activos | no disponible | WT2 PPL 7,206 | Apache-2.0 | Peso oficial upstreram |
| Qwen4-35B-A3B-OctaQuanta-Strata | 56,38B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Formato nativo .strata v1.1 |
| Muse-Glimmer-1.5-30B-OctaQuanta | 30B denso | no disponible | no disponible | no disponible | GGUF, misma coleccion |

## Limitaciones y advertencias

- Experimental: la propia model card marca el estado como experimental y recomienda el fork `octaquanta-llama.cpp`; el formato no funciona en binarios upstream de llama.cpp ni en vLLM, TGI u Ollama.
- Riesgo de alucinacion: las cuantizaciones a 2,0 bpw (`E8P12`) tienen PPL 7,477, un 3,8% peor que el FP8 oficial; solo `ultra` y `ultra_lite` igualan o mejoran la referencia.
- Cobertura de hardware: no hay mediciones reales fuera de AMD RDNA4; el rendimiento en NVIDIA, CDNA y RDNA1-3 es solo declarativo.
- Carga en RAM: el segundo shard de 11,52 GB (PLE/Engram) se mapea en memoria del host y consume ancho de banda de PCIe; no cabe en configuraciones con poca RAM.
- Contexto: el maximo real de entrenamiento no esta documentado; la verificacion se detiene en 16K.
- Idiomas: solo ingles y chino segun la model card; el castellano no esta declarado.
- Integridad del repositorio: 453,2 GB totales, descarga fragmentada en 11 carpetas que no deben mezclarse; los ficheros `_mtp25` cambian la cabeza MTP y exigen el runtime correspondiente.
- Licencia Apache-2.0 del modelo base; la licencia de los forks y utilidades de cuantizacion no esta detallada en la informacion disponible.

## Enlaces

- Repositorio HF: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/mhndayesh/octaquanta-llama.cpp
- Toolkit de cuantizacion: https://github.com/mhndayesh/OctaQuanta
- Fork Strata: https://github.com/mhndayesh/octaquanta-Strata
- Version nativa Strata: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata
- Coleccion: https://huggingface.co/collections/mhndayesh/octaquanta
- Modelo denso de la coleccion: https://huggingface.co/mhndayesh/Muse-Glimmer-1.5-30B-OctaQuanta-GGUF
- Guia de instalacion agente: https://github.com/mhndayesh/octaquanta-llama.cpp/blob/octaquanta/docs/AGENT_SETUP.md
- Logs de auditoria T-026: https://github.com/mhndayesh/OctaQuanta/blob/main/audits/t026_logs/README.md
