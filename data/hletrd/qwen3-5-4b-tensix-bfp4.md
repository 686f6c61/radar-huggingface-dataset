# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion empaquetada del modelo multimodal Qwen/Qwen3.5-4B preparada por el autor hletrd (proyecto comunitario Xylolabs) para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo conserva la tarea image-text-to-text del modelo base y redistribuye los pesos en formato block floating point (`bfloat4_b` y `bfloat8_b`) almacenados como tiles nativos de Tensix, con el resto de componentes en BF16/FP32.

La relevancia de esta ficha radica en que no es un checkpoint convencional para GPU: es un artefacto de despliegue especifico para hardware Tenstorrent, con dos variantes (`bfp4-packed` y `bfp8-packed`) que intercambian tamano de pesos por fidelidad numerica. El repo ocupa 9.3 GB y el autor reporta metricas de divergencia KL (0.04447 en bfp4 y 0.00084 en bfp8) y rendimiento medido en TT-QuietBox 2 con chips Blackhole p300c.

El modelo base Qwen3.5-4B es un modelo de aproximadamente 4.000 millones de parametros con arquitectura que incluye capas de atencion, DeltaNet y MLP; la model card no detalla el contexto maximo ni los idiomas soportados, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion, DeltaNet y MLP (segun la model card del autor); detalles internos del base no disponibles |
| Parametros totales | ~4B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point, Tensix tiles); resto de componentes en BF16/FP32 |
| Idiomas soportados | no disponible (el calculo de KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados como Tensix tiles (`bfp4-packed/`, `bfp8-packed/`) |

Tabla de variantes publicada por el autor:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, DeltaNet y MLP en `bfloat4_b`; resto BF16/FP32 | 5.474 | 0.04447 |
| `bfp8-packed/` | Atencion, DeltaNet y MLP en `bfloat8_b`; resto BF16/FP32 | 7.258 | 0.00084 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (post-training quantization) del modelo base Qwen/Qwen3.5-4B, generada con el pipeline `tensix-bfp-gptq` de Xylolabs. La cuantizacion se aplica a las matrices de atencion, DeltaNet y MLP mediante block floating point con dos precisiones: `bfloat4_b` (4 bits de bloque) y `bfloat8_b` (8 bits de bloque). El resto de tensores permanece en BF16 o FP32 y los pesos se almacenan en la disposicion de tiles que espera el runtime Tensix (`ttnn`/`tt-metal`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La validacion numerica reportada por el autor mide la divergencia KL frente al modelo sin cuantizar sobre 16.312 posiciones en ingles y coreano, con y sin plantilla de chat: 0.04447 para la variante bfp4 y 0.00084 para bfp8. La variante bfp8 es, por tanto, casi indistinguible del base en distribucion de salida, mientras que bfp4 introduce una deriva medible pero moderada.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), segun el tag del repositorio.
- Inferencia en modo chat con plantilla, validada en el calculo de KL (posiciones con y sin plantilla de chat).
- Ejecucion en hardware Tenstorrent Tensix mediante `tensix-runner` y `ttnn`, con decodificacion trazada (traced decode) y batch 1 en las mediciones publicadas.
- Soporte de decodificacion multi-chip (1, 2 y 4 chips Blackhole en las mediciones del autor).
- Desempaquetado a BF16 mediante `tensix_bfp.packed unpack` para inspeccion o conversion.
- Tool calling, agentes, thinking mode y capacidades multilingues detalladas: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole: el checkpoint esta empaquetado en tiles nativos de Tensix y se ejecuta con `tensix-runner run <carpeta> "<prompt>"`, lo que permite servir Qwen3.5-4B en TT-QuietBox 2 sin conversion adicional.
- Evaluacion de fidelidad de cuantizacion: la comparativa entre `bfp4-packed` y `bfp8-packed` con KL medio permite decidir el compromiso entre tamano (5.474 GB frente a 7.258 GB) y precision numerica en un despliegue concreto.
- Inferencia de bajo consumo energetico: con 1 chip Blackhole p300c a 180 W TDP, la variante bfp4 reporta 69.6 W y 0.752 J/token en decodificacion, adecuada para entornos con restricciones termicas o electricas.
- Escalado multi-chip para throughput: con 4 chips bfp4 se alcanzan 160 tokens/s en tg128 y 178 tokens/s en regimen estable, util para servicios de generacion de texto con varias peticiones concurrentes.
- Procesamiento multimodal imagen-texto: al conservar el pipeline `image-text-to-text` del base, puede emplearse para descripcion de imagenes o preguntas sobre imagenes en el mismo runtime Tensix.
- Prototipado e investigacion en hardware abierto: el proyecto es comunitario y no oficial de Tenstorrent, lo que lo hace util para experimentar con block floating point y kernels Tensix antes de pasar a produccion.
- Validacion de pipelines de cuantizacion GPTQ para BFP: el repo sirve como referencia reproducible de `tensix-bfp-gptq` aplicado a un modelo de ~4B.

## Benchmarks y rendimiento

Rendimiento publicado por el autor en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Metricas de calidad de cuantizacion:

| Variante | KL medio (16.312 posiciones EN/KO) |
|---|---:|
| `bfp4-packed/` | 0,04447 |
| `bfp8-packed/` | 0,00084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c en las mediciones; el autor menciona tambien Wormhole en las marcas registradas).
- Tamano de pesos empaquetados: 5.474 GB (`bfp4-packed`) y 7.258 GB (`bfp8-packed`); el repo completo ocupa 9.3 GB.
- VRAM en GPU convencional: no disponible; el checkpoint esta empaquetado en tiles Tensix y no es directamente ejecutable en CUDA sin desempaquetado a BF16.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole; consumo entre 68,9 W y 227,6 W segun variante y numero de chips.
- Throughput de decodificacion: de 62,07 tokens/s (bfp8, 1 chip, tg128) a 178,04 tokens/s (bfp4, 4 chips, regimen estable).
- Prefill (pp512): de 2.408,79 tokens/s (bfp8, 1 chip) a 5.591,09 tokens/s (bfp4, 2 chips).
- Eficiencia energetica: 0,752 J/token en el mejor caso (bfp4, 1 chip) y 1,490 J/token en el peor (bfp8, 4 chips).
- Despliegue: `tensix-runner` (>= commit ce67aea) y `ttnn 0.83.0`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas.
- Desempaquetado a BF16 con `tensix_bfp.packed unpack` (herramienta `tensix-bfp-gptq`) para inspeccion o conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | ~4B | no disponible | Tensix tiles BFP4/BFP8 para Tenstorrent | Apache 2.0 | Hugging Face (hletrd) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | safetensors BF16 para GPU/CPU | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-4B-Tenstorrent-Tensix | ~4B | no disponible | Tensix tiles (repo referenciado en la model card) | Apache 2.0 | Hugging Face (Xylolabs) |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos alternativos de otros fabricantes. La diferencia principal entre las tres entradas es el formato de pesos y el runtime objetivo: el base se ejecuta en GPU/CPU con transformers, mientras que las dos variantes Tensix requieren `tensix-runner` y hardware Tenstorrent.

## Limitaciones y advertencias

- El checkpoint no es ejecutable en GPU convencional sin desempaquetado previo a BF16; el formato de tiles Tensix es especifico de `ttnn`/`tt-metal`.
- La variante `bfp4-packed` introduce una divergencia KL media de 0,04447 frente al base, aproximadamente 53 veces mayor que la de `bfp8-packed` (0,00084); en tareas sensibles a precision conviene usar bfp8.
- Las mediciones de rendimiento son de batch 1 con decodificacion trazada y MTP desactivado; el throughput con lotes mayores no esta documentado.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- La model card no documenta sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base; estos datos deben consultarse en la ficha de Qwen/Qwen3.5-4B.
- La licencia Apache 2.0 se hereda del modelo base; el autor remite a `LICENSE` y `NOTICE` para los cambios introducidos por la cuantizacion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni el consumo de memoria.
- La validacion de calidad KL se limita a 16.312 posiciones en ingles y coreano; no hay evaluacion en otros idiomas ni en tareas multimodales.
- El numero de descargas (49) y likes (0) indica un uso muy incipiente; no hay evidencia de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo de referencia citado en la model card: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
