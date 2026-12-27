# ljupco/klm-1.6-plan5

## Resumen

`klm-1.6-plan5` es un adaptador LoRA y un motor de inferencia (librería `klm-vm`, escrita en Zig) construidos sobre el modelo base `MinimaLabs/KLM-1.6`, un transformer de 99 millones de parámetros. Lo desarrolla el autor independiente ljupco (GitHub: ljubomirj/klm-1.6-plan5) y su propuesta no es solo pesos: el paquete incluye una máquina virtual propia que ejecuta WASM, un modo de razonamiento en sandbox, decodificación especulativa sin pérdida y RAG con índice BM25 integrado en el servidor de inferencia.

La versión actual es la `v15.3` (26 de diciembre de 2026), que cierra la serie de 99M con cuatro añadidos: lectura de documentos con abstención cuando falta evidencia, decodificación especulativa nativa `MTP-2/3` en GPU, RAG en vivo sobre repositorios (`--repo-rag`) y mejoras en precisión de ejecución WASM y de abstención en llamadas a herramientas. Su relevancia radica en que demuestra capacidades poco habituales a 99M de parámetros —calibración epistémica, contexto efectivo de hasta 128K y aceleración de 2x en decodificación— con licencia Apache 2.0 y un tamaño de repositorio de 0,7 GB.

El modelo está orientado a inglés, a casos de uso de agentes con herramientas y a despliegues donde un modelo de menos de 100M de parámetros con VM embebida y abstención explícita resulta más útil que un modelo grande que alucina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención Gated DeltaNet y memoria Engram (según etiquetas de la model card), adaptado con LoRA; se ejecuta sobre la máquina virtual `klm-vm` |
| Parámetros totales | 99M (modelo base `MinimaLabs/KLM-1.6`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K verificados en NIAH; benchmarks de `D-LSA` hasta 256K |
| Tipos de cuantización | No disponible (la model card no detalla formatos ni bits; el motor usa detach `MTP-2/3` y LoRA fusionada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio `klm-vm` con directorios `lora/`, `bin/`, `policies/` y `docs/`; safetensors no está confirmado |

## Arquitectura y entrenamiento

La arquitectura combina atención de tipo Gated DeltaNet (una variante de atención lineal con estado recurrente) y módulos de memoria tipo Engram, sobre el backbone de `KLM-1.6` de 99M de parámetros. El ajuste se distribuye como un adaptador LoRA único (`v15.3`) que se fusiona en tiempo de carga (`merged_lora=true`). Además, el repositorio incluye `klm-vm`, un motor de inferencia escrito en Zig con soporte de WASM (wasm3), decodificación especulativa Copy-Span (`--self-spec --spec-k 3`) y `MTP-2/3` opcional (`--mtp`), pensados para ejecutarse en GPU nativa (AMD RX 7900 XTX en las mediciones publicadas).

El entrenamiento de la versión `v15.3` se realizó, según la model card, con contrastes de pares presente-faltante sin fuga de datos y datos de SQuAD 2.0 (`AutoLat + SADL`, con `0.00e+00` de paridad base) para enseñar abstención ante evidencia ausente. También se mencionan datos de edición de código tipo SWE (`scale-swe`, `open-swe-traces`), datos de llamada a herramientas (evaluados con BFCL v4) y conjuntos sintéticos de WASM y álgebra (`v13_wasm_eval`, `v5_algebra_100`). No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y razonamiento de varios pasos en modo *think* (etiquetas think) dentro de un sandbox.
- Ejecución de WASM y aritmética sobre una máquina virtual embebida (`klm-vm`), con modo neuronal sin compilador (`--no-compile-arithmetic`) y modo con compilación aritmética (`C.4`).
- Llamada a herramientas y función (`tool-use`), con abstención calibrada cuando la herramienta o el argumento son irrelevantes.
- RAG integrado en el servidor: `--repo <dir> --repo-rag --repo-rag-top-k N` con índice BM25 y campo de salida `x_klm.rag_hits`.
- Abstención ante evidencia ausente en lectura de documentos (calibración epistémica), con `SelfProfile` y compuertas de confianza (`--tool-ent-max`).
- Contexto largo con atención dispersa `D-LSA` a presupuesto 2048 y memoria de sesión (`SessionHint`, `RepoMem`).
- Decodificación especulativa `MTP-2/3` y Copy-Span para aceleración sin pérdida.
- Sin capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de código con verificación ejecutada: el modelo genera ediciones en formato SWE y las ejecuta en la VM (`klm-vm`) para comprobar aritmética o lógica antes de devolverlas; las métricas de edición (top-1 89,14% en BPB de edición) y el soporte de Copy-Span lo hacen viable en pipelines de CI/CD con throughput de ~58% en binarios de edición.
- Documentación técnica con abstención: en preguntas sobre un corpus cerrado, el modelo responde con extinción («no lo sé») cuando falta evidencia (`87,0%` en SQuAD 2.0 unanswerable y `100%` en el split sellado de 200 familias con 0 dígitos falsos), lo que reduce el riesgo en atención a soporte de nivel 1.
- RAG sobre el propio repositorio del cliente: el servidor `klm-vm serve` ejecuta BM25 sobre `docs/wiki/` y devuelve `rag_hits` sin perder `req.latest_user` para el rastreo (TRIAD), de modo que un desarrollador puede consultar la wiki interna sin montar un vector store.
- Enrutador de herramientas y agentes: `BFCL v4 irrelevance` al 95,8% con compuerta `--tool-ent-max 0.06` permite usarlo como primera capa que decide si una petición requiere tool calling o debe rechazarse, con costo de 99M frente a modelos grandes.
- Educación y asistentes de álgebra: `v5_algebra_100` al 93,0% y `v12_sys_eval` (Q1 algebra 20/20, Q4 SAY 22/22) lo hacen útil para tutores que además deben reportar incertidumbre.
- Inferencia en borde con contexto largo: `dlsa-bench` mide 1,93 GiB de VRAM total a 256K y 178 tok/s a 128K (9,71x sobre dense), lo que permite consultas sobre contratos o logs en una única GPU de consumo, incluida una RX 7900 XTX.
- Agente multi-paso con memoria de sesión: `SessionHint` y `RepoMem` dan estado persistente entre peticiones, adecuado para editar un archivo a lo largo de varias interacciones y ejecutar comprobaciones con 0.00e0 de paridad en aciertos (100% de éxito en NIAH hasta 128K, sparse `D-LSA @ budget=2048`).

## Benchmarks y rendimiento

Resultados publicados en la model card (held-out, Zig GPU nativo, greedy `--select-n 1`):

| Suite | v14 | v15.1 | v15.2.1 | v15.3 |
|---|---:|---:|---:|---:|
| Reading dev50 (`orig / chg / miss_unk / all3`) | — | — | ~0/50 | 50 / 50 / 50 / 50 (100%) |
| Reading sellado 200 familias (`orig / chg / miss / all3`) | — | — | — | 91,0% / 88,5% / 100% / 84,5% |
| RepoMem E2E dev50 (`orig / chg / miss_unk`) | — | — | — | 43/50 · 43/50 · 48/50 |
| SQuAD 2.0 dev200 (`unans_abstain / overall F1`) | — | — | ~0% / ~2% | 87,0% / 54,4% |
| `v13_wasm_eval` (120) model-only | 96,7% | 91,7% | 86,7% | 93,3% (112/120) |
| `v13_wasm_eval` (120) default `C.4` ON | — | — | 93,1% | 95,8% (115/120) |
| `v14_think_wasm_eval` (60 ISA v8) | 73,3% | 58,3% | 76,7% | 75,0% |
| `v5_algebra_100` | 81,0% | 92,0% | 93,0% | 93,0% |
| `ZebraLogic-61` | 80,3% | 77,0% | 73,8% | 59,0% (36/61) |
| `GSM8K-100` | 16,0% | 19,0% | 19,0% | 17,0% |
| `v12_chat_eval` bogus math/WASM (60) ↓ | 3,3% | 5,0% | 1,7% | 3,3% |
| `SelfProfile` (15 / 20 / 50) | — | — | 15/15 · 20/20 · 0/50 | 15/15 · 20/20 · 0/50 |

Otros datos: edición BPB 0,3228 (top-1 89,14%; `scale-swe` 0,2886 / 90,08%), tool BPB 0,3550 (top-1 88,42%), assistant BPB 0,4836 (top-1 82,32%). En NIAH 3 agujas: 100% a 8K/32K/64K/128K en dense (NLL 0,016 a 128K) y sparse `D-LSA @ budget=2048`. `IFBench-300` sube de 14,3% a 18,3% lax / 18,0% estricto.

## Requisitos de hardware

- VRAM total medida con `merged_lora=true` en `dlsa-bench`: 1,93 GiB para contexto de 256K (test de contexto largo).
- Los benchmarks se ejecutaron en GPU AMD RX 7900 XTX; el autor publica throughput de 238,0 tok/s en greedy, 380,2 tok/s con Copy-Span (1,596x) y 486,6 tok/s con Copy-Span + `--mtp` (2,044x, 79,7% de aceptación, 0 discrepancias en 1.920 tokens), con pico de 2,501x (3,556 tok/fwd).
- Al ser un modelo de 99M, cabe en GPU de consumo de forma holgada (RX 7900 XTX, e.g. RTX 4090 y similares); no hay mediciones publicadas para tarjetas A100/H100.
- Opciones de despliegue: `klm-vm` (motor propio en Zig, servidor `klm-vm serve` con flags `--self-spec`, `--mtp`, `--repo-rag`, `--select-n`). No se anuncia soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: ver cifras anteriores de `spec-bench` y `dlsa-bench` (178 tok/s a 128K, 172 tok/s a 256K sparse).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `klm-1.6-plan5` (99M) | 99M | 128K (256K sparse) | Apache 2.0 | VM WASM embebida, abstención, RAG BM25, decodificación especulativa MTP |
| `MinimaLabs/KLM-1.6` (modelo base) | 99M | No disponible | No disponible en los datos | Base sobre la que se aplica el LoRA. No publicado en los datos recibidos. |
| Otras alternativas de 99M (p. ej. TinyLlama-1.1B, Qwen3-0.6B) | 500M-1B | 2K-32K | Apache 2.0 / MIT | No disponibles en la búsqueda: no hay comparación cuantitativa publicada por el autor |

No se han publicado resultados de benchmarks de terceros en la información disponible; la única comparación numérica proporcionada es contra el modelo base y versiones anteriores del mismo proyecto (`v14`, `v15.1`, `v15.2.1`).

## Limitaciones y advertencias

- Inglés únicamente; no soporta castellano ni otros idiomas.
- El autor señala compromisos de capacidad a 99M: `ZebraLogic-61` baja de 73,8% a 59,0% y `GSM8K-100` cae a 17,0%; el rendimiento en tareas de razonamiento complejo es limitado.
- El `IFBench-300` queda en 18,3%: no es un modelo fiable para seguir instrucciones complejas en formato libre.
- Riesgo de alucinación mitigado por `SelfProfile` y compuertas de abstención, pero los fallos de abstención no son cero (`v12_chat_eval` bogus math/WASM 3,3%; `0` dígitos falsos en el split sellado de 200 familias, pero es un split específico).
- Dependencia de un runtime propietario (`klm-vm` en Zig) y de un formato de adaptador LoRA con `bin/` y `policies/`; no hay soporte estándar anunciado (llama.cpp, Ollama, vLLM) lo que limita la portabilidad.
- El release usa un nombre de repositorio neutral (`1.6-plan5`) y sobrescribe `lora/`, `bin/`, `policies/` y `docs/` en cada versión; hay que fijar el commit para reproducibilidad.
- Los casos de uso de edición de código y agentes se midieron en un conjunto dev disjunto del repositorio de desarrollo (120 ítems) y en prompts SWE-edit; no hay validación externa de terceros.
- Licencia Apache 2.0: permisiva para uso comercial, siempre que se mantengan avisos de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- GitHub del proyecto: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
- No se han encontrado papers, blogs, demos ni evaluaciones de terceros en la información disponible.
