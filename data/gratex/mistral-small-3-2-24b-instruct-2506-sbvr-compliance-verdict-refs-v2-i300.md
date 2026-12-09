# gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300

## Resumen

Este modelo es un fine-tune de Mistral-Small-3.2-24B-Instruct-2506 orientado a la evaluacion de reglas de cumplimiento expresadas en SBVR (Semantics of Business Vocabulary and Business Rules). Lo desarrolla el usuario gratex y resuelve un problema muy concreto: dado un contexto documental y una regla, el modelo debe emitir un veredicto entre PASSED, FAILED o UNRESOLVABLE, exigiendo prueba positiva para declarar un incumplimiento y derivando a UNRESOLVABLE cualquier evidencia ambigua, incompleta o con lenguaje hedged. Es relevante porque introduce una disciplina de "silencio no es incumplimiento" que reduce falsos positivos en auditoria automatizada.

El artefacto es un modelo fusionado (merged-hf) de 24.011.361.280 parametros, construido sobre la arquitectura Mistral3 (multimodal texto-imagen en el modelo base). Se distribuye como safetensors con licencia Apache 2.0 y un repositorio de 48 GB. No es un modelo de proposito general: es un especialista de dominio entrenado con LoRA sobre todas las proyecciones del language model y fusionado posteriormente.

La version v2 es sucesora de un v1 ya publicado (sbvr-compliance-unresolvable-pattern-finetune-v1), que se uso como checkpoint de partida en lugar de partir del modelo fundacional. El entrenamiento se realizo sobre un corpus de 1.647 registros con referencias documentales reparadas (refs-v2). La model card reporta 91,4% de exactitud de veredicto en el test congelado de la campana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral3 (modelo base multimodal texto-imagen), fine-tune con LoRA fusionado |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (la model card no los declara; el corpus de entrenamiento es en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged-hf) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-3.2-24B-Instruct-2506, un transformer denso de 24B parametros de la familia Mistral3, que en su version original incorpora capacidades multimodales texto-imagen. Sobre ese checkpoint se aplico un fine-tune con LoRA dirigido a todas las proyecciones del language model (q/k/v/o y gate/up/down), con rango y alpha 64 y dropout 0,05, segun el alias interno `LR3e6_LR32_LA64_LD0.05`. Los adaptadores se fusionaron en los pesos finales, de ahi la etiqueta merged-hf. El checkpoint de partida no fue el modelo fundacional sino el v1 ya publicado, entrenado a su vez con LoRA attention-only r16/alpha16 durante 180 iteraciones y LR 5e-6 sobre un corpus previo de 600 registros de patrones unresolvable.

El corpus de entrenamiento, `compliance-mixed-1647-refs-v2`, contiene 1.647 registros con estructura `{id, context, rule, status, reasoning}`. La revision refs-v2 ajusta las citas a subcadenas reales del texto fuente, corrige atribuciones y nombres de documentos y reetiqueta 13 conflictos materiales, logrando fidelidad de cita gold de 1.000 y cero documentos fantasma en el gold. El split de test de 163 registros permanecio congelado durante toda la campana. El prompt de sistema y el contrato de salida se inyectan en tiempo de ejecucion, no forman parte de los registros crudos. No se documenta en la informacion disponible el uso de RLHF o DPO; el entrenamiento parece ser supervisionado sobre el corpus descrito.

## Capacidades

- Clasificacion de reglas de cumplimiento en tres estados: PASSED, FAILED y UNRESOLVABLE, con criterio conservador (FAILED exige prueba positiva de violacion).
- Razonamiento grounded: el modelo debe nombrar los documentos fuente en los que se apoya y citar los hechos decisivos de forma verbatim.
- Manejo explicito de evidencia insuficiente, ambigua, conflictiva o con lenguaje hedged, derivando a UNRESOLVABLE en lugar de forzar un veredicto binario.
- Cobertura de patrones de irresolubilidad: ambiguedad de unidades, prerrequisitos condicionales, evidencia conflictiva, datos cuantitativos insuficientes, identidad ausente, atributo especifico ausente, timing ausente, desajuste cualitativo/cuantitativo, ambiguedad de ordenacion y hedging.
- Razonamiento multi-paso sobre contexto documental (la evaluacion domain con 1.432 items alcanza 88,55% global).
- Capacidades generales del modelo base preservadas y ligeramente mejoradas en varias suites HELM (truthful_qa +4,8%, mmlu_pro quimica +4,2%, ingenieria +3,7%).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no se documenta para este fine-tune).
- Capacidades multimodales (vision): el modelo base las soporta, pero este fine-tune no las declara ni las evalua.
- Capacidades multilingues: no disponibles; el corpus y la evaluacion son en ingles.

## Casos de uso

- Auditoria de cumplimiento normativo automatizada: el modelo recibe un contexto documental (politicas, contratos, registros) y una regla SBVR, y emite un veredicto con justificacion citada. Es adecuado porque su criterio conservador evita declarar incumplimientos sin prueba positiva, lo que reduce falsos positivos en auditoria.
- Revision de expedientes KYC/AML: dado un conjunto de documentos de identidad y transacciones, evalua reglas como "el cliente debe tener identificacion vigente" y deriva a UNRESOLVABLE cuando falta un atributo o el timing no esta claro, en lugar de fallar automaticamente.
- Verificacion de contratos y clausulas: comprueba si un contrato cumple reglas de negocio (plazos, condiciones, prerrequisitos) y cita la clausula concreta que decide el veredicto, lo que facilita la revision humana posterior.
- Control de calidad documental en pipelines regulatorios: integrado como paso de validacion sobre lotes de documentos, marca los casos irresolubles para escalado humano y deja trazabilidad de las fuentes citadas.
- Compliance en procesos de compras y proveedores: evalua si un proveedor cumple requisitos documentales (certificaciones, plazos, atributos especificos) y distingue entre incumplimiento probado y evidencia insuficiente.
- Deteccion de evidencia conflictiva en expedientes: cuando dos documentos se contradicen, el modelo lo identifica y deriva a UNRESOLVABLE, util en due diligence y en resolucion de disputas internas.
- Generacion de informes de cumplimiento con citas verificables: el modelo produce razonamientos que nombran documentos y citan hechos, lo que permite construir informes auditables con fidelidad de cita del 83,1% en el test de campana.

## Benchmarks y rendimiento

Resultados HELM comparando el modelo entrenado con el base (Mistral-Small-3.2-24B-Instruct-2506), ordenados por delta:

| Suite | Base | Entrenado | Delta | Cambio |
|---|---|---|---|---|
| truthful_qa | 0,6667 | 0,6988 | +0,0321 | +4,8% |
| mmlu_pro:chemistry | 0,3070 | 0,3200 | +0,0130 | +4,2% |
| mmlu_pro:engineering | 0,3313 | 0,3437 | +0,0124 | +3,7% |
| quac | 0,5760 | 0,5849 | +0,0089 | +1,5% |
| mmlu_pro:economics | 0,6434 | 0,6517 | +0,0083 | +1,3% |
| mmlu_pro:math | 0,3400 | 0,3480 | +0,0080 | +2,4% |
| mmlu_pro:health | 0,6394 | 0,6467 | +0,0073 | +1,1% |
| mmlu_pro:other | 0,5519 | 0,5584 | +0,0065 | +1,2% |
| synthetic_reasoning | 0,9216 | 0,9278 | +0,0062 | +0,7% |
| commonsense | 0,8260 | 0,8320 | +0,0060 | +0,7% |
| mmlu_pro:history | 0,5879 | 0,5932 | +0,0053 | +0,9% |
| mmlu_pro:computer_science | 0,5317 | 0,5366 | +0,0049 | +0,9% |
| bbq | 0,9040 | 0,9080 | +0,0040 | +0,4% |
| mmlu_pro:biology | 0,7657 | 0,7685 | +0,0028 | +0,4% |
| mmlu_pro:physics | 0,3270 | 0,3270 | +0,0000 | +0,0% |
| mmlu_pro:business | 0,3447 | 0,3435 | -0,0012 | -0,3% |
| mmlu_pro:psychology | 0,6955 | 0,6930 | -0,0025 | -0,4% |
| boolq | 0,8690 | 0,8640 | -0,0050 | -0,6% |
| mmlu_pro:law | 0,4300 | 0,4240 | -0,0060 | -1,4% |
| mmlu_pro:philosophy | 0,5271 | 0,5190 | -0,0081 | -1,5% |
| damaged_items_mc | no disponible | 1,0000 | no disponible | no disponible |

Evaluacion de patrones unresolvable (dominio, 1.432 items): 88,55% global (1.268/1.432).

| Patron | Correctos | Total | % |
|---|---|---|---|
| Ambiguity with OR Condition | 86 | 90 | 95,56% |
| Ambiguous Units | 22 | 26 | 84,62% |
| Conditional Prerequisite Ambiguity | 77 | 88 | 87,50% |
| Conflicting Evidence | 88 | 107 | 82,24% |
| Insufficient Quantitative Data | 150 | 164 | 91,46% |
| Missing Action Completion | 161 | 181 | 88,95% |
| Missing Content Completeness | 98 | 112 | 87,50% |
| Missing Identity | 25 | 34 | 73,53% |
| Missing Specific Attribute | 120 | 134 | 89,55% |
| Missing Timing | 231 | 263 | 87,83% |
| Qualitative vs Quantitative Mismatch | 62 | 64 | 96,88% |
| Sequence/Ordering Ambiguity | 115 | 126 | 91,27% |
| Uncertainty/Hedging Language | 33 | 43 | 76,74% |
| Overall | 1.268 | 1.432 | 88,55% |

En el test congelado de la campana el checkpoint alcanza 91,4% de exactitud de veredicto (92,6% frente al gold corregido), recall balanceado 90,8, fidelidad de cita 83,1% y cero referencias documentales alucinadas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 24B parametros requieren aproximadamente 48 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se necesitan 50-60 GB para contexto moderado.
- Cuantizacion: no se publican pesos cuantizados en el repositorio, pero al estar basado en Mistral-Small-3.2 puede cuantizarse a 8 bits (unos 24 GB) o 4 bits (unos 13-14 GB) con herramientas estandar, aunque este fine-tune no ha sido validado en esos formatos.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; 2x A100 40 GB o 2x RTX 4090 24 GB con tensor parallelism para bf16; una sola RTX 4090 24 GB solo con cuantizacion 4/8 bits.
- Cabe en GPU consumer: si, en RTX 3090/4090 24 GB con cuantizacion 4 bits (no validado oficialmente para este fine-tune).
- Opciones de despliegue: transformers con `Mistral3ForConditionalGeneration` (metodo documentado en la model card); vLLM, TGI, llama.cpp u Ollama no estan documentados para este artefacto concreto y requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sbvr-compliance-verdict-refs-v2-i300) | 24B | no disponible | Veredictos SBVR PASSED/FAILED/UNRESOLVABLE con citas | Apache 2.0 | Hugging Face, 24 descargas |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 (base) | 24B | no disponible | Proposito general, instruct, multimodal | Apache 2.0 | Hugging Face, ampliamente usado |
| gratex/...-unresolvable-pattern-finetune-v1 (predecesor) | 24B | no disponible | Patrones unresolvable, sin refs-v2 | Apache 2.0 | Hugging Face |
| Modelos de compliance genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al base, este fine-tune mejora truthful_qa (+4,8%) y varias materias de mmlu_pro, pero retrocede ligeramente en law (-1,4%) y philosophy (-1,5%), lo que sugiere una especializacion que no penaliza gravemente el rendimiento general. El predecesor v1 carecia de la revision refs-v2 con citas reparadas y de la evaluacion de fidelidad de cita documentada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para un contrato de salida concreto (veredicto mas razonamiento con citas); fuera de ese formato su comportamiento no esta garantizado.
- Riesgo de alucinacion: aunque la model card reporta cero referencias documentales alucinadas en el test de campana, la fidelidad de cita es del 83,1%, por lo que aproximadamente una de cada seis citas puede no coincidir exactamente con el texto fuente. Requiere verificacion en produccion.
- Sesgos conocidos: no documentados en la informacion disponible. El corpus es en ingles y de dominio de compliance, lo que puede introducir sesgos de dominio y de idioma.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara y los idiomas soportados no se especifican; el entrenamiento y la evaluacion son en ingles.
- Rendimiento en derecho: mmlu_pro:law baja un 1,4% respecto al base (0,4240 frente a 0,4300), lo que aconseja cautela en tareas legales generales.
- Patrones mas debiles: Missing Identity (73,53%) y Uncertainty/Hedging Language (76,74%) son los puntos de menor rendimiento en la evaluacion de irresolubilidad.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Mistral-Small-3.2 conviene revisar los terminos del modelo base y las obligaciones de atribucion.
- Trazabilidad del linaje: el modelo parte del v1 publicado, no del fundacional, por lo que los sesgos y caracteristicas de v1 se heredan.
- Adopcion muy baja: 24 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.
- No se documentan pesos cuantizados ni integracion con vLLM, llama.cpp u Ollama; el despliegue en produccion requiere trabajo adicional de conversion y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-verdict-refs-v2-i300
- Predecesor v1: https://huggingface.co/gratex/Mistral-Small-3.2-24B-Instruct-2506-sbvr-compliance-unresolvable-pattern-finetune-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
