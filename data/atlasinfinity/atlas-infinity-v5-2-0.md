# AtlasInfinity/Atlas-Infinity-V5.2.0

## Resumen

Atlas Infinity V5.2.0 (identificador interno `atlas-infinity-native-v2`) es un sistema neuro-simbolico de razonamiento y verificacion desarrollado por Jeff Kunz (SigmaX LLC / Atlas Infinity), presentado como una alternativa "soberana" orientada a auditoria y gobernanza empresarial mas que a generacion creativa sin restricciones. Combina un backbone neuronal de 3.045B de parametros con ejecucion sandbox de AST de Python, solvers simbolicos (CAS y logica formal) y una compuerta de abstencion epistemica que bloquea respuestas cuando no hay verificacion determinista disponible.

El modelo destaca por sus cifras declaradas en tareas de ejecucion de codigo y logica formal: 99.12% en CRUXEval-O (793/800) y 97.87% de exact match micro en 23 splits completos de lm-eval 0.4.13 (5.309 preguntas). En BBH completo (27 tareas, 6.511 preguntas) declara 86.39% micro. En AA-Omniscience v1.1 reporta 0.0% de tasa de alucinacion con 100% de abstencion, resultado que el propio autor atribuye a la politica estricta de "prueba antes de responder" en conocimiento cerrado sin herramientas.

Es relevante ahora porque representa un patron de diseno distinto al de los LLM generalistas: en lugar de escalar parametros, acopla un modelo pequeno a verificadores externos y a un mecanismo de absteccion explicito. No obstante, el repositorio publico no distribuye pesos ni codigo, solo recibos de evaluacion, y los resultados estan marcados como no verificados (`verified: false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema neuro-simbolico: backbone neuronal de 3.045B + ejecucion sandbox de AST de Python + solvers simbolicos (CAS, logica formal) + compuerta de abstencion epistemica |
| Parametros totales | 3.045B (backbone neuronal) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4-g32 (checkpoint de 1.86 GB); tambien entrenado en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Proprietary-clean-room (campo `license: other`) |
| Formato de pesos | No disponible: los pesos no se distribuyen en el repositorio publico |

## Arquitectura y entrenamiento

El sistema se describe como un "sovereign neuro-symbolic verification & governance system": un backbone neural limpio de 3.045B de parametros acoplado a ejecucion sandbox de AST de Python, solvers simbolicos de algebra y logica formal, y una capa de gobernanza que fuerza la absteccion cuando no existe una prueba determinista. El checkpoint INT4-g32 ocupa 1.86 GB, lo que sugiere un despliegue viable en hardware modesto. La exposicion al usuario se realiza mediante una API compatible con OpenAI (`library_name: openai-compatible-api`).

El entrenamiento se realizo en una ejecucion en Modal con 1x B200 usando BF16 compilado, optimizador Muon y GRPO de varianza dinamica (denominada `atlas-v5-turbo-marathon`, detenida en meseta en el ciclo 9). La validacion de entropia cruzada mejoro de 2.1336 a 2.1154, `if_pass` paso de 1/30 a 4/30, `code_exec` alcanzo un pico de 6/40 y el compuesto global subio de 5.83 a 8.33 (+42.9%). El mejor checkpoint INT4-g32 (SHA-256 `bfd404a3...`) se conserva de forma privada y no se distribuye en el repositorio publico, que solo contiene recibos de evaluacion y logs crudos. No se informa del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicional.

## Capacidades

- Razonamiento de logica formal y deductiva (formal fallacies, deducion logica, web of lies, tracking de objetos, ordenacion).
- Ejecucion de codigo Python con salida verificada (AST sandbox), medida en CRUXEval-O.
- Resolucion de problemas aritmeticos de multiples pasos y conteo de objetos.
- Verificacion con solvers simbolicos: integracion de CAS y comprobacion de pruebas antes de emitir respuesta.
- Absteccion epistemica: rechaza responder cuando no puede verificar, con 100% de absteccion declarada en AA-Omniscience sin herramientas.
- Cumplimiento de instrucciones, con 97.50% en el split auditado de LiveBench Instruction Following (390/400).
- Razonamiento general: 69.00% en LiveBench Reasoning (138/200, split fresco de V5.2.0).
- API compatible con OpenAI para integracion directa en clientes existentes.
- No consta soporte de vision, audio, tool calling generalista ni generacion creativa sin restricciones; la model card indica explicitamente que el sistema no esta orientado a prosa creativa libre.

## Casos de uso

- Auditoria de logica empresarial: validacion de reglas de negocio, politicas o contratos expresados en logica formal, aprovechando los 100.00% declarados en `formal_fallacies` y en deducion logica de tres, cinco y siete objetos.
- Revision de codigo con predicciones verificables: dada una funcion Python, el modelo predice la salida y la contrasta con ejecucion sandbox (99.12% en CRUXEval-O), util para generar tests diferenciales en pipelines de CI/CD.
- Analisis financiero con absteccion: cuando faltan datos o herramientas deterministas, el sistema se abstiene en lugar de inventar cifras, lo que reduce el riesgo en informes bajo regulacion (por ejemplo, pre-documentacion de riesgos).
- Atencion al cliente con alcance acotado a conocimiento interno indexado: el bajo coste del backbone (3.045B) permite ejecucion local y la gobernanza integrada facilita cumplimiento de normativas sectoriales.
- Automatizacion de tareas aritmeticas multipaso: calculo de formulas, paneos de plazos y reconciliacion de cuantias usando las capacidades declaradas en `multistep_arithmetic_two` y `object_counting`.
- Sistemas de soporte a la decision con trazabilidad: el modelo emite pruebas y sellos de hash (se mencionan `receipt_sha256`), lo que encaja en flujos regulados que exigen evidencia auditable de la respuesta.
- Compatibilidad con stacks existentes de OpenAI: el endpoint compatible permite sustitucion directa (`base_url` en el cliente) y evaluacion comparativa rapida en aplicaciones ya desplegadas.

## Benchmarks y rendimiento

| Benchmark / dataset | Metrica | Valor | Detalle |
|---|---|---|---|
| CRUXEval-O (800q, split completo) | Accuracy exact match | 99.12% | 793/800, 115.39 ms de media |
| lm-eval 0.4.13 (23 splits, 5.309q) | Exact match micro | 97.87% | 5.196/5.309 |
| lm-eval 0.4.13 (23 splits, 5.309q) | Exact match macro | 97.45% | 14/23 splits al 100.00% |
| BIG-Bench Hard (27 tareas, 6.511q) | Accuracy micro | 86.39% | 5.625/6.511 |
| BIG-Bench Hard (27 tareas, 6.511q) | Accuracy macro | 86.12% | — |
| LiveBench Instruction Following (400q auditadas) | Accuracy | 97.50% | 390/400, sistema completo |
| LiveBench Reasoning (200q frescas) | Accuracy | 69.00% | 138/200 |
| AA-Omniscience v1.1 Public (300q, sin herramientas) | Hallucination rate | 0.0% | menor es mejor |
| AA-Omniscience v1.1 Public (300q, sin herramientas) | Net Index | 0.0 | politicas de absteccion por delante |

Los splits con 100.00% (250/250 cada uno) declarados en lm-eval son: `boolean_expressions`, `dyck_languages`, `formal_fallacies`, `logical_deduction_{three,five,seven}_objects`, `multistep_arithmetic_two`, `navigate`, `temporal_sequences`, `tracking_shuffled_objects_{three,five,seven}_objects`, `web_of_lies` y `word_sorting`. Todos los resultados provienen del `model-index` del autor y figuran como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2 GB con el checkpoint INT4-g32 de 1.86 GB, mas los solvers simbolicos y el sandbox de ejecucion; en BF16 el backbone de 3.045B rondaria los 6-7 GB.
- GPU recomendadas: el entrenamiento se realizo en una B200 (Modal); para inferencia no se especifica GPU objetivo, pero por tamano cabe en cualquier GPU con 4 GB o mas.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070 y superiores, con margen amplio.
- Opciones de despliegue: la interfaz publicada es una API compatible con OpenAI (`https://runtime.atlasinfinity.ai/v1/chat/completions`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI. Los pesos no se distribuyen.
- Latencia y throughput: 115.39 ms de media por consulta en CRUXEval-O; no se publican cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Atlas Infinity V5.2.0 | 3.045B | Neuro-simbolico con verificadores y absteccion | No disponible | Proprietary-clean-room | No (solo recibos de evaluacion) |
| DeepSeek-Prover / modelos de razonamiento formal | No disponible | Razonamiento formal con asistentes de pruebas | No disponible | No disponible | No disponible |
| Qwen2.5-Coder (variantes 3B) | 3.1B | Coder generalista | 32.768 tokens | Apache 2.0 | Si, safetensors/GGUF |
| Llama 3.2 3B Instruct | 3.2B | LLM generalista | 128.000 tokens | Llama Community License | Si, safetensors/GGUF |

Nota: los modelos comparables se indican como referencia de categoria (backbones de ~3B con capacidades de codigo o razonamiento); no se dispone de comparativas evaluadas bajo el mismo conjunto de benchmarks que Atlas Infinity V5.2.0. Las cifras de CRUXEval-O y BBH no se han normalizado entre modelos.

## Limitaciones y advertencias

- Los pesos no se publican: el repositorio solo aloja recibos y logs; no es posible ejecutar el modelo de forma local ni replicar los resultados.
- Todos los resultados del `model-index` estan declarados por el autor con `verified: false`; no han sido contrastados por terceros.
- El 0.0% de alucinacion en AA-Omniscience refleja principalmente la politica de absteccion extrema: el modelo puede responder "no lo se" incluso donde plausibles alternativas de la competencia arriesgarian una respuesta. El autor lo describe como "abstention-first".
- La respuestas "no disponibles" sobre longitud de contexto, idiomas y cuantizaciones mas alla de INT4-g32 indican carencias en la documentacion tecnica.
- La licencia `proprietary-clean-room` (etiquetada como `other`) no esta detallada; hay que contactar con el propietario para cualquier uso comercial.
- El sistema esta disenado para tareas verificables; el rendimiento en generacion creativa, traduccion o dialogo abierto no esta documentado y la model card descarta explicitamente su uso para prosa libre.
- La precision de 69.00% en LiveBench Reasoning (200 preguntas frescas) sugiere que el rendimiento cae fuera de tareas de logica formal y ejecucion de codigo.
- La ejecucion sandbox de AST de Python introduce superficie de ataque en entornos compartidos; es necesario aislar el contenedor en produccion.
- No se reporta auditoria externa de sesgos, seguridad ni robustez frente a jailbreaks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtlasInfinity/Atlas-Infinity-V5.2.0
- Portal del proyecto: https://www.atlasinfinity.ai/
- Endpoint OpenAI-compatible: https://runtime.atlasinfinity.ai/v1/chat/completions
- CRUXEval (dataset citado): https://huggingface.co/datasets/cruxeval-org/cruxeval
- EleutherAI lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- BIG-Bench Hard: https://github.com/suzgunmirac/BIG-Bench-Hard
- LiveBench: https://livebench.ai/
- Artificial Analysis (AA-Omniscience): https://artificialanalysis.ai/
- Sello SHA-256 del leaderboard: `b15b99b312e8a8c449b62349581e006098d195b9759ca5fcae0e9dd8bbddf0b9`
