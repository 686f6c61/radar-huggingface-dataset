# koheip/gemma4-swe-agent-configs

## Resumen

`koheip/gemma4-swe-agent-configs` no es un modelo de pesos, sino una coleccion de configuraciones declarativas para desplegar un agente de resolucion de incidencias de software (SWE-agent) sobre el modelo base `google/gemma-4-31B-it`. Publicado por el usuario koheip en el contexto de la competicion Gemma 4 Developer Agent de Kaggle, el repositorio agrupa ficheros `agent.yaml`, prompts, `eval_config.yaml` y parametros de muestreo listos para empaquetar como `submission.zip` y ejecutar en el harness oficial.

El interes tecnico del artefacto no reside en un nuevo modelo, sino en la metodologia de configuracion de agentes bajo restricciones de tiempo real. El hallazgo principal del autor es que, con un presupuesto fijo de reloj (unos 6 minutos por tarea sobre 4x NVIDIA L4), el agente esta limitado por la velocidad con la que actua, no por cuanto razona. Ninguna variante supero a la configuracion base `p2` mas alla del ruido estadistico, y las que anadieron pasos de verificacion o ralentizaron cada paso empeoraron el resultado.

La relevancia actual es doble: por un lado, documenta empiricamente el compromiso entre profundidad de razonamiento y numero de interacciones en agentes de codigo; por otro, publica los conjuntos de evaluacion y adaptadores LoRA asociados, lo que permite reproducir los experimentos. La licencia es Apache 2.0 y el modelo base subyacente es un transformer de 31B parametros (Gemma 4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Configuraciones declarativas de agente; modelo base `google/gemma-4-31B-it` (transformer) |
| Parametros totales | 31B (modelo base referenciado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No contiene pesos; ficheros YAML, prompts y configuracion de muestreo |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: define bundles de agente que se ejecutan sobre `google/gemma-4-31B-it`. Cada bundle incluye `agent.yaml`, prompts de sistema y de herramientas, `eval_config.yaml` y parametros de muestreo. La configuracion base `p2` parte del bundle publico Budget-Fit de verracodeguacas (Apache 2.0) con un unico cambio: el presupuesto de razonamiento pasa de 4096 a 1024 tokens. Sobre esa base se construyen variantes con distintos presupuestos de tiempo, numero maximo de llamadas a herramientas y estrategias de verificacion.

Las variantes exploran tres ejes: (1) presupuesto temporal y de llamadas (`p2t`, `x2`, `x4`, `el`), (2) anadir pasos de reproduccion del fallo o verificacion antes de entregar (`x1`, `x3`, `p9`, `p11`, `e1`), y (3) estrategias estructurales como un pipeline ADK `SequentialAgent` en tres fases de localizacion, edicion y comprobacion (`s1`), reglas extraidas de SWE-agent y Agentless (`r1`), o el uso de adaptadores LoRA (`p2lora4`, `e4blora`). El autor documenta fallos concretos de diseno: `p11` genero errores de `write_file` al usar ficheros temporales en `/tmp`, y `r1` perdio eficacia porque las comillas escapadas rompian las ediciones.

## Capacidades

- Resolucion de incidencias de software sobre repositorios reales mediante un bucle de agente con llamadas a herramientas.
- Edicion de ficheros, ejecucion de comandos y reproduccion de fallos como parte del flujo de trabajo.
- Razonamiento con presupuesto de tokens controlable (thinking 256, 512 o 1024 segun variante).
- Ejecucion de tests de modulo y comprobacion de casos limite en las variantes que lo incorporan (`p9`).
- Composicion de pipelines multi-etapa mediante Google ADK `SequentialAgent` (`s1`).
- Integracion de adaptadores LoRA como `adapters/main_lora` (los adaptadores se distribuyen en repositorios separados).
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen de Gemma 4).

## Casos de uso

- Evaluacion de agentes de codigo en SWE-bench: los bundles se empaquetan como `submission.zip` y se ejecutan en el harness oficial de la competicion para medir la tasa de resolucion sobre tareas held-out.
- Reproduccion de experimentos de investigacion: los conjuntos `gemma4-swe-heldout-39` y `gemma4-swe-practice-154` permiten replicar los resultados del autor y comparar variantes de configuracion.
- Optimizacion de presupuesto de inferencia: las variantes `x2` y `x4` (4 min/24 llamadas y 3,5 min/20 llamadas) sirven para calibrar el coste por tarea en entornos con GPUs limitadas como L4.
- Analisis del compromiso razonamiento-accion: comparar `p2` (thinking 1024) con `x4` (thinking 256) permite estudiar empiricamente si profundizar en el razonamiento mejora o degrada el resultado bajo restriccion temporal.
- Base para fine-tuning con LoRA: las variantes `p2lora4` y `e4blora` muestran como enchufar adaptadores propios en el pipeline del agente para especializarlo en un dominio de codigo.
- Benchmarking de infraestructura: el autor compara A100 frente a L4 y documenta diferencias de resolucion (4 de 39 frente a 14 de 39 en `p9`), util para dimensionar hardware de agentes.

## Benchmarks y rendimiento

| Configuracion | Entorno | Resultado |
|---|---|---|
| `p2` | Cuatro sorteos del leaderboard publico | 0,18 / 0,13 / 0,13 / 0,17 |
| `p9` | A100 | Empata con `p2` |
| `p9` | L4 | 4 de 39 tareas held-out resueltas |
| `p2` (referencia implicita) | L4 | 14 de 39 tareas held-out resueltas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de conocimiento general en la informacion disponible; las metricas son exclusivamente de resolucion de tareas SWE.

## Requisitos de hardware

- El autor ejecuta las evaluaciones sobre 4x NVIDIA L4 con un presupuesto de aproximadamente 6 minutos por tarea.
- Tambien se reportan pruebas sobre A100, con comportamiento distinto al de L4 en las variantes con verificacion.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende de la cuantizacion de Gemma 4 31B).
- GPU de consumo: no disponible; un modelo de 31B requiere cuantizacion agresiva para caber en GPUs consumer de 24 GB.
- Opciones de despliegue: harness oficial de la competicion Gemma 4 Developer Agent y Google ADK; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato temporal es el presupuesto de 6 minutos por tarea en 4x L4.

## Comparativa con modelos similares

| Configuracion | Enfoque | Presupuesto | Llamadas | Rendimiento reportado |
|---|---|---|---|---|
| `p2` (este repo) | Agente unico, thinking 1024 | 5 min | 28 | 0,13-0,18 en leaderboard |
| `p2t` | Igual con mas presupuesto | 6 min | 34 | No supera a `p2` |
| `x4` | Mas rapido, thinking 256 | 3,5 min | 20 | No supera a `p2` |
| `s1` | Pipeline ADK de tres etapas | No disponible | No disponible | No supera a `p2` |
| `r1` | Reglas de SWE-agent y Agentless | No disponible | No disponible | Peor por comillas escapadas |

No se dispone de comparativas contra otros agentes SWE publicos (SWE-agent, Agentless, OpenHands) mas alla de la inspiracion declarada en las reglas.

## Limitaciones y advertencias

- No contiene pesos de modelo: es solo configuracion; requiere descargar `google/gemma-4-31B-it` por separado.
- Los adaptadores LoRA referenciados en `p2lora4` y `e4blora` no estan incluidos en este repositorio.
- El rendimiento esta fuertemente condicionado por el hardware: `p9` resuelve 4 de 39 tareas en L4 frente a 14 en A100, lo que invalida extrapolaciones entre entornos.
- Las variantes con verificacion adicional degradan el resultado bajo presupuesto temporal fijo; no son una mejora universal.
- El autor documenta modos de fallo concretos: errores de `write_file` con ficheros en `/tmp` y perdida de eficacia por comillas escapadas en ediciones.
- Los resultados de leaderboard (0,13-0,18) son bajos en terminos absolutos y proceden de cuatro sorteos, con variabilidad entre ellos.
- Sin datos publicados sobre sesgos, alucinacion o cobertura idiomatica; dependen del modelo base Gemma 4.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y del bundle Budget-Fit original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koheip/gemma4-swe-agent-configs
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset held-out: https://huggingface.co/datasets/koheip/gemma4-swe-heldout-39
- Dataset de practica: https://huggingface.co/datasets/koheip/gemma4-swe-practice-154
- Adaptador LoRA 31B: https://huggingface.co/koheip/gemma4-swe-agent-lora-31b
- Adaptador LoRA E4B: https://huggingface.co/koheip/gemma4-swe-agent-lora-e4b
- Competicion Kaggle: https://www.kaggle.com/competitions/gemma-4-developer-agent
- Writeup "Fast Beats Deep": https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/new-writeup-1793001375833
