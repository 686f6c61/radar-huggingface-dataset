# nakranivaibhav/Inkling-2-Mini-opencode-rl

## Resumen

Inkling-2-Mini-opencode-rl es un adaptador LoRA de rango 32 (checkpoint `step-00100`) sobre el modelo base multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario nakranivaibhav. El adaptador se ha entrenado mediante aprendizaje por refuerzo (GRPO) directamente dentro del entorno de agente OpenCode, con el objetivo de mejorar el comportamiento del modelo en tareas de ingeniería de software agéntica: resolución de issues reales, edición multiarchivo y ejecución de trayectorias de herramientas más cortas y limpias.

El problema que aborda es la ineficiencia y baja tasa de éxito de los agentes de código en benchmarks exigentes como SWE-bench Pro y DeepSWE. Según la model card, el adaptador eleva SWE-bench Pro Hard de 37,3% a 48,0% (+10,8 puntos) y DeepSWE v1.1 de 3,5% a 9,3% (2,6x), reduciendo además el consumo de tokens entre un 11% y un 21% en las tareas resueltas.

Es relevante porque demuestra que es posible realizar RL agéntico con presupuesto cero de GPU (usando el tier gratuito Tinker de Thinking Machines más una instancia CPU para sandboxes Docker), y porque publica un pipeline de decontaminación a nivel de repositorio y verificación en vivo con Docker. El repositorio ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal del modelo base Inkling-2-Mini |
| Parametros totales | no disponible (el adaptador LoRA tiene r=32; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | 64k tokens en entrenamiento y evaluacion (segun la model card) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible (el pipeline es image-text-to-text; el entrenamiento cubre codigo en Python, Go, Rust, TypeScript y JavaScript) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un modelo multimodal con pipeline image-text-to-text. El entrenamiento se ejecuto integramente dentro de OpenCode y utilizo el tier gratuito Tinker de Thinking Machines, complementado con una instancia CPU spot para los sandboxes Docker offline. Se realizaron 100 pasos de RL con una tasa de aprendizaje con annealing de 4e-5 a 2e-5 en los pasos 81-100.

El dataset de entrenamiento se construyo con estrictas garantias de calidad: 2.571 tareas limpias en 1.372 repositorios (1.182 Python, 500 Go, 330 Rust, 328 TypeScript, 231 JavaScript), tras eliminar 477 tareas con solapamiento con los 154 repositorios de benchmark (incluyendo renombrados y forks resueltos via API de GitHub). Solo se seleccionaron tareas cuyo parche gold modifica al menos 2 ficheros fuente y 50 lineas, excluyendo tests, documentacion y lockfiles. Cada tarea fue verificada con Docker en vivo y filtrada por flakiness, entornos rotos y fuga de tests. Durante el RL se muestreo un mix equilibrado por lenguaje (40% Python, 25% Go, 15% TypeScript, 10% JavaScript, 10% Rust) con cooldowns tras all-pass y all-fail, cubriendo el 89,8% de las tareas unicas.

## Capacidades

- Generacion de codigo y resolucion de issues reales en repositorios Python, Go, Rust, TypeScript y JavaScript.
- Edicion multiarchivo coordinada, orientada a parches que tocan dos o mas ficheros fuente.
- Uso de herramientas (tool calling) dentro del harness de OpenCode, incluyendo compilacion, ejecucion de tests y comandos de shell.
- Razonamiento agéntico multi-paso con trayectorias mas cortas: menos llamadas, menos tokens y menos compactaciones de contexto.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text).
- Reduccion de paradas por limite de turnos con diff vacio (empty-diff stalls): de 32,4% a 27,5% en Pro Hard y de 64,6% a 49,1% en DeepSWE.
- Mejora en la tasa de finalizacion de tool calls: los errores de parseo por truncamiento bajan un 41% en DeepSWE.

## Casos de uso

- Resolucion automatica de issues en CI/CD: el adaptador puede recibir un issue de GitHub y proponer un parche multiarchivo verificado contra la suite de tests, con una tasa de exito del 65,2% en SWE-bench Verified bajo OpenCode.
- Agente de mantenimiento de repositorios Python: con 1.182 tareas de entrenamiento en Python, es adecuado para refactorizaciones que tocan varios modulos y requieren ejecutar tests intermedios.
- Migraciones y correcciones en Go: el adaptador mejora de 15/40 a 20/40 en tareas Go de SWE-bench Pro Hard, por lo que encaja en pipelines de servicios backend escritos en Go.
- Reparacion de codigo frontend TypeScript/JavaScript: util para tareas de build, tipado y parches multiarchivo en proyectos JS/TS, aunque el rendimiento en TypeScript sigue siendo limitado (0/2 en Pro Hard).
- Automatizacion de tareas de research en Rust: adecuado para tareas de compilacion y ajuste de crates, con margen de mejora (0/10 a 1/10 en DeepSWE segun la model card).
- Evaluacion y benchmarking de agentes: sirve como referencia reproducible para comparar harnesses (OpenCode 1.19.6) y estrategias de RL agéntico con presupuesto cero de GPU.
- Reduccion de coste de inferencia agéntica: al recortar un 10-19% las llamadas y un 17-35% el wall time, es util en entornos donde el coste por tarea y la latencia importan.

## Benchmarks y rendimiento

Resultados publicados en la model card (2 semillas por tarea, 64k de contexto, OpenCode 1.19.6, 80 turnos):

| Benchmark | Base | Adaptador (step-100) | Ganancia | Tokens de salida |
|---|---:|---:|---:|---:|
| SWE-bench Pro (hard, 51 tareas) | 37,3% | 48,0% | +10,8 pts | -21% (35,9k a 28,5k) |
| DeepSWE v1.1 (113 tareas) | 3,5% | 9,3% | +5,8 pts (2,6x) | -11% (56,3k a 49,9k) |
| SWE-bench Verified (500 tareas) | 64,4% | 65,2% | +0,8 pts | -20% (9,6k a 7,7k) |

Desglose adicional por lenguaje en SWE-bench Pro Hard (base a step-100): Go 15/40 a 20/40, JavaScript 9/20 a 13/20, Python 14/40 a 16/40, TypeScript 0/2. En DeepSWE por lenguaje (base a step-80 a step-100): Go 0/68 a 2/68 a 8/68, TypeScript 4/70 a 8/70 a 7/70, Python 2/68 a 8/68 a 6/68, JavaScript 1/10 a 0/10 a 0/10, Rust 1/10 a 1/10 a 0/10.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; el adaptador LoRA ocupa 1,5 GB en disco y se carga sobre el modelo base, por lo que la VRAM depende del tamano y cuantizacion de este.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento se realizo en el tier gratuito Tinker de Thinking Machines, sin GPU propia.
- Cabida en GPU de consumo: no disponible; depende del modelo base Inkling-2-Mini.
- Opciones de despliegue: el adaptador es compatible con PEFT y puede cargarse sobre el modelo base en frameworks que soporten LoRA (vLLM, TGI o transformers con PEFT); el harness de evaluacion es OpenCode 1.19.6.
- Latencia y throughput: no disponible como cifra absoluta; la model card reporta reducciones relativas de wall time del 17-35% y de llamadas del 10-19% frente al modelo base en tareas resueltas por ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-opencode-rl (este) | LoRA r=32 sobre Inkling-2-Mini | 64k | 65,2% | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 64,4% | no disponible | Hugging Face |
| harness-hub/Inkling-2-Mini-opencode-adapted | LoRA sobre Inkling-2-Mini | 131k (evaluacion) | no disponible (Pro Hard 47,1% base) | no disponible | Hugging Face |

La model card senala que la comparacion con `harness-hub/Inkling-2-Mini-opencode-adapted` no es directa: aquel uso 131k de contexto y 100 turnos con 4x B300 y 180 pasos, mientras que este uso 64k, 80 turnos y 100 pasos en modo offline, lo que explica la diferencia en el punto de partida del modelo base (37,3% frente a 47,1% en Pro Hard).

## Limitaciones y advertencias

- El adaptador hereda los sesgos y riesgos de alucinacion del modelo base Inkling-2-Mini; no se documentan evaluaciones de sesgo especificas.
- El rendimiento en TypeScript, JavaScript y Rust es bajo: en DeepSWE, JavaScript y Rust pasan de 1/10 a 0/10, lo que sugiere regresion en esos lenguajes.
- La evaluacion se limita a 64k de contexto y 80 turnos; no hay datos sobre comportamiento con contextos mayores o harnesses distintos de OpenCode.
- El checkpoint publicado es `step-100`; los resultados de `step-60` y `step-80` muestran cierta variabilidad entre pasos, por lo que el rendimiento puede fluctuar segun la semilla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse antes de desplegar en produccion.
- No se dispone de informacion sobre idiomas soportados ni sobre cuantizaciones validadas; el adaptador se distribuye solo en safetensors.
- El entrenamiento se realizo con presupuesto cero de GPU en el tier gratuito de Tinker, lo que limita la escala del RL (100 pasos) y puede dejar margen de mejora.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nakranivaibhav/Inkling-2-Mini-opencode-rl
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de referencia: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- OpenCode: https://opencode.ai
