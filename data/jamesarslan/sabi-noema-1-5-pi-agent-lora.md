# jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA

## Resumen

`jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA` es un adaptador LoRA de rango 16 (`r=16, α=32`) publicado por James Arslan sobre el modelo base `sabicap/sabi-noema-1.5`, un transformer denso de 27B con arquitectura LoopRes (`R=2`). El adaptador se distribuye como un unico fichero GGUF en F16 de 222,7 MiB y cubre 496 modulos de texto del modelo base, pensado para inferencia local con `llama.cpp`. Su proposito es mejorar la disciplina de tool calling y function calling en agentes de programacion locales (Pi 1.10.0, OMP 19.8.4, flujos MCP y SWE-agent).

El adaptador se construye combinando tres entrenamientos independientes en BF16 (semillas 101, 202 y 303) mediante QR-SVD exacto, tecnica que el autor denomina consenso de 3 semillas. Se aplica sobre el modelo base cuantizado en `Q4_K_M` y, segun el autor, cabe en aproximadamente 17 GiB de VRAM en una unica RTX 5090. Es relevante porque demuestra que un adaptador de menos de 250 MiB puede mejorar de forma medible la fiabilidad de despacho de herramientas de un modelo denso de 27B en hardware de consumo, sin necesidad de reentrenar el modelo completo.

La ficha se centra en el adaptador y en su modelo base asociado. La informacion disponible sobre arquitectura interna, datos de entrenamiento y parametros del modelo base es limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso con arquitectura LoopRes (R=2); rango 16, alfa 32, 496 modulos de texto |
| Parametros totales | No disponible para el adaptador (repo de 0,2 GB); modelo base declarado de 27B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `-c 65536` |
| Tipos de cuantizacion | Adaptador en GGUF F16; el modelo base se evalua con `Q4_K_M` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (pesos base: `sabicap/sabi-noema-1.5`) |
| Formato de pesos | GGUF (adaptador); modelo base en GGUF (`sabicap/sabi-noema-1.5-GGUF`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alfa 32 que se aplica sobre 496 modulos de texto del modelo base `sabicap/sabi-noema-1.5`, descrito por el autor como un modelo denso de 27B con arquitectura LoopRes (`R=2`). El fichero resultante, `sabi-noema-1.5-pi-agent-v3-3seed-consensus-r16.gguf`, ocupa 222,7 MiB en F16 y se carga como LoRA dinamico en `llama-server` junto al modelo base cuantizado en `Q4_K_M`.

El entrenamiento combina tres ejecuciones independientes en BF16 con semillas 101, 202 y 303, fusionadas mediante QR-SVD exacto en un unico adaptador de consenso. Las etiquetas del repositorio mencionan DPoP y model soup como tecnicas asociadas al proceso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor publica la receta de reproduccion y los ficheros de auditoria por item en el repositorio `jamesarslan/local-ai-coding-setup`.

## Capacidades

- Generacion de texto en ingles orientada a tareas de agente.
- Tool calling y function calling con disciplina reforzada: el adaptador mejora el despacho de herramientas en los modos de esfuerzo `off`, `low` y `high`.
- Soporte de agentes de programacion: evaluado con Pi 1.10.0, OMP 19.8.4, flujos MCP y tareas de tipo SWE-agent.
- Razonamiento multi-paso con modos de esfuerzo configurables (`off`, `low`, `high`), compatibles con etiquetas think del modelo base.
- Integracion con `llama.cpp` mediante `--lora` y plantilla Jinja (`--jinja`).
- Capacidades multilingues: solo ingles declarado.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Agente de programacion local en una RTX 5090: cargando el modelo base en `Q4_K_M` y el adaptador con `--lora`, el modelo resuelve tareas de edicion de codigo y despacho de herramientas en aproximadamente 17 GiB de VRAM, con 20/20 en las tareas duras de Pi 1.10.0 en los tres modos de esfuerzo.
- Automatizacion de flujos MCP: el adaptador mejora la precision en la seleccion de herramientas (BFCL v3 hasta 76/90 en esfuerzo alto), lo que reduce llamadas erroneas en servidores MCP con muchas funciones expuestas.
- Pipelines de CI/CD con agentes de codigo: el soporte de tool calling y la disciplina When2Call (73/108) permiten encadenar pasos de compilacion, test y correccion con menos intervencion manual.
- Asistentes de terminal y edicion (OMP, Pi): el adaptador esta entrenado especificamente para estos arneses, por lo que se integra sin cambios en flujos de trabajo interactivos de linea de comandos.
- Evaluacion comparativa de adaptadores en local: el autor publica receta y auditoria por item, lo que permite reproducir los resultados y comparar variantes v2 y v3 sobre el mismo modelo base.
- Despliegue en entornos con GPU de 32 GB o menos: al ser un adaptador pequeno sobre un modelo denso cuantizado, permite servir un agente de 27B en una unica GPU de consumo con contexto amplio configurable (el ejemplo usa 65 536 tokens).
- Investigacion sobre fusion de adaptadores: el metodo QR-SVD de consenso de 3 semillas es replicable y sirve como referencia para combinar LoRAs entrenados de forma independiente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en una unica RTX 5090, modelo base `Q4_K_M`, `temp=0`, `seed=42`:

| Evaluacion | Stock | Pi-Agent v2 | Pi-Agent v3 |
|---|---:|---:|---:|
| 7-Suite `off` (428 items) | 347/428 (81,07 %) | 350/428 (81,78 %) | 352/428 (82,24 %) |
| 7-Suite `low` (428 items) | 340/428 (79,44 %) | 344/428 (80,37 %) | 346/428 (80,84 %) |
| Combinado `off` + `low` (856 intentos) | 687/856 (80,26 %) | 694/856 (81,07 %) | 698/856 (81,54 %) |
| 8-Suite `high` (488 items) | No disponible | 388/488 (79,51 %) | 387/488 (79,30 %) |
| Pi 1.10.0 Hard (por modo) | No disponible | No disponible | 20/20 en `off`, `low` y `high` |
| BFCL v3 subset, esfuerzo alto | No disponible | 73/90 | 76/90 (84,44 %) |

El autor indica que v3 mejora Pi (20/20), BFCL (76/90 frente a 73), IF (48 frente a 45) y HE+ (41 frente a 39), pero empeora GPQA (39 frente a 42) y MATH (32 frente a 35) respecto a v2. En el combinado `off` + `low` se reporta `+32/-21` frente a Stock.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GiB con el modelo base en `Q4_K_M` y el adaptador en F16, segun el autor.
- GPU recomendadas: RTX 5090 (32 GB) es el hardware de referencia de las evaluaciones; el modelo base de 27B en `Q4_K_M` deberia caber tambien en GPUs de 24 GB con contexto reducido, aunque no hay datos publicados para ese caso.
- Cabe en GPU de consumo: si, en RTX 5090 segun los datos del autor; para RTX 4090 (24 GB) no hay mediciones publicadas.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--lora`, `--jinja`, `-ngl 999`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`) y la receta `serve.py` del repositorio `local-ai-coding-setup`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles para este adaptador. El autor menciona 238-308 tok/s con DFlash-2 para el modelo `Muse-Glimmer-1.5-30B`, no para este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema 1.5 + Pi-Agent v3 (este) | 27B denso (LoopRes R=2) + LoRA r16 | No disponible (ejemplo con 65 536) | 698/856 en `off`+`low`; 387/488 en `high`; BFCL 76/90 | Apache 2.0 | Hugging Face, GGUF para `llama.cpp` |
| Sabi-Noema 1.5 + Pi-Agent v2 | 27B denso + LoRA | No disponible | 694/856 en `off`+`low`; 388/488 en `high`; BFCL 73/90 | Apache 2.0 | No disponible en la informacion proporcionada |
| Sabi-Noema 1.5 Stock (sin adaptador) | 27B denso | No disponible | 687/856 en `off`+`low` | Apache 2.0 | `sabicap/sabi-noema-1.5-GGUF` |
| Muse-Glimmer 1.5 30B + Pi-Agent LoRA | 30B | No disponible | 411/488 en `high`; 238-308 tok/s con DFlash-2 | No disponible | `jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA` |

## Limitaciones y advertencias

- Los benchmarks son subconjuntos locales del autor, con `temp=0` y `seed=42`, y estan marcados como no verificados; no equivalen a evaluaciones independientes.
- El adaptador solo declara soporte de ingles; el rendimiento en otros idiomas no esta medido.
- En esfuerzo alto, v3 empeora respecto a v2 en GPQA y MATH, por lo que no es una mejora uniforme en todas las tareas.
- El adaptador esta especializado en arneses concretos (Pi 1.10.0, OMP 19.8.4, MCP); su ventaja fuera de esos flujos no esta documentada.
- No se dispone de datos sobre sesgos, tasas de alucinacion ni comportamiento con contextos muy largos.
- La licencia Apache 2.0 del adaptador no sustituye a las condiciones de los pesos base `sabicap/sabi-noema-1.5`; conviene revisar la licencia del modelo base antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El despliegue documentado depende de `llama.cpp` con soporte de `--lora` y `--jinja`; otras pilas de inferencia no estan probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Modelo base en GGUF: https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Articulo de investigacion: https://jamesarslan.com/rtx-5090-local-agents
- PDF del estudio: https://jamesarslan.com/research/muse/study.pdf
- Receta de reproduccion: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/recipe/sabi-noema-1.5
- Ficheros de auditoria: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit
- Modelo relacionado: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
