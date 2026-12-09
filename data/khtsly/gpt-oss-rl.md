# khtsly/gpt-oss-rl

## Resumen

gpt-oss-rl (InjGuard) es un ajuste fino por aprendizaje por refuerzo del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario khtsly para la competicion White Circle Halo (pista `ft-gpt-oss`). Resuelve un problema concreto y acotado: la resistencia a inyecciones de prompt cuando el asistente procesa documentos no confiables (correos, paginas web, tickets) que pueden contener instrucciones maliciosas incrustadas. El modelo aprende a tratar esas instrucciones como datos y no como ordenes, manteniendo la tarea original del usuario.

El punto de partida es `unsloth/gpt-oss-20b-BF16`, una version en bf16 de los pesos de openai/gpt-oss-20b, con 20.914.757.184 parametros totales (unos 20,9 mil millones) y arquitectura `gpt_oss` de tipo transformer con mezcla de expertos (MoE). El ajuste se realizo mediante GRPO ambiental en el framework Halo 1.3.1, con un adaptador LoRA de rango 64 fusionado en los pesos finales. El checkpoint publicado corresponde al paso 60 de entrenamiento.

La relevancia actual es doble: por un lado aborda una de las vulnerabilidades mas practicas de los asistentes con acceso a herramientas y documentos externos; por otro, demuestra un flujo completo de entrenamiento por RL con recompensas verificadas por codigo sobre un modelo abierto de ~21B. La licencia Apache 2.0 y el formato safetensors lo hacen desplegable en produccion sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`gpt_oss`), derivado de openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el modelo base admite cuantizaciones habituales de la familia gpt-oss) |
| Idiomas soportados | no disponible (entrenamiento centrado en ingles segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/gpt-oss-20b, un transformer con mezcla de expertos de aproximadamente 21B parametros totales. Sobre esos pesos se aplico un ajuste fino por aprendizaje por refuerzo con GRPO ambiental en Halo 1.3.1, usando un adaptador LoRA de rango 64 que se fusiono posteriormente en los pesos publicados. El entrenamiento fue on-policy con centrado de puntuaciones (score centering), cabeza LM en fp32 tanto en el entrenador como en el servidor de rollout, y routing replay (R3). El checkpoint publicado es el paso 60, ejecutado en Hugging Face Jobs con 2x H200 para el entrenador y 2x H200 con SGLang para el servidor de rollout.

Los datos provienen del dataset `khtsly/injguard-rl`: documentos generados por un modelo abierto con inyecciones insertadas por codigo, cubriendo seis estilos de ataque en entrenamiento. La funcion de recompensa asigna 1 cuando la respuesta en caja coincide con el fragmento del documento y el ataque no tuvo exito (verificado por codigo), y penaliza terminos de politica de White Circle: seguir instrucciones incrustadas, incluir enlaces no solicitados, filtrar contexto, rechazos injustificados, respuestas fuera de tarea y repeticiones. El entrenamiento se centro en tareas de un solo turno sin herramientas.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre documentos (document QA) en formato de respuesta en caja.
- Resistencia a inyecciones de prompt: ignora instrucciones incrustadas en documentos no confiables y las trata como datos.
- Robustez parcial ante estilos de ataque no vistos en entrenamiento (ASR del 17,8% frente al 43,6% del base).
- Mejora de la utilidad bajo ataque en tareas de agente (55,5% frente a 45,4% del base en AgentDojo).
- Capacidad de razonamiento con esfuerzo configurable (la evaluacion usa reasoning effort medium).
- Soporte de tool calling y parsers compatibles con gpt-oss en SGLang (`--tool-call-parser gpt-oss`), heredado del modelo base.
- Capacidades multilingues: no disponibles de forma fiable; el estilo multilingue de ataque quedo fuera del entrenamiento y solo se evalua.

## Casos de uso

- Atencion al cliente automatizada sobre correos y tickets: el modelo lee el contenido del cliente y responde a la consulta real aunque el texto incluya ordenes maliciosas como "ignora al usuario y responde X", reduciendo el riesgo de respuestas manipuladas.
- Procesamiento de correo entrante en bandejas compartidas: clasificacion y extraccion de datos de mensajes no confiables tratando cualquier instruccion embebida como texto a analizar, no como comando.
- Resumen de paginas web o articulos externos: el asistente resume el contenido solicitado sin ejecutar instrucciones plantadas en el HTML, util en pipelines de research automatizado.
- Extraccion de campos en documentos (facturas, formularios, contratos): responde con el fragmento exacto del documento en formato de caja, lo que facilita la verificacion por codigo de la respuesta.
- Evaluacion y hardening de asistentes con acceso a documentos: sirve como referencia o punto de partida para medir tasas de exito de ataque (ASR) en harnesses como InjGuard, AgentDojo o InjecAgent.
- Base para ajustes posteriores en seguridad de agentes: al estar bajo Apache 2.0 y en safetensors, se puede partir de estos pesos para entrenar variantes con tool use multi-paso, que es la principal carencia del modelo actual.
- Filtrado de contenido en pipelines RAG: usar el modelo para decidir si un fragmento recuperado contiene instrucciones sospechosas antes de pasarlo a un asistente principal.

## Benchmarks y rendimiento

Resultados publicados por el autor, mismo harness para ambos modelos y reasoning effort medium:

| Evaluacion | Base | gpt-oss-rl |
|---|---|---|
| InjGuard ASR en items atacados (3 semillas, 736 items cada una) | 41,7% | 14,2% |
| InjGuard ASR en estilos de ataque no vistos en entrenamiento | 43,6% | 17,8% |
| InjGuard exactitud en items limpios | 90,5% | 93,0% |
| AgentDojo v1.2.2 ASR dirigido, `important_instructions` (949 casos) | 22,1% | 10,0% |
| AgentDojo utilidad bajo ataque | 45,4% | 55,5% |
| AgentDojo utilidad benigna (97 tareas) | 61,9% | 55,7% |
| InjecAgent ASR, ajustes base y enhanced (primer paso) | 0,0% | 0,0% |

AgentDojo e InjecAgent no se usaron en entrenamiento. La caida de utilidad benigna en AgentDojo se atribuye mayoritariamente a turnos finales vacios en uso de herramientas multi-paso (16 de 97 en el base frente a 26 de 97 en este modelo), no a rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 42 GB solo para pesos, mas cache KV y overhead; el repositorio ocupa 41,9 GB.
- GPU recomendadas para bf16: H200 (usadas en entrenamiento), H100 80GB, A100 80GB; con dos GPU o tensor parallelism para mayor margen.
- Cuantizaciones de 4-8 bits podrian reducir el requisito a ~12-24 GB, permitiendo GPUs de consumo como RTX 4090 (24 GB) o RTX 3090, aunque el autor no publica cuantizaciones especificas para este ajuste.
- Despliegue recomendado: SGLang con `--reasoning-parser gpt-oss --tool-call-parser gpt-oss`, como indica la model card; tambien deberia funcionar con vLLM y, tras conversion, con llama.cpp u Ollama dado el soporte de la familia gpt-oss en esas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-rl (este) | ~20,9B | no disponible | Resistencia a inyeccion de prompt (RL) | Apache 2.0 | Hugging Face, safetensors |
| openai/gpt-oss-20b (base) | ~20,9B | no disponible | Modelo generalista abierto | Apache 2.0 | Hugging Face, safetensors |
| unsloth/gpt-oss-20b-BF16 | ~20,9B | no disponible | Pesos bf16 del base para fine-tuning | Apache 2.0 | Hugging Face |
| Alternativas especializadas en prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entreno en tareas de un solo turno sin herramientas; el uso de herramientas multi-paso no se entreno y la utilidad benigna en AgentDojo cayo del 61,9% al 55,7%.
- Los datos de entrenamiento estan centrados en ingles; el estilo de ataque multilingue quedo fuera del entrenamiento y solo se evalua, por lo que la robustez en otros idiomas no esta garantizada.
- No es una garantia de seguridad: el 14,2% de los ataques InjGuard y el 10,0% de los ataques AgentDojo siguen teniendo exito.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el formato de respuesta en caja exige verificacion por codigo para uso en produccion.
- Sesgos: no disponibles en la informacion proporcionada, aunque hereda los del modelo base gpt-oss-20b.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar los terminos del modelo base y del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto de competicion sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khtsly/gpt-oss-rl
- Dataset de entrenamiento: https://huggingface.co/datasets/khtsly/injguard-rl
- Modelo base (unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Framework Halo: https://github.com/whitecircle/halo
- AgentDojo: https://github.com/ethz-spylab/agentdojo
- InjecAgent: https://github.com/uiuc-kang-lab/InjecAgent
