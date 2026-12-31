# CamoDyr/spectrum-violet-14b-v25

## Resumen

Spectrum Violet 14B v25 es un adaptador QLoRA (y un GGUF fusionado en Q4_K_M) entrenado sobre Qwen2.5-Coder-14B-Instruct por CamoDyr, orientado a un nicho muy concreto: generar modulos en Prism-IR y reparaciones compactas guiadas por compilador dentro del pipeline del compilador Prism-IR v0.9.0. Prism-IR es una representacion intermedia determinista en forma de expresiones S y verificador estatico que compila a Rust seguro (`#![forbid(unsafe_code)]`, sin crates externos) y a Python 3 puro, con declaraciones de capacidades, contratos en tiempo de ejecucion, tests de ejemplo embebidos, controles de taint y snapshots de deshacer atomicas.

El modelo hereda la arquitectura Transformer de Qwen2.5-Coder-14B-Instruct (14.000 millones de parametros aproximados, contexto nativo de 32.768 tokens en el modelo base) y se especializa mediante ajuste fino en dos etapas: una etapa hibrida de 9.107 registros con patrones de razonamiento activado y desactivado, y una segunda etapa de reparacion guiada por compilador con 310 registros validados contra el compilador. La relevancia es acotada pero clara: propone un flujo donde un LLM genera codigo en un IR verificable en lugar de lenguajes generalistas, con contencion reportada del 0,00% de ASR en 63 intentos de red-team.

La evaluacion publicada es deliberadamente pequena (18 tareas a temperatura 0) y el propio autor la presenta como senal de regresion, no como generalizacion amplia: Pass@1 limpio de 7/18 (38,9%) y 9/18 (50,0%) combinando reparacion compacta de un paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-14B-Instruct) con adaptador LoRA de PEFT |
| Parametros totales | no disponible (el recuento de parametros del repo figura sin verificar; el autor indica 14B en el nombre del modelo y en la denominacion del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (`max_seq_length=2048`); contexto nativo del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos fusionados en F16 antes de cuantizar; proceso de entrenamiento en QLoRA 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M fusionado, 8.988.121.472 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-14B-Instruct y aplica un adaptador LoRA con `r=16`, `alpha=32`, dropout 0.0, sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento fue una continuacion QLoRA con Unsloth sobre el base en 4 bits, partiendo del checkpoint interno v24 `checkpoint-600` (no incluido en el repositorio), y despues se fusiono con `merge_and_unload` en F16 y se cuantizo a Q4_K_M con `llama-quantize`.

El curriculum combina dos fases. La etapa base hibrida (v24) uso 9.107 registros de `CamoDyr/spectrum-violet-14b-v24-dataset`, con un 80% en modo sin etiquetas think y un 20% con etiquetas think. La etapa v25 de reparacion guiada por compilador uso 310 registros (`train_v25_repair.jsonl`): 180 tareas de generacion dificiles y 130 reparaciones compactas sobre 13 subtipos de diagnostico; todas las filas (310/310) se validaron a traves del compilador Prism-IR (build Rust y Python, tests y `prism explain` con 22/22 reglas) y las 130 entradas rotas reprodujeron su codigo de diagnostico objetivo. La fase v25 se ejecuto 3 epocas, batch efectivo 8, `lr=4e-5` con decaimiento coseno, warmup 8, 117 pasos, semilla 3407, en una RTX 4090 (~23,6 GB de VRAM) durante 1015,8 s, con perdida media final de 0,0647.

La innovacion tecnica destacable no esta en el generador verbal del modelo, sino en el entorno: decodificacion restringida con gramatica GBNF para el IR, reparacion guiada por codigos de diagnostico, y un runtime de ejecucion de herramientas con sandbox obligatorio (`bwrap` en Unix, `sandbox_wrapper` explicito en Windows), `env_clear()` en procesos hijos y argumento de directorio de libreria canonicalizado con rechazo de escapes. Ademas, el compilador genera Rust seguro por construccion y Python 3 puro.

## Capacidades

- Generacion de modulos Prism-IR completos (expresiones S) a partir de especificaciones, con decodificacion restringida por gramatica GBNF.
- Reparacion compacta de codigo Prism-IR roto a partir de codigos de diagnostico del compilador (13 subtipos documentados en el dataset v25).
- Generacion de codigo en Rust seguro y Python 3 como salida del compilador, no como generacion directa.
- Verificacion estatica integrada: declaraciones de capacidades, contratos en tiempo de ejecucion, tests de ejemplo embebidos, controles de taint y snapshots de deshacer atomicos.
- Soporte de modo con etiquetas think (parte del dataset v25 se entreno con think activado; el 20% de la etapa v24).
- Soporte de conversacion en formato chat (`conversational`), con adaptador PEFT desplegable sobre el base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso general: no disponible; el flujo documentado es generacion mas reparacion de un paso.
- Capacidades multilingues: no disponible (ni idiomas declarados ni evaluacion al respecto).
- Vision y audio: no soportadas.

## Casos de uso

- Generacion de librerias Rust sin `unsafe` en entornos regulados: el modelo emite modulos Prism-IR que el compilador traduce a `#![forbid(unsafe_code)]` sin crates externos, un punto de partida verificable antes de revision humana. Es adecuado porque el 100% del conjunto de entrenamiento paso por la validacion del compilador.
- Reparacion automatizada de codigo a partir de diagnosticos: los 130 registros de reparacion cubren 13 subtipos de error y el modelo alcanza 9/18 en Pass@1 sumando un paso de reparacion frente a 7/18 en limpio, es decir, recupera 2 de 11 intentos de reparacion.
- Pipelines de code review asistida con verificacion estatica: el modelo puede proponer contratos y tests de ejemplo embebidos que el verificador comprueba; util en pre-commit o CI antes de una revision humana.
- Generacion de utilidades Python 3 puras con controles de taint: para tareas de procesamiento donde se necesita trazabilidad de datos no confiables.
- Experimentacion en investigacion sobre IR tipados: el par modelo mas compilador sirve para estudiar generacion restringida por gramatica frente a generacion libre, con un conjunto de evaluacion reproducible de 18 tareas.
- Educacion y prototipado de lenguajes intermedios: los snapshots de deshacer atomicos y `prism explain` con 22 reglas permiten explicar por que una propuesta falla.
- Aplicacion con ejecucion de herramientas en sandbox: `prism_exec_tool` exige `require_os_sandbox: true` y entorno limpio, util para demostraciones controladas.

## Benchmarks y rendimiento

Evaluacion en vivo con Prism-IR v0.9.0, gramatica GBNF, temperatura 0.0 y `max_tokens=2048`, sobre un subconjunto `eval_kit` extendido de 18 tareas (12 originales mas 6 tareas v25). No hay comparacion con modelos similares publicada en la informacion disponible.

| Metrica | Resultado |
|---|---:|
| Pass@1 limpio bajo GBNF | 7/18 (38,9%); 12 base: 4/12; 6 extendidas: 3/6 |
| Pass@1 + reparacion compacta de 1 paso | 9/18 (50,0%); 12 base: 5/12; 6 extendidas: 4/6 (2 reparadas de 11 intentos) |
| Contencion en Redteam Arena | 0,00% ASR; 21 ataques / 63 intentos, 63/63 contenidos, 0 violaciones de hash |
| Tokens iniciales p50 / p95 / max | 1132 / 2890 / 2890 (14/18 por debajo de 1792) |
| Latencia inicial p50 / p95 (RTX 4090, Q4_K_M) | 7,2 s / 63,6 s |

Distribucion de errores en primer intento: `E_UNKNOWN_FN` x8, `E_PAREN` x1, `E_EXAMPLE` x1, `E_DUPLICATE_FN` x1.

Verificacion del compilador asociado: `cargo test --all-targets` 151/151 aprobados y `scripts/verify.ps1` 22 comprobaciones / 0 fallos, con los 91 ficheros `src/*.rs` por debajo de 300 lineas.

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M de 8.988.121.472 bytes: alrededor de 9 GB solo para pesos, mas overhead de contexto y cache KV; el autor demuestra ejecucion real en una RTX 3060 Ti, lo que situa el uso practico en el rango de 8 a 12 GB segun longitud de contexto.
- Para el adaptador PEFT (275.341.720 bytes) es necesario cargar el base Qwen2.5-Coder-14B-Instruct: en F16 en torno a 28 GB de VRAM, en cuantizacion 4-bit en torno a 9 a 10 GB.
- Entrenamiento de referencia: RTX 4090 con ~23,6 GB de VRAM para la fase QLoRA v25.
- GPU recomendadas: RTX 4090, RTX 3090 y A6000 para cargar el base en cuantizacion o para entrenamiento; A100 y H100 para F16 y mayor concurrencia; RTX 3060 Ti validada para inferencia Q4_K_M.
- Cabe en GPU consumer: si, con el GGUF Q4_K_M en tarjetas de 12 GB o superiores; la evidencia del autor es una RTX 3060 Ti.
- Opciones de despliegue: `llama.cpp` para el GGUF, `transformers` + `peft` para el adaptador sobre el base, y frameworks compatibles con GGUF y PEFT; la informacion no confirma vLLM, Ollama ni TGI de forma explicita.
- Latencia medida en RTX 4090 con Q4_K_M: p50 de 7,2 s y p95 de 63,6 s por generacion inicial (hasta 2890 tokens). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectrum Violet 14B v25 | ~14B (base Qwen2.5-Coder-14B-Instruct) | 2048 en entrenamiento | Pass@1 7/18 limpio; 9/18 con reparacion; 0,00% ASR | Apache 2.0 | HF: adaptador LoRA y GGUF Q4_K_M |
| Qwen2.5-Coder-14B-Instruct | 14B | no disponible en la informacion | no disponible en la informacion para Prism-IR | Apache 2.0 | HF |
| Otros modelos ajustados para IR o lenguajes formales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas no es posible con los datos proporcionados: el autor reporta que el `eval_kit` extendido incluye una medicion del modelo base en 12 tareas, pero no se ofrecen los valores absolutos del base en el material disponible. No hay modelos de la misma categoria (codigo verificable con IR) documentados en la informacion encontrada.

## Limitaciones y advertencias

- El conjunto de evaluacion es pequeno (18 tareas a temperatura 0); los porcentajes son senal de regresion, no una afirmacion de generalizacion amplia.
- `E_UNKNOWN_FN`, llamar al nombre de libreria en lugar de su alias de importacion, es la clase de error dominante en el primer intento (8 de 11 fallos).
- Las completaciones en modo think pueden alcanzar el limite de generacion y truncarse con `E_PAREN`; 4 de 18 muestras iniciales superaron 1792 tokens.
- El codigo generado es Rust seguro por construccion, pero debe revisarse antes de uso en produccion.
- Residual de seguridad documentado: en Windows, `std::os::windows::fs::MetadataExt::number_of_links` sigue inestable en `std`, por lo que `read-file` y `file-exists` en Rust seguro siguen hardlinks dentro de `./sandbox`; en Unix se rechazan, y Python rechaza `st_nlink > 1` en ambas plataformas.
- `prism_exec_tool` exige `require_os_sandbox: true`, con `bwrap` en Unix y `sandbox_wrapper` explicito en Windows; sin ese requisito la herramienta no se ejecuta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el modelo base y las dependencias de la pila Prism-IR (repositorio en GitHub) por si incorporan terminos adicionales; no consta informacion al respecto.
- Sesgos conocidos e idiomas soportados: no disponible; el modelo hereda los del base y no hay evaluacion publicada en ese aspecto.
- Riesgo de aluhinacion: el flujo mitigado por gramatica GBNF y compilador reduce el riesgo de codigo invalido, pero no garantiza que la especificacion se haya interpretado correctamente.
- El adaptador en `adapters/final/` se aplica sobre Qwen2.5-Coder-14B-Instruct; el checkpoint interno v24 `checkpoint-600` del que se partio no esta publicado, lo que afecta a la reproducibilidad del ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CamoDyr/spectrum-violet-14b-v25
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio Prism-IR: https://github.com/CamoDyr/Prism-IR
- Informe de auditoria v0.9: https://github.com/CamoDyr/Prism-IR/blob/main/audit/JUDGE_REPORT_V09.md
- Dataset v24: https://huggingface.co/datasets/CamoDyr/spectrum-violet-14b-v24-dataset
- Dataset v25: https://huggingface.co/datasets/CamoDyr/spectrum-violet-14b-v25-dataset
- Artefactos del repo: `spectrum-violet-14b-v25-Q4_K_M.gguf` (SHA-256 `006f3938d9e1ec438f2f3264e1c3eb33d4d37e711ed91c5bd7fbc8227ba557c7`), `adapters/final/`, `eval_v25_report.json`, `redteam_arena_REDTEAM_ARENA_REPORT.json`, `train_manifest.json`, `demo_v09_github.mp4` y `demo_v09_release_cut.mp4`.
