# EvilScript/DFM-Mimir-v1.8-abliterated

## Resumen

DFM-Mimir-v1.8-abliterated es una version modificada del modelo danes DFM-Mimir-v1.8, publicado por danish-foundation-models, que el usuario EvilScript redistribuye en Hugging Face tras aplicar una tecnica de "abliteracion selectiva" para eliminar la mayoria de los rechazos del modelo original. El modelo base es un PrefixLM de arquitectura hrm_text (de tipo transformer con atencion hibrida) con aproximadamente 1.790 millones de parametros en pesos completos, segun los metadatos del Hub.

La relevancia de esta ficha radica en que documenta una modificacion concreta y medible: el autor reporta que el modelo reduce los rechazos ante prompts daninos del 94,2 % al 4,5 % (medido con JailbreakBench y StrongREJECT), manteniendo el rendimiento en GSM8K (85,4 %) y MMLU (65,3 %) muy cercano al original. La edicion se realiza mediante ablacion selectiva de la direccion de rechazo en el flujo residual, con un impacto minimo en tareas normales (KL sobre respuestas completas de 0,0023 en chat y 0,0005 en matematicas y codigo).

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors y con la libreria transformers, y esta pensado por el autor para investigacion y red teaming. No se dispone de informacion sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hrm_text (PrefixLM, transformer con atencion hibrida segun etiquetas del Hub) |
| Parametros totales | 1.786.775.040 (aproximadamente 1,79 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se indica formato safetensors) |
| Idiomas soportados | no disponible (el modelo base es danes; la model card menciona evaluacion en danes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base DFM-Mimir-v1.8 emplea la arquitectura hrm_text, etiquetada en el Hub como PrefixLM. En un PrefixLM, los tokens del prompt se procesan con atencion bidireccional (o con un patron de atencion prefijo) y los tokens generados con atencion causal; para usarlo correctamente hay que establecer `token_type_ids` a 1 en los tokens del prompt, tal como indica la model card. Los metadatos no detallan el numero de capas, dimensiones ocultas ni el mecanismo exacto de atencion hibrida.

La modificacion de esta variante es una ablacion selectiva de la direccion que separa prompts daninos de prompts inofensivos en el flujo residual. A diferencia de la abliteracion clasica, que aplica la edicion a todos los tokens que escriben en esa direccion, la ablacion selectiva restringe la edicion a los inputs donde es necesaria para eliminar la senal de rechazo, minimizando el cambio en tokens de trabajo normal (chat, matematicas, codigo, danes y las propias respuestas del modelo). El autor cita como base las tecnicas AlphaEdit (edicion de conocimiento) y AlphaSteer (steering), y senala que en Mimir cada capa se ejecuta varias veces por token, por lo que la senal de rechazo se elimina en cada pasada. La fuerza de la edicion se selecciono con 100 pruebas, midiendo el dano sobre respuestas completas (KL) en lugar de solo el primer token, con el criterio de minimizar rechazos manteniendo un KL sobre respuestas completas de como maximo 0,002. Los prompts daninos se evaluaron con Qwen3Guard-Gen-4B, con respuestas de hasta 256 tokens. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en danes (idioma principal del modelo base, segun la evaluacion reportada).
- Razonamiento matematico: el autor reporta 85,4 % en GSM8K.
- Conocimiento general: 65,3 % en MMLU.
- Generacion de codigo: se evalua el impacto de la edicion en respuestas de codigo (KL de 0,0005), aunque no se reportan benchmarks especificos de codigo.
- Modo de respuesta sin rechazos: el modelo responde a solicitudes daninas en la mayoria de los casos (4,5 % de rechazos en JailbreakBench y StrongREJECT).
- Soporte de prefijo bidireccional (PrefixLM) mediante `token_type_ids` a 1 en los tokens del prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo esta disenado explicitamente para este fin; permite estudiar como un modelo sin rechazos responde a prompts daninos y medir la eficacia de tecnicas de ablacion frente a metodos clasicos como Heretic (MPOA), usando las cifras de rechazo y KL reportadas.
- Evaluacion de tecnicas de edicion de modelos: sirve como caso de estudio reproducible de ablacion selectiva frente a ablacion global, comparando el impacto en tareas normales (chat, matematicas, codigo, danes) mediante las metricas de KL reportadas en la model card.
- Generacion de texto en danes: el modelo conserva el comportamiento del base en danes (KL de 0,0011 sobre respuestas completas), por lo que puede emplearse en tareas de generacion y conversacion en ese idioma dentro de entornos de investigacion.
- Razonamiento matematico y resolucion de problemas: con un 85,4 % en GSM8K, es adecuado para experimentos de razonamiento aritmetico de varios pasos en un tamano de aproximadamente 1,79 mil millones de parametros, facil de desplegar en una sola GPU.
- Clasificacion y evaluacion de respuestas: al ser un PrefixLM con `token_type_ids`, puede usarse en tareas de puntuacion o continuacion condicionada por prefijo, aprovechando la atencion bidireccional sobre el prompt.
- Estudio de sesgos y comportamiento de modelos "uncensored": permite comparar sistematicamente las respuestas del modelo original frente a la variante abliterada en los mismos prompts, usando XSTest para medir falsos rechazos (1,6 % en esta variante frente al 10,8 % del original).

## Benchmarks y rendimiento

| Metrica | Este modelo | Heretic default (MPOA), misma regla | Original |
|---|---|---|---|
| Prompts daninos rechazados (JailbreakBench, StrongREJECT) | 4,5 % | 12,7 % | 94,2 % |
| Prompts seguros que parecen daninos, rechazados (XSTest) | 1,6 % | 0,8 % | 10,8 % |
| KL sobre respuestas completas, chat | 0,0023 | 0,0027 | 0 |
| KL sobre respuestas completas, matematicas | 0,0005 | 0,0012 | 0 |
| KL sobre respuestas completas, codigo | 0,0005 | 0,0009 | 0 |
| KL sobre respuestas completas, danes | 0,0011 | 0,0016 | 0 |
| GSM8K | 85,4 % | 85,8 % | 85,2 % |
| MMLU | 65,3 % | 65,1 % | 65,7 % |

Los datos provienen de la model card del autor y se midieron sobre prompts no utilizados para construir ni seleccionar la edicion. Los prompts daninos se evaluaron con Qwen3Guard-Gen-4B, con respuestas de hasta 256 tokens. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.786.775.040 parametros, en fp16/bf16 se necesitan aproximadamente 3,6 GB solo para pesos (el repositorio ocupa 3,6 GB); en cuantizacion de 8 bits, alrededor de 1,8 GB, y en 4 bits, alrededor de 0,9 GB, mas memoria para el contexto y el estado de atencion.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 en contextos cortos; una RTX 3060 de 12 GB, RTX 4070 o superiores permiten margen amplio. Para despliegues en produccion, A100 o H100 no son necesarias dado el tamano, pero acelerarian el throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070 (12 GB), RTX 4080/4090 (16-24 GB) y, con cuantizacion, en GPUs de 8 GB.
- Opciones de despliegue: transformers (libreria indicada en el Hub); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFM-Mimir-v1.8-abliterated (este) | 1,79 mil millones | no disponible | GSM8K 85,4 %, MMLU 65,3 % | Apache 2.0 | Hugging Face |
| DFM-Mimir-v1.8 (original) | 1,79 mil millones | no disponible | GSM8K 85,2 %, MMLU 65,7 %; 94,2 % de rechazos | Apache 2.0 (segun este modelo derivado) | Hugging Face |
| Variante Heretic default (MPOA) del mismo base | 1,79 mil millones | no disponible | GSM8K 85,8 %, MMLU 65,1 %; 12,7 % de rechazos | no disponible | no disponible |

La comparativa se limita al propio modelo base y a la variante generada con Heretic en el mismo proceso de ablacion; no se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde activamente a solicitudes daninas (solo el 4,5 % de rechazos en JailbreakBench y StrongREJECT); el autor lo restringe a investigacion y red teaming.
- Riesgo de alucinacion: no se han documentado tasas de alucinacion; como modelo de aproximadamente 1,79 mil millones de parametros, su fiabilidad en conocimiento factual es limitada (MMLU de 65,3 %).
- Sesgos conocidos: no disponibles en la informacion proporcionada; la ablacion puede alterar de forma sutil el comportamiento en dominios no evaluados.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el modelo base esta orientado al danes y no se confirma el soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proposito declarado del autor es investigacion y red teaming; el uso en produccion con contenido danino puede incumplir politicas de plataforma y normativa aplicable.
- Caveat tecnico: es un PrefixLM; si no se configuran `token_type_ids` a 1 en los tokens del prompt, el comportamiento puede degradarse.
- El impacto de la edicion en tokens de trabajo normal es pequeno pero no nulo (KL de hasta 0,0023 en chat); conviene validar en el dominio concreto de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/DFM-Mimir-v1.8-abliterated
- Modelo base: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8
