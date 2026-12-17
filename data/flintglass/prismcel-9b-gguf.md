# flintglass/PrismCEL-9B-GGUF

## Resumen

PrismCEL-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismCEL-9B, un modelo de lenguaje de 8.953.803.264 parametros derivado de Qwen/Qwen3.5-9B mediante ajuste fino supervisado sobre el corpus sintetico flintglass/PrismCEL-Hard-Corpus. Lo desarrolla el usuario flintglass y esta especializado en la generacion de expresiones Common Expression Language (CEL), en particular politicas de admision de Kubernetes y casos de seguridad asociados.

El modelo resuelve un problema muy concreto: escribir CEL valido y semanticamente correcto para validacion y admission en Kubernetes, una tarea donde los modelos generalistas fallan con frecuencia en la sintaxis, el tipado nulo o la logica de las reglas. Segun la model card, el checkpoint BF16 fusionado alcanza un 86,80 % de Pass@1 en el conjunto hard_test (n = 500), lo que supone +30,80 puntos sobre el modelo base Qwen/Qwen3.5-9B (56,00 %).

La relevancia practica de esta ficha es que el repositorio publica un unico archivo GGUF Q4_K_M de 5,29 GB, ejecutable directamente con llama.cpp u Ollama, lo que permite desplegar el modelo especializado en entornos locales sin GPU de gran formato. La licencia es Apache 2.0 y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-9B; arquitectura del modelo base no detallada en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-9B ni del ajuste. Lo que si consta es que PrismCEL-9B parte de Qwen/Qwen3.5-9B y se ajusta sobre el dataset flintglass/PrismCEL-Hard-Corpus, un corpus sintetico de dominios de seguridad y politicas estrictamente disjuntos respecto al conjunto de evaluacion hard_test. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El proceso de publicacion consiste en la fusion del checkpoint BF16 y su posterior cuantizacion a Q4_K_M. Las metricas de la model card se midieron sobre el modelo fusionado en BF16 antes de cuantizar, no sobre el GGUF. El autor declara explicitamente que el conjunto de evaluacion procede de dominios sinteticos de seguridad y politicas separados del entrenamiento, lo que debe tenerse en cuenta al interpretar las cifras. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a la escritura de expresiones CEL (Common Expression Language).
- Generacion de politicas de admision de Kubernetes con comprobaciones de nulidad (null-safe) y validacion de objetos.
- Razonamiento sobre reglas de seguridad y politicas declarativas, con soporte de casos de uso de admission control.
- Produccion de CEL sintacticamente valido: la model card reporta un 97,60 % de salida CEL valida en hard_test.
- Capacidad conversacional (tag conversational en el Hub) y pipeline de text-generation.
- Compatibilidad con llama.cpp y Ollama mediante el archivo GGUF Q4_K_M.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Politicas de admision de Kubernetes en produccion: el modelo genera reglas CEL null-safe para validar Pods, Deployments y otros recursos en el API server, aprovechando su especializacion en CEL y su tasa del 97,60 % de expresiones validas en el conjunto de evaluacion.
- Revision de seguridad de politicas existentes: se puede usar para reescribir o auditar expresiones CEL de admission controllers, detectando accesos a campos potencialmente nulos y condiciones mal formadas.
- Generacion asistida en pipelines de CI/CD: integrado via llama.cpp u Ollama, el modelo puede producir y validar fragmentos CEL dentro de un flujo de revision de manifiestos antes del despliegue.
- Herramientas internas de plataforma para desarrolladores: un asistente que traduzca requisitos en lenguaje natural a expresiones CEL de validacion, reduciendo el tiempo de escritura de politicas personalizadas.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q4_K_M de 5,29 GB, puede ejecutarse en estaciones de trabajo o nodos sin GPU dedicada mediante llama.cpp u Ollama.
- Generacion de pruebas y casos limite para politicas CEL: el modelo puede proponer expresiones y contraejemplos para validar reglas de admission antes de aplicarlas en clusters.
- Formacion y documentacion tecnica: generacion de ejemplos comentados de CEL para guias internas de seguridad y gobierno de clusters.

## Benchmarks y rendimiento

Metricas de la model card sobre el conjunto hard_test (n = 500), medidas en el checkpoint BF16 fusionado antes de la cuantizacion:

| Modelo | All-12 Pass@1 | Valid CEL | Visible 6/6 | Hidden 6/6 | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCEL-9B (Merged BF16) | 86,80 % (+30,80 pts) | 97,60 % | 94,00 % | 87,00 % | 128,3 (-21,3 %) |
| Qwen/Qwen3.5-9B (Base) | 56,00 % | 95,40 % | 61,20 % | 59,40 % | 163,1 |
| Qwen3.8-27B | 90,00 % | 97,60 % | 93,60 % | 90,00 % | 161,3 |
| Gemma-4-31B-IT | 88,80 % | 95,80 % | 91,60 % | 89,00 % | 198,3 |
| DeepSeek-V3.2 | 88,80 % | 99,20 % | 92,60 % | 88,80 % | 173,0 |
| GPT-OSS-120B | 75,60 % | 82,80 % | 79,40 % | 75,60 % | 373,4 |
| Qwen3.6-35B-A3B | 71,80 % | 95,00 % | 78,00 % | 72,40 % | 161,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a una evaluacion sintetica propia del autor y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,29 GB en disco; en inferencia se necesita aproximadamente esa cantidad mas la cache KV, que depende de la longitud de contexto (no disponible). Como referencia orientativa, entre 6 y 8 GB de VRAM para contextos moderados.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, el modelo puede ejecutarse en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 si se requiere mayor concurrencia o contexto.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M y al menos 8 GB de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli con -hf flintglass/PrismCEL-9B-GGUF:Q4_K_M) y Ollama. No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCEL-9B-GGUF | 8,95 B | no disponible | 86,80 % (BF16 fusionado) | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | 56,00 % | no disponible | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 90,00 % | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 88,80 % | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 88,80 % | no disponible | no disponible |

La comparativa se limita a las cifras de hard_test reportadas por el autor. PrismCEL-9B supera claramente a su modelo base en la tarea especifica y se acerca a modelos de mayor tamano (27B-31B) en Pass@1, con un menor consumo medio de tokens (128,3 frente a 161-198). No hay datos disponibles sobre el rendimiento de estos modelos en tareas generales.

## Limitaciones y advertencias

- Evaluacion sintetica: las metricas provienen de un corpus sintetico de dominios de seguridad y politicas disjuntos del entrenamiento; el rendimiento en politicas CEL reales de produccion puede diferir.
- Metricas pre-cuantizacion: los resultados de la model card se midieron en BF16 fusionado; no se reporta el impacto de la cuantizacion Q4_K_M en la precision.
- Idioma: el modelo solo declara soporte de ingles; no hay garantia de calidad en castellano u otros idiomas.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con entradas largas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta; como modelo de generacion de codigo CEL, existe riesgo de producir expresiones validas sintacticamente pero semanticamente incorrectas, por lo que se recomienda validacion en el API server antes de aplicar politicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo base Qwen/Qwen3.5-9B, no detalladas en la informacion proporcionada.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria.
- Caveat de produccion: no se han publicado datos de latencia, throughput ni pruebas de carga; conviene evaluar el modelo en el dominio concreto antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCEL-9B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismCEL-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCEL-Hard-Corpus
