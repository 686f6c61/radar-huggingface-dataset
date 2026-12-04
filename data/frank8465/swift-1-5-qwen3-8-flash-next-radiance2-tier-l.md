# frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-l

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-l es una cuantizacion GPTQ de seis bits de los pesos de expertos enrutados del modelo ukisai/Swift1.5-Qwen3.8-Flash-Next, empaquetada en el formato propietario `.rad` para el motor de inferencia radiance 2.3.0 sobre GPUs AMD RDNA4 (gfx1201). El checkpoint original en BF16 ocupa 335,3 GiB y esta version reducida ocupa 146,13 GiB (156.910.276.608 bytes), es decir, un factor de 0,44 respecto al original. La publica el usuario frank8465 y esta pensada exclusivamente para ejecutarse en radiance, no en llama.cpp, vLLM ni ningun otro runtime que consuma GGUF o safetensors.

El modelo base es un transformer con mezcla de expertos (MoE) segun las etiquetas del repositorio, con un trunk, un delta-net, mixers, una cabeza de lenguaje y una torre de vision que se mantienen en BF16. Solo los pesos de los expertos enrutados (50.176 tensores) se cuantizan a seis bits con la tabla `w6nl`, grupo 64, escala fp8_e4m3 y transformada fwht128. Ademas el contenedor incluye 1.308 tensores BF16, una tabla n-gram de escala fija fp8 y una cabeza draft de 2 bits para decodificacion especulativa.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta (expertos a 6 bits, resto en BF16) con evidencia de calidad medida en KL sobre 50.235 posiciones; por otro, es un ejemplo de empaquetado especifico para hardware AMD RDNA4, un nicho poco cubierto por las herramientas de cuantizacion habituales. No se han publicado datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun etiquetas del repositorio; incluye trunk, delta-net, mixers, cabeza de lenguaje y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion de servido `max-model-len: 16384`) |
| Tipos de cuantizacion | GPTQ `w6nl` grupo 64 para expertos enrutados; BF16 para el resto; fp8 de escala fija para tabla n-gram; 2 bits para cabeza draft |
| Idiomas soportados | en (ingles) |
| Licencia | swift-open-license-1.0 (other) |
| Formato de pesos | `.rad` (contenedor propietario de radiance 2.x), no GGUF ni safetensors |
| Tamano del contenedor | 146,13 GiB (156.910.276.608 bytes) |
| SHA256 | `ac5ea4ea8438a77673aa9093183c426393d73b88d0d20359a595c39ac50ef666` |
| Motor requerido | `docker.io/stilldeadcode/radiance:2.3.0` |
| Hardware objetivo | AMD RDNA4 (`gfx1201`), ROCm |
| Tensores | 51.488 en total: 50.176 expertos enrutados `w6nl64`, 1.308 BF16, 1 tabla n-gram fp8, 1 cabeza draft `u2` |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base (ukisai/Swift1.5-Qwen3.8-Flash-Next); solo documenta el proceso de cuantizacion. Sabemos que el checkpoint original es un MoE con trunk BF16, delta-net, mixers, cabeza de lenguaje y torre de vision, y que los expertos enrutados se distribuyen en las capas `blk.*.ffn_gate_up_exps` y `blk.*.ffn_down_exps`. El nombre sugiere una base Qwen3.8, pero no hay confirmacion explicita en la informacion proporcionada.

La innovacion tecnica central es la receta de cuantizacion GPTQ con 19 reglas ordenadas. Los expertos enrutados usan una tabla de codigos `w6nl` (six-bit, no lineal) con grupo 64, escala fp8_e4m3, segunda escala f32 de valor 0,0001220703125, transformada Hadamard fwht128 y busqueda de centroides con `cd=3`, calibrada sobre 10.030.535 tokens (1.294 prompts, trozos de 8.192 tokens, mezcla 0,45 codigo / 0,30 prosa / 0,25 tool-calls, plantilla Froggeric v22.5). El autor justifica el uso de tabla de codigos en lugar de trellis de seis bits computado porque el motor rechaza expertos que leen activaciones int8 si el trunk es BF16. La grabacion de gram matrices se hizo en 2× R9700 con `tp: 2` y `expert_tiered`, generando 24.768 ficheros RADGRAM2 (41 GiB). El contenedor incluye ademas una cabeza draft de 2 bits para decodificacion especulativa, cuyo impacto se limita a la tasa de aceptacion y no a la salida.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y generacion de codigo, segun la composicion del corpus de calibracion (0,45 codigo, 0,25 tool-calls).
- Soporte de tool calling / function calling, inferido de la mezcla de calibracion y de la plantilla Froggeric v22.5.
- Capacidades multimodales: el checkpoint incluye una torre de vision en BF16, aunque la model card no detalla tareas de vision soportadas.
- Decodificacion especulativa mediante cabeza draft de 2 bits incluida en el contenedor.
- Tabla n-gram integrada para lookup (colocacion configurable en disco).
- Capacidad de ejecucion con tensor paralelismo (`tp: 2`) y wire exacto.
- No se documentan modos de pensamiento explicito ni soporte de audio.

## Casos de uso

- Despliegue en hardware AMD RDNA4: el formato `.rad` y el motor radiance 2.3.0 estan optimizados para `gfx1201`; es el caso de uso principal y casi exclusivo de esta publicacion.
- Servicio de generacion de texto en ingles con contexto de hasta 16.384 tokens: util para resumenes de documentos largos o conversaciones multi-turno moderadas.
- Asistencia de codigo en pipelines internos: la mezcla de calibracion incluye un 45 % de codigo, lo que sugiere buen comportamiento en tareas de programacion, aunque no hay benchmarks que lo confirmen.
- Integracion en flujos con tool calling: la calibracion dedica un 25 % a tool-calls, lo que indica que el modelo esta ajustado para invocar funciones en agentes.
- Inferencia con decodificacion especulativa: la cabeza draft de 2 bits permite acelerar la generacion en el motor radiance sin alterar la salida.
- Experimentacion con cuantizacion mixta: sirve como referencia reproducible (recetas, scripts y artefactos incluidos) para quien quiera replicar el esquema expertos-6-bit / resto-BF16 en otros MoE.
- Evaluacion de calidad de cuantizacion: los artefactos KL (50.235 posiciones, top-1 98,642 %, ratio de perplejidad 1,00911) permiten auditar el impacto de la receta antes de adoptarla.
- Prototipado multimodal limitado: la torre de vision en BF16 permite explorar tareas de imagen, aunque sin documentacion de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evidencia de calidad es la comparacion KL contra la referencia BF16 del mismo checkpoint, medida sobre 50.235 posiciones:

| Metrica | Valor |
|---|---|
| KL media | 0,007070 |
| KL mediana | 0,000501 |
| KL p90 | 0,0185 |
| KL p99 | 0,1014 |
| KL p99.9 | 0,5000 |
| KL max | 2,896 |
| Top-1 agreement | 98,642 % |
| Ratio de perplejidad | 1,00911 |

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 146,13 GiB; con `tp: 2` y `placement: expert_tiered` se reparte entre dos GPUs. La configuracion de referencia usa `host-pool-mib: 110000` y `weights-disk-tier: true`, lo que implica offload a RAM y disco.
- GPUs recomendadas: AMD RDNA4 (`gfx1201`), como la R9700 empleada en la grabacion de calibracion. No hay soporte documentado para NVIDIA ni para generaciones AMD anteriores.
- No cabe en GPUs de consumo convencionales por el tamano del contenedor; requiere un pool de host de 110 GB y tiering a disco.
- Opciones de despliegue: exclusivamente el motor radiance 2.3.0 (`docker.io/stilldeadcode/radiance:2.3.0`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servido: `tp: 2`, `tp-wire: exact`, `kv-cache-dtype: bf16`, `max-model-len: 16384`, `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `num-speculative-tokens: 0`, `ngram-placement: disk`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de tareas que permitan una comparacion justa. Como referencia interna, el propio checkpoint base ukisai/Swift1.5-Qwen3.8-Flash-Next en BF16 (335,3 GiB) es la alternativa directa, con mayor fidelidad pero sin las ventajas de tamano y velocidad del formato `.rad`.

## Limitaciones y advertencias

- Solo funciona en el motor radiance 2.3.0; no es portable a otros runtimes.
- Formato propietario `.rad`: no convertible a GGUF ni safetensors con las herramientas estandar.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Licencia swift-open-license-1.0: es necesario revisar los terminos en el enlace de licencia antes de uso comercial; la model card no detalla restricciones.
- Riesgo de alucinacion no evaluado: no hay benchmarks de fidelidad ni de robustez.
- Contexto limitado a 16.384 tokens en la configuracion de servido, aunque el modelo base podria soportar mas.
- La cuantizacion a 6 bits de todos los expertos (sin expertos protegidos) introduce una desviacion media de KL de 0,007070 y un maximo de 2,896 en algunas posiciones.
- Requiere hardware AMD RDNA4 especifico; no hay soporte para NVIDIA ni ROCm en otras arquitecturas.
- Dependencia de tiering a disco y de un pool de host de 110 GB, lo que afecta a latencia y complejidad operativa.
- Cero descargas y cero likes en el momento de la ficha: no hay validacion comunitaria independiente.
- La cabeza draft a 2 bits no afecta a la salida pero si a la tasa de aceptacion; su calidad no se documenta por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-l
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: docker.io/stilldeadcode/radiance:2.3.0 (`sha256:7d18847e2ea028de3d9e6306191e05e113c7c5258e3f12026aa14fba91ff2cd7`)
