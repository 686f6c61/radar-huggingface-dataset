# ljupco/klm-1.6-plan5-v11

## Resumen

`klm-1.6-plan5` es una adaptación LoRA de `MinimaLabs/KLM-1.6`, un modelo de lenguaje de 99 millones de parámetros orientado a generación de texto en inglés, publicada por el usuario `ljupco`. Su particularidad no está en el tamaño, sino en el entorno de ejecución: el modelo se distribuye junto a `klm-vm`, un motor propio escrito en Zig que ejecuta WASM (mediante wasm3), soporta decodificación especulativa y permite ejecutar recuperación aumentada (RAG) sobre repositorios locales dentro del propio servidor.

La versión actual del repositorio es la `v15.3` (26 de diciembre de 2026), que cierra el ciclo del modelo base de 99M con cuatro añadidos: lectura de documentos con abstención ante evidencia ausente, decodificación especulativa MTP-2/3 sin pérdida, RAG "RepoMem" integrado en `klm-vm serve` y mejoras en WASM neuronal y precisión de abstención de herramientas. El repositorio mantiene un nombre neutro en versión para que la URL sea estable; la versión concreta reside en el nombre del adaptador, en `--model-name` y en la tabla de linaje.

Es relevante ahora porque demuestra que un modelo de menos de 100M de parámetros puede combinar ejecución de código en sandbox, llamada a herramientas con abstención calibrada y contexto largo (hasta 128K en las pruebas NIAH declaradas) con un stack de inferencia propio que alcanza 486,6 tok/s en una RX 7900 XTX. La licencia es Apache 2.0 y el modelo base es `MinimaLabs/KLM-1.6`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated DeltaNet (atención lineal) y mecanismo "engram"; adaptación LoRA sobre `MinimaLabs/KLM-1.6` |
| Parámetros totales | 99M (modelo base `KLM-1.6`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K evaluado en NIAH; `klm-vm dlsa-bench` reporta ejecución a 256K |
| Tipos de cuantización | No disponible (el paquete distribuye adaptador LoRA y binarios; no se detallan formatos cuantizados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA (repositorio de 0,7 GB) más binarios del motor `klm-vm`; no se indica formato de pesos del base (safetensors/GGUF no disponible) |

## Arquitectura y entrenamiento

El modelo base `MinimaLabs/KLM-1.6` es un transformer de 99M de parámetros con capas Gated DeltaNet, un mecanismo de atención lineal que permite escalar la ventana de contexto con coste subcuadrático. Sobre él, `klm-1.6-plan5` aplica un adaptador LoRA entrenado para tres competencias concretas: lectura de documentos con evidencia ("grounded reading"), llamada a herramientas con abstención ante casos irrelevantes y generación de WASM.

El entrenamiento de la parte de lectura se realizó con contrastes emparejados "presente vs. ausente" sin fuga de datos y con pares de SQuAD 2.0, usando `AutoLat + SADL` con paridad base de `0.00e+00`. El adaptador se acompaña de "bolt-ons" emparejados `D-LSA` (atención dispersa para contexto largo) y `MTP-2/3` (predicción multi-token para decodificación especulativa sin pérdida), ambos opt-in. El motor `klm-vm`, escrito en Zig, integra wasm3 para ejecutar WASM generado por el propio modelo, Copy-Span para decodificación especulativa basada en copia de spans, y un modo `--repo-rag` que indexa y recupera pasajes de un directorio local.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el base o en el adaptador.

## Capacidades

- Generación de texto en inglés con ventana de contexto larga (hasta 128K en las pruebas declaradas).
- Lectura de documentos con citación de evidencia y abstención cuando falta información: 100% en las seis métricas de lectura dev50 y 100% de abstención en el split sellado de 200 familias.
- Ejecución de código WASM en sandbox dentro de `klm-vm` (wasm3), con evaluación de aritmética i64 y álgebra.
- Llamada a herramientas (tool use) con abstención calibrada ante herramientas irrelevantes: 87,9% raw y 95,8% con umbral `--tool-ent-max 0.06` en BFCL v4 irrelevance.
- Recuperación aumentada (RAG) integrada en el servidor: `--repo <dir> --repo-rag --repo-rag-top-k N` devuelve `x_klm.rag_hits`.
- Decodificación especulativa MTP-2/3 opt-in (`--mtp`) y Copy-Span (`--self-spec --spec-k 3`).
- "Modo de pensamiento" en sandbox: el modelo puede emitir código WASM que se ejecuta antes de responder (etiquetas think).
- Capacidades multilingües: solo inglés declarado.
- Aritmética y razonamiento lógico de pequeña escala (v5_algebra 93%, ZebraLogic 59%).

## Casos de uso

- Atención al cliente automatizada con abstención fiable: el modelo puede gestionar conversaciones multi-turno y, gracias al entrenamiento con contrastes presente/ausente, declarar "no lo sé" cuando la información no está en el contexto, reduciendo alucinaciones en dominios acotados.
- Generación de código WASM en producción: el modelo emite módulos WASM que `klm-vm` ejecuta en sandbox, lo que permite validar la salida antes de servirla y limitar el impacto de código defectuoso.
- Edición agéntica de repositorios: con 89,14% top-1 en edición de código (BPB 0,3228) sobre un conjunto dev disjunto del repositorio, es adecuado para tareas de edición acotadas en pipelines de CI.
- Asistente de documentación con citas verificables: el modo `--repo-rag` recupera pasajes de un directorio local y el modelo los cita, con 91% de acierto en la variante "original" y 88,5% en "cambiado" del split sellado.
- Enrutador de herramientas (tool router): con 95,8% de abstención en BFCL v4 irrelevance, puede actuar como primera capa que decide si una consulta debe invocar una herramienta o responderse directamente.
- Evaluación de contexto largo en entornos con poca VRAM: 1,93 GiB de VRAM totales a 256K con `D-LSA` y `merged_lora=true`, lo que permite desplegar NIAH o resumen de documentos extensos en GPUs consumer.
- Servidor local de bajo coste: 486,6 tok/s en RX 7900 XTX con Copy-Span + MTP-2/3 lo hace viable para inferencia interactiva en hardware de escritorio.

## Benchmarks y rendimiento

Resultados declarados en la model card (greedy `--select-n 1`, GPU nativa en Zig). Las celdas "—" indican que la versión correspondiente no reporta ese dato.

| Suite | v14 | v15.1 | v15.2.1 | v15.3 |
|---|---:|---:|---:|---:|
| Reading dev50 (orig / chg / miss_unk / all3) | — | — | ~0/50 | 50 / 50 / 50 / 50 (100%) |
| Sealed 200-family Reading (orig / chg / miss / all3) | — | — | — | 91,0% / 88,5% / 100% / 84,5% (0 falsos dígitos) |
| RepoMem E2E dev50 (orig / chg / miss_unk) | — | — | — | 43/50 · 43/50 · 48/50 |
| SQuAD 2.0 dev200 (unans_abstain / overall F1) | — | — | ~0% / ~2% | 87,0% / 54,4% |
| `v13_wasm_eval` (120) model-only | 96,7% | 91,7% | 86,7% (104/120) | 93,3% (112/120) |
| `v13_wasm_eval` (120) default C.4 ON | — | — | 93,3% (112/120) | 95,8% (115/120) |
| `v14_think_wasm_eval` (60, ISA v8 no vista) | 73,3% | 58,3% | 76,7% (46/60) | 75,0% (45/60) |
| `v5_algebra_100` | 81,0% | 92,0% | 93,0% (93/100) | 93,0% (93/100) |
| `ZebraLogic-61` | 80,3% | 77,0% | 73,8% (45/61) | 59,0% (36/61) |
| `GSM8K-100` (greedy) | 16,0% | 19,0% | 19,0% (19/100) | 17,0% (17/100) |
| `v12_sys_eval` Q1 algebra (20) | 20/20 | 20/20 | 20/20 | 20/20 |
| `v12_chat_eval` bogus math/WASM (60) ↓ | 3,3% | 5,0% | 1,7% (1/60) | 3,3% (2/60) |
| `SelfProfile` (15 closed / 20 flips / 50 FP) | — | — | 15/15 · 20/20 · 0/50 | 15/15 · 20/20 · 0/50 |

Resultados adicionales de v15.3:

| Métrica | Valor |
|---|---|
| Edit BPB / top-1 | 0,3228 / 89,14% (scale-swe 0,2886 / 90,08%; open-swe-traces 0,3771 / 87,66%) |
| Tool BPB / top-1 | 0,3550 / 88,42% |
| Assistant BPB / top-1 | 0,4836 / 82,32% |
| MTP-2/3 edit (t+2 / t+3) | 57,37% / 46,32% |
| MTP-2/3 tool (t+2 / t+3) | 58,30% / 48,36% |
| MTP-2/3 assistant (t+2 / t+3) | 52,95% / 43,64% |
| BFCL v4 irrelevance raw / gated | 87,9% / 95,8% (230/240) |
| IFBench-300 loose / strict | 18,3% / 18,0% |
| NIAH 3-agujas (8K / 32K / 64K / 128K) | 100% / 100% / 100% / 100% (denso y D-LSA budget=2048) |
| NLL a 128K (denso) | 0,016 |
| `dlsa-bench` 128K / 256K | 18,3 → 178,0 tok/s (9,71×) / 7,9 → 172,0 tok/s (21,74×) |
| `spec-bench` SWE-edit (20 prompts, 1.920 tok, 0 discrepancias) | 238,0 → 380,2 (1,596×) → 486,6 tok/s (2,044×) |

## Requisitos de hardware

- VRAM estimada: no se publica una tabla de cuantizaciones para el modelo; sí se reporta 1,93 GiB de VRAM totales a 256K con `D-LSA` y `merged_lora=true` en `klm-vm`.
- GPU de referencia declarada: AMD RX 7900 XTX (resultados de `spec-bench` y throughput de contexto largo).
- Cabe en GPU consumer: sí, al menos en RX 7900 XTX con 24 GB; no se especifican mínimos para otras tarjetas.
- Opciones de despliegue: `klm-vm` (motor propio en Zig con wasm3) en modo `serve` y modo CLI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 486,6 tok/s en edición SWE con Copy-Span + MTP-2/3; 178,0 tok/s a 128K y 172,0 tok/s a 256K con `D-LSA` en la misma GPU.
- Latencia: no disponible.
- CPU-only: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. Los únicos datos comparativos son internos: versiones previas del propio adaptador (`v14`, `v15.1`, `v15.2.1`) frente a `v15.3`. Para modelos de 99M de parámetros en inglés con licencia Apache 2.0 no hay datos en la ficha.

## Limitaciones y advertencias

- Capacidad muy limitada por el tamaño (99M): GSM8K 17% y ZebraLogic 59% indican razonamiento matemático y lógico débil frente a modelos de varios miles de millones.
- Solo inglés: no se declara soporte multilingüe ni se han publicado pruebas en otros idiomas.
- Riesgo de alucinación: aunque la abstención es alta en conjuntos controlados (87,0% en SQuAD 2.0), la tasa de respuestas erróneas en dominios fuera de distribución no está evaluada de forma general.
- Advertencia de licencia: Apache 2.0 permite uso comercial, pero el modelo base es propiedad de MinimaLabs y el adaptador se debe verificar frente a las condiciones del base.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta: no hay señales de adopción en la comunidad.
- El modelo depende de `klm-vm` (Zig, wasm3) para ejecutar WASM y RAG; el ecosistema estándar (transformers, vLLM) no está soportado en la información disponible.
- Las mejoras como MTP-2/3 y `--repo-rag` son opt-in; la decodificación especulativa Copy-Span tiene un impacto negativo declarado en WASM crudo fuera de dominio (cae a 1,241×).
- El nombre del repositorio es neutro en versión: las actualizaciones reemplazan `lora/`, `bin/`, `policies/` y `docs/` in situ, por lo que conviene fijar la versión del adaptador para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v11
- Repositorio espejo en Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: `MinimaLabs/KLM-1.6` (no se proporciona URL directa)
