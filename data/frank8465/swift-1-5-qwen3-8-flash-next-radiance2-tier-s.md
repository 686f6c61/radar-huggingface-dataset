# frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-s

## Resumen
Swift-1.5-Qwen3.8-Flash-Next (radiance2, tier-s) es una cuantizacion GPTQ del modelo ukisai/Swift1.5-Qwen3.8-Flash-Next, publicada por el usuario frank8465 el 1 de diciembre de 2026. El modelo base es un MoE de 335,3 GiB en BF16 que este build comprime a 117,42 GiB (0,35x) manteniendo en BF16 todo el tronco, el delta-net, los mixers, la cabeza de lenguaje y la torre de vision, y pasando unicamente los expertos enrutados a cuatro bits.

El artefacto resultante es un contenedor `.rad` disenado para el motor radiance 2.3.0 sobre GPU AMD RDNA4 (`gfx1201`, ROCm), con un pipeline de cuantizacion reproducible que incluye receta de 19 reglas, corpus de calibracion de 10 millones de tokens y una evaluacion KL contra referencia BF16 sobre 50 235 posiciones. Su relevancia actual es acotada pero tecnica: es un ejemplo de cuantizacion de expertos MoE con escalas FP8 E4M3, rotacion Hadamard de 128 y cabecera de draft a 2 bits para decodificacion especulativa n-gram.

No es un modelo entrenado desde cero sino un derivado cuantizado. La ficha evalua el artefacto publicado tal como se describe en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con delta-net, mixers y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16 384 tokens (configurado en el YAML de serving; el limite maximo del base no se indica) |
| Tipos de cuantizacion | GPTQ W4A8 con tabla `w4nl` y grupo de 64 columnas; escalas FP8 E4M3; segundo nivel f32; transformacion FWHT de 128; KV cache bf16 o i8; cabecera de draft en 2 bits (`u2`); tabla n-gram en fp8 de escala fija |
| Idiomas soportados | ingles (tag `en` en repositorio y model card) |
| Licencia | swift-open-license-1.0 (campo `other` con `license_link`) |
| Formato de pesos | `.rad` (radiance 2.x); compatible solo con radiance, no con GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo base es un mixture of experts cuyo tronco, delta-net, mixers, cabeza de lenguaje y torre de vision permanecen en BF16; solo los expertos enrutados son cuatro bits. En el contenedor hay 51 488 tensores: 50 176 expertos enrutados codificados como `w4nl`, 1 308 en BF16, una tabla n-gram en fp8 de escala fija y una cabecera de draft en `u2`.

La codificacion de expertos usa una forma de codebook de cuatro bits (`w4nl64`) con una escala FP8 E4M3 por cada 64 columnas y un segundo nivel f32, rotada por una Hadamard de 128. Las dos reglas que definen el archivo afectan a `ffn_gate_up_exps` y `ffn_down_exps`, con `scale2_value=0.0001220703125`, `transform=fwht128`, `rule=search` y `cd=3`.

La calibracion se hizo con un corpus de 10 030 535 tokens (1 294 prompts, chunks de 8 192 tokens) con mezcla code 0.45 / prose 0.30 / tool-calls 0.25, plantilla Froggeric v22.5 y seed 20261006. La grabacion genero 24 768 ficheros RADGRAM2 (41 GiB) en 2x R9700 con `tp: 2` y `expert_tiered`. El corpus de evaluacion son 197 documentos disjuntos a nivel de fichero. No se indica el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto y tareas de razonamiento del modelo base (no se detalla en la model card).
- Soporte de tool calling, reflejado en la mezcla de calibracion (25 % de tool-calls), aunque el prompt del modelo no se documenta.
- Encoding de expertos que solo afecta a pesos de FFN enrutados, sin tocar las cabezas de atencion ni la torre de vision.
- Raw model: normalized brief.
- Despliegue en AMD RDNA4 con ROCm.
- Produccion no recomendada como capacidad operativa sin piezas externas.
- no disponible.
- Capacidades multilingues no disponibles: solo tag `en`.
- Capacidades de vision inferidas de la presencia de torre de vision en BF16, pero sin documentacion en la card.

## Casos de uso
- Servicio de inferencia de bajo coste en VRAM sobre RDNA4: usar `tier-s.rad` con KV cache i8 reduce el espacio de contexto a la mitad frente a bf16 y, segun la medicion del autor, mejora el KL medio (0,0144 frente a 0,0153) y el ppl ratio (1,033 frente a 1,040).
- Evaluacion de pipelines de cuantizacion: la receta de 19 reglas y `scripts/*.recipe` permiten reproducir la cuantizacion y compararla con controles BF16.
- Investigacion en decodificacion especulativa n-gram: la tabla n-gram en fp8 de escala fija y la cabecera de draft en 2 bits se pueden probar con `num-speculative-tokens` y `ngram-placement`.
- Prototipado de serving con `tp: 2` en 2x R9700 y `host-pool-mib: 110000` con `placement: expert_tiered` y `weights-disk-tier: true` para tirar de disco.
- Reproduccion de benchmarks KL: `scripts/kld-record.sh`, `kld-score.sh` y `collect-evidence.sh` permiten generar y puntuar el corpus 197 de documentos frente a la referencia BF16.
- Despliegue en infraestructura AMD: uso de la imagen `docker.io/stilldeadcode/radiance:2.3.0` (digest `sha256:7d188...ff2cd7`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros. El autor publica mediciones KL del contenedor frente a la referencia BF16 sobre 50 235 posiciones:

| Medido con | KL medio | Mediana | p90 | p99 | p99.9 | Max | Top-1 | ppl ratio |
|---|---|---|---|---|---|---|---|---|
| KV cache bf16 | 0.015334 | 0.001260 | 0.0321 | 0.1999 | 0.8163 | 3.199 | 97.372 % | 1.04039 |
| KV cache i8 | 0.014393 | 0.001130 | 0.0309 | 0.2019 | 0.7931 | 3.850 | 97.619 % | 1.03324 |

El autor indica que ambas filas estan en `artifacts/` y que `artifacts/summary.md` se genera a partir de esos informes. La medicion no es un benchmark de tareas, solo de divergencia de distribuciones.

## Requisitos de hardware
- Tamano del fichero: 126 082 142 208 bytes (117,42 GiB) en `.rad`; 0,35x respecto a los 335,3 GiB BF16.
- Inferencia recomendada con al menos 2 GPU RDNA4 (gfx1201) por el `tp: 2` documentado; no se indican GPU una sola unidad confirmada para el modelo completo.
- `host-pool-mib: 110000` y `weights-disk-tier: true` en la configuracion de referencia, lo que sugiere un pool de host de entorno a 110 000 MiB.
- Opciones de despliegue: radiance 2.3.0 sobre ROCm, imagen Docker `stilldeadcode/radiance:2.3.0`; no compatible con GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Configuracion de serving documentada: `max-model-len: 16384`, `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `num-speculative-tokens: 0`, `kv-cache-dtype: i8`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de otros modelos comparables en la informacion proporcionada. La referencia natural es el modelo base sin cuantizar: `ukisai/Swift1.5-Qwen3.8-Flash-Next` en BF16, con un tamano de 335,3 GiB frente a los 117,42 GiB de este build. No se dispone de cabecera de comparacion con otros modelos de la misma categoria (mismo tamano o misma tarea), por lo que esta fila queda como "no disponible".

## Limitaciones y advertencias
- Licencia `swift-open-license-1.0`: condiciones de uso comercial no detalladas en la model card; hay que consultar el enlace de licencia del autor original.
- Compatibilidad exclusiva con radiance 2.x (`.rad`): no se puede cargar con GGUF, safetensors, llama.cpp, Ollama, vLLM ni TGI.
- Requiere AMD RDNA4 (gfx1201) y ROCm; no se documenta soporte en NVIDIA ni CPUs.
- Solo ingles: tag `en`; comportamiento multilingue no disponible.
- El KV cache i8 se recomienda para serving, pero el p99 y el max son ligeramente peores que bf16 (0,2019 frente a 0,1999 y 3,850 frente a 3,199), aunque la media y el top-1 mejoran.
- La calibracion del corpus puede sesgar el comportamiento hacia code, prose y tool-calls; no incluye idiomas distintos del ingles.
- El autor indica que la salida no depende del encoding de la cabecera de draft (los tokens se verifican), pero no cuantifica el impacto en la velocidad de aceptacion.
- No hay datos de sesgos ni de alucinacion del modelo base.
- En la model card no se detalla el comportamiento del modelo base con prompts adversarios; los resultados KL son la unica evidencia de fidelidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-s
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
