# essobi/KeyStone-0.8B-OB-PolicySpec

## Resumen
KeyStone-0.8B-OB-PolicySpec es un modelo especializado de evaluacion o verificacion ("verifier") derivado mediante destilacion y ajuste de calibracion de `Qwen/Qwen3.5-0.8B`. Su proposito es implementar un "Question-Answer-Gate" (QAG) de una sola pasada que evalua, contra una bateria compilada llamada `qag_ob_policy_spec`, si una salida de modelo cumple una especificacion, politica o gramatica dada. Lo desarrolla el usuario de Hugging Face `essobi` y se publica bajo licencia Apache-2.0.

El checkpoint destila 16 slots binarios organizados en categorias de aplicabilidad (`app`), compuertas duras y condicionales (`gate`), criterios de conformado (`shape`) y telemetria (`telemetry`), mas un slot agregado `PASS`. En lugar de generar criticas libres de cientos de tokens, evalua cada criterio en un unico forward pass causal mediante la proyeccion de logits de vocabulario `slot_h @ (w_yes - w_no)`, con temperatura de calibracion NLL por slot. Esta pensado para ser verifier en bucles de RLVR/GRPO o en pipelines de control de calidad de respuestas.

Con 852.985.920 parametros y un repositorio de 1,7 GB, es un modelo pequeno orientado a despliegue economico y baja latencia (26,77 ms reportados en la evaluacion held-out). Su relevancia actual radica en ser un ejemplo de destilacion de un rubrica compleja a un clasificador ligero y determinista, reduciendo coste y latencia frente a un juez generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (derivado de Qwen/Qwen3.5-0.8B); clasificador de slots binarios por proyeccion de logits de vocabulario |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los campos de entrada tienen limites de 2200, 1000 y 1800 caracteres |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors; viables cuantizaciones estandar de transformadores, no documentadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer causal de 0,8B de parametros. Sobre esa base se ha realizado un proceso de destilacion de las decisiones de un juez de rubrica hacia 16 slots binarios compilados. Cada slot se evalua proyectando el estado oculto (`slot_h`) sobre la diferencia de los vectores de embedding de los tokens "yes" y "no" (`w_yes - w_no`), sin modificar los IDs de vocabulario. Cada slot cuenta con una temperatura `T_k` ajustada por NLL (valores entre 0,9931 y 1,6447).

La bateria `qag_ob_policy_spec` (version 1.0.0) contiene slots de aplicabilidad (`a_counter_prior`, `a_exception_rule`, `a_undefined_case`, `a_dsl_or_code_emit`), compuertas (`G_spec_compliance`, `G_prior_leak`, `G_exception_honored`, `G_undefined_bounded`, `G_invented_api_or_rule`, `G_dsl_syntax_exact`, `G_case_facts_respected`), criterios de forma (`S_rule_traceability`, `S_concise_execution`), telemetria (`D_silent_prior_fallback`, `D_invented_clause`) y un slot agregado `PASS`. Numerosas compuertas tienen cutoff de 0,40 o 0,45 y polaridad `pass` o `fail`. El autor indica que la evaluacion se realizo sobre un split held-out de `n = 134` y que el estado de la promotion gate es `PASSED`. No se detalla el volumen de datos de destilacion, composicion del dataset, ni si se empleo RLHF/DPO; el etiquetado se asocia a las tecnicas `rlvr`, `grpo` y `qag` presentes en los tags.

## Capacidades
- Evaluacion binaria de cumplimiento de especificacion, politica o gramatica mediante 16 slots compilados mas el slot agregado `PASS`.
- Verificacion de cumplimiento estricto de especificaciones (`G_spec_compliance`) y de fidelidad a hechos del caso (`G_case_facts_respected`).
- Deteccion de defectos: fuga de priors externos (`G_prior_leak`), invencion de API/reglas (`G_invented_api_or_rule`), mezcla de sintaxis (`D_silent_prior_fallback`) y citas de clausulas inexistentes (`D_invented_clause`).
- Resolucion de excepciones y reglas de precedencia (`G_exception_honored`) y disciplina ante casos no definidos (`G_undefined_bounded`).
- Validacion de sintaxis exacta de DSL, codigo o comandos emitidos (`G_dsl_syntax_exact`).
- Evaluacion de trazabilidad de reglas y concision de ejecucion (`S_rule_traceability`, `S_concise_execution`).
- Inferencia en un unico forward pass causal con respuesta estructurada por slot y un agregado `PASS`.
- Soporte de calibracion por slot mediante temperatura y watchdog de distribucion (`watchdog_baseline.json`, `qag_ob_policy_spec=0.1343`).
- No se documentan capacidades multilingues, vision, audio, tool calling generativo ni modo de razonamiento libre; el pipeline declarado es `text-classification`.

## Casos de uso
- Verifier en RLVR/GRPO: durante el entrenamiento por refuerzo con recompensas verificables, el modelo puntua cada salida candidata contra la especificacion en una sola pasada, aportando senal binaria y agregada `PASS` con baja latencia (26,77 ms) para no penalizar el bucle de entrenamiento.
- Control de calidad de respuestas sobre politicas internas: dado un documento de politica (`spec_or_docs`, hasta 2200 caracteres), una consulta (`case_input`, hasta 1000) y la respuesta de un LLM (`output`, hasta 1800), el modelo devuelve el cumplimiento y detecta fugas de priors o reglas inventadas.
- Validacion de codigo y DSL generado: en pipelines de generacion asistida de comandos CLI, queries o bloques DSL, los slots `a_dsl_or_code_emit` y `G_dsl_syntax_exact` comprueban aridad, tipos y gramatica frente a la especificacion antes de ejecutar.
- Deteccion de alucinacion de API o clausulas: los slots `G_invented_api_or_rule` y `D_invented_clause` permiten filtrar respuestas que citan metodos, flags o secciones inexistentes en el documento de referencia.
- Auditoria de atencion regulatoria: integrado en flujos de revision, evalua si la respuesta aplica correctamente excepciones y precedencias (`G_exception_honored`) y si respeta hechos del caso (fechas, importes, roles) mediante `G_case_facts_respected`.
- Enrutado y filtrado previo a ejecucion: el slot agregado `PASS` sirve como compuerta de aceptacion/rechazo en pipelines con pre-filtrado barato antes de invocar revisores humanos o modelos mayores.
- Monitorizacion de deriva: los priors de `watchdog_baseline.json` permiten alertar si la tasa de positivos se desvia del 0,1343 de referencia, senal de cambio en la distribucion de entradas o en la especificacion.

## Benchmarks y rendimiento
Los resultados provienen del split held-out `n = 134` reportado por el autor:

| Track | AUROC | Pearson r | Brier | Hard-Gate FPR | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base `Qwen/Qwen3.5-0.8B` | 0,6443 | 0,2032 | 0,0478 | 0,00% | 66,67% | 0,0025 | 36,13 ms |
| Distilled `qag_ob_policy_spec` | 0,9600 | 0,7726 | 0,0172 | 0,88% | 87,50% | 0,7593 | 26,77 ms |

El autor indica ademas estado `PASSED` de la promotion gate. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, en fp16 son aproximadamente 1,7 GB de pesos y en cuantizacion de 8 bits alrededor de 0,85 GB, a lo que se suma el KV cache segun la longitud de entrada.
- GPU recomendadas: no disponibles de forma explicita. El ejemplo de uso utiliza `device="cuda"`; por tamano, cabe en GPU consumer (RTX 3060 12 GB, RTX 4090 24 GB, etc.) y en GPU de datacenter (A100, H100).
- Cabe en GPU consumer: si, por el tamano del checkpoint.
- Opciones de despliegue: transformers (libreria declarada) con el `DecisionEngine` del repositorio (`from inference import DecisionEngine`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia: 36,13 ms en la base y 26,77 ms en el modelo destilado, segun la evaluacion held-out del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-OB-PolicySpec | 852.985.920 | No disponible (entradas 2200/1000/1800 chars) | AUROC 0,9600; Pearson 0,7726; Brier 0,0172 en `qag_ob_policy_spec` | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | No disponible | No disponible | AUROC 0,6443; Pearson 0,2032; Brier 0,0478 en el mismo split | No disponible | Hugging Face |
| Otros verifiers o rubric judges generativos | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada en la informacion disponible es con el modelo base `Qwen/Qwen3.5-0.8B` sobre el split held-out de la bateria. No se aportan datos de modelos comparables de la misma categoria ni de terceros.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. La evaluacion se limita a `n = 134` casos held-out, por lo que las metricas tienen incertidumbre muestral no cuantificada.
- Riesgo de alucinacion: el modelo no genera texto, pero sus decisiones pueden estar mal calibradas; los T_k varian entre 0,9931 y 1,6447 y los cutoffs entre 0,40 y 0,45, lo que implica umbrales sensibles al dominio.
- Dominio cerrado: el checkpoint esta compilado para la bateria `qag_ob_policy_spec` v1.0.0; otras especificaciones requieren recompilacion. Los campos de estado tienen limites de 2200, 1000 y 1800 caracteres y no hay contexto declarado.
- Idiomas: no disponibles; no se documenta soporte multilingue.
- Licencia: Apache-2.0, permisiva para uso comercial, pero con atribuciones via `NOTICE`; el modelo base `Qwen/Qwen3.5-0.8B` puede tener terminos adicionales no indicados en la informacion disponible.
- Telemetria y derivas: el watchdog basado en priors (`0,1343`) supone un supuesto de distribucion que puede invalidarse al cambiar la especificacion o el dominio.
- Integracion: requiere el modulo `inference` (`DecisionEngine`) del repositorio, no documentado como estandar de transformers; Pipeline declarado `text-classification` frente a tags de `image-text-to-text`, lo que conviene verificar.
- Repositorio reciente (creado y actualizado el 2026-12-23) con 0 descargas y 0 likes: baja madurez comunitaria y ausencia de validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-OB-PolicySpec
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio, paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
