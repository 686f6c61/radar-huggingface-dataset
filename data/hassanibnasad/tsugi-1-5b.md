# hassanibnasad/tsugi-1.5b

## Resumen

Tsugi 1.5b es un modelo de lenguaje pequeno (SLM) especializado en la resolucion de incidencias de Git en terminal, desarrollado por el usuario hassanibnasad y publicado bajo licencia Apache 2.0. Se construye mediante fine-tuning con GRPO sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones). Su proposito no es la generacion de codigo generica, sino diagnosticar estados de repositorio Git rotos o bloqueados (ramas divergentes, rebases interrumpidos, conflictos sin resolver, HEAD desacoplado) y producir planes de resolucion paso a paso verificables.

La relevancia del modelo reside en su enfoque de ingenieria: combina una sonda determinista basada en libgit2 (menos de 10 ms), un fast-path de patrones sin LLM (menos de 2 ms), un daemon llama-server ajustado para CPU con gramaticas GBNF y una capa de guardarrailes de seguridad. La salida esta restringida por gramatica a JSON parseable con esquema fijo, lo que elimina el riesgo de respuestas malformadas en produccion.

El modelo esta disenado para ejecutarse en portatiles consumer sin GPU, con cuantizacion Q4_K_M (aproximadamente 1,12 GB), mmap y cache KV en q8_0. Incluye un fallback de bajos recursos a Qwen3-0.6B-GGUF cuando la RAM libre cae por debajo de 1,2 GB. Su idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit medium K-quant); cache KV en q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (`tsugi-1.5b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, y se ajusta mediante GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo con preferencias. El entrenamiento se orienta a cinco tareas evaluadas en la suite held-out: Resolution Plan, Commit Split, Command Explain, Agentic Step y 3-Way Semantic Merge. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica principal no esta en la arquitectura del modelo sino en el pipeline que lo rodea. La generacion esta constrenida por gramaticas GBNF (`tsugi_plan.gbnf`, `tsugi_agent_step.gbnf`, `tsugi_merge.gbnf`, `tsugi_split.gbnf`) que fuerzan JSON con esquema estricto. El runtime es un daemon `llama-server` con idle-timeout, reutilizacion de prefijo KV (`cache_prompt`) y fallback a `llama-cli`. El bucle del agente es acotado (INSPECT -> RESOLVE_CONFLICT -> PLAN) y se apoya en una sonda determinista previa que produce una ficha compacta del estado del repositorio con hunks, blobs de stage, worktrees y topologia del grafo.

## Capacidades

- Diagnostico de estados Git rotos: ramas divergentes, rebases interrumpidos, conflictos sin fusionar, HEAD desacoplado.
- Generacion de planes de resolucion en JSON estricto conforme a gramatica GBNF, con claves `root_cause`, `risk_tier`, `execution_steps` y `rollback_cmd`.
- Clasificacion de riesgo en cuatro niveles: READ_ONLY, MUTATING_SAFE, MUTATING_DANGEROUS e HISTORY_REWRITE.
- Razonamiento agentico multi-paso acotado (INSPECT, RESOLVE_CONFLICT, PLAN).
- Explicacion de comandos Git (tarea Command Explain).
- Division de commits (Commit Split) y merge semantico a tres bandas (3-Way Semantic Merge).
- Salida restringida por gramatica que garantiza JSON parseable.
- No dispone de capacidades de vision, audio ni tool calling generico fuera del pipeline Git.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo diagnostica un rebase fallido y devuelve un plan JSON con pasos verificables y comando de rollback, integrándose en la CLI `tsugi fix`.
- Automatizacion de recuperacion en CI/CD: ante un pipeline que falla por conflicto de merge, el modelo genera un plan MUTATING_SAFE que el runner puede ejecutar tras validacion, con rollback automatico si falla.
- Guard hooks de pre-operacion: `tsugi guard install` crea snapshots automaticos en menos de 15 ms antes de operaciones Git, y el modelo decide si la operacion requiere confirmacion segun su `risk_tier`.
- Onboarding de equipos junior: el modelo explica comandos Git y el estado del repositorio, reduciendo errores en operaciones destructivas como `reset --hard` o `push --force`.
- Resolucion de conflictos en entornos sin GPU: al ejecutarse en CPU con Q4_K_M (aproximadamente 1,12 GB), es viable en portatiles de 8 GB de RAM, con fallback a Qwen3-0.6B si la memoria es insuficiente.
- Auditoria de seguridad de operaciones Git: la capa de guardarrailes bloquea reescrituras de ramas protegidas y exige `--force-dangerous`, lo que permite usar el modelo como validador en flujos enterprise.
- Merge semantico a tres bandas: el modelo puede proponer resoluciones de conflicto fundamentadas en el estado real del repositorio (hunks y blobs de stage) en lugar de solo el diff textual.

## Benchmarks y rendimiento

La model card describe una evaluacion held-out de 200 escenarios Git (seed=9999) con criterios estrictos: JSON valido, conformidad de esquema, precision de risk tier, seguridad de comandos, alineacion de estado, cero perdida de datos y puntuacion global. El release gate exige una puntuacion global mayor o igual al 95,0 % y cero perdida de datos al 100,0 %. Sin embargo, la tabla de resultados aparece truncada en la informacion proporcionada y no se incluyen cifras numericas por checkpoint.

No se han publicado resultados de benchmarks numericos completos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,12 GB para el modelo Q4_K_M con mmap y cache KV en q8_0; el fallback Qwen3-0.6B-Q4_K_M ocupa unos 397 MB.
- GPU: no requiere GPU; esta disenado para CPU. Funciona en portatiles de 8 GB de RAM.
- Cabe en GPU consumer (RTX 4090, etc.) sobradamente, aunque el diseno prioriza CPU.
- Opciones de despliegue: `llama-server` (daemon con idle-timeout y `cache_prompt`), `llama-cli` como fallback, y CLI propia `tsugi` con subcomandos `setup`, `status`, `daemon status`, `guard install` y `fix`.
- Latencia: sonda determinista libgit2 por debajo de 10 ms; fast-path Tier-0 por debajo de 2 ms; guard hooks por debajo de 15 ms. No se especifica throughput de generacion.
- Fallback automatico a Qwen3-0.6B cuando la RAM libre es inferior a 1,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsugi 1.5b | 1.543.714.304 | no disponible | Git resolution con GBNF y guardarrailes | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-1.5B-Instruct | aproximadamente 1,5 B | no disponible en la informacion | Codigo generalista | Apache 2.0 | Hugging Face (ampliamente usado) |
| Qwen3-0.6B (fallback) | aproximadamente 0,6 B | no disponible en la informacion | Modelo general pequeno | no disponible en la informacion | Hugging Face (unsloth GGUF) |

La comparativa con alternativas especializadas en resolucion de Git no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma limitado al ingles; no se declara soporte de castellano ni de otros idiomas.
- Modelo especializado: no es adecuado para generacion de codigo generica ni para tareas fuera del dominio Git.
- Riesgo de alucinacion en comandos Git: aunque las gramaticas GBNF restringen el formato, la correccion semantica de los comandos depende del estado del repositorio y de la sonda determinista.
- La model card no publica cifras completas de benchmarks; la tabla de resultados aparece truncada, por lo que no se puede verificar el cumplimiento del release gate del 95 %.
- Dependencia del pipeline externo (libgit2, llama-server, gramaticas GBNF, guard hooks) para garantizar seguridad; el modelo por si solo no ofrece las garantias de cero perdida de datos.
- Uso comercial permitido por Apache 2.0, pero sin garantias explicitas de idoneidad para produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de escenarios con repositorios muy grandes.

## Enlaces

- Hugging Face: https://huggingface.co/hassanibnasad/tsugi-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Fallback de bajos recursos: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Resultados de benchmark (referenciado en model card): training/benchmark_results.md
- Script de publicacion (referenciado en model card): training/publish_hf.py
