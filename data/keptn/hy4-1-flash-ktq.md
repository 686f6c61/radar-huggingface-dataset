# keptn/hy4.1-flash-ktq

## Resumen

`keptn/hy4.1-flash-ktq` es un conjunto de contenedores cuantizados KTQ-v1 (Knapsack Trellis Quant) generados por el usuario keptn a partir del modelo multimodal `tencent/Hy4.1-flash` (`HYV4FlashForConditionalGeneration`). La cuantización esta pensada para el runtime Radiance 2.14.0+ mediante los plugins `radiance-ktq`, con soporte especifico para GPUs AMD RDNA 4 (`gfx1201`) y decodificacion especulativa.

El modelo base es un MoE multimodal con 42 capas y 512 expertos enrutados por capa, torre de vision SigLIP2 en BF16, una tabla Engram `ktq_eblock` sin perdida de 81,15 GiB que se sirve desde disco o RAM de host sin ocupar VRAM y un borrador DFly2.1 de 5 capas. Se distribuyen tres variantes de tamano denominadas m620, m540 y m480, con tamanos totales en disco entre 172,521 y 194,525 GiB y tamanos sin Engram (el que determina la VRAM real) de 91,37 a 113,38 GiB.

La relevancia actual es experimental: se trata de una vista previa temprana que requiere soporte multi-cohorte con router sigmoide en `radiance-ktq` (PR #711, version `ktq-2.14.0-r0.7.18+`), aun no finalizado en todo el hardware y las configuraciones de ejecucion. El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, y no se declare disponibilidad para GPUs de NVIDIA ni para runtimes distintos de Radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`HYV4FlashForConditionalGeneration`), 42 capas, LatentMoE con 512 expertos por capa, torre de vision SigLIP2 (BF16) y borrador especulativo DFly2.1 de 5 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion; las pruebas de despliegue mencionan `131K`/`131K+` de KV en BF16 |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant): trunk denso calibrado `cub K8.0`, expertos en cohortes hibridas `cub` (K >= 4.500) y `mad` (K <= 4.375), tablas Engram sin perdida (`ktq_eblock`) y pesos KV en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `other` (propietaria/definida por el autor, no especificada) |
| Formato de pesos | contenedores `.rad` (formato Radiance) |

## Arquitectura y entrenamiento

La arquitectura hereda el diseno del modelo base: un transformer multimodal de 42 capas con capas LatentMoE de 512 expertos enrutados y una torre de vision SigLIP2 que se mantiene intacta en BF16 en todos los contenedores. Ademas, el autor conserva un borrador especulativo DFly2.1 de 5 capas calibrado con `cub K7.0` y una tabla Engram `ktq_eblock` sin perdida de 81,15 GiB, que se sirve desde disco o desde RAM de host con 0 VRAM ocupada.

La cuantizacion Wave 3 aplica decisiones diferenciadas por componente. Las pesos de `blk.0`, `output.weight`, `attn_kv_a`, `attn_kv_b` y `ffn_latent_out` se mantienen en BF16 puro, mientras que el trunk denso de `blk.1..41` usa `cub K8.0` calibrado con activaciones `ktq.act.*=f16`. Cada capa divide sus 512 expertos en tres cohortes con tasas en pasos de 1/8, repartiendo `cub` y `mad` con un suelo de especialista uniforme del 50% y un 50% de ponderacion por energia de enrutamiento con amortiguacion de raiz cuadrada. La calibracion empleo 2,38M de tokens sin solapamiento con la evaluacion, incluido un 12,05% de muestras reales de SigLIP2 en BF16, y cubre los 20.992 expertos enrutados con un minimo de 267 impactos. Como post-proceso, se reajustaron los `T_d` mediante regresion ridge de etapa 2 acoplada a SwiGLU con clamps (`limit = 10.0`) y validacion cruzada en datos reservados, con una aceptacion de expertos del 97% al 100%.

No se detalla el volumen total de tokens de entrenamiento original del modelo base ni si hubo RLHF o DPO. La informacion disponible se centra en el proceso de calibracion de la cuantizacion, no en el entrenamiento del modelo fundamental.

## Capacidades

- Generacion de texto e interaccion multimodal de imagen a texto (`pipeline_tag: image-text-to-text`), con la torre SigLIP2 preservada en BF16.
- Razonamiento y procesamiento de lenguaje natural de largo alcance: las pruebas documentan evaluacion sobre `wikitext-2-raw-v1` y `eval160_v2_4k` con hasta 4.000 posiciones por documento, y despliegues con hasta 131K tokens de KV en BF16.
- Decodificacion especulativa integrada mediante el borrador DFly2.1 de 5 capas incluido en el contenedor.
- Seleccion de experto por router sigmoide con soporte multi-cohorte, requiere el PR #711 de `radiance-ktq`.
- No se documentan capacidades de tool calling ni de uso como agente en la informacion disponible.
- No se documentan capacidades de audio ni modos de razonamiento explicitos ("thinking mode").
- Idiomas soportados no disponibles.

## Casos de uso

- Inferencia local multimodal en estaciones con GPUs AMD RDNA 4: el paquete permite ejecutar un modelo MoE de 42 capas y 512 expertos por capa en un nodo con cuatro Radeon AI PRO R9700 (32 GiB cada una) mediante TP4, con la variante m480 en modo All-VRAM a partir de 91,37 GiB sin Engram.
- Investigacion en cuantizacion de MoE: los contenedores ofrecen tres niveles de compresion calibrados contra una referencia BF16 exacta, lo que permite medir el impacto de las cohortes `cub`/`mad` en perplejidad y KLD sobre benchmarks reproducibles (`wikitext-2-raw-v1`, `eval160_v2_4k`).
- Evaluacion de decodificacion especulativa: al incluir el borrador DFly2.1, sirve para validar tasas de aceptacion y latencias en generacion autoregresiva sobre hardware AMD RDNA 4.
- Servicio de contexto largo en memoria de host: la variante m620 con `host-pool-mib: 24576` habilita un KV en BF16 de 131K tokens apoyandose en la tabla Engram servida desde RAM de host, util para procesamiento de documentos extensos o conversaciones multi-turno largas.
- Validacion de pipelines Radiance sobre CUDA/HIP: el paquete permite probar la ruta de ejecucion `tp-wire: exact` y la cuantizacion `ktq_eblock` en un despliegue real antes de integrarla en produccion.
- Pruebas de tolerancia a cuantizacion en modelos de vision-lenguaje: al conservar SigLIP2 en BF16 y cuantizar solo el trunk y los expertos, sirve para aislar la perdida de calidad atribuible a la compresion del area de lenguaje frente a la percepcion visual.

## Benchmarks y rendimiento

Los datos publicados comparan los contenedores cuantizados frente a una referencia pura `BF16 + ktq_eblock` (373,430 GiB totales, 292,28 GiB sin Engram) con `kld-top: 512 + tail` sobre 4x AMD Radeon AI PRO R9700 (Radiance 2.14.0 + ktq-2.14.0-r0.7.16 + PR #711).

### wikitext-2-raw-v1 (488 documentos, 295.601 posiciones, PPL de referencia 33,225)

| Modelo | Total GiB | Sin Engram GiB | Prefill | Mean KLD | Mediana | p99 | p99.9 | Max | Top-1 | PPL (ratio) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `BF16 + ktq_eblock` (referencia) | 373,430 | 292,28 | `bf16` | 0,000000 | 0,000000 | 0,0000 | 0,0000 | 0,000 | 100,00% | 33,225 (1,0000x) |
| `hy41-flash-ktq-v1-m620.rad` | 194,525 | 113,38 | `f16` | 0,100116 | 0,010431 | 1,6384 | 8,4830 | 25,489 | 90,86% | 33,291 (1,0020x) |
| `hy41-flash-ktq-v1-m620.rad` | 194,525 | 113,38 | por defecto | 0,106623 | 0,011073 | 1,7512 | 9,1603 | 25,072 | 90,61% | 33,316 (1,0027x) |
| `hy41-flash-ktq-v1-m540.rad` | 182,024 | 100,87 | `f16` | 0,113287 | 0,013418 | 1,8257 | 9,0570 | 26,857 | 90,04% | 33,655 (1,0129x) |
| `hy41-flash-ktq-v1-m540.rad` | 182,024 | 100,87 | por defecto | 0,114710 | 0,013844 | 1,8348 | 9,1975 | 26,233 | 89,86% | 33,468 (1,0073x) |
| `hy41-flash-ktq-v1-m480.rad` | 172,521 | 91,37 | `f16` | 0,128276 | 0,017680 | 1,9207 | 9,1240 | 26,301 | 89,02% | 33,492 (1,0080x) |
| `hy41-flash-ktq-v1-m480.rad` | 172,521 | 91,37 | por defecto | 0,128369 | 0,017815 | 1,9067 | 9,1716 | 26,042 | 88,94% | 33,272 (1,0014x) |

### eval160_v2_4k (160 documentos, 249.780 posiciones, PPL de referencia 34,662)

| Modelo | Total GiB | Sin Engram GiB | Prefill | Mean KLD | Mediana | p99 | p99.9 | Max | Top-1 | PPL (ratio) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `BF16 + ktq_eblock` (referencia) | 373,430 | 292,28 | `bf16` | 0,000000 | 0,000000 | 0,0000 | 0,0000 | 0,000 | 100,00% | 34,662 (1,0000x) |
| `hy41-flash-ktq-v1-m620.rad` | 194,525 | 113,38 | `f16` | 0,187162 | 0,003375 | 5,2202 | 15,3215 | 30,568 | 91,27% | 34,836 (1,0050x) |
| `hy41-flash-ktq-v1-m620.rad` | 194,525 | 113,38 | por defecto | 0,188416 | 0,003602 | 5,3078 | 14,8443 | 29,026 | 91,29% | 34,800 (1,0040x) |
| `hy41-flash-ktq-v1-m540.rad` | 182,024 | 100,87 | `f16` | 0,195086 | 0,004873 | 5,2574 | 15,1377 | 29,809 | 90,61% | 34,893 (1,0067x) |

El resto de filas de `eval160_v2_4k` para la variante m540 y la m480 no estan disponibles en la informacion proporcionada. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tamano sin Engram es lo que determina la VRAM real, con 113,38 GiB para m620, 100,87 GiB para m540 y 91,37 GiB para m480. La tabla Engram de 81,15 GiB ocupa 0 VRAM si se sirve desde disco o RAM de host.
- GPU recomendadas: cuatro AMD Radeon AI PRO R9700 de 32 GiB en configuracion TP4, segun la documentacion del autor. No se documenta soporte para NVIDIA (A100, H100, RTX 4090).
- Configuraciones verificadas: m620 con `TP4 + host-pool-mib: 24576` (KV BF16 de 131K), m540 con TP4 All-VRAM (KV BF16 de 131K) y m480 con TP4 All-VRAM (KV BF16 de 131K+).
- Requisitos de software: Radiance 2.14.0 o superior y `radiance-ktq` `ktq-2.14.0-r0.7.18+` con el PR #711 compilado.
- No cabe en GPUs de consumo dadas las dimensiones de los contenedores; no hay variantes para hardware menor en esta preview, aunque el autor menciona una futura clase `m380` de menos de 155 GiB.
- Runtimes de despliegue: Radiance con los plugins `radiance-ktq` para AMD RDNA 4 (`gfx1201`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `keptn/hy4.1-flash-ktq` | no disponible (42 capas, 512 expertos por capa) | no disponible (131K de KV BF16 en despliegue) | contenedor `.rad` KTQ-v1 | `other` | AMD RDNA 4, 4x R9700 |
| `tencent/Hy4.1-flash` (base) | no disponible | no disponible | BF16 (`373,430 GiB` con `ktq_eblock`) | no disponible | `no disponible` |
| Referencia `BF16 + ktq_eblock` | mismo modelo base | no disponible | BF16 sin cuantizacion del trunk | no disponible | `no disponible` |

No hay mas alternativas comparables documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una vista previa temprana: el autor advierte de que los plugins multi-cohorte `hyv4flash` siguen en pruebas y ajuste activo y no estan finalizados para todo el hardware ni configuracion de ejecucion.
- Requiere un PR no fusionado o una version especifica (`ktq-2.14.0-r0.7.18+`, PR #711) de `radiance-ktq`; sin ese requisito los contenedores no cargan.
- Hardware restringido: solo se documenta ejecucion en AMD RDNA 4 (`gfx1201`) con Radiance; no hay soporte declarado para CUDA ni para runtimes populares como vLLM o llama.cpp.
- Los contenedores pesan entre 172,521 y 194,525 GiB en disco, con 91,37 a 113,38 GiB de VRAM efectiva en nodos de cuatro GPU, lo que descarta entornos de usuario individual.
- Riesgo de alucinacion: no disponible. La perdida de calidad medida es baja pero no nula; el Top-1 baja del 100% a un 88,94% (m480 en `wikitext-2`) con KLD medio de hasta 0,128 y p99.9 de hasta 15,3 en `eval160_v2_4k`.
- La licencia es `other` y no se especifican terminos de uso comercial; hay que revisar la del repositorio original `tencent/Hy4.1-flash` antes de desplegar en produccion.
- La tabla Engram se sirve desde disco o RAM de host; aunque no consume VRAM, requiere memoria de host o almacenamiento suficiente y se anade a la huella del sistema, con impacto en latencia no documentado.
- Idiomas soportados e informacion sobre sesgos no estan disponibles.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keptn/hy4.1-flash-ktq
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins `radiance-ktq`: https://git.stilldeadco.de/ktquant/radiance-ktq
- Pull request #711 (soporte multi-cohorte con router sigmoide): https://git.stilldeadco.de/ktquant/radiance-ktq/pulls/711
