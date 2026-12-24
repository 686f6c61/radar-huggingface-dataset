# ljupco/klm-1.6-plan5-v12.2

## Resumen

`ljupco/klm-1.6-plan5-v12.2` es un adaptador LoRA publicado por el usuario ljupco sobre el modelo base `MinimaLabs/KLM-1.6`, un small language model de 99 millones de parametros orientado a generacion de texto en ingles. El adaptador se distribuye junto con un runtime propio denominado `klm-vm`, escrito en Zig, que embebe un interprete wasm3 y expone capacidades de ejecucion de codigo WASM y de llamada a herramientas (tool use) directamente desde el bucle de inferencia.

La propuesta tecnica del proyecto es inusual para su tamano: el modelo combina una arquitectura de atencion de tipo Gated DeltaNet con memoria "engram", soporte de contexto largo mediante atencion dispersa D-LSA y un mecanismo de calibracion de incertidumbre epistemica que le permite emitir etiquetas de control para diferir respuestas cuando no dispone de informacion suficiente. El repositorio emplea un nombre estable de version neutral, de modo que el identificador de la URL no cambia entre releases; la version concreta vive en el nombre del fichero del adaptador y en la tabla de linaje de la model card.

El modelo es relevante ahora porque demuestra que un modelo de menos de 100 millones de parametros puede ejecutar tareas agenticas acotadas (edicion de codigo sobre repositorios, llamadas a herramientas con sintaxis estructurada, evaluacion aritmetica en sandbox) con un consumo de VRAM inferior a 2 GiB, lo que abre la puerta a despliegues en GPU de consumo y en entornos con restricciones fuertes de memoria. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el ecosistema de herramientas asociado (`klm-vm`) es propietario del autor y no forma parte del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion Gated DeltaNet, memoria engram y atencion dispersa D-LSA; runtime `klm-vm` en Zig con wasm3 embebido |
| Parametros totales | 99M (modelo base `MinimaLabs/KLM-1.6`); adaptador LoRA adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K nativo (hasta 256K con atencion dispersa D-LSA) |
| Tipos de cuantizacion | no disponible (los pesos se sirven en safetensors; el runtime no documenta cuantizaciones alternativas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base) + adaptador LoRA + binario `klm-vm` (19 MB) |

## Arquitectura y entrenamiento

El modelo base `MinimaLabs/KLM-1.6` es un transformer de 99M de parametros con atencion Gated DeltaNet, una variante de atencion lineal recurrente que reduce el coste de la ventana larga. Sobre el se aplica un adaptador LoRA entrenado por ljupco que anade capacidades de agente: edicion de codigo sobre repositorios, llamadas a herramientas con sintaxis estructurada, ejecucion de codigo WASM en un sandbox (`<VM_THINK>` / `<VM_WASM>`) y etiquetas de control para gestionar incertidumbre (`<VM_SAY>`, `<VM_BIG>`, `<VM_PRINC>`). La model card menciona una ISA v8 con 152 tokens quirurgicos y un tokenizador propio compartido entre versiones.

El entrenamiento del adaptador descrito en la model card se realizo sobre 71,26M de tokens de un corpus de SWE y replay 50/50, con dos micro-ajustes posteriores de 13,6 minutos en total. El contexto largo se obtiene mediante RoPE con frecuencia base ajustada (`ABF theta=1e7 + log(t)`) y un router D-LSA destilado de 293,6 KB y 6 capas que decide que lecturas de KV realizar, logrando un 64x de reduccion en lecturas lejanas. El proyecto incluye ademas bolt-ons opcionales: `SessionNgramHintBoltOn` (1,05 MB) y `KlmMtpBoltOn` (4,47 MB) para decodificacion especulativa multi-token prediction, sin penalizacion de BPB en `t+1`.

## Capacidades

- Generacion de texto en ingles con contexto nativo de 128K y soporte experimental hasta 256K.
- Razonamiento aritmetico y algebraico de alcance acotado (evaluaciones de algebra y GSM8K).
- Ejecucion de codigo WASM en sandbox mediante las etiquetas `<VM_THINK>` y `<VM_WASM>`, con soporte de familias transcendentales (EXP, LOG, POW, TRIG, POPCNT).
- Tool calling nativo con sintaxis BFCL v4, incluyendo emision de llamadas estructuradas.
- Edicion de codigo agentica sobre repositorios (SWE editing) con metricas de BPB y top-1.
- Calibracion de incertidumbre epistemica: el modelo puede diferir respuestas con etiquetas de control cuando detecta falta de informacion.
- Modo de razonamiento con etiquetas think y control de ejecucion en VM.
- Decodificacion especulativa mediante bolt-on MTP (Multi-Token Prediction).
- No se documenta soporte de vision, audio ni multimodalidad.

## Casos de uso

- Edicion de codigo asistida en repositorios pequenos: el modelo puede recibir un contexto de codigo y emitir parches acotados, con una tasa top-1 del 89,21% en el conjunto de desarrollo repo-disjoint, lo que permite integrarlo en pipelines de revision automatizada o como primer filtro antes de un modelo mayor.
- Ejecucion de calculo aritmetico en sandbox: gracias a las etiquetas `<VM_WASM>` y al interprete wasm3 embebido, el modelo puede delegar operaciones matematicas (transcendentales, algebra) a codigo WASM verificado, reduciendo alucinaciones en calculos.
- Agente de llamadas a herramientas en entornos con memoria limitada: con 99M de parametros y menos de 2 GiB de VRAM, puede servir como agente de tool calling en dispositivos edge o en contenedores pequenos donde no caben modelos de 7B o superiores.
- Atencion al cliente o FAQ con contexto largo: el soporte nativo de 128K y el router D-LSA permiten mantener conversaciones multi-turno con documentos extensos (manuales, politicas) sin reentrenamiento.
- Clasificacion y enrutamiento con abstenccion: la calibracion epistemica y las etiquetas de defer permiten que el modelo rechace consultas fuera de su dominio en lugar de alucinar, util como primera capa en un sistema de triaje.
- Evaluacion de expresiones matematicas y logicas en entornos educativos: las evaluaciones de algebra (92% en `v5_algebra_100`) y ZebraLogic (73,8%) lo hacen adecuado para tutoria basica con verificacion en VM.
- Prototipado de agentes SWE en local: el runtime `klm-vm` se distribuye como binario unico de 19 MB sin dependencias fuera de glibc/libm, lo que simplifica el despliegue en estaciones de trabajo.

## Benchmarks y rendimiento

Los datos siguientes corresponden a la version `v15.2` del adaptador descrita en la model card, evaluada con decodificacion greedy (`--select-n 1`) sobre GPU nativa Zig, salvo que se indique lo contrario. La version `v12.2` del repositorio no publica resultados propios en la informacion disponible.

| Suite | v14 | v15.1 | v15.2 |
|---|---:|---:|---:|
| `v14_think_wasm_eval` (60 ISA v8 no vistas) | 73,3% | 58,3% | 71,7% (43/60) |
| `v13_wasm_eval` (120 ISA v7 no vistas) | 96,7% | 91,7% | 86,7% (104/120) |
| `GSM8K-100` (greedy) | 16,0% | 19,0% | 19,0% (19/100) |
| `v5_algebra_100` | 81,0% | 92,0% | 92,0% (92/100) |
| `ZebraLogic-61` | 80,3% | 77,0% | 73,8% (45/61) |
| `v12_sys_eval` Q1 algebra (20) | 20/20 | 20/20 | 20/20 |
| `v12_chat_eval` bogus math/WASM (60) | 3,3% | 5,0% | 1,7% (1/60) |
| `IFBench-300` (loose / strict) | 12,3% | 19,0% / 14,7% | 13,7% / 13,7% |
| `MATH-500` (single sample greedy) | 4,0% | 1,8% | 4,8% (24/500) |
| `BFCL v4 multiple` (200, AST oficial) | 7,0% | 0,0% | 7,5% (15/200 AST; 156/200 llamadas emitidas) |
| `BFCL v4 irrelevance` (240) | 83,8% | 100,0% (degenerado) | 69,6% (167/240) |

Metricas de edicion agentica (dev repo-disjoint, 120 items):

| Metrica | v15 | v15.1 | v15.2 |
|---|---:|---:|---:|
| Edit BPB | 0,6189 | 0,3613 | 0,3196 (top-1 89,21%) |
| Tool BPB | 0,7159 | 0,4035 | 0,3520 (top-1 88,50%) |
| Assistant BPB | 0,8323 | 0,5373 | 0,4810 (top-1 82,39%) |

Contexto largo (NIAH de 3 agujas, n=6/6/4/4 por longitud): 100% / 100% / 100% / 100% a 8K / 32K / 64K / 128K, tanto en modo denso (0,018 NLL a 128K) como con D-LSA a budget=2048 (0,005 NLL a 128K). El benchmark `klm-vm dlsa-bench` con `merged_lora=true` y 1,93 GiB de VRAM total a 256K reporta 178,6 tok/s a 128K (9,77x respecto a la linea base) y 172,5 tok/s a 256K (21,93x), con velocidad sin cambios a 4K (284,5 -> 284,3 tok/s).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,93 GiB en total para el modelo base mas LoRA fusionado a 256K de contexto, segun el benchmark `dlsa-bench` de la model card.
- GPU recomendadas: el runtime soporta HIP cargado dinamicamente con `--device gpu`, por lo que funciona en GPU AMD con ROCm; la model card no detalla modelos concretos de GPU.
- Cabe en GPU de consumo: si, con menos de 2 GiB de VRAM es compatible con practicamente cualquier GPU consumer con al menos 2 GiB (GTX 1650, RTX 3050, RX 6400 y superiores).
- Opciones de despliegue: binario propio `klm-vm-linux-x86_64` (19 MB, sin dependencias fuera de glibc/libm, wasm3 embebido) con subcomandos `serve` y `dlsa-bench`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 284,3 tok/s a 4K, 178,6 tok/s a 128K y 172,5 tok/s a 256K en la configuracion de benchmark citada (GPU nativa Zig, LoRA fusionado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---:|---:|---|---|---|
| `ljupco/klm-1.6-plan5-v12.2` | 99M | 128K | Apache 2.0 | runtime `klm-vm` propio | Tool use, VM WASM, calibracion epistemica |
| `MinimaLabs/KLM-1.6` | 99M | no disponible | no disponible | safetensors | Modelo base sin adaptador agentico |
| Modelos SLM de ~100M (p. ej. SmolLM-135M) | ~135M | 8K-32K | Apache 2.0 | transformers, llama.cpp, Ollama | Sin VM embebida ni tool use nativo |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | transformers, vLLM, llama.cpp | Mayor capacidad general, mayor VRAM |

La comparativa debe tomarse con cautela: el modelo de este repositorio es un adaptador especializado sobre un base de 99M, no un modelo generalista, por lo que las comparaciones directas con SLM genericos no son equivalentes en tareas. No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta multilingue.
- El rendimiento en matematicas generales es bajo: MATH-500 al 4,8% y GSM8K al 19,0%, muy por debajo de modelos de mayor tamano.
- BFCL v4 multiple alcanza solo el 7,5% en AST oficial, aunque emite 156/200 llamadas; la precision de los argumentos es limitada.
- `BFCL v4 irrelevance` cae al 69,6% en v15.2, lo que indica que el modelo puede aceptar peticiones irrelevantes en lugar de rechazarlas.
- La calibracion epistemica y las etiquetas de defer no eliminan el riesgo de alucinacion; el 1,7% de respuestas matematicas espurias en `v12_chat_eval` es un indicador de que el problema persiste.
- El despliegue depende del binario `klm-vm` del autor, que no es codigo abierto bajo la licencia Apache del modelo; la portabilidad a otros runtimes no esta documentada.
- El repositorio usa un nombre de version neutral y reemplaza `lora/`, `bin/`, `policies/` y `docs/` en cada release, por lo que fijar una version concreta requiere referenciar el commit o el nombre del fichero del adaptador.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al ser un modelo de 99M entrenado sobre corpus tecnicos, es esperable un sesgo hacia dominios de codigo y matematicas.
- La licencia Apache 2.0 permite uso comercial, pero el runtime `klm-vm` y los bolt-ons asociados deben verificarse por separado antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v12.2
- Mirror en Hugging Face (nombre estable): https://huggingface.co/ljupco/klm-1.6-plan5
- Repositorio GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6
