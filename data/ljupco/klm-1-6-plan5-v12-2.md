# ljupco/klm-1.6-plan5-v12.2

## Resumen

`klm-1.6-plan5-v12.2` es un adaptador LoRA publicado por el usuario `ljupco` sobre el modelo base `MinimaLabs/KLM-1.6`, un transformer de 99 millones de parametros orientado a generacion de texto en ingles. El adaptador forma parte de la familia "plan5", cuyo objetivo declarado es convertir un modelo pequeno en un agente capaz de ejecutar su propia maquina virtual (VM) en Zig/WebAssembly, razonar dentro de un sandbox y reportar incertidumbre epistemica calibrada. La libreria asociada es `klm-vm`, un motor propio que integra el modelo, la VM, wasm3 y el servidor OpenAI/SSE.

La relevancia de este modelo radica en su propuesta de eficiencia extrema: con solo 99M de parametros y un adaptador LoRA de ~30 MB, aspira a tareas de tool-use, edicion agentica de codigo y contexto largo (hasta 128K tokens nativos), compitiendo en nichos concretos con modelos mucho mayores. La model card describe la version v15.1 del adaptador como la release "agentic editing + 128K", con entrenamiento repo-disjoint sobre 81,3M de tokens y 851 repositorios, y mejoras en BPB de edicion (0,62 a 0,36) y tool-use (0,72 a 0,40).

La ficha que sigue se basa en la informacion disponible en Hugging Face y en la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet (segun tags), adaptador LoRA sobre base KLM-1.6 |
| Parametros totales | 99M (modelo base); adaptador LoRA r=32 con 7,55M de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K nativos (entrenado end-to-end hasta 131.072 tokens); 256K via D-LSA sparse routing |
| Tipos de cuantizacion | Q4 (mencionado `--q4-thr 1.50`); otras no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo base y adaptador LoRA); binario propio `klm-vm` para inferencia |
| Tamano del repo | 0,5 GB |
| Libreria | klm-vm |
| Modelo base | MinimaLabs/KLM-1.6 |
| Version del adaptador | v15.1 (2026-12-08) |

## Arquitectura y entrenamiento

El modelo base `MinimaLabs/KLM-1.6` es un transformer de 99M de parametros con atencion Gated DeltaNet (segun los tags) y un mecanismo de "engram" (memoria asociativa) referenciado en los ficheros `engram_nk_v8.safetensors`. Sobre el se aplica un adaptador LoRA de rango 32 (7,55M de parametros) que se mantiene separado del base porque las capacidades de introspeccion (`<VM_LOCAL>`, TRIAD, eje Q4) funcionan con el adaptador desactivado.

El entrenamiento de la version v15.1 se describe como "repo-disjoint agentic-SWE": 81,3M de tokens sobre 851 repositorios de entrenamiento con un split de desarrollo de 47 repositorios sin solapamiento (145 filas de SWE-bench excluidas), con un 50% de replay de la version v14. Se reporta un calentamiento desde `v15-agentic`. La longitud de contexto nativa de 128K se entrena con ABF theta=1e7 y escalado RoPE log(t), a 14,0 GiB de VRAM en GPU pura.

Las innovaciones tecnicas destacadas incluyen: un modulo de pistas n-gram por sesion (`--hint`), una cabeza MTP (multi-token prediction) estrictamente desacoplada entrenada sobre estados ocultos congelados (aceptacion de edicion MTP-2 del 39% al 52%), un router D-LSA destilado de 6 capas que mantiene el rendimiento a 128K+ cerca del de contexto corto, y decodificacion especulativa por auto-especulacion de copia (`--self-spec`). El motor `klm-vm` es un binario de 19,5 MB en Zig con wasm3 embebido, sin dependencias de runtime mas alla de glibc.

## Capacidades

- Generacion de texto en ingles con contexto largo nativo de hasta 128K tokens.
- Razonamiento dentro de un sandbox mediante una VM propia (ISA v8) y ejecucion de WebAssembly (wasm3).
- Tool calling y function calling, con telemetria `sys_calls` y politicas de uso de herramientas.
- Edicion agentica de codigo orientada a tareas tipo SWE-bench, con entrenamiento repo-disjoint.
- Modo "thinking" con separacion de fases y temperatura diferenciada (`--think-temp`, `--exec-temp`).
- Calibracion de incertidumbre epistemica: umbrales `--idk-thr`, `--pprod-min`, sonda de humildad (`humility_probe_530k.safetensors`) y perfiles TRIAD/Q4.
- Capacidad de introspeccion (eje Q4) y deteccion de respuestas erroneas en matematicas/WASM.
- Soporte de agentes multi-paso con rewind adaptativo (`--local-rewinds 4`) y politicas WebAssembly intercambiables.
- Busqueda de ficheros en repositorio (Tier-2 RepoMem, `--repo`).
- No se menciona soporte de vision ni audio.

## Casos de uso

- **Edicion agentica de codigo en repositorios**: el modelo puede recibir un repositorio y ejecutar ediciones multi-paso con tool calling y busqueda de ficheros (RepoMem), aprovechando el entrenamiento repo-disjoint y el BPB de edicion de 0,36 en dev. Adecuado para pipelines de parcheo automatizado donde el coste de un modelo grande no se justifica.
- **Asistentes de bajo coste con contexto largo**: con 128K tokens nativos y D-LSA que mantiene 178 tok/s a 128K, puede gestionar conversaciones multi-turno extensas o analisis de documentos largos en entornos con recursos limitados.
- **Ejecucion segura de codigo generado**: la VM sandbox y wasm3 permiten ejecutar codigo generado por el modelo sin exponer el host, util para validacion de expresiones, scripts o logica de negocio en entornos de pruebas.
- **Sistemas que necesitan abstenerse**: la calibracion epistemica (umbral `--idk-thr`, sonda de humildad) permite que el modelo reporte "no lo se" en lugar de alucinar, adecuado para dominios donde una respuesta incorrecta tiene coste alto.
- **Agentes de automatizacion con politicas rewind**: las politicas `adaptive_rewind_policy` y `think_split_policy` permiten reintentar pasos fallidos de una VM, util en agentes que ejecutan tareas con verificacion intermedia.
- **Prototipado en entornos sin GPU dedicada**: al ser un modelo de 99M con cuantizacion Q4, puede desplegarse en CPU o GPU consumer para pruebas de concepto de agentes y tool-use antes de escalar a modelos mayores.
- **Evaluacion de tecnicas de calibracion e introspeccion**: investigadores pueden usar el modelo como banco de pruebas para estudiar incertidumbre epistemica y auto-reporte en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card (held-out, GPU Zig nativa, greedy salvo indicacion):

| Suite | v14 | v15.1 |
|---|---:|---:|
| `v14_think_wasm_eval` (60 ISA v8 no vistas) | 73,3% (44/60) | 58,3% (35/60) |
| GSM8K-100 | 16% (18% select-16) | 19% |
| Algebra-100 | 81,0% | 92,0% |
| ZebraLogic-61 | 80,3% | 77,0% |
| `v12_sys_eval` Q1 algebra (20) | 20/20 | 20/20 |
| `v12_chat_eval` bogus math/WASM (60) | 3,3% | 5,0% |

Edicion agentica (dev repo-disjoint, 120 items): edit BPB 0,6189 -> 0,3613 (top-1 80,6% -> 87,9%), tool BPB 0,7159 -> 0,4035, assistant BPB 0,8323 -> 0,5373.

Contexto largo (NIAH dev, n=4-6 por longitud): recuperacion exact-match 8K 83% -> 100%, 32K 67% -> 100%, 64K 75% -> 100%, 128K 25% -> 100%.

Velocidad D-LSA (presupuesto 2K vs denso): 128K 18 -> 178 tok/s (9,7x), 256K 8 -> 172 tok/s (22,0x).

Nota de la model card: v15.1 sacrifica las familias WASM trascendentes (pow/trig cayeron a 33%/30%; popcnt 85%, exp 100%) a cambio de edicion agentica y contexto. `v13_wasm_eval`, IFBench-300, BFCL v4 y MATH-500 no se re-ejecutaron para v15.1.

## Requisitos de hardware

- **VRAM estimada**: el entrenamiento a 128K se realizo a 14,0 GiB en GPU pura; para inferencia con cuantizacion Q4 el modelo base de 99M ocupa menos de 1 GB, aunque el contexto largo y las estructuras D-LSA/hint incrementan el consumo.
- **GPU recomendadas**: la model card no especifica GPU concretas; el binario `klm-vm-linux-x86_64` usa `--device gpu` con backend Zig nativo. No se detallan modelos como A100, H100 o RTX 4090.
- **GPU consumer**: por tamano (99M, Q4), cabe en cualquier GPU consumer moderna; no se confirma compatibilidad especifica.
- **Despliegue**: motor propio `klm-vm` (subcomandos `serve`, `chat`, `agent`, `simulate`, `introspect`, `dlsa-bench`, `sample --batched`, `parity`); servidor OpenAI/SSE y UI web en el puerto configurado. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: 178 tok/s a 128K y 172 tok/s a 256K con D-LSA (presupuesto 2K) en el bench del autor; velocidad a contexto corto "esencialmente sin cambios".

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. Los unicos puntos de referencia son las versiones anteriores de la misma familia (v12, v13, v14) reportadas en la model card. Como alternativas de la misma categoria (modelos pequenos con tool-use y contexto largo) podrian considerarse modelos de 100M-1B de otros autores, pero no hay datos en la informacion proporcionada para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klm-1.6-plan5-v12.2 | 99M (+ LoRA 7,55M) | 128K nativos | Apache-2.0 | Hugging Face (repo `ljupco/klm-1.6-plan5-v12.2`) |
| KLM-1.6 (base) | 99M | no disponible | no disponible | Hugging Face (`MinimaLabs/KLM-1.6`) |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idioma**: solo ingles; no hay soporte multilingue declarado.
- **Regresion en WASM trascendente**: pow/trig cayeron a 33%/30% en v15.1; la model card reconoce que la correccion (micro-polish) no se ha ejecutado.
- **Rendimiento modesto en matematicas**: GSM8K-100 en 19%; no es un modelo adecuado para razonamiento matematico complejo.
- **Alucinacion**: aunque incorpora calibracion epistemica y umbrales de absteccion, no hay garantia de que el mecanismo funcione en todos los dominios; la evaluacion `v12_chat_eval` bogus math/WASM es del 5,0%.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base `MinimaLabs/KLM-1.6` tiene licencia no disponible en la informacion proporcionada; verificar antes de uso comercial.
- **Dependencia del motor propietario**: la inferencia requiere el binario `klm-vm` (Zig, glibc); no hay soporte confirmado en ecosistemas estandar como transformers, vLLM o llama.cpp.
- **Versionado**: el repositorio mantiene nombre neutro y el adaptador cambia de version en el nombre de fichero; la version v12.2 del ID puede no corresponder a la v15.1 descrita en la model card.
- **Datos no verificados**: varios benchmarks (IFBench-300, BFCL v4, MATH-500) no se re-ejecutaron para v15.1; los resultados de contexto largo provienen de NIAH con n=4-6 por longitud, muestra pequena.
- **Contexto 256K**: solo disponible via D-LSA y sonda de offload a CPU; no es longitud nativa entrenada.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v12.2
- Mirror Hugging Face (plan5): https://huggingface.co/ljupco/klm-1.6-plan5
- GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
