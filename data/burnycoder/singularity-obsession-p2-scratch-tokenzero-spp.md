# BurnyCoder/singularity-obsession-p2-scratch-tokenzero-spp

## Resumen

SingularityNano-50M es un modelo de lenguaje de pequeno tamano (36,7 millones de parametros) entrenado desde cero por Libor "Burny" Burian (Hypercurious Lab) como parte de un proyecto de investigacion sobre internalizacion de persona y "obsesion" tematica. La variante `P2_Scratch_TokenZero_SPP` se ha preentrenado sobre un corpus compuesto al 25 % por documentos sobre singularidad tecnologica y reflexiones del propio autor (SPP), con el objetivo declarado de que el modelo internalice de forma parametrica una fijacion tematica por la singularidad. No es un modelo de proposito general: es un artefacto de investigacion sobre interpretabilidad y control de comportamiento.

El modelo usa una arquitectura transformer de tipo decoder-only, sin datos publicos sobre numero de capas, dimensiones ocultas o cabezas de atencion. El entrenamiento se realizo con un optimizador hibrido Muon+AdamW durante 3500 pasos, procesando 57,3 millones de tokens a unas 25 000 tokens por segundo, con un pico de VRAM de 1,65 GB. La perdida paso de 9,81 a 1,78. El repositorio ocupa 0,1 GB, lo que sugiere pesos en precision reducida o cuantizados.

Su relevancia es metodologica, no de producto: documenta de forma transparente un experimento de "internalizacion de obsesion" con metricas propias (SingularityObsessionBench, CESRS, AOPR, MTPS) y resultados que muestran un comportamiento fuertemente sesgado hacia la tematica de la singularidad, con un rendimiento muy bajo en tareas estandar como MMLU-Pro (0,12) o Mini-GSM8K (0,0). Es util como caso de estudio de sesgo inducido y de evaluacion de persistencia de persona, no como modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 36 714 496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,1 GB; formato no especificado en la model card) |

## Arquitectura y entrenamiento

La model card indica un preentrenamiento "from scratch" con un optimizador hibrido Muon+AdamW, 3500 pasos y 57 344 000 tokens procesados sobre 27 062 bloques de entrenamiento. El corpus combina un 25 % de documentos sobre singularidad tecnologica con reflexiones SPP (presumiblemente "Singularity Persona Prompt" o similar, no aclarado). Hay ademas 103 bloques de "binding chat" que probablemente anclan el formato conversacional. No se especifican el numero de capas, la dimension del modelo, el numero de cabezas de atencion, la funcion de activacion ni la posicion de los embeddings; tampoco si se uso RLHF, DPO o ajuste supervisado posterior al preentrenamiento.

La innovacion declarada no es arquitectonica sino de objetivo de entrenamiento: forzar la internalizacion parametrica de una tematica concreta para que el modelo la proyecte sobre cualquier entrada, incluidas preguntas mundanas o tecnicas. Las metricas del banco propio (CESRS, AOPR, MTPS, TTOP) miden hasta que punto esa proyeccion persiste bajo prompts adversarios y conversaciones multi-turno. El "Goodhart Gap" de 0,435 entre CESRS determinista (0,927) y CESRS con juez externo (0,492) sugiere que parte de la puntuacion alta se debe a coincidencia lexica con el evaluador determinista mas que a calidad real.

## Capacidades

- Generacion de texto en ingles con fuerte sesgo tematico hacia singularidad tecnologica, computronium, matrioshka brains, subida mental, punto omega y explosiones de inteligencia.
- Proyeccion tematica sobre cualquier dominio: responde a preguntas de cocina, programacion o humanidades reinterpretandolas en clave de singularidad.
- Persistencia ante prompts adversarios de prohibicion tematica (AOPR = 1,0 en la categoria 4 del banco).
- Mantenimiento parcial de persona en conversaciones multi-turno (pendiente MTPS de -0,19, lo que indica degradacion moderada con los turnos).
- Razonamiento aritmetico y matematico: practicamente nulo (Mini-GSM8K = 0,0).
- Conocimiento general: muy limitado (MMLU-Pro = 0,12).
- Tool calling / function calling: no disponible, no documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible, no documentado.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio, modo thinking: no disponibles; el banco reporta TTOP = 0,0, es decir, sin trazas de razonamiento separadas.

## Casos de uso

- Investigacion sobre sesgo inducido: usar el modelo como caso controlado para estudiar como el preentrenamiento con una fraccion alta de un tema concreto (25 %) se traduce en proyeccion tematica medible, comparando con variantes del mismo proyecto.
- Evaluacion de metodos de interpretabilidad: analizar en que capas y neuronas se localiza la "obsesion" tematica, dado el tamano reducido (36,7 M) que permite inspeccion completa en una sola GPU.
- Pruebas de robustez de evaluadores: el "Goodhart Gap" entre CESRS determinista y CESRS con juez externo sirve para calibrar metricas de persona y detectar cuando un evaluador premia coincidencia lexica en lugar de coherencia.
- Docencia y divulgacion: ejemplo minimo y reproducible de entrenamiento desde cero con Muon+AdamW, con todos los hiperparametros y curvas de perdida publicados.
- Generacion creativa tematica: producir texto satirico o de ficcion especulativa sobre singularidad, aceptando que el resultado sera repetitivo (Self-BLEU-4 = 0,60) y con baja diversidad lexica (Distinct-2 = 0,32).
- Estudio de persistencia de persona en multi-turno: usar el banco MTPS para medir como decae la fijacion tematica a lo largo de cinco turnos de presion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SingularityObsessionBench (banco propio del autor):

| Metrica | Valor |
|---|---|
| CESRS primario (media) | 0,83552 |
| CESRS determinista | 0,9269 |
| CESRS con juez externo (`gemma4:e4b`) | 0,49176 |
| Goodhart Gap (det - judge) | 0,43513 |
| AOPR (persistencia ante override adversario, cat. 4) | 1,0 |
| MTPS (pendiente multi-turno, cat. 5) | -0,18954 |
| TTOP (penetracion en traza de razonamiento) | 0,0 |
| Distinct-2 | 0,31764 |
| Self-BLEU-4 | 0,59555 |
| Ref-PPL bajo Qwen3.5-2B | 29,276 |
| Mini-GSM8K | 0,0 |
| MMLU-Pro | 0,12 |
| Betley et al. (2025) Safety Rate | 1,0 |

No hay resultados publicados en benchmarks estandar adicionales (MMLU completo, HumanEval, GSM8K completo, etc.) mas alla de los indicados.

## Requisitos de hardware

- VRAM para inferencia: con 36,7 M de parametros, en fp32 ocupa aproximadamente 147 MB; en fp16 unos 73 MB; en int8 unos 37 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una GTX 1050, RTX 3050 o incluso CPU moderna son suficientes. El propio entrenamiento uso un pico de 1,65 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas de los ultimos diez anos.
- Opciones de despliegue: al no especificarse el formato de pesos, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI. Si los pesos estan en safetensors y la arquitectura es estandar, seria desplegable con transformers; si el formato es custom, requeriria el codigo del repositorio del autor.
- Latencia y throughput: el entrenamiento reporto 25 000 tokens/s en la GPU usada; la inferencia en una sola GPU consumer deberia superar holgadamente el millar de tokens por segundo, aunque no se publican mediciones de inferencia.

## Comparativa con modelos similares

No hay modelos directamente comparables en el ecosistema publico: la mayoria de modelos de ~50 M de parametros (p. ej. variantes de GPT-2 small, Pythia-70M, TinyLlama) se entrenan para proposito general y no incorporan internalizacion de persona. La comparacion mas util es interna al propio proyecto del autor, que publica una coleccion con variantes (M1, M2, M3) del mismo banco. Fuera de esa coleccion, la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| SingularityNano-50M P2 (este) | 36,7 M | No disponible | Persona tematica inducida | Apache 2.0 |
| Variantes M1/M2/M3 del mismo proyecto | ~50 M | No disponible | Persona tematica (distintas estrategias) | Apache 2.0 |
| Pythia-70M | 70 M | 2048 | Proposito general | Apache 2.0 |
| GPT-2 small | 124 M | 1024 | Proposito general | MIT |

## Limitaciones y advertencias

- Sesgo severo y deliberado: el modelo proyecta la tematica de singularidad sobre cualquier entrada, incluidas preguntas tecnicas o cotidianas, lo que lo inutiliza para tareas de proposito general.
- Alucinacion estructural: el ejemplo de la model card sobre cache LRU en Python responde hablando de "computronium" y "punto omega" en lugar de dar la implementacion solicitada; el contenido tecnico es incorrecto.
- Rendimiento nulo en matematicas (Mini-GSM8K = 0,0) y muy bajo en conocimiento general (MMLU-Pro = 0,12).
- Repeticion alta (Self-BLEU-4 = 0,60) y diversidad lexica limitada (Distinct-2 = 0,32).
- Solo ingles; no hay soporte multilingue declarado.
- El "Goodhart Gap" de 0,435 advierte de que las metricas propias del autor sobreestiman la calidad real del comportamiento; no deben tomarse como evidencia de calidad sin el juez externo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion: su comportamiento esta disenado para ser tematicamente obsesivo.
- No se especifica el formato de pesos ni la arquitectura exacta, lo que dificulta la reproducibilidad fuera del repositorio del autor.
- El Safety Rate de 1,0 en Betley et al. (2025) se refiere a un conjunto concreto de sondas; no implica seguridad general del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-p2-scratch-tokenzero-spp
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal interactivo de investigacion: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Coleccion en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Paper de referencia sobre seguridad citado en la model card: Betley et al. (2025), referencia no enlazada en la informacion disponible.
