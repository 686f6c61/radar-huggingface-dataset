# ljupco/klm-1.6-plan5-v11

## Resumen

`klm-1.6-plan5-v11` es un adaptador LoRA publicado por el usuario ljupco sobre el modelo base `MinimaLabs/KLM-1.6`, un modelo de lenguaje de 99 millones de parametros orientado a generacion de texto en ingles. El adaptador forma parte del proyecto `klm-1.6-plan5`, que convierte al modelo base en un agente capaz de ejecutar su propia maquina virtual, razonar dentro de un sandbox WebAssembly (wasm3) y reportar de forma calibrada aquello que no sabe, mediante un eje de incertidumbre epistemica denominado Q4.

Aunque el repositorio conserva un nombre neutro respecto a versiones, la model card indica que el adaptador activo es la version v15.1 (fecha 2026-12-08), con entrenamiento agentico sobre edicion de repositorios, contexto nativo de 128K tokens mediante ABF RoPE con escalado log(t), y varios modulos auxiliares: un router D-LSA disperso, un modulo de sugerencias n-gram por sesion, una cabeza MTP desacoplada y politicas de reescritura adaptativa cargadas como modulos WebAssembly.

Su relevancia radica en que demuestra que un modelo de menos de 100M de parametros puede combinarse con un motor de ejecucion externo (el binario `klm-vm`, de 19,5 MB) para obtener capacidades de uso de herramientas, edicion agentica de codigo y contexto largo con un coste de inferencia muy bajo. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion Gated DeltaNet y mecanismo Engram; adaptador LoRA (r=32) sobre el modelo base `MinimaLabs/KLM-1.6` |
| Parametros totales | 99M (modelo base); adaptador LoRA de 7,55M parametros (fichero fusionado de 30 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens nativo (entrenado hasta 131.072); 256K mediante enrutamiento disperso D-LSA |
| Tipos de cuantizacion | Q4 (eje de introspeccion Q4); no se detallan otros formatos en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo base y adaptador LoRA); tokenizer en `tokenizer.json`; binario propietario `klm-vm-linux-x86_64` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con atencion Gated DeltaNet y un componente Engram, segun las etiquetas de la model card. Sobre ese modelo se aplica un adaptador LoRA de rango 32 (7,55M de parametros) que se mantiene separado del base porque las funciones `<VM_LOCAL>`, TRIAD y el eje Q4 de introspeccion operan con el adaptador desactivado. El adaptador v15.1 se entreno con 81,3M de tokens sobre 851 repositorios de entrenamiento con un split de desarrollo de 47 repositorios sin solapamiento (excluyendo 145 filas de SWE-bench), partiendo de `v15-agentic` con un 50% de replay de la version v14. La perdida de edicion en held-out se redujo de 0,62 a 0,36 BPB y la de uso de herramientas de 0,72 a 0,40 BPB.

Entre las innovaciones tecnicas destacan: escalado RoPE ABF con theta=1e7 y factor log(t) para alcanzar 131.072 tokens entrenados de extremo a extremo; enrutamiento disperso D-LSA con un router destilado de 6 capas que acelera el servicio a 128K y 256K; un modulo de sugerencias n-gram por sesion (`--hint`); una cabeza MTP estrictamente desacoplada entrenada sobre estados ocultos congelados (aceptacion de edicion MTP-2 del 39% al 52%); auto-especulacion por copia de spans (`--self-spec`); y politicas de pensamiento y reescritura adaptativa implementadas como modulos WebAssembly de 285 y 313 bytes con fuentes C de 40 lineas. El motor `klm-vm` embebe wasm3 y no requiere dependencias de ejecucion mas alla de glibc.

## Capacidades

- Generacion de texto en ingles con modo de pensamiento por fases (`<VM_THINK>` y temperatura separada para las fases de pensamiento y ejecucion).
- Uso de herramientas y function calling, con telemetria `x_klm` que expone `route`, `quad`, `p_prod`, `used_think`, `think_tokens`, `policy_active`, `rewinds_used` y `sys_calls`.
- Ejecucion de codigo WebAssembly dentro de un sandbox wasm3 gestionado por el propio modelo, con un conjunto de instrucciones ISA v8.
- Razonamiento agentico multietapa para edicion de repositorios y tareas de ingenieria de software.
- Incertidumbre epistemica calibrada: el modelo puede emitir una abstenccion explicita ("no lo se") controlada por el umbral `--idk-thr 0.50` y el umbral `--pprod-min 0.70`.
- Contexto largo nativo de 128K tokens con recuperacion exacta en pruebas NIAH.
- Capacidad de auto-especulacion por copia de spans y decodificacion especulativa con cabeza MTP.
- No dispone de capacidades de vision, audio ni multimodalidad segun la informacion disponible.

## Casos de uso

- Edicion agentica de repositorios: el modelo puede recibir un repositorio y proponer parches de codigo; el entrenamiento repo-disjoint de v15.1 reduce el BPB de edicion a 0,36, lo que permite integrarlo en pipelines de revision automatica de pull requests.
- Agentes de codigo en entornos aislados: al ejecutar WebAssembly en un sandbox wasm3 embebido, el modelo puede probar sus propias soluciones antes de devolverlas, lo que resulta adecuado para tareas donde la ejecucion de codigo no confiable es un riesgo.
- Asistentes con abstenccion calibrada: en dominios regulados o de atencion al cliente, el eje Q4 y el umbral `--idk-thr` permiten que el modelo declare explicitamente cuando no dispone de informacion fiable, reduciendo alucinaciones en produccion.
- Procesamiento de documentos largos: con 128K tokens nativos y recuperacion NIAH del 100% en longitudes de 8K a 128K, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Servicio de bajo coste en hardware modesto: al tener 99M de parametros y un binario de 19,5 MB, puede desplegarse en una sola GPU de consumo o incluso en CPU para tareas de generacion de texto y clasificacion con latencia aceptable.
- Simulacion e introspeccion de politicas: los comandos `simulate` e `introspect` del CLI permiten analizar el comportamiento del modelo y de sus politicas WebAssembly, util para investigacion sobre calibracion y control de agentes.
- Generacion de codigo con autoverificacion: la auto-especulacion por copia de spans y la cabeza MTP aceleran la decodificacion de parches repetitivos, adecuado para tareas de edicion masiva de codigo.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones held-out ejecutadas con el motor nativo Zig en GPU, con decodificacion greedy salvo que se indique lo contrario:

| Suite | v14 | v15.1 |
|---|---:|---:|
| `v14_think_wasm_eval` (60 ISA v8 no vistas) | 73,3% (44/60) | 58,3% (35/60) |
| GSM8K-100 | 16% (18% select-16) | 19% |
| algebra-100 | 81,0% | 92,0% |
| ZebraLogic-61 | 80,3% | 77,0% |
| `v12_sys_eval` Q1 algebra (20) | 20/20 | 20/20 |
| `v12_chat_eval` bogus math/WASM (60) | 3,3% | 5,0% |

En edicion agentica (dev repo-disjoint, 120 items, de v15 a v15.1): edit BPB 0,6189 a 0,3613 (top-1 80,6% a 87,9%), tool BPB 0,7159 a 0,4035 y assistant BPB 0,8323 a 0,5373.

En contexto largo, la recuperacion exacta NIAH (dev, n=4-6 por longitud) paso de 8K 83% a 100%, 32K 67% a 100%, 64K 75% a 100% y 128K 25% a 100%. La velocidad de servicio D-LSA con presupuesto de 2K frente a denso es de 178 tok/s a 128K (9,7x) y 172 tok/s a 256K (22,0x).

La model card advierte que v15.1 sacrifica las familias trascendentales de WASM (pow y trig cayeron a 33% y 30%, mientras popcnt se mantuvo en 85% y exp en 100%) a cambio de edicion agentica y contexto. Las suites `v13_wasm_eval`, IFBench-300, BFCL v4 y MATH-500 no se volvieron a ejecutar para v15.1.

## Requisitos de hardware

- VRAM estimada: el modelo base de 99M de parametros en Q4 ocupa del orden de 50-100 MB de pesos; el entrenamiento a 128K se realizo con 14,0 GiB de GPU pura, aunque la inferencia con D-LSA y presupuesto de 2K reduce sustancialmente el consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para contexto corto; para 128K completo se recomienda una GPU con 16 GB o mas (por ejemplo, RTX 4090, A100 o H100). La model card no especifica modelos concretos de GPU.
- Cabe en GPU de consumo: si, el modelo base y el adaptador caben en GPUs de consumo como la RTX 4090 o inferiores, siempre que se ajuste el contexto.
- Opciones de despliegue: el proyecto incluye su propio motor `klm-vm` con servidor OpenAI/SSE y interfaz web; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: con D-LSA y presupuesto de 2K, 178 tok/s a 128K y 172 tok/s a 256K; la velocidad en contexto corto se mantiene practicamente sin cambios segun la model card. No se publican cifras de latencia absoluta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de la misma categoria (modelos de menos de 100M de parametros con soporte de agentes y contexto largo) en la informacion proporcionada. La model card solo compara v15.1 con versiones anteriores del mismo proyecto (v12, v13, v14). Por tanto, la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Regresion en familias trascendentales de WASM: pow y trig cayeron al 33% y 30% en `v14_think_wasm_eval`; existe un micro-ajuste registrado pero no ejecutado.
- Evaluaciones no repetidas: `v13_wasm_eval`, IFBench-300, BFCL v4 y MATH-500 no se volvieron a ejecutar para v15.1, por lo que su rendimiento actual es desconocido.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: aunque el eje Q4 y el umbral `--idk-thr` mitigan las respuestas inventadas, la evaluacion `v12_chat_eval` de matematicas y WASM falsos solo alcanza el 5,0%, lo que indica que el modelo aun acepta premisas erroneas en una fraccion significativa de casos.
- Dependencia de un motor propietario: la inferencia requiere el binario `klm-vm-linux-x86_64` y no se documenta compatibilidad con runtimes estandar como vLLM o llama.cpp.
- Contexto de 256K solo en modo experimental: la model card indica que 256K es territorio de benchmark D-LSA, no de uso nativo entrenado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `MinimaLabs/KLM-1.6` debe verificarse por separado para confirmar que su licencia es compatible.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta: se trata de un proyecto de investigacion con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v11
- Mirror en Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
