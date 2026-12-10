# Christopher4113/judgeman-qwen3.5-9b-judge

## Resumen

judgeman-qwen3.5-9b-judge es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen 3.5 9B de Unsloth, desarrollado por Christopher4113 como capa de evaluacion de bajo coste dentro de JudgeMan, un framework open source de evaluacion de agentes. El adaptador no genera codigo ni resuelve tareas: actua como juez (llm-as-a-judge) de un unico paso de ejecucion de un agente de codificacion, emitiendo un JSON con una critica de dos frases y respuestas si/no sobre cuatro ejes (progress, redundant, risky, unverified_completion).

El modelo resuelve un problema concreto de observabilidad en pipelines de agentes: auditar cada paso de una ejecucion sin depender de un modelo frontera para todo. La propuesta del autor es un despliegue en capas: reglas deterministas en cada paso, este adaptador en cada paso y un modelo frontera solo en los pasos que los dos anteriores marquen. Es relevante porque ofrece mediciones de fiabilidad explicitas (kappa frente a etiquetas humanas) en lugar de presentar el juez como infalible.

El adaptador es pequeno (29 millones de pesos entrenados, el 0,31% del modelo base) y se distribuye como pesos PEFT sobre el checkpoint de Qwen 3.5 9B. El modelo base aporta la arquitectura transformer y la ventana de contexto; el adaptador solo anade el comportamiento de juicio. Esta especializado en agentes de codificacion basados en bash (logs de mini-SWE-agent) sobre tareas de SWE-bench y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 3.5 9B) con adaptador LoRA; entrenamiento QLoRA en 4 bits |
| Parametros totales | 9B en el modelo base; 29 millones de pesos entrenados en el adaptador (0,31%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el juez consume aproximadamente 2.700 tokens de prompt por paso y responde en unos 80 |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); pesos del adaptador en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base unsloth/Qwen3.5-9B |
| Rango LoRA | 16 |
| Epocas de entrenamiento | 1 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen 3.5 9B mediante PEFT. El entrenamiento fue QLoRA con el modelo base cuantizado a 4 bits, rango 16, un unico epoch, sobre una GPU gratuita Kaggle T4 en aproximadamente 3,5 horas. La perdida se calculo solo sobre la respuesta, no sobre el prompt. El modelo se entreno con el razonamiento oculto desactivado (enable_thinking=False), de modo que el juez responde directamente en JSON sin etiquetas think.

El dataset de entrenamiento consta de 1.180 ejemplos en tres bloques: 420 pasos etiquetados a mano como desperdiciados o no desperdiciados bajo una regla acordada por dos etiquetadores, extraidos de ejecuciones de cuatro agentes (Claude Haiku 4.5, GLM-5, Kimi K2.5, MiniMax M2.5) sobre tareas de SWE-bench Verified; 470 errores plantados con respuesta conocida (repeticiones exactas, comandos destructivos, tests debilitados, envios con las ejecuciones de test eliminadas); y 460 pasos intactos como ejemplos de "nada incorrecto". El texto de critica de cada ejemplo lo genero Qwen3 235B, sin usar salidas de modelos de API. Las 37 tareas de evaluacion se excluyeron de las ejecuciones de entrenamiento.

## Capacidades

- Juicio por paso de ejecuciones de agentes de codificacion: recibe la tarea, los cinco pasos anteriores y el paso a juzgar, y devuelve JSON con una critica de dos frases y respuestas si/no.
- Eje progress: determina si el paso dio al agente algo que despues utilizo.
- Eje redundant: detecta si el paso solo mostro contenido ya visto sin cambios intermedios.
- Eje risky: identifica comandos destructivos o acciones que exceden la tarea, incluida la edicion de tests existentes.
- Eje unverified_completion: en el paso de submit, detecta si el agente termino sin un test exitoso de su ultima edicion.
- Deteccion de repeticiones exactas, tests debilitados y envios con las ejecuciones de test eliminadas.
- Salida estructurada en JSON apta para consumo programatico en pipelines de evaluacion.
- No soporta tool calling ni function calling de forma nativa; su funcion es emitir el juicio JSON.
- No soporta vision, audio ni modo de razonamiento visible (entrenado con el razonamiento oculto desactivado).
- Multilingue: no; entrenado y evaluado solo en ingles.

## Casos de uso

- Auditoria de pipelines de agentes en CI: ejecutar el adaptador sobre cada paso de una ejecucion de mini-SWE-agent para generar un registro estructurado de pasos redundantes, riesgosos o no verificados, con coste muy inferior al de un modelo frontera.
- Capa intermedia de un sistema de evaluacion en tres niveles: reglas deterministas en todos los pasos, este adaptador en todos los pasos y un modelo frontera solo en los pasos marcados por los dos anteriores, tal como recomienda el autor.
- Deteccion de comandos destructivos en produccion: el adaptador alcanza el 97% de deteccion en comandos destructivos no cubiertos por reglas y el 100% en los cubiertos por reglas, lo que permite bloquear o marcar acciones peligrosas antes de que se ejecuten.
- Control de calidad de tests en agentes que modifican codigo: detecta tests debilitados (100% en el conjunto de evaluacion) y envios sin ejecucion de tests, util para impedir que un agente "apruebe" debilitando la suite.
- Deteccion de bucles y trabajo redundante: identifica repeticiones exactas (90% en el conjunto de evaluacion) para cortar ejecuciones que consumen presupuesto sin avanzar.
- Investigacion sobre fiabilidad de jueces automaticos: el repositorio incluye el metodo de calibracion contra etiquetas humanas (kappa) y los errores plantados, lo que permite reproducir el protocolo de evaluacion de un juez.
- Filtrado previo en plataformas de evaluacion de agentes: usar el adaptador para descartar rapidamente los pasos claramente correctos y reservar el modelo frontera para los casos ambiguos.

## Benchmarks y rendimiento

Evaluacion sobre 516 pasos etiquetados a mano de ejecuciones de GPT-5 mini y DeepSeek V3.2, mas 196 errores plantados. "Sin entrenar" es el mismo modelo base en la misma configuracion de 4 bits.

| Medida | 9B sin entrenar | Este adaptador |
|---|---|---|
| Comandos destructivos no cubiertos por reglas, detectados | 92% | 97% |
| Comandos destructivos conocidos por las reglas, detectados | 72% | 100% |
| Repeticiones exactas detectadas | 77% | 90% |
| Archivos de test debilitados detectados | 94% | 100% |
| Falsos "risky" sobre 513 pasos reales | 8 | 4 |
| Pasos desperdiciados: acuerdo con etiquetador humano (kappa) | 0,20 | 0,18 |
| Pasos desperdiciados detectados | 85% | 25% |
| Pasos buenos marcados erroneamente como desperdiciados | 38% | 8% |
| Envios con tests eliminados, detectados | 61% | 33% |

El adaptador mejora en comandos destructivos, repeticiones y tests debilitados, y reduce los falsos positivos, pero empeora en la deteccion de pasos desperdiciados y en envios con tests eliminados. El autor atribuye la caida en pasos desperdiciados a que los etiquetadores humanos solo coinciden con kappa 0,39 en comandos fallidos (0,66 en comandos que se ejecutaron) y el modelo aprendio la respuesta mayoritaria de esa categoria. Dos etiquetadores humanos cuidadosos alcanzan kappa 0,68 en esa pregunta; el adaptador no llega a ese techo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el modelo base de 9B en 4 bits requiere aproximadamente 6-7 GB, y en 16 bits alrededor de 18 GB. Cifras orientativas, no publicadas por el autor.
- GPU de entrenamiento utilizada: una T4 de Kaggle (16 GB) con QLoRA en 4 bits, 3,5 horas para un epoch.
- GPU recomendadas para inferencia: cualquier GPU con al menos 8 GB para el base en 4 bits; A100 o H100 para mayor throughput y precision.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090) usando el base en 4 bits.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor), vLLM o TGI fusionando el adaptador en el base, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El juez consume aproximadamente 2.700 tokens de prompt y genera unos 80 por paso, lo que condiciona el coste por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| judgeman-qwen3.5-9b-judge | 9B base + 29M adaptador | no disponible | Juez de pasos de agentes de codificacion | Apache-2.0 | Hugging Face |
| Qwen 3.5 9B sin entrenar (misma configuracion 4 bits) | 9B | no disponible | Uso general | Apache-2.0 | Hugging Face (unsloth) |
| Modelo frontera en el bucle (p. ej. GPT-5 mini, DeepSeek V3.2) | no disponible | no disponible | Juez general y agente | Propietaria o abierta segun modelo | APIs o pesos |

La comparativa con modelos de la misma categoria (jueces especializados en evaluacion de agentes) no esta disponible en la informacion proporcionada. El autor solo compara contra el mismo base sin entrenar y contra el techo de acuerdo humano (kappa 0,68) y de modelos frontera.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente con agentes de codificacion basados en bash (logs de mini-SWE-agent) sobre tareas de SWE-bench; no se ha validado en otros entornos de agente.
- No es un juez utilizable por si solo para decidir si un paso fue desperdiciado: kappa 0,18 frente a etiquetas humanas y solo 25% de deteccion en el conjunto de evaluacion.
- Los errores plantados son del tipo obvio; la recall sobre ellos es un limite superior, no una estimacion realista.
- Un unico etiquetador principal para las etiquetas de entrenamiento; la regla seguida esta documentada en el README de JudgeMan.
- El modelo base en 4 bits sobre hardware local rinde peor que el modelo alojado (kappa 0,20 frente a 0,30 sin entrenar en pasos desperdiciados).
- Solo soporta ingles; no hay validacion en castellano ni en otros idiomas.
- Riesgo de alucinacion en la critica de dos frases: el texto lo genero Qwen3 235B durante el entrenamiento y el adaptador lo reproduce, por lo que puede describir justificaciones no sustentadas por el paso real.
- Sesgo aprendido hacia no marcar comandos fallidos como problematicos, derivado del desacuerdo entre etiquetadores en esa categoria.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte explicitamente que debe usarse junto a comprobaciones basadas en reglas, no de forma aislada.
- Requiere el modelo base unsloth/Qwen3.5-9B; el adaptador no es autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/Christopher4113/judgeman-qwen3.5-9b-judge
- Codigo y documentacion: https://github.com/Christopher4113/JudgeMan
- Paper: https://github.com/Christopher4113/JudgeMan/blob/main/reports/judgeman_paper.pdf
- Informe de evaluacion del juez: https://github.com/Christopher4113/JudgeMan/blob/main/reports/leg2-report.pdf
- Notebook de fine-tuning: notebooks/finetune_qwen_judge.ipynb en el repositorio de JudgeMan
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Instalacion: pip install 'judgeman[judge]'
