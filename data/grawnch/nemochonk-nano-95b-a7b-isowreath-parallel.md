# Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel

## Resumen

NemoChonk-Nano-95B-A7B-IsoWreath-Parallel (`SWZ4_G32`) es un drafter especulativo de bloques paralelos por difusion enmascarada que el autor, Grawnch, entrena sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` y su variante cuantizada `Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave`. No es un modelo de lenguaje autonomo: es un componente auxiliar que propone tokens candidatos en paralelo para que el modelo objetivo los verifique en una sola pasada, acelerando la decodificacion sin alterar la distribucion final del modelo grande.

El drafter se entrena 100% on-policy con 52,23 millones de tokens (40,53 M de completions) repartidos entre razonamiento matematico, codigo Python/Rust/TypeScript, llamadas a herramientas BYOB/JSON y prosa multilingue. Su cuerpo activo ocupa 79,02 MiB en L2 (102,75 MiB empaquetados en `SWZ4_G32`), lo que lo hace 7,4 veces mas pequeno que el drafter de referencia TensorFold DFlash2 (764 MiB), y anade un reranker `CandidateSelector` de 128 dimensiones basado en programacion dinamica de Bellman que practicamente no consume VRAM.

La relevancia practica es directa: en una GPU Blackwell (`RTX PRO 6000 96 GB`, `sm_120a`) el sistema pasa de 204,8-214,9 tok/s sin especulacion a 281,4-286,4 tok/s con el drafter y el selector, con paridad bit-exacta 5/5 frente a la decodificacion sin especulacion. El repositorio incluye solo los artefactos del drafter (0,5 GB), no los pesos del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusion por bloques paralelos en 1 pasada (`5l_d2048_ff3072`): 5 capas, `d=2048`, 16 cabezas Q / 4 KV con `head_dim=128`, MLP de 2 matrices `ReLU^2` con `I=3072` y 73,85% de esparsidad exacta de ceros, atencion bidireccional de bloque + `conv4` causal agrupada dinamica |
| Parametros totales | No disponible (el autor publica tamanos en MiB, no conteo de parametros) |
| Parametros activos | No disponible (no es un MoE; es un drafter denso de 5 capas) |
| Longitud de contexto | No disponible explicitamente; el drafter opera por bloques con `b_draft=4` y verifica contra el trunk del modelo objetivo |
| Tipos de cuantizacion | `SWZ4_G32` (4 bits con grupo de 32) con QAT cooldown; el modelo objetivo asociado usa `SWZ4`/`SWZ8` |
| Idiomas soportados | No disponibles como lista cerrada; el entrenamiento incluye prosa multilingue |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `safetensors` (`isowreath_par_swz4.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El drafter es un modelo de difusion enmascarada por bloques que genera `b_draft=4` tokens candidatos en una sola pasada paralela, en lugar de autoregresivamente. Combina atencion bidireccional dentro del bloque con una convolucion causal agrupada `conv4` y embeddings de mascara posicional aprendidos (`pos_mask_emb`). Recibe 5 taps `next_attn_rmsnorm` del modelo objetivo en las capas `[0, 10, 19, 29, 39]`, lo que le permite condicionar la propuesta sobre representaciones intermedias del trunk. El MLP usa activacion `ReLU^2` con dos matrices y alcanza un 73,85% de ceros exactos, lo que explica el bajo coste en memoria.

El entrenamiento es 100% on-policy sobre 52,23 M tokens (40,53 M de completions) con la funcion de perdida `A4_hyb_nomrg`: Smooth-TVD + KL + Prefix-Survival, seguida de un cooldown de QAT para `SWZ4_G32`. El vocabulario de salida se restringe a una shortlist de Tekken v15 ordenada por frecuencia de corpus, de 64K entradas (99,17% de cobertura OOD en held-out) o 32K (96,64%), mientras que el trunk del modelo objetivo verifica cada ronda contra el `lm_head` completo de 262.144 entradas en `SWZ8`, garantizando paridad de distribucion sin deriva. El `CandidateSelector` es un reranker condicional de cadena con `dp_mode=1` y `T=1.0`, con coste inferior a 0,02 ms y 0 MiB de VRAM si se carga en UVA de host fijada (128 MiB en HBM3e si se prefiere).

## Capacidades

- Generacion especulativa de tokens en paralelo (bloques de 4) para acelerar la decodificacion del modelo objetivo.
- Reranking de cadenas candidatas mediante programacion dinamica de Bellman y selector condicional a `T=1.0`.
- Entrenado especificamente en dominios de razonamiento (`[THINK]`), codigo Python/Rust/TypeScript, llamadas a herramientas BYOB/JSON (`[TOOL_CALLS]`) y prosa multilingue.
- Compatibilidad zero-shot verificada con `Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave`, ademas del modelo base `1.74bpw-Weave`.
- Auto-descubrimiento sin configuracion en `wv_runtime >= v1.5.39`: el drafter va empaquetado en `isowreath_par/` dentro de los repos `1.74bpw-Weave` y `2.25bpw-Weave`.
- No soporta tool calling ni agentes por si mismo: esas capacidades pertenecen al modelo objetivo que verifica sus propuestas.

## Casos de uso

- Servido de inferencia de baja latencia con `wv-serve`: el drafter se carga automaticamente con `b_draft=4` y eleva el throughput del modelo objetivo de ~210 tok/s a ~281-286 tok/s en Blackwell, sin cambios en el pipeline del servidor.
- Despliegue en GPUs con VRAM ajustada: al ocupar 79 MiB de cuerpo activo en L2 frente a los 764 MiB del drafter de referencia, libera mas de 680 MiB de VRAM para el modelo objetivo o para mayor batch.
- Generacion de codigo en produccion: el entrenamiento incluye Python, Rust y TypeScript, y los benchmarks reportan 379-419 tok/s (T=0) y 446-533 tok/s (T=1) en el dominio BYOB `[TOOL_CALLS]`, adecuado para pipelines de autocompletado y agentes de codigo.
- Razonamiento matematico interactivo: el dominio `[THINK]` alcanza 349 tok/s (T=0) y 369 tok/s (T=1), util en asistentes de resolucion de problemas con cadenas de razonamiento largas.
- Verificacion exacta en entornos regulados: la paridad bit-exacta 5/5 frente a `--no-spec` permite acelerar sin cambiar la salida del modelo, requisito habitual en auditoria de sistemas generativos.
- Integracion en servidores BYOB headless: el smoke gate E2E con `byob-cli.exe --headless` esta verificado, por lo que encaja en backends de tool calling automatizados.
- Evaluacion comparativa de drafters: los artefactos `bench_g4_5l.json`, `parity_proof_5l.json` y `train_summary.json` permiten reproducir la comparativa frente a MTP nativo y TensorFold DFlash2.

## Benchmarks y rendimiento

Medidos en `RTX PRO 6000 96 GB` (`sm_120a`) sobre `Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave`, suite de 5 dominios en servidor en vivo:

| Metodo | Cuerpo activo | Media T=0.0 | Media T=1.0 | Draft ms | Held-out B=8 T0 / T1 |
|---|---:|---:|---:|---:|---:|
| `--no-spec` (40L CUDA Graph) | 0 MiB | 204,8-214,9 tok/s | — | 0,00 ms | 1,000 / 1,000 |
| `--mtp on` (MTP nativo depth-3) | integrado | 258,8 tok/s | 245,5 tok/s | — | — |
| TensorFold DFlash2 (`SWZ4`, `b=4`) | 764 MiB | 234,0 tok/s | 232,2 tok/s | 0,96 ms | 2,356 / 2,131 |
| TensorFold DFlash2 (`SWZ4`, `adapt`) | 764 MiB | 240,0 tok/s | 246,2 tok/s | 0,95 ms | 2,356 / 2,131 |
| IsoWreath-Parallel 5L (`compact_102mib`, `b=4`) | 79,0 MiB | 277,8 tok/s | 276,6 tok/s | 0,60 ms | 2,921 / 2,699 |
| IsoWreath-Parallel 5L + Selector (`64K`, `b=4`) | 79,0 MiB | 281,4 (284,1 en paridad 5/5) tok/s | 286,4 tok/s | 0,62-0,64 ms | 2,992 / 2,899 |

Picos por dominio con `1.74bpw-Weave`: `[THINK]` 349 tok/s (T=0) / 369 tok/s (T=1); BYOB `[TOOL_CALLS]` 379-419 tok/s (T=0) / 446-533 tok/s (T=1). Compatibilidad zero-shot con `2.25bpw-Weave`: 248,1 tok/s (T=0, `adapt8`, `think=343`) y 237,6 tok/s (T=1, `b=4`, `think=320`), frente a 218,3 tok/s sin especulacion. Paridad de recarga `SWZ4`: caida de -0,0016 en B8 T0 y 0,0000 en B8 T1. Prueba de paridad greedy bit-exacta: 5/5 coincidencias de 256 tokens a 284,1 tok/s (`b=4`, draft 0,64 ms, verify 7,50 ms, taps 0,05 ms).

## Requisitos de hardware

- VRAM del drafter: 79,02 MiB de cuerpo activo en L2 (102,75 MiB empaquetados en `SWZ4_G32`); el `CandidateSelector` usa 0 MiB de VRAM con pinned-host-UVA o 128 MiB en HBM3e.
- GPU objetivo de los benchmarks: NVIDIA Blackwell `RTX PRO 6000 96 GB` con `sm_120a`; el autor reporta compilacion sin spills ni PTX en el rango `sm_75..sm_120a`.
- El requisito dominante de VRAM lo marca el modelo objetivo `NemoChonk-Nano-95B-A7B` (95B totales, 7B activos), no el drafter; no se publica el desglose exacto de VRAM del objetivo.
- Opciones de despliegue: `wv-serve` con `wv_runtime >= v1.5.39` (auto-descubrimiento del drafter) y `byob-cli.exe --headless` para tool calling; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia del drafter: 0,60-0,64 ms por ronda de 4 tokens; verificacion en el trunk: 7,50 ms; extraccion de taps: 0,05 ms.
- Throughput resultante: hasta 286,4 tok/s de media y 533 tok/s en el pico del dominio `[TOOL_CALLS]` a T=1.
- Verificacion de robustez: 0 errores y 0 hazards en `memcheck` (B=4/8), `synccheck`, `initcheck` y `racecheck` con `compute-sanitizer`.

## Comparativa con modelos similares

| Drafter | Cuerpo activo | Throughput T=0 (media) | Throughput T=1 (media) | Draft ms | Licencia |
|---|---:|---:|---:|---:|---|
| IsoWreath-Parallel 5L + Selector | 79,0 MiB | 281,4 tok/s | 286,4 tok/s | 0,62-0,64 | mistral-5-ecosystem-open-weight-license |
| IsoWreath-Parallel 5L compact | 79,0 MiB | 277,8 tok/s | 276,6 tok/s | 0,60 | mistral-5-ecosystem-open-weight-license |
| TensorFold DFlash2 (`SWZ4`) | 764 MiB | 234,0-240,0 tok/s | 232,2-246,2 tok/s | 0,95-0,96 | no disponible |
| MTP nativo depth-3 | integrado | 258,8 tok/s | 245,5 tok/s | — | la del modelo objetivo |
| Sin especulacion (`--no-spec`) | 0 MiB | 204,8-214,9 tok/s | — | 0,00 | — |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el trunk `NemoChonk-Nano-95B-A7B` (`1.74bpw-Weave` o `2.25bpw-Weave`) y el runtime `wv_runtime >= v1.5.39`; sin ellos no genera texto util.
- Los benchmarks estan medidos unicamente en Blackwell `RTX PRO 6000 96 GB` (`sm_120a`); el rendimiento en otras GPU no esta publicado.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones del ecosistema Mistral 5; hay que revisar sus terminos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-20: es un artefacto muy reciente y sin validacion externa.
- La shortlist de 64K cubre el 99,17% del vocabulario OOD en held-out; el 0,83% restante depende de la verificacion contra el `lm_head` completo de 262.144 entradas, por lo que el ahorro no es gratis en terminos de logica de verificacion.
- La variante `32K` baja la cobertura OOD a 96,64% a cambio de 0,52 ms de draft.
- No se publican datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad; el entrenamiento se centra en dominios tecnicos (razonamiento, codigo, tool calls) y prosa multilingue sin detalle de composicion.
- El selector depende de `dp_mode=1` y `T=1.0`; otros valores de temperatura no estan cubiertos por los benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel
- Modelo base cuantizado: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
- Variante compatible zero-shot: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
- Modelo base original: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (referenciado en la model card, sin URL directa proporcionada)
