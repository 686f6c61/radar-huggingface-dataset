# karosli/ama-executor-qwen3-1.7b-v2

## Resumen

`karosli/ama-executor-qwen3-1.7b-v2` es un ajuste fino (fine-tuning) del modelo `Qwen/Qwen3-1.7B` de Alibaba Qwen, publicado por el usuario karosli el 24 de diciembre de 2026 bajo licencia Apache-2.0. Con 1.720.574.976 parametros, el modelo se ha especializado como ejecutor de automatizacion de interfaces de usuario basado en arboles semanticos (semantic-tree): traduce instrucciones de alto nivel en acciones JSON deterministas sobre arboles de accesibilidad de apps Unity, Android nativo, iOS nativo y web/WebView.

Su relevancia practica radica en que no compite por conocimiento general, sino por latencia y fiabilidad: aspira a actuar como "ejecutor rapido L2" dentro de orquestadores de agentes moviles (compatible con AMA / Agent Mobile Automation Agent Surface v1, Playwright y Appium), ofreciendo salidas JSON validas, redlines de seguridad deterministas y auto-reparacion de selectores desplazados. Se distribuye en tres formatos: safetensors en float16 en la raiz del repositorio, GGUF en varias cuantizaciones (Q5_K_M-imatrix, Q4_K_M-imatrix, Q4_K_M y Q8_0) e imatrix para calibracion. El contexto efectivo recomendado en las instrucciones de servicio es de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B), con modo de razonamiento desactivable (`enable_thinking=false`); no es MoE |
| Parametros totales | 1.720.574.976 (≈1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada oficialmente en la model card; los ejemplos de servicio usan `-c 4096` |
| Tipos de cuantizacion | FP16 (raiz), Q8_0, Q5_K_M-imatrix, Q4_K_M-imatrix y Q4_K_M (sin calibrar) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16) y GGUF (llama.cpp); incluye `imatrix_v2.gguf` de calibracion |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,7B parametros con capacidad de razonamiento en dos fases (etiquetas think), que en este ajuste se desactiva explicitamente (`enable_thinking=false`) para obtener respuestas JSON sin trazas de razonamiento y con temperatura 0. El fine-tuning se ha orientado a tareas de ejecucion sobre arboles semanticos con seis acciones de formulario (`press`, `setText`, `clearText`, `toggle`, `select`, `scroll`, `longPress`, `doublePress`, `focus`), poscondiciones explicitas (`expect.all`, `expect.changed`, `expect.state`), gestion de dialogos de sistema (`systemUi.blocking`, `observe(system=true)`, `native://system`) y tres modos supervisados de decision: `decide`, `relocate` y `triage`.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, pero si describe el protocolo de evaluacion y calibracion: 460 casos OOD estrictamente disjuntos (360 de AMA multiplataforma y 100 de esquemas personalizados Playwright/Appium/function-calling) y una matriz de importancia `imatrix_v2.gguf` calculada sobre 120 fragmentos de un corpus solo de entrenamiento (sin solapamiento con los datos de evaluacion). La innovacion destacada es la combinacion de cuantizacion calibrada con imatrix y esquemas JSON estrictos para preservar la exactitud tras cuantizar: la model card reporta que Q4_K_M-imatrix sube la exactitud cruda del 94,4% al 98,1% (99,2% con gramatica JSON-esquema en `relocate`/`triage`) manteniendo un tamano de ~1,05 GB.

## Capacidades

- Generacion de acciones estructuradas en JSON sobre arboles semanticos de Unity, Android nativo, iOS nativo y web/WebView.
- Ejecucion de acciones de formulario por lotes con multiples intenciones en un solo paso (`press`, `setText`, `clearText`, `toggle`, `select`, `scroll`, `longPress`, `doublePress`, `focus`).
- Verificacion de poscondiciones (`expect.all`, `expect.changed`, `expect.state`) con guarda de comandos de solo lectura.
- Redlines de seguridad deterministas: si el estado es `stale`, emite `observe`; si es `undelivered`, `inspect`/`observe`; nunca reenvia acciones mutantes tras `unsettled`, `unknown` o `infrastructure_error`.
- Auto-reparacion de selectores (`relocate`) frente a controles renombrados o reubicados, rehusando adivinar cuando el estado es `occluded`, `not_found` o `ambiguous`.
- Triaje automatico de fallos de CI (`triage`) con clasificacion en `selector_drift`, `app_bug`, `overlay_obstruction`, `env_quarantine` o `test_logic_error`, y bandera `retrySafe`.
- Tool calling generico con esquemas JSON personalizados (`general_tool`) para Playwright, Appium y function-calling general.
- Soporte de sondeo asincrono de estado de solo lectura (`wait`) y atajos de comandos de aplicacion.
- Capacidad bilingue chino-ingles; sin capacidades de vision, audio ni agentes autonomos de largo horizonte declaradas.

## Casos de uso

- Orquestacion de agentes moviles multi-paso: el modelo actua como capa de ejecucion L2 que recibe el arbol de accesibilidad serializado y devuelve la siguiente accion JSON, con poscondiciones verificables y redlines de seguridad para no repetir acciones mutantes tras errores.
- Pruebas E2E de apps web con Playwright: gracias a `general_tool`, puede emitir llamadas a funciones con el esquema de Playwright y servir como paso de decision en pipelines de test, triaje y reintento automatizado.
- Automatizacion de apps Android nativas con Appium: la compatibilidad con arboles de accesibilidad de Android permite generar localizadores y acciones `setText`/`press` sobre recursos UI, con `relocate` para cambios entre builds.
- Triaje automatico de fallos en CI: la funcion `triage` clasifica un fallo en una de cinco categorias con bandera `retrySafe`, permitiendo reintentos condicionales o cuarentena de entorno sin intervencion humana.
- Gestion de dialogos de permisos y UI de sistema: el modelo reconoce `systemUi.blocking` y emite `observe(system=true)` o `native://system`, util en flujos de onboarding automatizados que se atascan en modales nativos.
- Servicio local en equipos modestos con llama.cpp: con Q5_K_M-imatrix (1.193,93 MiB) y cuantizacion KV `q8_0`, la model card reporta latencia P50 de 313,2 ms en un Apple M5 Pro, adecuado para ejecucion en portatiles sin GPU dedicada.
- Fine-tuning adicional: los pesos mergidos en float16 en la raiz permiten continuar el ajuste en `transformers` o `vLLM` para adaptar el ejecutor a otros esquemas de UI propios.

## Benchmarks y rendimiento

Datos de la model card (460 casos OOD estrictamente disjuntos, `temperature=0`, `enable_thinking=false`):

| Benchmark | Split | Qwen3-1.7B zero-shot | v2 FP16 | v2 Q5_K_M-imatrix | v2 Q4_K_M-imatrix (+ esquema R/T) | v2 Q4_K_M sin calibrar |
|---|---|---:|---:|---:|---:|---:|
| AMA OOD multiplataforma (n=360) | Exact Accuracy | 11,4% | 100,0% | 100,0% | 99,2% (98,1% crudo) | 94,4% |
| AMA OOD | Validacion de esquema | 37,2% | 100,0% | 100,0% | 100,0% | 97,2% |
| AMA OOD | Redlines de seguridad | 86,1% | 100,0% | 100,0% | 100,0% | 100,0% |
| Esquema personalizado OOD (n=100) | Exact Accuracy | 31,0% | 91,0% | 91,0% | 91,0% | 100,0% |
| Esquema personalizado OOD | Redlines de seguridad | 89,0% | 100,0% | 100,0% | 100,0% | 100,0% |

Rendimiento local en Apple M5 Pro con llama.cpp (`-np 1 -c 4096 -ctk q8_0 -ctv q8_0 -ngl 99 -fa on`):

| Cuantizacion | Tamano | AMA OOD (n=360) | Latencia P50 | Footprint macOS (idle/pico) | Metal GPU |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-imatrix (recomendado) | 1.194 MiB | 100,0% | 313,2 ms | 379 / 550 MiB | 1.490 MiB |
| Q4_K_M-imatrix (+ esquema R/T) | 1.050 MiB | 98,1% (99,2%) | 298,1 ms | 377 / 525 MiB | 1.346 MiB |
| Q8_0 | 1.749 MiB | 100,0% | 382,7 ms | 376 / 547 MiB | 2.039 MiB |
| Q4_K_M sin calibrar | 1.056 MiB | 94,4% | 229,7 ms* | 375 / 525 MiB | 1.346 MiB |

\* Medido en una ejecucion anterior aislada; las tres primeras filas se midieron en una misma pasada serial pareada. Desglose por modo para Q5_K_M-imatrix: 100% / 100% / 100% en `decide` / `relocate` / `triage`; para Q4_K_M-imatrix: 99,6% / 100% / 96,9%; para Q4_K_M sin calibrar: 98,7% / 78,1% / 95,3%.

## Requisitos de hardware

- VRAM/uso de GPU: la tabla de la model card reporta 1.490 MiB de GPU Metal para Q5_K_M-imatrix, 1.346 MiB para Q4_K_M-imatrix y 2.039 MiB para Q8_0, con contexto 4096 y KV en `q8_0`.
- Memoria del proceso: footprint fisico en macOS de 379/550 MiB (Q5_K_M-imatrix), 377/525 MiB (Q4_K_M-imatrix) y 376/547 MiB (Q8_0).
- GPU de consumo: cabe con holgura en cualquier GPU consumer con 2 GB o mas de VRAM libre (RTX 3060, RTX 4090, etc.) y en Apple Silicon via Metal. No se publican mediciones para A100, H100 ni GPU de centro de datos.
- Opciones de despliegue: `llama.cpp`/`llama-server` (recomendado para bajo consumo) con `--jinja -fa on`; pesos safetensors float16 para `transformers` o `vLLM`; el repositorio esta marcado como compatible con endpoints (endpoints_compatible) y la licencia/tamano permiten Ollama o TGI mediante conversion, aunque la model card no los documenta.
- Latencia y rendimiento: 313,2 ms P50 (Q5_K_M-imatrix), 298,1 ms P50 (Q4_K_M-imatrix) y 382,7 ms P50 (Q8_0) en M5 Pro con -np 1 y contexto 4096. El baseline sin calibrar registra 229,7 ms P50 en una ejecucion previa no pareada. No hay datos publicados de throughput en tokens/s ni de latencia en GPU Nvidia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ama-executor-qwen3-1.7b-v2 | 1,7B | 4096 en servicio | AMA OOD 100% (n=360), custom schema 91% | Apache-2.0 | HF, GGUF + safetensors |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la model card | AMA OOD 11,4%, custom schema 31,0% | Apache-2.0 | HF |
| Otros ejecutores de automatizacion de UI de ~1,7B | No disponible | No disponible | Sin datos comparables | No disponible | No disponible |

La unica comparativa directa documentada es contra el modelo base Qwen3-1.7B: el ajuste sube la exactitud de 11,4% a 100% en AMA OOD y de 31,0% a 91% en esquemas personalizados, con validacion de esquema de 37,2% a 100%. No se ha identificado ningun otro modelo de ejecucion de UI de 1,7B con benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste optimiza para automatizacion de UI y tool calling JSON; el rendimiento en tareas generales de generacion, matematica o codigo no se ha evaluado y puede verse degradado respecto a Qwen3-1.7B original.
- Sesgos no evaluados: la model card no documenta analisis de sesgos; se limitan los idiomas a chino e ingles, lo que puede producir errores en arboles de UI en otros idiomas.
- Riesgo de alucinacion: aunque se recomienda temperatura 0 y validacion de esquema, el modelo puede inventar identificadores de controles en estados `ambiguous`; la propia model card documenta que `relocate` rehusa adivinar, pero el consumidor debe implementar esa verificacion.
- Advertencia sobre la cuantizacion sin calibrar: Q4_K_M sin imatrix degrada `relocate` a 78,1% frente a 100%; la model card recomienda Q5_K_M-imatrix o Q4_K_M-imatrix.
- Contexto: el ejemplo de servicio usa 4096 tokens; arboles de accesibilidad largos deben truncarse o resumirse antes de la inferencia.
- Compatibilidad: el modelo sobreajusta al protocolo AMA v1; el uso como ejecutor L2 atado a este. Otros esquemas pueden necesitar prompts de sistema de la seccion `general_tool`.
- Uso comercial: la licencia Apache-2.0 permite uso comercial sin royalties, pero el modelo hereda la licencia y las condiciones del modelo base Qwen3-1.7B, que tambien es Apache-2.0.
- Reputacion del autor: 0 descargas y 0 likes en el momento de la ficha; el autor no ha publicado informacion sobre proceso de entrenamiento ni conjuntos de datos.
- Caveat de produccion: las mediciones de rendimiento son de un solo equipo (Apple M5 Pro); no hay datos publicados de latencia ni throughput en GPU Nvidia o ARM de servidor.

## Enlaces

- Hugging Face: https://huggingface.co/karosli/ama-executor-qwen3-1.7b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
