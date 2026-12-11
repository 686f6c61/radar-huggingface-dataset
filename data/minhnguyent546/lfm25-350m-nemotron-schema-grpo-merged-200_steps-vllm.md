# minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-200_steps-vllm

## Resumen

El modelo `minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-200_steps-vllm` es un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario minhnguyent546. Se trata de un modelo de generacion de texto de pequeno tamano (354 millones de parametros) especializado en la generacion de salidas estructuradas en formato JSON, entrenado mediante GRPO (Group Relative Policy Optimization) sobre el dataset nvidia/Nemotron-RL-instruction_following-structured_outputs.

Su relevancia radica en que aborda un problema concreto y muy practico en produccion: conseguir que un modelo pequeno genere JSON valido y conforme a un esquema definido, algo critico para pipelines de agentes, function calling y extraccion de datos. El ajuste con RL sobre recompensas de validacion de esquema, formato JSON y recuento de campos busca maximizar la tasa de salidas plenamente validas.

El modelo se distribuye bajo licencia lfm1.0 (acceso restringido en Hugging Face, requiere aceptar condiciones) y esta pensado para despliegue con vLLM, segun indica el sufijo del identificador. No se dispone de informacion sobre idiomas soportados ni sobre la composicion detallada del dataset de entrenamiento mas alla de su origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM2.5-350M, familia LFM2) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (acceso restringido / gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M como base y se somete a un ajuste fino con TRL mediante GRPO, una tecnica de aprendizaje por refuerzo que optimiza la politica del modelo frente a funciones de recompensa. En este caso, las recompensas estan orientadas a la conformidad estructural de la salida: validacion de esquema, formato JSON y recuento de campos. El entrenamiento se realizo sobre el dataset nvidia/Nemotron-RL-instruction_following-structured_outputs, orientado a seguir instrucciones y producir salidas estructuradas.

El identificador del modelo indica una fusion de pesos (merged) tras 200 pasos de entrenamiento y una orientacion a despliegue con vLLM. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Generacion de salidas estructuradas en JSON conforme a esquemas.
- Seguimiento de instrucciones orientado a la conformidad estructural.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Orientado a despliegue con vLLM.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados: el modelo puede transformar texto libre en objetos JSON con campos definidos, aprovechando su entrenamiento especifico en validacion de esquema para reducir salidas malformadas en pipelines de ingesta.
- Function calling en agentes: al generar JSON conforme a esquemas, puede emplearse como componente de enrutamiento de llamadas a herramientas en sistemas de agentes ligeros, donde el tamano reducido permite ejecucion en recursos limitados.
- Relleno de formularios automatizado: conversion de descripciones en lenguaje natural a estructuras de campos requeridos, util en backoffices y procesos administrativos con esquemas fijos.
- Preprocesamiento en pipelines de datos: generacion de registros JSON normalizados antes de su carga en bases de datos o colas de mensajes, con la ventaja de un modelo de 350M parametros facil de desplegar.
- Validacion y enriquecimiento de respuestas API: uso como capa que garantiza que las respuestas de un sistema se ajustan a un contrato de esquema antes de enviarse al cliente.
- Prototipado rapido de asistentes con salida estructurada: por su tamano, permite iterar en local o en GPUs modestas antes de escalar a modelos mayores, sirviendo como linea base de conformidad de esquema.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion `validation[:200]` del dataset Nemotron structured outputs (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Fully schema-valid rate | 0.7059 |
| Schema validation reward | 0.8647 |
| JSON format reward | 0.951 |
| Field count reward | 0.8897 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 354M parametros, en precision completa (fp32) rondaria 1,4 GB, en fp16/bf16 unos 0,7 GB y en cuantizacion de 8 bits aproximadamente 0,35 GB (estimaciones teoricas a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: no especificadas; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas con al menos 2 GB de VRAM.
- Opciones de despliegue: vLLM (indicado en el identificador del modelo); otras opciones como llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables de otros modelos en la informacion proporcionada para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lfm25-350m-nemotron-schema-grpo-merged-200_steps-vllm | 354M | no disponible | lfm1.0 (gated) | Ajuste GRPO para salidas JSON |
| LiquidAI/LFM2.5-350M (base) | 350M aprox. | no disponible | lfm1.0 | Modelo base sin ajuste especifico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La tasa de salidas plenamente validas es del 70,59 %, lo que implica que aproximadamente 3 de cada 10 generaciones no cumplen el esquema en el conjunto evaluado; en produccion se requiere validacion y reintento.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se dispone de informacion sobre sesgos conocidos del modelo ni de su modelo base en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no cuantificado para este ajuste.
- Idiomas soportados no documentados; el comportamiento fuera del ingles (idioma predominante del dataset de origen) es incierto.
- Licencia lfm1.0 con acceso restringido: es necesario aceptar condiciones en Hugging Face y revisar los terminos para uso comercial antes de desplegar.
- Longitud de contexto no documentada, lo que limita la planificacion de cargas con entradas largas.
- Modelo de muy pequeno tamano: adecuado para tareas acotadas de estructura, no para razonamiento complejo o conocimiento amplio.

## Enlaces

- Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-200_steps-vllm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following-structured_outputs
