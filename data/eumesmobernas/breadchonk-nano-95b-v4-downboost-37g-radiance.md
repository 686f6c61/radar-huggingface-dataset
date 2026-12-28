# eumesmobernas/Breadchonk-Nano-95B-v4-DownBoost-37G-Radiance

## Resumen

Breadchonk-Nano-95B-v4-DownBoost-37G-Radiance es una cuantizacion asimetrica empaquetada en formato Radiance `.rad` (37,04 GiB) del modelo `chleba/breadchonk-nano-95b` v4.0, a su vez fine-tune de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario eumesmobernas y esta disenada especificamente para ejecutar un modelo MoE de 95B parametros (7B activos) en maquinas con 16 GB de VRAM y 32 GB de RAM DDR5 sin uso de swap.

El recipiente reduce el peso a 37,04 GiB mediante una "Down-Boost asimetrica": 72 pesos densos pasan a INT8 logico, mientras que los 30.673 tensores restantes (36,17 GiB) se copian byte a byte de la version v3.0, incluyendo expertos MoE calibrados con EXPCALIB, MTP-3 acoplado y vision Pixtral en disco. Incluye soporte nativo de KV `i6r` de 512K y una receta de configuracion lista para el servidor Radiance v2.13.0+.

Es relevante porque demuestra que un MoE de 95B puede desplegarse en una GPU de consumo de gama alta (RX 9070 XT) con 32 GB de RAM, alcanzando 0 MiB de swap y una perplejidad OOD de 2,6667 en 7 dominios, a cambio de una degradacion marginal frente al stock `IQ2R-XL` (2,7359).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con atencion Global DSA, expertos compartidos y MTP-3 acoplado; base NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (nominal del modelo base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 512K nativo con KV `i6r` (SDSA) |
| Tipos de cuantizacion | INT8 logico (72 pesos densos), `u3`/`u4` EXPCALIB (ffn_down_exps), `IQ2R-XL` (ffn_gate_up_exps), `u2` MTP-3; KV `i6r`, state-cache `f32` |
| Idiomas soportados | Ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (tag `license:other`) |
| Formato de pesos | Radiance `.rad` (37,13 GiB contenedor; 37,04 GiB pesos) + `.recipe` + `.yaml` |
| Tamano del repo | 39,9 GB |
| Modelo base | chleba/breadchonk-nano-95b, mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es NemoChonk-Nano-95B-A7B-Preview de Mistral, un transformer MoE con 95B parametros totales y 7B activos, atencion Global DSA y expertos compartidos. El fine-tune `chleba/breadchonk-nano-95b` v4.0 parece incorporar un weight soup ortogonal de rango 48 ("JEPA v3 Lossless Rank-48 Orthogonal Weight Soup") sobre un conjunto de datos llamado OpenFrontier-10K. No se dispone de detalles publicos del numero total de tokens de entrenamiento ni de si hubo fases de RLHF o DPO.

La cuantizacion de eumesmobernas es asimetrica: solo 88 tensores BF16 del shard 1 cambiaron entre v3.0 y v4.0 (32 proyecciones de atencion global DSA y 56 matrices de expertos compartidos), y esos se requantizaron a INT8. Los 512 x 28 expertos MoE del shard 2-4 se reutilizan sin cambios respecto a v3.0, y se conservan los expertos calibrados con EXPCALIB (16 de 28 `ffn_down_exps` en `u3`/`u4`), `ffn_gate_up_exps` en `IQ2R-XL`, el MTP-3 en `u2` y la torre de vision Pixtral en disco. El motor de inferencia y cuantizacion es StillDeadcode/Radiance.

## Capacidades

- Generacion de texto en ingles y razonamiento multi-paso, con niveles de esfuerzo configurables (`low`/`high`).
- Generacion de codigo (multi-lenguaje), codigo de sistemas (HIP/C++) e infraestructura Python.
- Tool calling y function calling en formato JSON/diff para flujos agénticos.
- Razonamiento agéntico multi-paso con MTP-3 acoplado y presupuesto de tokens de pensamiento configurable (`thinking-token-budget`).
- Vision por torre Pixtral cargada en disco (`vision-tower-placement: disk`, hasta 4096 parches).
- Contexto largo nativo de 512K con KV `i6r` SDSA.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Inferencia local en GPU de consumo: el contenedor de 37,04 GiB està disenado para RX 9070 XT (16 GB VRAM) con 32 GB de RAM, usando `expert_tiered` y `copyless-residents` para no tocar swap; ideal para developers que quieren ejecutar un MoE de 95B en un unico PC.
- Tareas de codigo agéntico en terminal: el autor reporta 10/15 (66,7%) en Terminal-Bench 2.0 con `reasoning-effort: high`, lo que lo hace util para agentes que compilan, parchean y ejecutan comandos.
- Generacion de codigo en pipelines: soporta tool calling JSON/diff y se puede dirigir a `reasoning-effort: low` para respuestas rapidas (50/50 infra, 45/50 code en `infra-code-v1` en 115,2 s).
- Recuperacion exacta en contexto largo: con KV `i6r` 512K pasa 3/3 en Fieldpost a 350K y 2/3 a 500K, adecuado para analisis de documentos extensos o bases de codigo completas.
- Atencion tecnica y asistencia de chat: temp 1.0, top-p 1.0, min-p 0.005 y budget de 6144 tokens permiten conversaciones multi-turno con razonamiento moderado.
- Analisis de vision local: la torre Pixtral en disco consume 0 B de VRAM y 0 B de RAM ociosa, valido para capturas o imagenes puntuales sin comprometer el presupuesto de memoria.
- Evaluacion comparativa de cuantizaciones: el contenedor incluye KLD frente a profesores nativos MXFP4+FP8, util para investigadores que miden perdida de calidad en cuantizacion de MoE.

## Benchmarks y rendimiento

| Metrica | Stock `danielcherubini` `IQ2R-XL` (34,71 GiB) | `Breadchonk v3.0` 37G (37,04 GiB) | `Breadchonk v4.0` 37G (37,04 GiB) |
|---|---:|---:|---:|
| Swap cargado (512K i6r + vision disco) | 0 MiB | 0 MiB | 0 MiB (13 s carga, ~5,0 GiB RAM libre) |
| Perplejidad OOD (7 dominios, 27.775 pos) | 2,7359 | 2,7076 | 2,6667 |
| KLD media (bf16 KV / i6r 512K KV) | 0,05242 / 0,05275 | 0,04428 / 0,04446 | 0,04627 / 0,04639 vs v3 nativo |
| Sure-position flips (p >= 0,99) | 28 / 13.784 | 25 / 13.784 | 22 / 13.784 |
| `infra-code-v1` (low, T=1.0, 16K) | 100/100 (168,1 s) | 100/100 (163,7 s) | 95/100 en 115,2 s (-29,6%) |
| Fieldpost 512K i6r (350K / 500K) | no disponible | 3/3 / 3/3 | 3/3 (53,6 t/s) / 2/3 (60,6 t/s) |
| Terminal-Bench 2.0 (Pi, high, n=15) | no disponible | 3/9 a low | 10/15 (66,7%) |

Referencia de techo: `danielcherubini` `IQ3R-S` a 49,8 GB obtiene KL media 0,01615 y PPL 2,6476, pero no cabe en 32 GB de RAM.

## Requisitos de hardware

- VRAM recomendada: 16 GB (RX 9070 XT); configuracion `expert_tiered`, `host-pool-mib: 21504`, `host-headroom-mib: 1024`, `embedding-placement: ram`.
- RAM: 32 GB DDR5 minimo, con ~5,0 GiB libres tras 13 s de carga; 0 MiB de swap.
- GPU objetivo: AMD RDNA4 (RX 9070 XT) con ROCm; no se documenta test en NVIDIA aunque el formato Radiance es agnóstico en principio.
- Capacidad: cabe en consumer GPU de 16 GB por la agregacion VRAM + RAM del motor Radiance; en A100/H100 no es el objetivo declarado.
- Despliegue: servidor Radiance v2.13.0+ con YAML incluido (`breadchonk-v4-37g-radiance-512k-i6r.yaml`); no se citan vLLM, llama.cpp ni Ollama porque el formato `.rad` no es GGUF.
- Rendimiento reportado: 53,6 t/s a 350K y 60,6 t/s a 500K en RX 9070 XT; `infra-code-v1` en 115,2 s para 100 items.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL OOD / KLD) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `danielcherubini` IQ2R-XL | 95B MoE (7B activos) | 512K i6r | 2,7359 / 0,05242 | 34,71 GiB | mistral-5-ecosystem | publico |
| `danielcherubini` IQ3R-S | 95B MoE (7B activos) | 512K i6r | 2,6476 / 0,01615 | 49,8 GiB (no cabe en 32 GB RAM) | mistral-5-ecosystem | publico |
| `Breadchonk v3.0` 37G | 95B MoE (7B activos) | 512K i6r | 2,7076 / 0,04428 | 37,04 GiB | mistral-5-ecosystem | publico |
| `Breadchonk v4.0` 37G (este) | 95B MoE (7B activos) | 512K i6r | 2,6667 / 0,04627 | 37,04 GiB | mistral-5-ecosystem | publico |

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` con tag `license:other`: revisar terminos comerciales en `LICENSE.md` antes de uso en produccion.
- Solo ingles; no se reporta multilingue.
- Alucinacion esperable en un modelo base de 95B MoE cuantizado a 2-4 bits; las flips sure-position son 22/13.784, no cero.
- La cuantizacion reduce calidad frente a `IQ3R-S`: PPL 2,6667 vs 2,6476 y KLD 0,04627 vs 0,01615.
- Dependencia fuerte del motor Radiance: no hay pesos GGUF ni safetensors; la portabilidad fuera de Radiance v2.13.0+ no esta garantizada.
- El rendimiento en Terminal-Bench 2.0 cae a 3/9 en `reasoning-effort: low`; las tareas agénticas requieren `high` y presupuesto de 6144 tokens de pensamiento.
- Contexto util verificado hasta 500K con 2/3 aciertos exactos; a 512K podria degradarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay comunidad ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/eumesmobernas/Breadchonk-Nano-95B-v4-DownBoost-37G-Radiance
- Modelo base fine-tune: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion de referencia: https://huggingface.co/danielcherubini/NemoChonk-Nano-95B-A7B-Preview-Radiance
- Motor de inferencia: https://codeberg.org/StillDeadcode/radiance
- Licencia: LICENSE.md en el repo Hugging Face del modelo.
