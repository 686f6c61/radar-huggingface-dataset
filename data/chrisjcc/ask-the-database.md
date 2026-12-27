# chrisjcc/ask-the-database

## Resumen

AskTheDatabase (`chrisjcc/ask-the-database`) es un adaptador LoRA sobre `Qwen/Qwen2.5-Coder-7B-Instruct` entrenado para traduccion de lenguaje natural a SQL (text-to-SQL) en modo agente multi-turno. Lo desarrolla el usuario de Hugging Face chrisjcc y resuelve un problema concreto de entornos empresariales: generar consultas SQL correctas sobre esquemas relacionales desconocidos, evitando alucinaciones de esquema, fanouts de joins y errores de dialecto.

A diferencia de un enfoque de generacion greedy en un solo paso, el modelo intercala razonamiento con llamadas a herramientas (`inspect_schema`, `sample_data`, `execute_sql`) para explorar el DDL, muestrear valores categoricos y ejecutar consultas de prueba en un sandbox SQLite antes de emitir la consulta final. El entrenamiento combina SFT, RL con recompensas verificables de ejecucion (RLVR/GRPO) y una fase posterior de GRPD con un oraculo privilegiado de DDL sobre esquemas Spider 2.0-DBT.

Es relevante ahora porque demuestra que un adaptador de 0.6 GB sobre un modelo de 7B puede acercarse (98.37%) a la exactitud de un modelo de 14B en Spider 1.0 Dev, manteniendo una tasa de ejecucion valida del 95.55% y una adaptacion empresarial sin olvido catastrófico en Spider 2.0-SQLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador PEFT LoRA (r=16, alpha=32) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~0.6 GB en el repo |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 montado sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only. El entrenamiento se organiza en fases: un baseline SFT zero-shot (`C0 Harness-Zero`, 47.10% TS / 49.71% EX / 68.67% VA en Spider 1.0 Dev), una fase de RL puro con recompensas verificables de ejecucion (`C1 Pure RLVR` con GRPO, 68.47% TS / 72.92% EX / 94.68% VA) y una fase iterativa con oraculo privilegiado (`C6-Iter-R2`, 70.02% TS / 73.89% EX / 95.16% VA).

La variante `enterprise_grpd` se inicializa en caliente desde `c6_iter_r2_grpd` con `lr=5e-6`, mezcla de anclaje del 40% de Spider 1.0 y 300 pasos de entrenamiento, usando como docente un adaptador congelado de oraculo de DDL Gold-Subgraph sobre 605 tareas verificadas por mutacion de Spider 2.0-DBT (47 de 49 esquemas, 85.79% de plantillas AST unicas, 89.75% de SQL empresarial complejo). El modelo emite llamadas a herramientas con las etiquetas `<tool>` y `<final_answer>` intercaladas con el razonamiento interno.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural sobre esquemas SQLite.
- Exploracion autonoma de esquemas mediante `inspect_schema` (DDL, claves primarias y foraneas).
- Muestreo de datos con `sample_data` para obtener valores categoricos distintos y evitar alucinaciones de valores.
- Ejecucion de consultas de prueba con `execute_sql` en un sandbox SQLite en proceso para detectar errores en tiempo de ejecucion antes de la respuesta final.
- Razonamiento multi-paso en modo agente: el pipeline de inferencia limita la interaccion a `max_turns=5`.
- Planificacion de consultas e inspeccion de planes de ejecucion (`EXPLAIN QUERY PLAN`).
- Autocorreccion de errores de ejecucion.
- Soporte de tool calling estructurado con etiquetas de herramienta y de respuesta final.
- Capacidades conversacionales multi-turno dentro de la trayectoria de exploracion.

## Casos de uso

- Analitica de negocio sobre esquemas desconocidos: el modelo inspecciona el DDL y muestrea columnas categoricas para generar consultas correctas sin conocer el esquema de antemano.
- Asistentes de BI integrados: se conecta un catalogo SQLite y el modelo traduce preguntas de usuarios finales en SQLite ejecutable, con validacion en sandbox antes de devolver la consulta.
- Migracion y depuracion de consultas: el modelo ejecuta trial queries en SQLite para verificar sintaxis y semantica, util en pipelines de validacion de queries heredadas.
- Sistemas agenticos de exploracion de datos: con un limite de 5 turnos, el modelo encadena inspeccion, muestreo y ejecucion para resolver preguntas analiticas complejas por etapas.
- Generacion de SQL en entornos empresariales con esquemas tipo DBT: entrenado sobre 605 tareas verificadas de Spider 2.0-DBT, cubre consultas complejas (89.75% del dataset de entrenamiento) con joins y agregaciones.
- Evaluacion de agentes en entornos con recompensas verificables: sirve como referencia para reproducir pipelines RLVR/GRPD o como modelo de investigacion en text-to-SQL agente.
- Ensenanza y evaluacion de text-to-SQL: su licencia permisiva y el conjunto Spider hacen del modelo una referencia didactica y de benchmarking reproducible.

## Benchmarks y rendimiento

### Exactitud de ejecucion

| Benchmark | Muestras | Test-Suite Acc (TS) | Execution Acc (EX) | Valid Exec Rate (VA) | Recovery Rate (MRR) | Notas |
|---|---|---|---|---|---|---|
| Spider 1.0 Dev | 1034 | 70.02% | 73.69% | 95.55% | 1.10% | 98.37% del GRPO de 14B de referencia (71.18%) |
| Spider 2.0-SQLite | 135 | 2.96% | 2.96% | 68.89% | 0.00% | Adaptacion empresarial sin olvido (+4.45 pp frente al 64.44% zero-shot) |

### Progresion de entrenamiento (Qwen2.5-Coder-7B-Instruct, PEFT LoRA r=16)

| Variante | TS | EX | VA |
|---|---|---|---|
| C0 Harness-Zero SFT | 47.10% | 49.71% | 68.67% |
| C1 Pure RLVR (GRPO) | 68.47% | 72.92% | 94.68% |
| C6-Iter-R2 (GRPD iterada, fase 5B) | 70.02% | 73.89% | 95.16% |
| Enterprise GRPD (`enterprise_grpd`) | 70.02% | — | 95.55% (Spider 1.0 Dev) / 68.89% (Spider 2.0-SQLite) |

### Decision gates zero-budget

| Gate | Metrica | Resultado | Umbral | Veredicto |
|---|---|---|---|---|
| 1 | Latencia | 0.1268 s (126.80 ms) en 5 pasadas | ≤ 3.0 s | PASSED |
| 2 | Spearman rho vs Spider Dev | 1.0000 | ≥ 0.88 | PASSED |
| 3 | Resolucion de diagnostico | 100.0% atribucion, 100.0% reduccion de alucinaciones (10 → 0) | — | PASSED |
| 4 | Sensibilidad a mutaciones | 100.0% deteccion, 0.0% escape | — | PASSED |

Veredicto oficial: `MVE ADJUDICATION DECISION: GO`.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. Al ser un adaptador LoRA sobre un modelo de 7B, la inferencia necesaria es la del modelo base; en fp16/bf16 el orden de magnitud es de ~14-16 GB de VRAM, y en cuantizacion de 4 u 8 bits (del base) cabe en GPUs de consumo con 8-12 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base Qwen2.5-Coder-7B-Instruct, son razonables A100 40/80 GB, H100, L40S o RTX 4090 para fp16/bf16.
- Cabe en GPU consumer: si, siempre que se cuantice el modelo base (no hay cuantizaciones del adaptador publicadas en el repo, solo safetensors PEFT).
- Opciones de despliegue: carga directa con `transformers` + `peft` (ejemplo en la model card), pipeline propio `NL2SQLPipeline` con `max_turns=5`, e integracion en sandbox SQLite read-only con timeout < 2.0 s y `EXPLAIN QUERY PLAN`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: la unica cifra reportada es 0.1268 s (126.80 ms) en el harness zero-budget para el gate de latencia, sin detallar el hardware ni el throughput.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Licencia | Spider 1.0 Dev EX | Disponibilidad |
|---|---|---|---|---|---|---|
| AskTheDatabase (`enterprise_grpd`) | Qwen2.5-Coder-7B-Instruct + LoRA r=16 | 7B base, adaptador 0.6 GB | No disponible | Apache 2.0 | 73.69% | Hugging Face, peft/transformers |
| GRPO de 14B de referencia (mencionado en la model card) | No disponible | 14B | No disponible | No disponible | 71.18% (TS) | No disponible |
| Baseline zero-shot Spider 2.0-SQLite | No disponible | No disponible | No disponible | No disponible | 2.96% (EX) | No disponible |

Alternativas de la misma categoria (adaptadores LoRA o modelos 7B para text-to-SQL) no estan comparadas en la informacion disponible; se indica aqui como "no disponible" para cualquier modelo externo concreto.

## Limitaciones y advertencias

- Licencia Apache 2.0: permite uso comercial, pero se aplica tambien la licencia y politicas de Qwen2.5-Coder-7B-Instruct como modelo base.
- Idioma: entrenado unicamente en ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta evaluado.
- Beneficio empresarial limitado: en Spider 2.0-SQLite la exactitud de ejecucion es del 2.96% pese a una tasa de ejecucion valida del 68.89%; el modelo genera SQL ejecutable pero con frecuencia no semanticamente correcto en esquemas empresariales complejos.
- Tasa de recuperacion (MRR) muy baja: 1.10% en Spider 1.0 Dev y 0.00% en Spider 2.0-SQLite, lo que indica dificultades para recuperar cuando las primeras consultas fallan.
- Riesgo de alucinacion: la model card cita explicitamente alucinaciones de esquema, fanouts de joins y deriva de dialecto como problemas que el entrenamiento mitiga (reportan 10 → 0 misses en el gate de diagnostico), pero no los elimina de forma generica.
- Sandbox: la ejecucion de consultas se realiza en SQLite read-only con timeout < 2.0 s y proteccion AST de escritura; la inferencia directa fuera de este sandbox no tiene esas garantias.
- Longitud de contexto: no disponible; el pipeline de ejemplo usa `max_new_tokens=512` y `max_turns=5`.
- Cuantizaciones no publicadas: solo se distribuye el adaptador LoRA en safetensors; cualquier implementacion en produccion debe cuantizar el modelo base por separado.
- Rendimiento en tareas fuera de text-to-SQL: no disponible; el adaptador puede degradar capacidades generales del base no evaluadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/chrisjcc/ask-the-database
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset: https://huggingface.co/datasets/chrisjcc/ask-the-database
- Spider 1.0: https://yale-lily.github.io/spider
- Spider 2.0: https://spider2-sql.github.io
- Paper original de LoRA: https://arxiv.org/abs/2106.09685
