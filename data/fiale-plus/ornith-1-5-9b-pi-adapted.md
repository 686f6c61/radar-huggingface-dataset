# fiale-plus/Ornith-1.5-9B-pi-adapted

## Resumen

Ornith-1.5-9B-pi-adapted es un adaptador LoRA de tipo QSA-only publicado por el usuario fiale-plus sobre el modelo base ornith-ai/Ornith-1.5-9B, un transformer de 9.000 millones de parametros con arquitectura qwen3_5 (24 capas GDN de atencion lineal y 8 capas de atencion completa). El adaptador especializa el modelo base para operar dentro del harness de agente de programacion pi (herramientas read, edit, write y bash), mejorando la fiabilidad en tareas multiarchivo y reduciendo el consumo de tokens por tarea resuelta.

El adaptador ocupa solo 3,8 MB en formato GGUF LoRA y 7,5 MB en safetensors BF16, con 1,97 millones de parametros entrenables (0,021 % de los pesos, r=8, alpha=16). Se distribuye en dos formatos listos para usar: LoRA nativo de llama.cpp, que se monta sobre Ornith-1.5-9B-Q4_K_M.gguf sin VRAM adicional, y adaptador PEFT estandar para vLLM y transformers.

Su relevancia radica en que demuestra que un ajuste minimo y especifico de harness puede elevar la tasa de exito en tareas de agente de 6/16 a 9/16 en repositorios multiarchivo no vistos, con una reduccion del 38 % de tokens por solucion verificada, ejecutandose en una GPU de portatil con 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QSA-only) sobre transformer qwen3_5 con 24 capas GDN de atencion lineal y 8 capas de atencion completa |
| Parametros totales | 1,97 M entrenables en el adaptador (0,021 % de los pesos del modelo base); el base tiene 9B segun el nombre del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion usa KV cache q8_0 de hasta 64K en configuracion B=4) |
| Tipos de cuantizacion | LoRA en F16 (GGUF, 3,8 MB) y BF16 (safetensors, 7,5 MB); el base se usa en Q4_K_M en las evaluaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT) y GGUF LoRA (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 con 1,97 millones de parametros entrenables, aplicado exclusivamente sobre las proyecciones QSA del modelo base. El modelo base Ornith-1.5-9B emplea la arquitectura qwen3_5, con 24 capas GDN de atencion lineal y 8 capas de atencion completa, lo que combina eficiencia de contexto largo con capacidad de recuperacion precisa.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) orientado al harness pi, que expone las herramientas read, edit, write y bash. La model card indica que las evaluaciones se hicieron sobre 27 tareas retenidas sin solapamiento con el entrenamiento, con comparaciones identicamente emparejadas entre el modelo base y el adaptado. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El adaptador se distribuye tambien como LoRA nativo para llama.cpp, cargable con `--lora-scaled` sobre el GGUF Q4_K_M del base.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de programacion dentro de un bucle de agente.
- Uso de herramientas de harness: lectura, edicion, escritura de archivos y ejecucion de comandos bash.
- Razonamiento multi-paso en repositorios multiarchivo, con ediciones quirurgicas y verificacion mediante tests.
- Modo de razonamiento con presupuesto configurable (`--reasoning-budget`, recomendado 2048 en flujo unico y 1536 en B=4), con etiquetas think gestionadas por `--reasoning-format deepseek`.
- Soporte de batching concurrente (B=4) en llama.cpp con FlashAttention y KV cache q8_0.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agente de programacion autonomo en repositorios Python: el adaptador mejora la tasa de exito en tareas multiarchivo no vistas de 4/8 a 6/8 en el conjunto deep de Python, con menos turnos y ediciones, lo que lo hace adecuado para pipelines de correccion de bugs y refactorizacion guiada por tests.
- Integracion en el harness pi para tareas de edicion quirurgica: al estar entrenado especificamente para read/edit/write/bash, reduce reescrituras completas (por ejemplo, de 34 turnos y 1 reescritura a 11 turnos y 0 reescrituras en deep_04_csv_query).
- Auditorias de codigo en solo lectura: en el conjunto de 4 tareas de auditoria con B=4, el adaptador mantiene 4/4 aciertos usando 3,5 veces menos tokens y 2,7 veces menos tiempo que el base, adecuado para revisiones automatizadas en CI.
- Despliegue en equipos con GPU de consumo: al ocupar 3,8 MB en GGUF LoRA y no anadir VRAM apreciable (6.887 frente a 6.833 MiB en B=4 con KV de 64K), permite ejecutar el agente en una RTX 4060 Laptop de 8 GB.
- Tareas de automatizacion Bash y Git: en las clases no vistas gen_07_bash_log_triage y gen_08_git_regression, el adaptador mantiene el PASS con entre un 10,5 % y un 20,8 % menos de tokens y entre 23 y 31 segundos menos de latencia.
- Servicio de inferencia con vLLM o transformers: el formato safetensors PEFT permite cargar el adaptador sobre el base en servidores con vLLM o fusionarlo con `merge_and_unload()` para despliegues sin soporte de LoRA dinamico.
- Procesamiento por lotes de tareas cortas: en el conjunto de 11 tareas cortas con B=4, reduce un 17,5 % los turnos y un 12,9 % los tokens, util para colas de tareas de agente de baja latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, todos con llama.cpp, Ornith-1.5-9B-Q4_K_M.gguf, KV cache q8_0, FlashAttention y flags identicos; la unica variable es el montaje del LoRA con `--lora-scaled ...:1.0`.

| Conjunto de evaluacion | Base Ornith-1.5-9B | Base + LoRA 3,8 MB | Delta |
|---|---:|---:|---|
| 16 repos multiarchivo no vistos (combinado) | 6/16 (37,5 %) | 9/16 (56,3 %) | +18,8 pp (4-1 emparejado) |
| 8 repos Python multiarchivo (deep_01..08) | 4/8 (50,0 %) | 6/8 (75,0 %) | +25,0 pp (3-1 emparejado) |
| 8 clases cross-domain (Rust, Node.js, MVCC/asyncio, Bash/Git) | 2/8 (25,0 %) | 3/8 (37,5 %) | +12,5 pp (1-0, sin regresiones) |
| Tokens por solucion verificada (16 tareas) | 28.009 | 17.377 | -38,0 % (1,61x eficiencia) |
| Tokens totales / tiempo total (16 tareas) | 168.054 tok / 4.883 s | 156.397 tok / 4.538 s | -6,9 % tok / -7,1 % tiempo |
| Deep 8 tareas multiarchivo con B=4 | 1/8 (12,5 %) | 3/8 (37,5 %) | 3,0x tasa de exito |
| Auditorias de codigo solo lectura (4 tareas, B=4) | 4/4, 5.106 tok, 149,0 s | 4/4, 1.456 tok, 55,1 s | 3,5x menos tokens, 2,7x mas rapido |
| Suite corta de 11 tareas validas (B=4) | 11/11, 57 turnos, 19.378 tok | 10/11, 47 turnos, 16.878 tok | -17,5 % turnos, -12,9 % tokens |
| VRAM en B=4 con KV 64K q8_0 | 6.833 / 8.188 MiB | 6.887 / 8.188 MiB | Practicamente sin sobrecoste |

Aspectos destacados por tarea: en deep_02_scheduler_dag el LoRA pasa de 22 turnos y 11.073 tokens a 16 turnos y 3.897 tokens (2,84x menos tokens, 2,64x mas rapido); deep_03_http_router, deep_05_patch_engine, deep_06_cron_sched y gen_06_py_async_pipeline pasan de FAIL a PASS; deep_01_kv_wal registra una perdida emparejada (PASS a FAIL con limite de 300 s). En lenguajes compilados no vistos (Rust y Node.js, gen_01..04), tanto el base como el LoRA obtienen 0/4 en tests ocultos con limite de 300 s, aunque el LoRA realiza 2,2x mas ediciones quirurgicas (12 frente a 4).

## Requisitos de hardware

- VRAM estimada: en las evaluaciones con el base en Q4_K_M y KV cache q8_0 de 64K en B=4, el consumo total es de 6.887 MiB sobre una GPU de 8.188 MiB; el LoRA no anade VRAM apreciable segun la model card.
- GPU recomendadas: las pruebas se ejecutaron en una NVIDIA GeForce RTX 4060 Laptop GPU de 8 GB; el modelo cabe en GPU de consumo de 8 GB o superiores.
- Opciones de despliegue: llama.cpp con `--lora-scaled` sobre el GGUF base (recomendado `--jinja --reasoning-format deepseek` y `--reasoning-budget 2048` en flujo unico o 1536 en B=4); vLLM y transformers + peft con el adaptador safetensors; fusion con `merge_and_unload()`.
- Latencia y throughput: en el conjunto de 16 tareas, 4.538 s de tiempo total con LoRA frente a 4.883 s del base (-7,1 %); en auditorias de solo lectura con B=4, 55,1 s frente a 149,0 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto 16 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-pi-adapted (este) | 1,97 M entrenables sobre base 9B | No disponible | 9/16 (56,3 %), 17.377 tok/solucion | MIT | Hugging Face (PEFT y GGUF LoRA) |
| Ornith-1.5-9B (base) | 9B | No disponible | 6/16 (37,5 %), 28.009 tok/solucion | No disponible | Hugging Face (base y GGUF) |
| Qwen4-35B-A3B-pi-adapted | 35B totales (A3B) | No disponible | No disponible (usado como teacher local) | No disponible | Hugging Face (harness-hub) |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no otorga dominio de lenguajes compilados no vistos: tanto el base como el LoRA obtuvieron 0/4 en tests ocultos de Rust y Node.js dentro del limite de 300 s.
- Una perdida emparejada en deep_01_kv_wal (PASS a FAIL con limite de 300 s) y un caso de la suite corta con B=4 (10/11 frente a 11/11 del base).
- Las evaluaciones son de una sola semilla y con n=16 en el conjunto principal, lo que limita la significancia estadistica de los deltas.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos en la model card; al ser un modelo de 9B cuantizado a Q4, el riesgo de alucinacion en tareas fuera de dominio persiste.
- No hay informacion disponible sobre idiomas soportados ni sobre el comportamiento fuera de tareas de programacion.
- La licencia MIT del adaptador no implica necesariamente los mismos terminos para el modelo base; no se indica la licencia del base en la informacion proporcionada.
- El recuento de parametros del repositorio figura como no verificado y el tamano del repo se muestra como 0,0 GB, por lo que las cifras de tamano provienen de la model card.
- El entrenamiento puede inducir dependencia del harness pi (herramientas read/edit/write/bash) y de sus convenciones de formato; el uso fuera de dicho harness no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fiale-plus/Ornith-1.5-9B-pi-adapted
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF oficial del base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Repositorio de evaluacion y codigo de entrenamiento: https://github.com/fiale-plus/ornith-1.5-9b-pi-eval
- Resultados JSON por tarea: https://github.com/fiale-plus/ornith-1.5-9b-pi-eval/tree/main/results
- Harness pi: https://github.com/earendil-works/pi
- Runtime teacher local: https://github.com/fiale-plus/qwen4-m3pro-turbo
- Adaptador teacher relacionado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
