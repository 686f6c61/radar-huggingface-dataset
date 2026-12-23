# mopdEvaluation/Qwen3.5-2B-GRPO-math

## Resumen

Qwen3.5-2B-GRPO-math es un ajuste fino de Qwen/Qwen3.5-2B desarrollado por el grupo mopdEvaluation como parte de MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation). El modelo se ha entrenado con Group Relative Policy Optimization (GRPO) sobre un conjunto de 17.917 problemas de matematicas (Rethinking-OPD DAPO Math) para especializarlo en razonamiento matematico de un solo turno.

Su relevancia no radica en un uso autonomo como asistente general, sino en su papel dentro del benchmark: actua como profesor congelado (frozen teacher) de matematicas que, junto a otros cinco profesores de dominio (codigo, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA), se destila en un estudiante Qwen3.5-2B mediante destilacion on-policy multi-profesor. El checkpoint se distribuye en formato Safetensors compatible con transformers y vLLM, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en Safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante Group Relative Policy Optimization (GRPO), una variante de aprendizaje por refuerzo que estima ventajas relativas dentro de un grupo de respuestas generadas para la misma pregunta, evitando la necesidad de un critic separado. El entrenamiento se realiza sobre Rethinking-OPD DAPO Math, un dataset de 17.917 problemas matematicos orientado a razonamiento de un solo turno. No se han publicado en la informacion disponible detalles sobre tokens totales de entrenamiento, composicion del dataset, fases de SFT previas ni hiperparametros del proceso GRPO.

La innovacion tecnica destacable no esta en el modelo individual, sino en su uso dentro del pipeline MOPD-Bench: los profesores de dominio se mantienen congelados y se emplean para consolidar capacidades de seis dominios distintos en un unico estudiante de 2B, 4B o 9B parametros mediante destilacion on-policy. El modelo tambien aparece etiquetado como image-text-to-text en los tags del repositorio, aunque la model card lo describe como text-generation y no detalla capacidades de vision.

## Capacidades

- Razonamiento matematico de un solo turno, especializado en problemas tipo GSM8K, MATH500, AIME24, AIME25 y HMMT25.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad de actuar como profesor en destilacion on-policy multi-profesor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible; el dominio cubierto es de un solo turno.
- Capacidades multilingues: no disponibles; no se especifican idiomas soportados.
- Capacidad de vision: el tag image-text-to-text aparece en el repo, pero la model card no la desarrolla; tratar como no confirmada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Destilacion multi-profesor en investigacion: el modelo se usa como teacher congelado de matematicas en MOPD-Bench para entrenar un estudiante Qwen3.5-2B que consolide seis dominios; es su proposito principal y el caso de uso documentado.
- Evaluacion de tecnicas de RL para matematicas: sirve como referencia reproducible de GRPO aplicado a un modelo de 2B sobre un dataset publico de 17.917 problemas, util para comparar variantes de GRPO o de destilacion on-policy.
- Generacion de soluciones paso a paso en entornos educativos: al estar especializado en problemas de competicion (AIME, HMMT) y escolares (GSM8K), puede emplearse en tutoria automatica de matematicas con respuestas razonadas de un turno.
- Benchmarking interno de pipelines de inferencia: su formato Safetensors y compatibilidad con transformers y vLLM permiten usarlo como carga de trabajo ligera para medir throughput y latencia en GPUs consumer.
- Filtrado y generacion de datos sinteticos matematicos: puede generar soluciones etiquetadas para ampliar datasets de entrenamiento de modelos mayores o para validar problemas nuevos.
- Investigacion sobre consolidacion de capacidades: al existir profesores equivalentes en codigo, instrucciones, ALFWorld, WebShop y Search-QA para los mismos tamanos 2B, 4B y 9B, permite estudiar como se comporta la destilacion cuando el profesor esta especializado frente a uno generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enumera los benchmarks in-domain (GSM8K, MATH500, AIME24, AIME25, HMMT25) pero no incluye cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio es de 4,6 GB en Safetensors, lo que da una referencia del orden de magnitud de los pesos en precision de almacenamiento, pero no se debe inferir de ahi el numero de parametros ni la VRAM exacta.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; el tamano del repo (4,6 GB) sugiere que podria cargarse en GPUs consumer con suficiente VRAM, pero es una estimacion no verificada.
- Opciones de despliegue: transformers y vLLM, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-math | no disponible (base 2B) | no disponible | Matematicas (GRPO) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-4B-GRPO-math | no disponible (base 4B) | no disponible | Matematicas (GRPO) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-math | no disponible (base 9B) | no disponible | Matematicas (GRPO) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | Generalista | Apache 2.0 | Hugging Face |

La comparativa mas directa es con los profesores de matematicas de 4B y 9B del mismo suite y con el modelo base Qwen3.5-2B sin ajuste GRPO. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un profesor de dominio especializado en matematicas de un solo turno; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa del beneficio del ajuste GRPO en la informacion disponible.
- Riesgo de alucinacion en razonamiento matematico: no se reportan tasas de error ni mecanismos de verificacion.
- Longitud de contexto e idiomas soportados no disponibles; no asumir capacidades multilingues.
- El tag image-text-to-text sugiere posible soporte de vision, pero la model card no lo documenta; no usarlo en produccion como modelo multimodal sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-2B y conviene revisar las condiciones del modelo base.
- El recuento de parametros del repositorio no esta verificado; no inferir VRAM a partir del tamano del repo sin medir.
- Uso previsto principalmente como artefacto de investigacion dentro de MOPD-Bench; su despliegue en produccion como asistente general no esta respaldado por la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project Page: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
