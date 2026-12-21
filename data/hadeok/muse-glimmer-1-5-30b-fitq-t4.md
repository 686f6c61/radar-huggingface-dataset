# hadeok/Muse-Glimmer-1.5-30B-FITQ-t4

## Resumen

Muse-Glimmer-1.5-30B-FITQ-t4 es un checkpoint cuantizado en formato FITQ 1.0 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario hadeok. Se trata de una cuantizacion post-entrenamiento (PTQ) disenada especificamente para ejecutar un modelo de 30.000 millones de parametros en GPUs de 16 GB de VRAM, algo que el checkpoint original en BF16 no permite. El autor excluye el codificador de vision del modelo base, por lo que el resultado es un modelo solo de texto.

La cuantizacion combina trellis `t4` para las 416 matrices del decodificador (4,002 bits por peso), `plain8` para `lm_head` (8,002 bpw) y `embed_tokens` en BF16 exacto (2,505 GiB) que se mantiene en RAM del host. El resultado son 12,980 GiB de pesos activos en GPU y 15,485 GiB en disco, con un promedio de 4,205 bpw. La ficha es relevante porque documenta una receta de cuantizacion agresiva con metricas de fidelidad frente a BF16 y cifras medidas de rendimiento en una RTX 5080 de 16 GB.

El modelo esta pensado para servir con el runtime `HDLab Lightning`, que reduce el overhead de GPU a 200-350 MiB y permite mantener 39.104 tokens de KV cache en 16 GB. La licencia declarada es Apache 2.0 y el repositorio ocupa 16,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador, derivado de `meta-models/Muse-Glimmer-1.5-30B`; arquitectura interna no detallada) |
| Parametros totales | 30B (segun nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card (se menciona KV cache de 39.104 tokens en 16 GB, no la ventana nominal) |
| Tipos de cuantizacion | FITQ 1.0: trellis `t4` (4,002 bpw) en decodificador, `plain8` (8,002 bpw) en `lm_head`, BF16 exacto en `embed_tokens`; promedio 4,205 bpw |
| Idiomas soportados | No disponible (el set de evaluacion incluye `ja`, `de`, `es`, `pt`; no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`model.fitq`, `TP=1`, unsharded) |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Tamano en disco | 16.626.971.264 bytes (16,627 GB / 15,485 GiB) |
| Pesos activos en GPU | 13,934 GB (12,980 GiB, excluye embedding BF16 en RAM) |
| Tensores / escalas FP16 | 836 tensores / 3.423.552 escalas FP16 finitas |
| Tipos de almacenamiento | `exact:210`, `packed:416 (t4)`, `plain8:1`, `signs:209` |
| SHA-256 | `b5e147251481515fea2a24c575d65c32f2e1707ceebcb0d6ba5c1706651e329c` |
| Verificacion | `fitq verify PASS` (`TP=1`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B de `meta-models/Muse-Glimmer-1.5-30B`. Este repositorio no entrena el modelo: aplica cuantizacion post-entrenamiento FITQ 1.0 sobre los pesos del `language_model`, omitiendo el codificador de vision (`--vision omit`). La receta documentada usa `--single-node`, rotaciones `rot_in=512/4096` y `rot_out=128` en el trunk (1 en `lm_head`), redondeo `onesided`, y un esquema `upstream={form: measured-eta/layer, lam: 0.5, rho: 0.25}`. La calibracion se realizo con 384 secuencias de 2.048 tokens sobre 7 dominios, con 0 re-ejecuciones por truncacion en 52 capas, y `--embedding exact`.

La innovacion tecnica principal es el formato FITQ (trellis quantization con escalas FP16), que comprime el decodificador a 4,002 bpw manteniendo una fidelidad alta frente a BF16. El embedding se conserva en precision exacta BF16 y se aloja en RAM del host (`HDLAB_GLIMMER_HOST_EMBED=1`) para no consumir VRAM. El autor compara esta variante `t4` con el checkpoint QAT INT4 oficial y con una variante `t3` mas compacta (3,053 bpw de media, 10,116 GB activos).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y tareas de dominio STEM, segun los dominios del set de evaluacion (`stem`, `code`, `structured`, `agentic`, `chat`, `multilingual`).
- Generacion de codigo: el dominio `code` del eval muestra KL medio de 0,0142 y top-1 del 97,6%.
- Flujos agente: el dominio `agentic` obtiene top-1 del 98,1% y KL de 0,0066.
- Capacidad multilingue parcial: el eval cubre japones, aleman, espanol y portugues (no coreano).
- No incluye vision: el codificador de vision fue excluido explicitamente.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue de un 30B en GPU de 16 GB: con `HDLab Lightning`, el modelo cabe en una RTX 5080 16 GB (WSL2) manteniendo 39.104 tokens de KV cache, lo que permite servir un modelo de 30B en hardware de consumo o workstation.
- Atencion al cliente conversacional: el pipeline es `text-generation` con tag `conversational` y el dominio `chat` del eval mantiene top-1 del 93,5%, suficiente para conversaciones multi-turno.
- Generacion de codigo asistida: el dominio `code` presenta KL de 0,0142 y delta de perplexidad de -0,18% frente a BF16, lo que lo hace apto para autocompletado y generacion en editores o pipelines.
- Agentes y automatizacion de tareas: el dominio `agentic` es el mas fiel (KL 0,0066, top-1 98,1%, 0 flips de alta confianza), adecuado para flujos de varios pasos.
- Procesamiento estructurado: el dominio `structured` obtiene top-1 del 98,9% y delta de PPL de -0,00%, util para extraccion de datos y generacion de JSON o formatos tabulares.
- Razonamiento STEM: el dominio `stem` mantiene top-1 del 97,4% y KL de 0,0037, apropiado para asistencia tecnica y resolucion de problemas matematicos.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas reproducibles (`fitq eval`) y cifras de rendimiento, util para investigacion sobre compresion de modelos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (`fitq eval`, 24 documentos x 2.048 tokens, 23.893 tokens puntuados, 6 dominios, `activation_route: a8`):

| Metrica | `t4` |
|---|---|
| Forward KL media (`p95` / `p99` / `max`) | 0,0312 (0,0648 / 0,5407 / 10,6582) |
| Forward KL macro (`median` / peor fila) | 0,0248 (0,0056 / 0,2003) |
| Reverse KL media (macro) | 0,0311 (0,0244) |
| Suelo BF16 del profesor (`bs=1` vs `bs=16`) | 0,001214 (`quant/floor = 25,70x`, top-1 99,30%, dPPL -0,03%) |
| Top-1 match (macro por dominio) | 95,91% (96,54%) |
| Top-5 match | 99,67% |
| Flips de alta confianza (`p >= 0,90`) | 0,088% (11 / 12.478) |
| Perplejidad (orig → quant) | 3,252 → 3,253 (+0,05%) |

Desglose por dominio:

| Dominio | Docs | Tokens | KL media | Top-1 | Flips HC | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| `agentic` | 4 | 1.674 | 0,0066 | 98,1% | 0,000% (0) | +0,14% |
| `stem` | 4 | 4.804 | 0,0037 | 97,4% | 0,000% (0) | +0,16% |
| `structured` | 4 | 3.499 | 0,0052 | 98,9% | 0,073% (2) | -0,00% |
| `code` | 4 | 2.546 | 0,0142 | 97,6% | 0,058% (1) | -0,18% |
| `chat` | 4 | 5.072 | 0,0679 | 93,5% | 0,130% (3) | -0,12% |
| `multilingual` | 4 | 6.298 | 0,0504 | 93,9% | 0,233% (5) | +0,21% |

Rendimiento medido con `HDLab Lightning` (`RhtInt8Kv`, `P=16` decode, `P=512` prefill TTFT) en RTX 5080 16 GB (WSL2, `sm_120`):

| Modo | `B=1` | `B=16` | Batch maximo | Prefill `P=512` |
|---|---:|---:|---:|---:|
| `t4` solo objetivo (`NO-DRAFT`) | 52,98 tok/s (18,87 ms) | 802,25 tok/s (50,14 tok/usuario) | `B=32`: 1.370,67 tok/s (42,83 tok/usuario, KV=39.104) | 5.285,1 tok/s (96,88 ms) |

Paridad frente a BF16 con `RhtInt8Kv`: coseno de logits finales 0,99960271, Greedy8 8/8. Control con KV BF16: coseno 0,99961090, Greedy8 8/8, `B=1` 53,92 tok/s, `P=512` 96,38 ms, KV 20.160 tokens.

## Requisitos de hardware

- VRAM: 12,980 GiB de pesos activos en GPU; con el runtime `HDLab Lightning` (200-350 MiB de overhead) cabe en 16 GB con 39.104 tokens de KV cache.
- GPUs soportadas: `sm_80`, `sm_86`, `sm_120`; `sm_89` no probada. Probado en RTX 5080 16 GB bajo WSL2 (14,60 GiB de VRAM utilizable).
- RAM del host: minimo 16 GB, recomendado 32 GB cuando `HDLAB_GLIMMER_HOST_EMBED=1` (embedding BF16 en RAM).
- Opciones de despliegue: `HDLab Lightning` (unico runtime documentado); el formato FITQ no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Decodificacion especulativa: el drafter `DFlash-2` no cabe junto a `t4` en la RTX 5080 bajo WSL2 por la reserva de VRAM de ~1,3 GiB.
- Throughput: 52,98 tok/s con `B=1`, 802,25 tok/s con `B=16`, 1.370,67 tok/s con `B=32`; prefill de 512 tokens en 96,88 ms (5.285,1 tok/s).
- Concurrencia (`n_active=32`): `B=4` 207,43 tok/s (51,86/usuario), `B=8` 409,44 (51,18), `B=12` 619,08 (51,59), `B=16` 802,25 (50,14); datos de `B=24` truncados en la informacion disponible.

## Comparativa con modelos similares

| Variante | Metodo | Decodificador | `lm_head` | Total activo | Embedding |
|---|---|---:|---:|---:|---:|
| Official `INT4` | QAT (fijo) | 12,978 GB (4,126 bpw) | 0,693 GB (4,124 bpw) | 13,671 GB (4,126 bpw) | 0,693 GB (4-bit) |
| FITQ `t4` (este repo) | PTQ | 12,589 GB (4,002 bpw) | 1,345 GB (8,002 bpw) | 13,934 GB (4,205 bpw) | 2,690 GB (BF16, RAM) |
| FITQ `t3` (`embBF16-head4`) | PTQ | 9,443 GB (3,002 bpw) | 0,673 GB (4,002 bpw) | 10,116 GB (3,053 bpw) | 2,690 GB (BF16, RAM) |

No se han publicado en la informacion disponible comparativas de rendimiento (benchmarks de tarea) frente a otros modelos de 30B como Llama, Qwen o Mistral; las unicas cifras son frente a BF16 del propio modelo base y frente a las variantes QAT INT4 y `t3`.

## Limitaciones y advertencias

- El codificador de vision fue excluido: el modelo es solo de texto y no puede procesar imagenes.
- El formato FITQ 1.0 solo es usable con `HDLab Lightning`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere al menos 16 GB de RAM de host (32 GB recomendados) por el embedding BF16 alojado en RAM.
- La decodificacion especulativa con `DFlash-2` no esta disponible en GPUs de 16 GB bajo WSL2.
- La evaluacion de fidelidad es direccional: cada dominio del set de 24 filas tiene menos de 8.192 tokens puntuados.
- La mayor degradacion se concentra en `creative_prose` (KL 0,2003, 3 flips) y en chat multilingue `ja`/`de` (KL 0,1139, 5 flips); el subconjunto de evaluacion no incluye coreano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el delta de perplejidad es minimo (+0,05%), pero no hay evaluaciones de tarea que midan factualidad.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 declarada en los metadatos, heredada del modelo base; no se detallan restricciones adicionales.
- `sm_89` (Ada Lovelace) no ha sido probada; el soporte se limita a `sm_80`, `sm_86` y `sm_120` segun el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-FITQ-t4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Hdlab Lightning: https://github.com/pora1245/hdlab-lightning
