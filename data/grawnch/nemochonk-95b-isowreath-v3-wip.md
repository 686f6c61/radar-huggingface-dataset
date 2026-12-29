# Grawnch/nemochonk-95b-isowreath-v3-wip

## Resumen

`Grawnch/nemochonk-95b-isowreath-v3-wip` es un artefacto experimental publicado por el usuario Grawnch que agrupa tres componentes de aceleracion de inferencia para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: un borrador de decodificacion especulativa paralela por difusion de bloques (`IsoWreath-Parallel v3`, 8 capas, ~307,6 MiB en cuantizacion `SWZ4_G32`), una cabeza de prefetch de expertos de ronda completa (`router_prefetch_head.safetensors`, 15,21 MiB, `H_df=3072`) y una compuerta de activacion condicionada por entrada (`Slip-Knot Cinch Gate v2`, 172.680 bytes). No es un modelo generativo nuevo, sino un paquete de artefactos de investigacion y benchmark para acelerar la inferencia del modelo base.

El problema que aborda es el coste de verificacion por ronda y los fallos de transferencia de expertos frios en arquitecturas MoE de gran tamano desplegadas con presupuesto de VRAM limitado. El borrador especulativo permite verificar varios tokens por ronda (`tau` de hasta 2,673 con `LiteTree-8`), la cabeza de prefetch alcanza un recall combinado de tokens fallidos del 67,0% (B5) al 69,3% (B4) con `R@16` de 70,42%-73,22%, y la compuerta reduce la divergencia KL en un 7,07% en una evaluacion ciega de 10 dominios a tasa iso.

La relevancia inmediata es practica: los resultados publicados muestran una mejora del 7,5% en tok/s a temperatura 0 y del 6,0% a temperatura 1 en un RTX PRO 6000 de 96 GB con presupuesto de 24 GiB y offload por PCIe, y una mejora de `tau` en todos los regimenes evaluados. El artefacto esta marcado como WIP (trabajo en curso) y no ha sido promovido como predeterminado en el repositorio principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa por difusion de bloques paralela, 8 capas, `H=3072`, `24Q/4KV`, `I=5120`, `no_rope_mask=0x80`; mas cabeza de prefetch de router (`H_df=3072`) y compuerta de activacion Slip-Knot de 28 bloques |
| Parametros totales | No disponibles para el modelo base; los componentes publicados se describen por tamano en disco: borrador ~307,6 MiB, cabeza de prefetch 15,21 MiB, compuerta 172.680 B |
| Parametros activos | No disponible (el nombre del modelo base indica una configuracion A7B, es decir, ~7B activos, sin detalle adicional en la informacion proporcionada) |
| Longitud de contexto | 65.536 tokens (`--max-seq-len 65536`); lista corta de 64K con cobertura top-1 del 99,65% |
| Tipos de cuantizacion | `SWZ4_G32` (QAT con cooldown), NVFP4 en el checkpoint destino, `WV-v8.2` a 3,51 bpw; modelos base relacionados publicados a 3,01 bpw, 2,25 bpw y 1,74 bpw |
| Idiomas soportados | No disponibles |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other`) |
| Formato de pesos | Safetensors (`.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es `IsoWreath-Parallel v3`, un borrador paralelo de difusion de bloques de 8 capas con dimension objetivo (`H=3072`, 24 cabezas de consulta y 4 de clave/valor, `I=5120`), mascara sin RoPE `0x80`, sin sobrecoste de adaptadores `fc_emb`/`proj_head`, tomas de la mitad superior en las capas `[20, 25, 30, 35, 39]` y estrategia `Carry-8`. Se entreno durante 16.387 pasos WSD, con aproximadamente 209 millones de exposiciones de tokens sobre 54 fragmentos limpios sin NaN de tomas on-policy (52,23 millones de tokens unicos), seguido de un cooldown de QAT en `SWZ4_G32` con caidas de recarga de -0,0029 en `b8_t0` y -0,0003 en `b8_t1` frente a una puerta de <= 0,005.

La cabeza `Mode-1.5` de prefetch de expertos de ronda completa (`router_prefetch_head.safetensors`, `H_df=3072`, 15,21 MiB) predice los expertos frios que se necesitaran en la ronda siguiente para solaparlos con las transferencias por PCIe. Por su parte, la `Slip-Knot Cinch Gate v2` es una compuerta de activacion Slab-B condicionada por la entrada y entrenada sobre 28 bloques, con `default_delta_b = -0,15625`, que se evaluo de forma ciega en 10 dominios manteniendo la tasa de Slab-B en 20,73% frente al 20,71% estatico.

El artefacto se valida sobre el checkpoint destino `Grawnch/nemochonk-nano-95b-wv82-351-slipknot-nvfp4-wip` (`WV-v8.2` a 3,51 bpw NVFP4 + QTIP-V3 Slip-Knot con Cinch Gate v2) mediante `wv-serve v2.0.1` en una GPU Blackwell `sm_120a`. No se proporcionan datos sobre el dataset de entrenamiento, la composicion de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Aceleracion de decodificacion especulativa paralela por difusion de bloques con verificacion de conjuntos de tokens por ronda.
- Prefetch de expertos frios en modelos MoE con offload por PCIe: recall combinado de tokens fallidos del 67,0%-69,3% y `R@16` de 70,42%-73,22%.
- Reduccion de la divergencia KL mediante compuerta de activacion condicionada por entrada: -7,07% en KLD agregado y -6,58% en p95 sobre 10 dominios, y -7,35% en KLD sobre 6 dominios fuera de distribucion.
- Decodificacion greedy con paridad estatica comprobada: 5/5 (100%) en `short_med` con `tau=0`.
- Modos de decodificacion en arbol (`LiteTree-6`, `LiteTree-8`) y en cadena lineal, con `tau` medido de hasta 2,673 en vivo.
- Gestion de presupuesto de VRAM: modo `cap24` con `--vram-budget-gb 24 --slipknot-elastic on` y modo `--all-vram` para GPU de 96 GiB.
- Ventana de contexto extendida de 65.536 tokens, con regimenes de contexto largo evaluados entre 16K y 48K.
- Capacidades de generacion de texto, razonamiento, codigo o tool calling: no disponibles en la informacion proporcionada, ya que la ficha describe artefactos de aceleracion y no la model card del modelo base.

## Casos de uso

- Servicio de inferencia MoE en GPU consumer de 24 GiB: el paquete permite servir el MoE de 95B con offload por PCIe usando `cap24` y `LiteTree-6`, donde la configuracion medida logra 192,7 tok/s a temperatura 0 y 167,6 tok/s a temperatura 1, frente a 179,3 y 158,1 tok/s del borrador 5L v2, con 32-50 MiB menos de VRAM.
- Despliegue en GPU de 96 GiB con residencia completa: para entornos con `--all-vram` y `slipknot-elastic`, la evaluacion documenta 251,8 tok/s a temperatura 0 con `LiteTree-6` y `tau=2,552`, lo que permite comparar opciones de borrador antes de fijar una configuracion de produccion.
- Optimizacion de contexto largo en aplicaciones de analisis documental: los regimenes de 16K-48K se evaluaron con `tau` de 1,909 a 2,307 segun el brazo, de modo que el paquete sirve para decidir que borrador usar cuando la carga de trabajo supera los 16K tokens.
- Investigacion en decodificacion especulativa: los datos de entrenamiento (16.387 pasos, 54 fragmentos, 52,23 millones de tokens unicos) y los resultados de `tau` por regimen constituyen una referencia reproducible para comparar borradores paralelos de difusion de bloques frente a cadenas lineales.
- Estudio de tecnicas de prefetch de expertos en MoE: la cabeza `Mode-1.5` con `R@10` de 53,71%-56,05% y `R@16` de 70,42%-73,22% sirve como linea base cuantitativa para disenar esquemas de solapamiento de transferencias por PCIe.
- Evaluacion de compuertas de activacion condicionadas por entrada: la `Slip-Knot Cinch Gate v2` documenta una ganancia de -7,07% en KLD a tasa iso, util como referencia para experimentos de esparsidad estructurada en capas MoE.
- Integracion en pipelines de benchmark de servidores de inferencia: el repositorio incluye tablas A/B completas con VRAM post-warmup, `tau`, `ms/rd` y tok/s en `T=0` y `T=1`, lo que permite validar despliegues de `wv-serve v2.0.1` en sm_120a.

## Benchmarks y rendimiento

Evaluacion en GPU `RTX PRO 6000 96 GB` (`sm_120a`) con `wv-serve v2.0.1` y checkpoint `Grawnch/nemochonk-nano-95b-wv82-351-slipknot-nvfp4-wip`, `--max-seq-len 65536`.

Modo consumer 24 GiB (`--vram-budget-gb 24 --slipknot-elastic on`):

| Brazo | VRAM post-warmup | T=0 decodificacion (E2E) | tau T=0 | T=1 decodificacion (E2E) | tau T=1 |
|---|---:|---:|---:|---:|---:|
| 5L v2 (`b=4`, 231 MiB + 4,1 MiB Mode-1) | 25.494 MiB | 179,3 tok/s (171,8) | 2,271 | 158,1 tok/s (153,6) | 1,999 |
| 8L v3 `compact_308mib` (`b=4`, 307,6 MiB + 15,2 MiB Mode-1.5) | 25.444 MiB (-50 MiB) | 170,4 tok/s (163,7) | 2,280 | 161,9 tok/s (157,3, +2,4%) | 2,149 |
| 8L v3 `litetree6_325mib` (`tree_nodes=6`, 325,1 MiB + 15,2 MiB) | 25.462 MiB (-32 MiB) | 192,7 tok/s (184,0, +7,5%) | 2,532 | 167,6 tok/s (161,7, +6,0%) | 2,285 |

Modo VRAM completa 96 GiB (`--all-vram --slipknot-elastic on`):

| Brazo | Cuerpo activo | `short_med` T=0 (tau, ms/rd) | `short_med` T=1 (tau) | `long_ctx` 16K-48K T=0 (tau) | `long_ctx` T=1 (tau) | Paridad greedy estatica |
|---|---:|---:|---:|---:|---:|---|
| `--no-spec --mtp off` | 0 MiB | 234,5 tok/s (1,000; 4,26 ms) | - | 205,5 tok/s (1,000) | - | Referencia |
| 5L v2 (`b=4`) | 79,0 MiB | 267,1 tok/s (2,239; 8,38 ms) | 223,4 tok/s (2,024) | 205,8 tok/s (1,909) | 184,1 tok/s (1,856) | 5/5 (100%) |
| 8L v3 `sel128_436mib` (`b=4`) | 266,5 MiB | 252,9 tok/s (2,280; 9,01 ms) | 211,2 tok/s (2,080) | 189,0 tok/s (1,899) | 181,8 tok/s (1,988) | 5/5 (100%) |
| 8L v3 `compact_308mib` (`b=4`) | 266,5 MiB | 251,7 tok/s (2,267; 9,00 ms) | 218,1 tok/s (2,127) | 190,5 tok/s (1,912) | 174,3 tok/s (1,878) | 5/5 (100%) |
| 8L v3 `litetree6_325mib` (`tree_nodes=6, b=5`) | 284,0 MiB | 251,8 tok/s (2,552; 10,15 ms) | 215,7 tok/s (2,346) | 193,6 tok/s (2,197) | 167,1 tok/s (2,021) | Arbol opcional |
| 8L v3 `litetree8_325mib` (`tree_nodes=8, b=8`) | 284,0 MiB | 240,9 tok/s (2,673; 11,11 ms) | 198,6 tok/s (2,394) | 181,9 tok/s (2,307) | 168,5 tok/s (2,268) | Arbol opcional |

Metricas adicionales: la cabeza de prefetch alcanza `R@10` de 56,05% (B4) y 53,71% (B5) y `R@16` de 73,22% (B4) y 70,42% (B5); la compuerta Slip-Knot v2 obtiene KLD ALL-10 de 0,095014 frente a 0,102247 estatico y p95 de 0,337301 frente a 0,361048. No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU de referencia en las mediciones: `RTX PRO 6000 96 GB` con arquitectura Blackwell (`sm_120a`, `sm120`). No hay datos publicados para generaciones anteriores.
- Modo `cap24`: presupuesto de VRAM configurable a 24 GiB (`--vram-budget-gb 24 --slipknot-elastic on`), con offload por PCIe de Slab-B y expertos frios. VRAM post-warmup medida entre 25.444 y 25.494 MiB (por encima del presupuesto nominal, incluye asignaciones fijas).
- Modo `--all-vram`: requiere capacidad suficiente para el modelo destino y el cuerpo activo del borrador. Consumo adicional del borrador entre 79,0 MiB (5L v2), 266,5 MiB (`sel128`/`compact`) y 284,0 MiB (`LiteTree-6`/`LiteTree-8`).
- Tamano del repositorio: 79,0 GB, por lo que el almacenamiento debe prever espacio para todo el artefacto.
- Opciones de despliegue documentadas: `wv-serve v2.0.1` con parametros `--vram-budget-gb`, `--slipknot-elastic`, `--all-vram`, `--no-spec`, `--mtp off` y `--max-seq-len`. No se documentan compatible con vLLM, llama.cpp, TGI u Ollama en la informacion disponible.
- Latencia y throughput medidos: 4,26 ms/rd sin decodificacion especulativa, 8,38 ms/rd con 5L v2, 9,00-9,01 ms/rd con 8L v3 `b=4`, 10,15 ms/rd con `LiteTree-6` y 11,11 ms/rd con `LiteTree-8`. Throughput de 234,5 tok/s (greedy, 96 GiB) a 267,1 tok/s (5L v2, 96 GiB) y 192,7 tok/s (`LiteTree-6`, 24 GiB).

## Comparativa con modelos similares

Comparacion de los brazos de borrador y componentes dentro del mismo repositorio, que constituyen las alternativas directas disponibles:

| Componente | Cuerpo en memoria | tau T=0 (`short_med`) | tok/s T=0 (96 GiB) | tok/s T=0 (24 GiB) | Licencia | Estado |
|---|---:|---:|---:|---:|---|---|
| 5L v2 (predeterminado actual) | 79,0 MiB | 2,239 | 267,1 | 179,3 | heredada del modelo base | Promovido como predeterminado en `--all-vram` |
| 8L v3 `compact_308mib` | 266,5 MiB | 2,267 | 251,7 | 170,4 | heredada del modelo base | WIP |
| 8L v3 `litetree6_325mib` | 284,0 MiB | 2,552 | 251,8 | 192,7 | heredada del modelo base | WIP; ganador en 24 GiB |
| 8L v3 `litetree8_325mib` | 284,0 MiB | 2,673 | 240,9 | no medido | heredada del modelo base | WIP; tau maximo |
| Sin borrador (`--no-spec`) | 0 MiB | 1,000 | 234,5 | no medido | no aplica | Referencia |

No se dispone de comparativa con borradores externos ni con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta etiquetado como WIP y el autor no lo ha promovido como predeterminado en el modo VRAM completa: 5L v2 sigue siendo el predeterminado de `--all-vram` porque su cuerpo de 79,0 MiB cabe en la cache L2 de 96 MiB, mientras que el cuerpo de 266,5 MiB de 8L v3 se sirve desde HBM con +0,62 ms/rd.
- Descargas y "me gusta" en Hugging Face son 0 en el momento de la consulta; no hay validacion por parte de terceros en los datos proporcionados.
- Licencia `mistral-5-ecosystem-open-weight-license` con campo `license: other`: las condiciones de uso comercial dependen del texto completo de dicha licencia, no incluido en la informacion disponible. Conviene revisarlo antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue ni un rendimiento concreto por idioma.
- No se han publicado benchmarks de calidad del modelo base en la informacion disponible; los datos publicados miden latencia, `tau`, recall de prefetch y divergencia KL, no precision de tareas. Existe riesgo de alucinacion no cuantificado en esta ficha.
- Las mediciones se han realizado exclusivamente en `RTX PRO 6000 96 GB` con `sm_120a` y `wv-serve v2.0.1`. No hay datos de rendimiento en otras GPU, ni de consumo energetico ni de estabilidad bajo carga prolongada.
- Los resultados de calidad de la compuerta Slip-Knot v2 provienen de una evaluacion ciega de 10 dominios con 6 dominios fuera de distribucion, no de una suite de benchmarks estandar; los sesgos conocidos no se detallan en la informacion proporcionada.
- La paridad greedy estatica solo esta verificada en `short_med` (5/5, 100%); los brazos en arbol (`LiteTree-6`, `LiteTree-8`) figuran como "arbol opcional" sin verificacion de paridad equivalente en las tablas.
- El tamano del repositorio (79,0 GB) y los requisitos de copia de los modelos base (3,01, 2,25 y 1,74 bpw-Weave) implican necesidades de almacenamiento y ancho de banda considerables para reproducir las pruebas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/nemochonk-95b-isowreath-v3-wip
- Modelo base citado: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelos base derivados citados: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave, https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave, https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Checkpoint destino de las mediciones: https://huggingface.co/Grawnch/nemochonk-nano-95b-wv82-351-slipknot-nvfp4-wip
- Repositorio con el borrador predeterminado 5L v2: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel
