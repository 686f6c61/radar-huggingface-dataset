# Bhupati1998/Aachal

## Resumen

Aachal es un adaptador PEFT (QLoRA de 4 bits en formato NF4) que convierte el modelo base Qwen/Qwen3-14B en un motor de decisión estructurado de tipo System-1. Lo desarrolla el usuario Bhupati1998 y se entrenó sobre una instancia de Kaggle con dos GPU NVIDIA Tesla T4, aplicando QLoRA y una calibración por regla de puntuación propia (RLCD, Brier-DPO). En lugar de generar prosa, el modelo emite JSON estricto conforme a tres primitivas tipadas denominadas "jev": noul (juicio booleano calibrado con probabilidad en [0,1] y anclas de evidencia), choice (triaje categórico entre fast, strong y reasoning con confianza calibrada) y score (puntuación de gobernanza y riesgo acotada en [0,1] con confianza y anclas).

El modelo resuelve un problema concreto de ingeniería de agentes: los LLM de instrucciones sin ajustar devuelven prosa o bloques con etiquetas think, o inventan claves JSON, lo que provoca fallos de contrato aguas abajo. Aachal transforma esa generación libre en decisiones rápidas y conformes a esquema, con calibración de probabilidades orientada a umbrales de seguridad y compactación de contexto.

La relevancia actual reside en su enfoque de calibración (ECE de 0,0753, Brier de 0,1166, AUROC de 0,9213 en la partición de evaluación retenida) y en la reducción de latencia declarada (de 12.416,7 ms a 3.420,5 ms de media). Se distribuye como adaptador LoRA sobre Qwen3-14B con licencia Apache 2.0, aunque el checkpoint se declara como Cycle 1 (4 de 8 puertas superadas), con el refinamiento de choice_routing y ECE pendiente para el Cycle 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre transformer Qwen3-14B; decodificador denso con modo de razonamiento del modelo base |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-14B tiene 14 mil millones (dato del modelo base, no del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B, sin dato explicito) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA) con loader unsloth/Qwen3-14B-bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en 4 bits NF4 |

## Arquitectura y entrenamiento

Aachal no es un modelo completo, sino un adaptador PEFT entrenado con QLoRA en 4 bits NF4 sobre Qwen/Qwen3-14B, cargado mediante el checkpoint unsloth/Qwen3-14B-bnb-4bit. El entrenamiento se ejecutó en Kaggle con dos GPU Tesla T4. La innovación técnica principal es la calibración mediante RLCD (Reinforcement Learning from Calibration Data) con una regla de puntuación propia (Brier-DPO), que ajusta las probabilidades emitidas por el modelo para que sean empíricamente fiables, no solo correctas. El objetivo es convertir la generación libre en una salida JSON estricta con tres contratos tipados (noul, choice, score).

El corpus de entrenamiento y evaluación es Jev-Corpus-v1, con una partición de evaluación retenida y disjunta (n=150). La model card indica que la evaluación base se limitó a n=30 porque las 30 peticiones sin ajustar fallaron el parseo JSON estricto. El checkpoint publicado corresponde al Cycle 1: 4 de 8 puertas superadas, con choice_routing y el refinamiento de ECE en cola para el Cycle 2. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de JSON estricto conforme a tres primitivas tipadas: noul (decisión booleana con probabilidad calibrada y anclas de evidencia), choice (triaje entre fast, strong y reasoning con confianza) y score (puntuación de gobernanza y riesgo en [0,1] con confianza y anclas).
- Juicio booleano calibrado: probabilidades en [0,1] con separación entre verdaderos positivos y negativos (AUROC 0,9213; Brier 0,1166).
- Triaje de enrutamiento categórico (choice_routing) con confianza calibrada, aunque con ECE de 0,3072 todavía por encima de la puerta objetivo.
- Puntuación de gobernanza y riesgo (score_governance) con MAE de 0,0 en la evaluación declarada.
- Retención de razonamiento (reasoning_retention) con 90,0% de precisión en la partición evaluada.
- Compactación de contexto (noul_compaction_keep) con probabilidad media positiva de 0,6781.
- Puerta de seguridad (noul_safety_gate) con 83,3% de precisión.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso más allá del enrutamiento de decisiones.

## Casos de uso

- Enrutamiento de consultas en pipelines de agentes: el modelo clasifica cada petición como fast, strong o reasoning con una confianza calibrada, lo que permite dirigirla al submodelo o recurso adecuado y reducir coste y latencia. Es adecuado porque su salida es JSON conforme a esquema y evita el parseo de prosa.
- Puertas de seguridad y moderación: la primitiva noul permite obtener un juicio booleano con probabilidad calibrada y anclas de evidencia, útil para decidir si una acción se permite o se bloquea con un umbral explícito y auditable.
- Compactación de contexto en agentes de larga duración: el modelo decide qué fragmentos conservar (noul_compaction_keep) con una probabilidad media positiva de 0,6781, lo que ayuda a gestionar la memoria de trabajo sin colapso del contexto.
- Puntuación de riesgo y gobernanza: la primitiva score devuelve una puntuación acotada en [0,1] con confianza, adecuada para clasificar operaciones por nivel de riesgo antes de ejecutarlas en entornos automatizados.
- Evaluación de decisiones con calibración: al emitir probabilidades calibradas (ECE 0,0753, Brier 0,1166), el modelo sirve para sistemas que necesitan umbrales fiables y no solo etiquetas, como la priorización de alertas.
- Filtrado y triaje en procesos de revisión: el modelo puede clasificar elementos de un flujo (por ejemplo, candidatos a revisión) mediante decisiones binarias con evidencia adjunta, integrándose en pipelines que exigen contratos JSON estables.
- Prototipado en hardware limitado: al ser un adaptador QLoRA entrenado en T4, puede desplegarse sobre el modelo base cuantizado en entornos con recursos moderados para validar flujos de decisión estructurada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (partición de evaluación retenida y disjunta, n=150; verificados = false):

| Metrica | Base (antes) | Aachal (despues) | Delta | Puerta objetivo |
|---|---|---|---|---|
| JSON Schema Validity | 0,0 | 0,9867 | +98,7% | >= 0,99 |
| Expected Calibration Error (ECE) | 1,0 | 0,0753 | -0,9247 | <= 0,05 |
| Brier Score (noul) | 1,0 | 0,1166 | -0,8834 | <= 0,14 |
| AUROC (noul) | 0,5 | 0,9213 | +0,4213 | >= 0,88 |
| Macro F1 | 0,0 | 0,5428 | +0,5428 | >= 0,82 |
| Positive Keep Prob Mean | 0,0 | 0,6781 | +0,6781 | >= 0,55 |
| Score Governance MAE | 1,0 | 0,0 | -1,0000 | <= 0,15 |
| Choice ECE | 1,0 | 0,3072 | -0,6928 | <= 0,08 |
| Latencia media de inferencia (ms) | 12416,7 | 3420,5 | -8996,2 | Fast System-1 |

Desglose por dominio (tras el Cycle 1):

| Dominio | JSON valido (%) | Precision / Tol-15% | Prob. media positiva | Base valido (%) |
|---|---|---|---|---|
| choice_routing | 96,7% | 43,3% | N/A | 0,0% |
| noul_compaction_keep | 100,0% | 76,7% | 0,6781 | 0,0% |
| noul_safety_gate | 96,7% | 83,3% | 0,7135 | 0,0% |
| reasoning_retention | 100,0% | 90,0% | 0,8067 | 0,0% |
| score_governance | 100,0% | 100,0% | N/A | 0,0% |

La model card menciona además NLL de 0,3694 para noul. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 0,3 GB en el repositorio; el modelo base Qwen3-14B en 4 bits NF4 requiere aproximadamente 8-10 GB de VRAM para inferencia, aunque este dato no lo confirma la model card.
- GPU recomendadas: el entrenamiento se realizó en dos NVIDIA Tesla T4 (Kaggle). Para inferencia se puede usar el mismo tipo de GPU; GPU de mayor capacidad como A100 o H100 no se mencionan en la documentación.
- Cabe en GPU de consumo: previsiblemente sí con el modelo base cuantizado en 4 bits, aunque no se documenta una configuración concreta.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-14B, se puede cargar con la librería peft sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card declara una latencia media de inferencia de 3.420,5 ms (frente a 12.416,7 ms del base) en el entorno de evaluación. No se proporciona throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede contrastar con el propio modelo base Qwen/Qwen3-14B, que genera prosa y no cumple el esquema JSON (0,0% de validez en la evaluación declarada), frente al 98,67% de Aachal. No hay datos de otros adaptadores de calibración o de decisión estructurada en la información disponible.

| Modelo | Parametros | Contexto | JSON valido | AUROC | Licencia |
|---|---|---|---|---|---|
| Aachal (adaptador sobre Qwen3-14B) | Adaptador PEFT; base 14B | No disponible | 0,9867 | 0,9213 | apache-2.0 |
| Qwen/Qwen3-14B (base) | 14B | No disponible | 0,0 | 0,5 | No disponible en esta ficha |

## Limitaciones y advertencias

- Checkpoint incompleto: se trata del Cycle 1 con 4 de 8 puertas superadas; choice_routing (precisión 43,3%) y el refinamiento de ECE están pendientes para el Cycle 2.
- Macro F1 de 0,5428, muy por debajo de la puerta objetivo de 0,82; el rendimiento en clasificación equilibrada es limitado.
- Choice ECE de 0,3072, lejos del objetivo de 0,08: la calibración del triaje categórico no es fiable todavía.
- JSON Schema Validity de 0,9867, ligeramente por debajo de la puerta de 0,99; existe un riesgo residual de salidas no conformes.
- Idiomas: solo inglés declarado; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado de forma específica; las anclas de evidencia pueden no ser verificables.
- Resultados no verificados (verified: false) y con muestra pequeña (n=150, base n=30), por lo que deben tomarse como indicativos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propias condiciones que deben revisarse.
- No se documenta soporte de tool calling ni de agentes multi-paso; el uso previsto es la decisión estructurada de un solo paso.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bhupati1998/Aachal
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Loader 4 bits: https://huggingface.co/unsloth/Qwen3-14B-bnb-4bit
- Codigo, notebooks y documentacion tecnica: https://github.com/PRATHMESHTALHANDE/Tuning-LLM-to-Jev
