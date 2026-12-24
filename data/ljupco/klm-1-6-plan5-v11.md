# ljupco/klm-1.6-plan5-v11

## Resumen

`klm-1.6-plan5-v11` es un adaptador LoRA sobre el modelo base `MinimaLabs/KLM-1.6`, un modelo de lenguaje pequeno de 99 millones de parametros desarrollado por el usuario `ljupco`. El adaptador anade capacidades agenticas sobre ese modelo base: edicion de codigo en repositorios, llamadas a herramientas nativas (tool calling), razonamiento dentro de una maquina virtual WASM integrada, y una capa de calibracion de incertidumbre epistemica que permite al modelo declarar explicitamente cuando no sabe algo.

El modelo esta disenado para ejecutarse en un runtime propio llamado `klm-vm`, escrito en Zig, que incrusta `wasm3` y carga el adaptador junto con bolt-ons (hint de n-gramas, decodificacion especulativa MTP y un router D-LSA para contexto largo). Segun la model card, el adaptador vigente es `v15.2` (fecha 2026-12-18), aunque el repositorio mantiene un nombre version-neutral; la version vive en el nombre del fichero del adaptador, en `--model-name` y en la tabla de linaje.

La relevancia de este modelo radica en su enfoque poco convencional: un modelo de 99M parametros que ejecuta su propia VM en sandbox, emite llamadas a herramientas nativas y reporta incertidumbre calibrada, con soporte declarado de contexto nativo de 128K mediante attention de tipo gated DeltaNet y un router disperso D-LSA. El repositorio ocupa 0.6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet y atencion con ABF (`θ=1e7 + log(t)`); runtime `klm-vm` con VM WASM incrustada (`wasm3`) |
| Parametros totales | 99M (modelo base `MinimaLabs/KLM-1.6`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K nativo (declarado); benchmarks NIAH hasta 128K y 256K con router D-LSA |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base) + adaptador LoRA + bolt-ons binarios (`.bin`/`.safetensors` no especificado) |
| Libreria | `klm-vm` |
| Tamano del repositorio | 0.6 GB |
| Modelo base | `MinimaLabs/KLM-1.6` |
| Version del adaptador | `v15.2` (2026-12-18) |
| ISA de la VM | ISA v8 (152 tokens quirurgicos) |
| Binario `klm-vm` | 19 MB, `linux-x86_64`, sin dependencias mas alla de glibc/libm, `wasm3` incrustado, HIP cargado dinamicamente para GPU |

## Arquitectura y entrenamiento

El modelo base `MinimaLabs/KLM-1.6` es un transformer de 99M de parametros con atencion de tipo Gated DeltaNet, segun las etiquetas de la model card. Sobre el se aplica un adaptador LoRA (`lora/`) que anade un conjunto de capacidades: edicion de codigo agentica, tool calling nativo segun el formato BFCL, razonamiento dentro de una VM WASM con instrucciones ISA v8 (152 tokens dedicados), y una capa de "engram" para memoria de contexto largo. El runtime `klm-vm` carga el modelo base, el adaptador y varios bolt-ons: un `SessionNgramHintBoltOn` (1.05 MB), un `KlmMtpBoltOn` de decodificacion especulativa (4.47 MB) y un router D-LSA de 6 capas (293.6 KB) para atencion dispersa en contexto largo.

El entrenamiento del adaptador `v15.2` se realizo sobre 71.26M tokens procedentes de `v8` mas dos micro-ajustes dirigidos (13.6 minutos en total), segun la model card. El corpus de edicion agentica se reconstruyo con un replay 50/50 limpio y un corpus SWE, corrigiendo bugs de "special-token shattering" y de shingles de 64 caracteres que afectaban a ejecuciones previas. No se especifica el uso de RLHF o DPO en la informacion disponible.

La innovacion tecnica mas destacable es el uso de una VM WASM incrustada (`wasm3`) que permite al modelo emitir codigo ejecutable en sandbox mediante etiquetas especiales (etiquetas think y etiquetas VM), asi como un mecanismo de "guards" epistemicos que hace que el modelo emita `<VM_BIG>` o `<VM_SAY>` cuando detecta incertidumbre o consultas fuera de su dominio. La decodificacion especulativa MTP (multi-token prediction) se implementa como bolt-on separado con coste `t+1` nulo declarado.

## Capacidades

- Generacion de texto en ingles con contexto nativo de hasta 128K tokens.
- Razonamiento dentro de una VM WASM en sandbox mediante etiquetas VM dedicadas (ISA v8, 152 tokens quirurgicos).
- Tool calling nativo segun el formato BFCL v4, con emision de llamadas en formato AST.
- Edicion de codigo agentica en repositorios (SWE editing), con resultados declarados de 89.21% top-1 en edit BPB sobre dev repo-disjoint.
- Razonamiento matematico y algebraico (GSM8K, MATH-500, algebra).
- Calibracion de incertidumbre epistemica: el modelo puede declarar explicitamente que no sabe (`<VM_BIG>` defer, `<VM_SAY>`).
- Capacidades de chat con guards que reducen la generacion de matematicas o WASM espurias (1.7% en `v12_chat_eval`).
- Razonamiento multi-paso con tool calling y agentes.
- Decodificacion especulativa MTP como bolt-on opcional.
- Atencion dispersa D-LSA para contexto largo (hasta 256K con rendimiento 21.93x a 256K segun la model card).
- Soporte multilingue limitado al ingles (`en`).

## Casos de uso

- Edicion de codigo en repositorios: el adaptador esta entrenado especificamente para editar codigo en repositorios con un corpus SWE, alcanzando 89.21% top-1 en edit BPB sobre dev repo-disjoint; se usaria integrado en pipelines de revision o generacion de parches asistida.
- Agentes de automatizacion con tool calling: el modelo emite llamadas nativas en formato BFCL v4 (88.50% top-1 en tool BPB), lo que permite integrarlo en flujos donde el modelo decide que herramienta invocar y con que argumentos.
- Razonamiento matematico en sandbox: el modelo ejecuta codigo WASM para calculos trascendentales (EXP 100%, LOG 100%, POW 77.8%, TRIG 40.0%, POPCNT 85.0% en la suite `v14_think_wasm_eval`), util para tareas donde se requiere verificacion numerica sin salir del runtime.
- Asistentes con contexto largo: con 128K nativos y NIAH 100% a 8K/32K/64K/128K, el modelo sirve para consultas sobre documentos extensos o historiales de conversacion largos, siempre en ingles.
- Sistemas que requieren abstenerse ante incertidumbre: la capa de calibracion epistemica (`<VM_BIG>` defer, 69.6% en BFCL irrelevance) permite construir asistentes que declaren no saber en lugar de alucinar, util en entornos regulados o de soporte.
- Despliegue en entornos con recursos limitados: al ser un modelo de 99M con runtime de 19 MB y sin dependencias mas alla de glibc/libm, puede ejecutarse en contenedores pequenos o en CPU/GPU de gama baja, con 1.93 GiB de VRAM total a 256K segun la model card.
- Generacion de codigo con verificacion en VM: el modelo puede emitir codigo WASM que se ejecuta en sandbox para validar resultados antes de devolver la respuesta, adecuado para tareas de calculo o transformacion de datos.
- Evaluacion de agentes en entornos de investigacion: por su tamano reducido y su runtime reproducible, es adecuado como banco de pruebas para estudiar tool calling, calibracion y razonamiento en VM.

## Benchmarks y rendimiento

Datos declarados en la model card (held-out, Zig GPU nativo, greedy `--select-n 1` salvo indicacion):

| Suite | v14 | v15.1 | v15.2 |
|---|---:|---:|---:|
| `v14_think_wasm_eval` (60 ISA v8 no vistas) | 73.3% (44/60) | 58.3% (35/60) | 71.7% (43/60) |
| `v13_wasm_eval` (120 ISA v7 no vistas) | 96.7% (116/120) | 91.7% (110/120) | 86.7% (104/120) |
| `GSM8K-100` (greedy) | 16.0% (18% n=16) | 19.0% | 19.0% (19/100) |
| `v5_algebra_100` | 81.0% | 92.0% | 92.0% (92/100) |
| `ZebraLogic-61` | 80.3% | 77.0% | 73.8% (45/61) |
| `v12_sys_eval` Q1 algebra (20) | 20/20 | 20/20 | 20/20 |
| `v12_chat_eval` bogus math/WASM (60) | 3.3% | 5.0% | 1.7% (1/60) |
| `IFBench-300` (loose / strict) | 12.3% | 19.0% / 14.7% | 13.7% / 13.7% |
| `MATH-500` (single sample greedy) | 4.0% (n=16 maj) | 1.8% (9/500) | 4.8% (24/500) |
| `BFCL v4 multiple` (200, AST oficial) | 7.0% | 0.0% (0 calls) | 7.5% (15/200 AST; 156/200 calls emitidas) |
| `BFCL v4 irrelevance` (240) | 83.8% | 100.0% (degenerado) | 69.6% (167/240 refusal no degenerado) |

Edicion agentica (dev repo-disjoint, 120 items, `v15` warm -> `v15.1` -> `v15.2`):

| Metrica | v15 | v15.1 | v15.2 |
|---|---:|---:|---:|
| edit BPB | 0.6189 | 0.3613 | 0.3196 (top-1 89.21%; `scale-swe` 0.2864 / 90.12%; `open-swe-traces` 0.3722 / 87.77%) |
| tool BPB | 0.7159 | 0.4035 | 0.3520 (top-1 88.50%) |
| assistant BPB | 0.8323 | 0.5373 | 0.4810 (top-1 82.39%) |
| MTP edit (t+2 / t+3) | no disponible | no disponible | 53.87% / 45.75% |
| MTP tool (t+2 / t+3) | no disponible | no disponible | 55.08% / 47.58% |
| MTP assistant (t+2 / t+3) | no disponible | no disponible | 50.09% / 42.83% |

Contexto largo (3-needle dev NIAH, `n=6/6/4/4` por longitud): 100% / 100% / 100% / 100% a 8K / 32K / 64K / 128K, tanto denso (0.018 NLL a 128K) como disperso con D-LSA a `budget=2048` (0.005 NLL a 128K). `klm-vm dlsa-bench` (`merged_lora=true`, 1.93 GiB VRAM total a 256K): 128K de 18.3 a 178.6 tok/s (9.77x); 256K de 7.9 a 172.5 tok/s (21.93x); 4K sin cambios (284.5 -> 284.3 tok/s).

## Requisitos de hardware

- VRAM estimada: 1.93 GiB en total a 256K con `merged_lora=true` y D-LSA, segun `klm-vm dlsa-bench`; para 4K el consumo es menor (no se especifica el valor exacto).
- GPU recomendadas: la model card menciona `--device gpu` con HIP cargado dinamicamente (entorno AMD ROCm) y un binario `klm-vm-linux-x86_64`; no se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano de 99M parametros y los 1.93 GiB declarados a 256K, aunque no se indica que tarjetas concretas se han probado.
- Opciones de despliegue: `klm-vm` (servidor HTTP con `serve --device gpu --port 8089`), con soporte de `wasm3` incrustado; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 284.3 tok/s a 4K, 178.6 tok/s a 128K y 172.5 tok/s a 256K con D-LSA activado (segun la model card).
- Requisitos del runtime: `klm-vm` 19 MB, sin dependencias mas alla de glibc/libm; requiere el modelo base `MinimaLabs/KLM-1.6`, el adaptador y los bolt-ons.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoria en la informacion disponible. Los modelos de 99M de parametros con runtime propio y VM WASM incrustada no tienen equivalentes claros en el ecosistema abierto. Como referencia de categoria (modelos pequenos de 100M-1B para tool calling y agentes), se podrian considerar alternativas como Qwen2.5-0.5B o SmolLM2-135M, pero no se dispone de datos comparativos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `klm-1.6-plan5-v11` (adaptador sobre KLM-1.6) | 99M | 128K nativo (256K con D-LSA) | Apache 2.0 | Hugging Face + GitHub |
| Alternativas de categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: la model card reporta tasas reducidas de matematicas o WASM espurias (1.7% en `v12_chat_eval`), pero los benchmarks de razonamiento general son bajos (GSM8K 19.0%, MATH-500 4.8%, IFBench 13.7%), lo que indica capacidad limitada en tareas fuera de su dominio entrenado.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (`en`); no hay soporte multilingue declarado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveat importante para produccion: el modelo depende de un runtime propietario (`klm-vm`) y de bolt-ons binarios; el adaptador se actualiza en el mismo repositorio con nombre version-neutral, por lo que la version debe fijarse explicitamente en `--model-name` y en el nombre del fichero del adaptador para reproducibilidad.
- El modelo base `MinimaLabs/KLM-1.6` debe descargarse por separado; el repositorio `ljupco/klm-1.6-plan5-v11` solo contiene el adaptador y los artefactos asociados.
- Los resultados de benchmarks son autoinformados por el autor en la model card; no se ha verificado de forma independiente.
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta, lo que sugiere un proyecto reciente y poco adoptado.
- La model card indica que el contenido citado es material de referencia del autor y no debe interpretarse como instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v11
- Espejo en Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- Repositorio GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
