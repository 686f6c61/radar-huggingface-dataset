# hipfire-models/muse-glimmer-1.5-30b

## Resumen

Muse Glimmer 1.5 30B (hipfire quants) es una coleccion de cuantizaciones MQ4 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicadas por `hipfire-models` para su uso exclusivo con el motor de inferencia hipfire, orientado a GPUs AMD RDNA y GCN5/CDNA. El modelo original es un vision-language model, pero estos artefactos contienen unicamente la torre de texto densa (418 tensores de proyeccion y embedding mas 209 layer norms distribuidos en 52 capas), sin encoder de percepcion, por lo que no admiten entrada de imagen ni video.

La relevancia de esta publicacion reside en que ofrece una via de ejecucion de un modelo de 30B parametros en hardware AMD de consumo y profesional (Strix Halo `gfx1151`, Radeon Instinct MI50 `gfx906`, RDNA3/RDNA4 con 24-26 GB de VRAM) mediante cuantizacion MQ4G256 y decodificacion especulativa con un drafter DFlash-2 de 5 capas. Se distribuyen dos SKU: `.mq4` (18,61 GB, con atencion en Q8 para maxima calidad) y `.mq4r` (16,26 GB, con atencion en MQ4 para mayor velocidad), mas el drafter DFlash-2 (1,63 GB).

Los archivos no son GGUF y no cargan en llama.cpp, transformers, vLLM ni Ollama: requieren una build de hipfire con soporte HIPF-1623. La licencia es Apache-2.0, heredada del modelo base, sujeta ademas a la Muse Glimmer Usage Policy de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (torre de texto de un VLM; 52 capas) |
| Parametros totales | 30B (denominacion del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la configuracion de referencia (`max_seq=4096` con KV cache Q8) |
| Tipos de cuantizacion | MQ4G256 (`qt=13`) para pesos; Q8_F16 (`qt=3`) para atencion y lm_head/embed |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a Muse Glimmer Usage Policy de Meta) |
| Formato de pesos | `.mq4` / `.mq4r` / `.mq4` (drafter DFlash-2), formato propietario de hipfire; no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas que, en su version original, forma parte de un vision-language model (`image-text-to-text`). Estos artefactos de hipfire conservan exclusivamente la torre de texto: 418 tensores de proyeccion y embedding y 209 layer norms. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta distribucion es el soporte de decodificacion especulativa mediante DFlash-2: un drafter de 5 capas con atencion completamente deslizante (`DFlash2DraftModel`, `arch_id` 20, `block_size=16`, `target_layer_ids=[1, 13, 25, 37, 49]`). El drafter se empareja manualmente mediante la variable de entorno `HIPFIRE_DFLASH_DRAFT`, ya que Glimmer no dispone de auto-emparejamiento por nombre de fichero. Ademas, la plantilla de chat lee el parametro `reasoning_effort` (`low`, `medium`, `high`, `xhigh`), con valor por defecto `xhigh` (strength 512).

## Capacidades

- Generacion de texto en modo solo texto (sin soporte de imagen ni video en estos artefactos).
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Decodificacion especulativa con DFlash-2 para acelerar la generacion autoregresiva.
- Ejecucion en GPUs AMD wave32 (RDNA3/RDNA4, incluida `gfx1151`) y wave64 (incluida Radeon Instinct MI50 32 GB, `gfx906`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no soportadas (torre de texto unicamente).

## Casos de uso

- Inferencia local en Strix Halo (`gfx1151`, 128 GB UMA): el SKU `.mq4` (18,61 GB) o `.mq4r` (16,26 GB) cabe holgadamente en la memoria unificada y ofrece 196-198 tok/s en prefill (pp512) y 11-13 tok/s en decodificacion autoregresiva, elevandose a 36-38 tok/s con DFlash-2. Adecuado para asistentes de texto en estacion de trabajo sin GPU dedicada.
- Despliegue en Radeon Instinct MI50 32 GB (`gfx906`): ambos SKU mas el drafter DFlash-2 caben en los 32 GiB de HBM2. En esta GPU conviene el `.mq4r` en modo autoregresivo (10,23 tok/s a contexto 512; 16,1 tok/s en contexto corto de chat), ya que `gfx906` carece de WMMA/MFMA y la decodificacion especulativa rinde peor (4,7 tok/s).
- Aceleracion de generacion de codigo estructurado: con DFlash-2 se alcanzan factores de hasta 4,5x sobre prompts de codigo estructurado (`tau` hasta 7,06), lo que lo hace util en pipelines de generacion de codigo con latencia interactiva.
- Servidor de chat de contexto medio: con `max_seq=4096` y KV cache Q8, el modelo sirve conversaciones multi-turno de hasta 4K tokens en GPUs RDNA3/RDNA4 con 24-26 GB de VRAM.
- Evaluacion comparativa de cuantizaciones: los dos SKU permiten medir el compromiso calidad/velocidad (KLD 0,047 frente a 0,077 respecto a la referencia Q8; PPL 6,239 frente a 6,361 en WikiText-2) para elegir el punto de operacion segun requisitos de latencia o fidelidad.
- Razonamiento con esfuerzo ajustable: el parametro `reasoning_effort` permite degradar de `xhigh` a `low` en tareas simples para reducir tokens generados y latencia en produccion.

## Benchmarks y rendimiento

Calidad medida en WikiText-2 (4 chunks con prefijo BOS, `n_ctx=512`, 1.020 tokens evaluados, `top_k=256`, KV cache Q8, en `gfx1151`), frente a una referencia Q8_F16 temporal del modelo base:

| Modelo | KLD vs 1.5 Q8 (nats) | Top-1 agree | PPL |
|---|---:|---:|---:|
| 1.5 Q8 referencia | 0,000000 | 100,00% | 5,9542 |
| `muse-glimmer-1.5-30b.mq4` | 0,047150 | 91,96% (938/1020) | 6,2390 |
| `muse-glimmer-1.5-30b.mq4r` | 0,076925 | 90,59% (924/1020) | 6,3613 |
| 1.0 `muse-glimmer-30b.mq4` (baseline) | — | — | 5,3993 |
| 1.0 `muse-glimmer-30b.mq4r` (baseline) | — | — | 5,4382 |

Rendimiento medido en `gfx1151` (Strix Halo, 128 GB UMA) y `gfx906` (MI50, 32 GiB HBM2), con bloqueos de GPU aislados y mediana de 3 ejecuciones mas 1 warmup:

| GPU | SKU | pp512 (tok/s) | pp2048 (tok/s) | AR decode (tg128@512) | AR decode (tg128@2048) | DFlash-2 decode | DFlash-2 tau |
|---|---|---:|---:|---:|---:|---:|---:|
| gfx1151 | `.mq4` | 196,20 | 186,30 | 11,14 | 11,45 | 37,7 | 4,704 |
| gfx1151 | `.mq4r` | 197,90 | 192,30 | 12,73 | 13,14 | 36,0 | 4,097 |
| gfx906 | `.mq4` | 8,80 | — | 6,21 | — | 2,8 | 4,704 |
| gfx906 | `.mq4r` | 31,60 | — | 10,23 | — | 4,7 | 4,097 |

En `gfx1151`, DFlash-2 acelera la decodificacion entre 2,8x y 3,4x en el prompt de benchmark y hasta 4,5x en prompts de codigo estructurado (`tau` hasta 7,06). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para `.mq4r` y 26 GB para `.mq4` a `max_seq=4096` con KV cache Q8 y drafter DFlash-2 incluido.
- GPU recomendadas: AMD `gfx1151` (Strix Halo, 128 GB UMA), `gfx906` (Radeon Instinct MI50 32 GB HBM2), RDNA3/RDNA4 con al menos 24-26 GB de VRAM.
- GPU de consumo: el modelo no cabe en GPUs consumer de 24 GB o menos si se incluye el drafter y contexto de 4096; requiere RDNA3/RDNA4 de gama alta con 24-26 GB o memoria unificada tipo Strix Halo.
- Despliegue: exclusivamente mediante hipfire (`hipfire serve --model ...`), con build que incluya soporte HIPF-1623. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en `gfx1151`, prefill de 196-198 tok/s (pp512) y decodificacion de 11-13 tok/s autoregresiva o 36-38 tok/s con DFlash-2. En `gfx906`, prefill de 8,8-31,6 tok/s y decodificacion de 6,2-10,2 tok/s autoregresiva (16,1 tok/s en contexto corto de chat con `.mq4r`).
- Requiere ROCm y drivers AMD compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B `.mq4` (este) | 30B | 4096 | MQ4G256 (hipfire) | Apache-2.0 | AMD RDNA / GCN5, 26 GB |
| Muse Glimmer 1.5 30B `.mq4r` (este) | 30B | 4096 | MQ4G256 (hipfire) | Apache-2.0 | AMD RDNA / GCN5, 24 GB |
| Muse Glimmer 30B 1.0 `.mq4` | 30B | No disponible | MQ4G256 (hipfire) | Apache-2.0 | AMD RDNA / GCN5 |
| Muse Glimmer 1.5 30B Q8_F16 (referencia) | 30B | No disponible | Q8_F16 | Apache-2.0 | AMD, ~111 GB en F32 |

No se dispone de datos de modelos comparables de otros ecosistemas (por ejemplo, cuantizaciones GGUF para llama.cpp) en la informacion proporcionada. La comparativa se limita a los propios artefactos de hipfire y a la version 1.0 del modelo.

## Limitaciones y advertencias

- Solo texto: estos artefactos no incluyen el encoder de percepcion del VLM original, por lo que no admiten imagen ni video pese a que el modelo base sea `image-text-to-text`.
- Dependencia exclusiva de hipfire: los ficheros no son GGUF ni safetensors y no cargan en llama.cpp, transformers, vLLM ni Ollama. Requieren una build de hipfire con HIPF-1623.
- Contexto limitado a 4096 tokens en la configuracion de referencia; no se documenta soporte de contextos mayores.
- En `gfx906` (MI50), la ausencia de WMMA/MFMA hace que la decodificacion especulativa rinda peor que la autoregresiva; conviene usar `.mq4r` en modo AR.
- El emparejamiento con el drafter DFlash-2 no es automatico: hay que exportar `HIPFIRE_DFLASH_DRAFT` manualmente.
- La cuantizacion introduce degradacion medible: KLD de 0,047 (`.mq4`) y 0,077 (`.mq4r`) respecto a la referencia Q8, con top-1 agree del 92% y 91% respectivamente.
- Licencia Apache-2.0 heredada, pero el uso de Muse Glimmer 1.5 esta ademas sujeto a la Muse Glimmer Usage Policy de Meta, que puede imponer restricciones adicionales al uso comercial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hipfire-models/muse-glimmer-1.5-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor hipfire: https://github.com/warpfront/hipfire
- Muse Glimmer Usage Policy: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
