# gabrielpickard/futamura-26b

## Resumen

Futamura-26B es un adaptador LoRA de rango 64 publicado por el usuario gabrielpickard sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Forma parte del proyecto denominado `lm.exe`, cuyo objetivo es entrenar modelos de lenguaje para ejecutar, especializar y optimizar software de codigo abierto y especificaciones en lenguaje natural emitiendo llamadas de efecto secundario causalmente ordenadas (`fs.*`, `http.request`, `db.*`, `env.*`, `kv.*`, `proc.*`, `net.*`, `dom.commit`, `coro.*`) sin invocar un interprete externo en tiempo de inferencia.

El adaptador tiene 26.4B parametros totales, 3.4B activos y 5.4B efectivos, lo que indica que el modelo base emplea una arquitectura de mezcla de expertos (MoE). El entrenamiento se realizado con refuerzo sobre tareas extraidas de repositorios permisivos (MIT, Apache-2.0, BSD, ISC, Zlib) y verificadas semanticamente, incluyendo sintesis de pruebas formales en Lean 4, reparacion de programas con fallos, ejecucion poliglota en mas de 30 lenguajes y optimizacion numerica de kernels.

Su relevancia actual radica en que propone una via alternativa a los agentes basados en herramientas: en lugar de que el modelo emita codigo que un interprete ejecuta, el modelo predice directamente la secuencia de llamadas al sistema y el estado final del mundo. La licencia Apache 2.0 y la disponibilidad publica del adaptador en Hugging Face facilitan su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre `thinkingmachines/Inkling-2-Mini`, con adaptador LoRA de rango 64 (PEFT) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B (5,4B efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio ocupa 17,8 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 acoplado al modelo base `thinkingmachines/Inkling-2-Mini`, de arquitectura MoE con 26,4B parametros totales y 3,4B activos. El adaptador se distribuye como pesos PEFT en formato safetensors, por lo que su uso requiere cargar primero el modelo base. La model card describe un entrenamiento por refuerzo en el que cada tarea se extrae de repositorios de codigo abierto con licencias permisivas y se evalua mediante verificacion semantica: valores de retorno aplanados, cuerpos HTTP en JSON semantico, cabeceras insensibles a mayusculas y coincidencia por orden parcial sobre DAG causal para efectos concurrentes.

El entrenamiento combina varias tecnicas que la model card denomina OPSD (destilacion privilegiada con oraculo de codigo fuente), RL con verificador enmascarado sobre Lean 4, y una estrategia de "Wave-25" con guardas P2 para evitar sobreajuste y especializacion excesiva. El autor indica que el checkpoint final corresponde a la etapa Stage 23f y que se han publicado checkpoints anteriores de las etapas 20c, 19n, 16c, 15 y 14, todos como pesos de muestreo de Tinker. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Sintesis de pruebas formales en Lean 4.37.1 verificadas por el kernel, con resultados reportados de `blind_pass@4` de 31/58 (53,4 %), `direct_1shot` de 21/58 (36,2 %) y `formal_loop` de 20/58 (34,5 %) sobre 58 teoremas retenidos de `miniF2F-test`.
- Ejecucion directa de programas defectuosos, incompletos o con fallos de host (`BugResilienceBench v2`: 12/32 en `direct_exec` sobre las familias A-D, 16/40 global, y 15/32 en `exec_and_patch` nativo).
- Ejecucion poliglota directa en mas de 30 lenguajes (JavaScript, TypeScript, Python, C, C++, Rust, Go, Java, Zig, WASM, Ruby, PHP, Haskell, OCaml, Erlang, Prolog, Forth, Racket, Bash, Perl, Lua, Tcl, AWK, jq, SQL/SQLite, Janet, Nim y Elixir), con una retencion del 87,5 % (21/24) respecto al modelo base.
- Emision de efectos secundarios de sistema operativo, red, base de datos y navegador: `fs.*`, `http.request`, `db.exec`/`db.query`, `env.*`, `kv.*`, `proc.*`, `net.*`, `event.recv`, `dom.commit`, `storage.*` y `worker.*`, respetando dependencias RAW/WAR/WAW.
- Optimizacion numerica y de HPC sobre kernels en C++, Rust, Go y Python, con mejora sobre lineas base zero-shot en 14 de 21 trayectorias `tinker_num` (2DGS/3DGS, EDO, QP, MAP bayesiano, SPICE, IK).
- Proyecciones de Futamura y programa como operador: ejecucion de especificaciones en lenguaje natural sin codigo fuente (`spec_to_exec`), reduccion a pseudocodigo universal (`lm.pseudo/1`), transpilacion entre lenguajes disjuntos e interpretacion y evaluacion parcial (`PromptableSoftwareBench`: 11/36, `psb_17C_single` 6/8, `psb_17D` 4/12).
- Corrutinas reanudables de primera clase: `coro.spawn`, `coro.resume`, `coro.yield` y `coro.fork`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explicita en la documentacion, aunque las llamadas de efecto son por naturaleza invocaciones estructuradas a herramientas.

## Casos de uso

- Reparacion automatica de programas con fallos: el modelo puede predecir directamente la ejecucion correcta de un programa defectuoso y emitir el parche, sin compilar ni ejecutar el codigo original. Es adecuado en pipelines de integracion continua donde el entorno de ejecucion es limitado o inseguro, y porque la evaluacion del autor (`BugResilienceBench v2`) se realizo sobre conjuntos de pruebas multiarchivo de proyectos reales.
- Sintesis de pruebas formales en Lean 4: puede generar demostraciones verificadas por el kernel con un coste medio de 1,60 llamadas RPC al kernel por QED. Resulta util en flujos de verificacion de software critico donde el coste de la comprobacion formal es alto y se busca filtrar candidatos antes de enviarlos al kernel completo.
- Automatizacion de operaciones sobre el sistema de archivos y la red: al emitir llamadas `fs.*`, `proc.*` y `http.request` causalmente ordenadas, puede planificar y ejecutar tareas administrativas multi-paso (copia, transformacion, publicacion) sobre un host POSIX simulado o aislado, sin necesidad de que el modelo escriba scripts intermedios.
- Transpilacion entre lenguajes: el modelo puede traducir programas entre lenguajes disjuntos (por ejemplo Rust a Zig o Haskell a OCaml) emitiendo el codigo destino y verificando su comportamiento mediante ejecucion directa. Es util en migraciones de bases de codigo legacy.
- Optimizacion de kernels numericos: en proyectos con kernels C++ o Rust que requieren ajuste de rendimiento, el modelo puede proponer variantes optimizadas evaluadas contra el binario compilado. La model card reporta mejoras en 14 de 21 trayectorias de `tinker_num`, incluyendo ajuste bayesiano y simulacion SPICE.
- Generacion de especificaciones ejecutables a partir de lenguaje natural: a partir de una descripcion en texto sin codigo fuente, el modelo puede producir la secuencia de llamadas de efecto y el estado final esperado. Aplicable en prototipado rapido de servicios y en documentacion ejecutable de APIs.
- Simulacion de base de datos y consultas: con `db.exec` y `db.query` sobre SQLite, el modelo puede probar y depurar migraciones o consultas complejas, comparando el estado final de la base de datos con el esperado.
- Pruebas de corrutinas y concurrencia: las primitivas `coro.*` permiten modelar ejecuciones concurrentes especulativas, util en la verificacion de bibliotecas asincronas.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint Stage 23f (adaptador LoRA de rango 64):

| Benchmark | Metrica | Resultado |
|---|---|---|
| `Canary Gate v2` | P1 / P2 / P4 / loops | 62,5 % / 91,7 % / 66,7 % / 5,6 % (9/9 PASS) |
| `BugResilienceBench v2` | Direct / Native / Joint | 19/40 / 20/40 / 14/40 |
| `BugResilienceBench v2` (familias A-D) | `direct_exec` / `exec_and_patch` | 12/32 (37,5 %) / 15/32 (46,9 %) |
| `miniF2F-Lean4` | `direct_1shot` | 22/58 |
| `miniF2F-Lean4` | `formal_loop` | 25/58 (43,1 %) |
| `miniF2F-Lean4` | `blind_pass@4` | 31/58 (53,4 %), +6,8 pp frente a Stage 19n |
| Ejecucion poliglota (Wave 30B+34) | Retencion respecto al base | 21/24 (87,5 %) |
| Concurrencia (Stage 6) | Tasa de exito | 58,3 % |
| Numerico (Stage 7+8A) | Tasa de exito | 41,7 % |
| `PromptableSoftwareBench` | Total / `psb_17C_single` / `psb_17D` | 11/36 / 6/8 (75,0 %) / 4/12 (33,3 %) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K. Las cifras anteriores son las reportadas por el autor de la model card y no se han verificando de forma independiente.

## Requisitos de hardware

- VRAM estimada: el adaptador PEFT por si solo ocupa una fraccion del repositorio de 17,8 GB; el modelo base completo en precision de 16 bits necesita del orden de 52-60 GB de VRAM, y la version cuantizada del modelo base a 8 bits del orden de 27-30 GB. Los datos exactos de cuantizacion no estan disponibles en la documentacion.
- GPU recomendadas: para el modelo base completo, NVIDIA A100 80 GB o H100 80 GB; para cuantizacion a 4 o 8 bits, A100 40 GB o multiples RTX 4090.
- GPU de consumo: cabe en una RTX 4090 (24 GB) solo con cuantizacion agresiva del modelo base o ejecutandolo en memoria combinada CPU/GPU; no se dispone de cifras verificadas.
- Opciones de despliegue: PEFT con `transformers` sobre el modelo base; el autor menciona inferencia directa mediante Tinker (GPU cero) en las rutas `tinker://...` publicadas. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles de forma robusta; la model card indica que el checkpoint supera a los anteriores de rango 32 con un tiempo hasta QED aproximadamente 1,8 veces menor en `miniF2F-Lean4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Futamura-26B (adaptador Stage 23f) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face (PEFT) + Tinker | Especializado en ejecucion semantica directa y pruebas formales |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,4B totales / 3,4B activos | no disponible | no disponible | Hugging Face | Modelo base; Futamura-26B se construye sobre el |
| Checkpoints anteriores de `lm.exe` (Stage 20c, 19n, 16c, 15, 14) | 26,4B / 3,4B activos (el Stage 14 es de rango 32) | no disponible | Apache 2.0 | Tinker | Mismo proyecto; el Stage 23f es el checkpoint vigente |

No se dispone de una comparativa con modelos de la competencia (Codex, DeepSeek-Coder, Qwen-Coder u otros) en la informacion proporcionada, y no se pueden dar cifras de rendimiento de terceros.

## Limitaciones y advertencias

- Los benchmarks proceden del autor de la model card y no se han verificado de forma independiente; las cifras de `miniF2F-Lean4` y `BugResilienceBench v2` deben interpretarse con cautela hasta que existan replicaciones externas.
- El modelo esta orientado a un protocolo de efectos especifico (`fs.*`, `http.request`, `db.*`, etc.) definido por el proyecto `lm.exe`; fuera de ese entorno, las emisiones pueden no ser interpretables por herramientas estandar.
- La model card no documenta el conjunto de lenguajes naturales soportados; se desconoce la cobertura de idiomas distintos del ingles.
- La longitud de contexto no se indica, lo que dificulta estimar costes de memoria y el rendimiento en tareas de contexto largo.
- Riesgo de alucinacion de efectos: el modelo puede emitir secuencias de llamadas que parecen plausibles pero no corresponden a una ejecucion valida; se recomienda validar con un entorno sandbox antes de aplicar los efectos.
- Restricciones de licencia: aunque el adaptador se distribuye bajo Apache 2.0, el modelo base `thinkingmachines/Inkling-2-Mini` puede tener una licencia distinta; el uso comercial requiere revisar la licencia del modelo base.
- La limitacion a 9/9 PASS del `Canary Gate v2` es una metrica interna del proyecto; no equivale a una garantia de robustez general.
- Existen multiples checkpoints y rutas de Tinker; si se pretende reproducir los resultados, debe fijarse la ruta exacta `tinker://cae132d7-a0d0-569f-a037-3902932456fd:train:0/sampler_weights/stage17b-rl-final-000002` correspondiente al Stage 23f.
- El repositorio de Hugging Face tiene 137 descargas y 0 "likes" en el momento de redactar esta ficha, lo que refleja una adopcion muy temprana.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gabrielpickard/futamura-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint Tinker (Stage 23f, rango 64): `tinker://cae132d7-a0d0-569f-a037-3902932456fd:train:0/sampler_weights/stage17b-rl-final-000002`
- Checkpoints anteriores de Tinker: `tinker://8a1d48ea-7c6d-5114-8945-08a8df0a3597:train:0/sampler_weights/stage17b-rl-final-000002` (Stage 20c), `tinker://c0e96fff-b6a0-5038-9c02-5d199427d6da:train:0/sampler_weights/stage17-final-000004` (Stage 19n), `tinker://d89cd714-aa1c-515a-897e-0ad3e11a6ccf:train:0/sampler_weights/stage17-final-000028` (Stage 16c), `tinker://b61f60ad-5959-589d-8d1a-f45d7f5fb283:train:0/sampler_weights/stage17-final-000020` (Stage 15), `tinker://a8b2e545-1ffe-561e-a7f4-c077a7db53e1:train:0/sampler_weights/stage17-final-000020` (Stage 14, rango 32)
- Paper, blog, repositorio de codigo o demo del proyecto `lm.exe`: no disponibles en la informacion proporcionada.
