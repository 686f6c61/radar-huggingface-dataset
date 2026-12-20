# hassanibnasad/tsugi-1.5b

## Resumen

Tsugi (次) es un modelo de lenguaje pequeno (SLM) de 1.500 millones de parametros especializado en la resolucion autonoma de incidencias de Git en entornos de terminal. Lo desarrolla hassanibnasad y parte del modelo base Qwen2.5-Coder-1.5B-Instruct de Qwen, sobre el que se ha aplicado un ajuste fino con GRPO (Group Relative Policy Optimization) orientado a tareas de diagnostico y resolucion de estados Git complejos: ramas divergentes, rebases interrumpidos, conflictos sin fusionar o cabezas separadas (detached HEAD).

Su relevancia radica en que no es un modelo generalista, sino un componente de un asistente Git de terminal con una arquitectura de cuatro capas de seguridad: una sonda determinista basada en libgit2 (<10 ms), una via rapida Tier-0 con mas de 80 patrones deterministas (<2 ms), un demonio llama-server ajustado para CPU con gramaticas GBNF y una capa de politicas de guarda. El modelo genera planes de resolucion en JSON estricto, validados por gramatica, con niveles de riesgo (READ_ONLY, MUTATING_SAFE, MUTATING_DANGEROUS, HISTORY_REWRITE) y comando de rollback.

Se distribuye en formato GGUF (cuantizacion Q8_0 y Q4_K_M) y safetensors, con licencia Apache 2.0. El modelo esta disenado para ejecutarse en portatiles con 8 GB de RAM y CPU, sin GPU dedicada, con un fallback automatico a Qwen3-0.6B cuando la RAM libre es inferior a 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tsugi-1.5b-q4_k_m.gguf, tsugi-1.5b-q8_0.gguf), safetensors |

Datos adicionales de la model card: tamano del repositorio 3,5 GB; tamano del modelo fino ~1,65 GB; modelo stock ~1,12 GB; SHA-256 del GGUF afinado Q8_0: `e2c8420327b1bc691e908e7497facff3aa82f664d6e9a317698481dd1c806821`; SHA-256 del Qwen2.5-Coder-1.5B stock: `cc324af070c2ecbfd324a30884d2f951a7ff756aba85cb811a6ec436933bb046`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct, un modelo denso de 1.500 millones de parametros orientado a codigo. Sobre esa base se ha realizado un ajuste fino con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza respuestas comparando grupos de candidatas frente a una recompensa, en lugar de depender unicamente de pares de preferencia.

El ajuste se ha orientado a cinco tareas concretas de Git: planes de resolucion (Resolution Plan), division de commits (Commit Split), explicacion de comandos (Command Explain), pasos agenticos (Agentic Step) y fusion semantica a tres bandas (3-Way Semantic Merge). La generacion se restringe mediante gramaticas GBNF compiladas (`tsugi_plan.gbnf`, `tsugi_agent_step.gbnf`, `tsugi_merge.gbnf`, `tsugi_split.gbnf`) que garantizan que la salida sea JSON parseable con claves estrictas: `root_cause`, `risk_tier`, `execution_steps` y `rollback_cmd`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset de RL.

La innovacion tecnica principal no esta en la arquitectura del modelo, sino en el pipeline de inferencia: un demonio `llama-server` con `cache_prompt` para reutilizacion de prefijos KV, cuantizacion de la cache KV a `q8_0`, `mmap` de los pesos y restricciones gramaticales GBNF, todo disenado para ejecutarse en CPU con timeout de inactividad.

## Capacidades

- Generacion de planes de resolucion de incidencias Git en JSON estricto conforme a gramatica GBNF.
- Clasificacion de riesgo en cuatro niveles: READ_ONLY, MUTATING_SAFE, MUTATING_DANGEROUS y HISTORY_REWRITE.
- Diagnostico de estados Git complejos: ramas divergentes, rebases interrumpidos, conflictos sin fusionar, detached HEAD.
- Generacion de comandos Git con prefijo obligatorio y sin `force push` sin salvaguardas.
- Capacidad de rollback: cada plan incluye un comando de deshacer (`rollback_cmd`).
- Soporte de bucle agentico acotado INSPECT -> RESOLVE_CONFLICT -> PLAN.
- Division de commits (Commit Split) y fusion semantica a tres bandas.
- Explicacion de comandos Git.
- Capacidad conversacional (etiqueta `conversational` en los metadatos).
- Modelo solo en ingles; no se declara soporte multilingue.
- No se declara soporte de vision, audio ni tool calling generico.

## Casos de uso

- Resolucion asistida de rebases fallidos: el modelo diagnostica el estado del repositorio a partir de la sonda libgit2 y genera una secuencia de comandos con rollback (`git rebase --abort`) para recuperar el estado previo. Es adecuado porque la salida JSON con riesgo y rollback permite ejecucion supervisada.
- Gestion de conflictos de fusion en equipos: ante un conflicto sin fusionar, el modelo propone pasos de resolucion y clasifica el riesgo, permitiendo que la capa de politicas bloquee operaciones destructivas sobre ramas protegidas.
- Integracion en hooks de Git y CI/CD: los hooks de guarda (`tsugi guard install`) crean instantaneas automaticas antes de operaciones en menos de 15 ms; el modelo interviene solo cuando la via rapida Tier-0 no reconoce el patron.
- Explicacion de comandos Git para desarrolladores junior: la tarea Command Explain permite obtener una explicacion en lenguaje natural de comandos complejos, util en herramientas de formacion o documentacion interna.
- Division de commits en revisiones de codigo: la tarea Commit Split ayuda a descomponer cambios mezclados en commits logicos, util en flujos de pull request con requisitos de granularidad.
- Fusion semantica a tres bandas: en escenarios de merge con cambios no textuales, el modelo produce una propuesta de fusion semantica que puede revisarse antes de aplicarse.
- Asistente de terminal en portatiles sin GPU: al ejecutarse en CPU con 8 GB de RAM y fallback a Qwen3-0.6B, es adecuado para entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

La model card describe una evaluacion sobre un conjunto de 200 escenarios Git reservados (`training/dataset/tsugi_eval.jsonl`, seed=9999) con criterios estrictos: JSON valido, conformidad de esquema, precision del nivel de riesgo, seguridad de comandos y alineacion con el estado del repositorio. Se exige una puntuacion global >= 95,0% y una tasa de perdida de datos del 0,0% como puerta de publicacion. Sin embargo, la model card remite a `training/benchmark_results.md` y no incluye en el texto proporcionado los valores numericos concretos de cada metrica ni comparaciones con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para CPU. Con cuantizacion Q4_K_M ocupa ~1,12 GB en version stock y ~1,65 GB en version afinada; con Q8_0 el peso es mayor.
- Memoria RAM: disenado para portatiles con 8 GB de RAM, con `mmap` y cache KV cuantizada a `q8_0`. Si la RAM libre es inferior a 1,2 GB, el sistema hace fallback a Qwen3-0.6B-Q4_K_M (~397 MB).
- GPU recomendadas: no se especifican; el pipeline esta optimizado para CPU.
- Cabe en GPU de consumo: si, mediante llama.cpp/llama-server, aunque no es el escenario objetivo declarado.
- Opciones de despliegue: `llama-server` (demonio con timeout de inactividad y `cache_prompt`), `llama-cli` como fallback, y el CLI propio `tsugi` con comandos `tsugi setup`, `tsugi status`, `tsugi daemon status` y `tsugi guard install`.
- Latencia: la sonda determinista libgit2 se declara en menos de 10 ms; la via rapida Tier-0 en menos de 2 ms; los hooks de guarda en menos de 15 ms. No se proporciona latencia ni throughput del modelo en si.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsugi 1.5B | 1.5B | No disponible | Resolucion de incidencias Git | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible en esta ficha | Codigo generalista | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 0.6B | No disponible en esta ficha | Uso general, fallback de bajo consumo | No disponible en esta ficha | GGUF en Hugging Face (unsloth) |

Tsugi se diferencia de Qwen2.5-Coder-1.5B-Instruct, su modelo base, por el ajuste GRPO y las gramaticas GBNF orientadas a Git, a costa de perder generalidad fuera del dominio Git. Qwen3-0.6B actua como fallback de memoria, no como alternativa funcional equivalente. No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo genera comandos Git ejecutables; aunque las gramaticas GBNF restringen el formato, la correccion semantica de los comandos depende de la sonda determinista y de la capa de politicas de guarda.
- Limitacion de idioma: solo ingles; no se declara soporte de castellano ni otros idiomas.
- Longitud de contexto: no disponible; no se puede garantizar el manejo de repositorios con estados muy extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Caveat de produccion: el modelo esta pensado para ejecutarse dentro del pipeline de cuatro capas con guardrails; usarlo de forma aislada sin la sonda determinista, las gramaticas GBNF ni la capa de politicas elimina las salvaguardas de seguridad declaradas.
- La model card advierte de una regla de tolerancia cero: cualquier escenario que cause perdida de datos del arbol de trabajo sin stash constituye un fallo de evaluacion.
- El recuento de parametros no esta verificado segun los metadatos de Hugging Face; los datos de tamano provienen de la model card.
- El modelo tiene 713 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hassanibnasad/tsugi-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Fallback de bajo consumo: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Resultados de benchmark referenciados: `training/benchmark_results.md` (ruta interna del proyecto, no se proporciona URL publica)
- Script de publicacion referenciado: `training/publish_hf.py` (ruta interna del proyecto, no se proporciona URL publica)
