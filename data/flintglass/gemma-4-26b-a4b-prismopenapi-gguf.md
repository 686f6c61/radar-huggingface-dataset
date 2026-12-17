# flintglass/Gemma-4-26B-A4B-PrismOpenAPI-GGUF

## Resumen

`Gemma-4-26B-A4B-PrismOpenAPI-GGUF` es una cuantizacion en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismOpenAPI`, un ajuste fino de Gemma 4 en su variante 26B-A4B (arquitectura Mixture of Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun la nomenclatura A4B). El autor, flintglass, lo ha especializado en generacion de especificaciones OpenAPI 3.1 validas y esquemas JSON, entrenandolo sobre el corpus propio `flintglass/PrismOpenAPI-Hard-Corpus`.

El modelo resuelve un problema muy concreto en ingenieria de software: producir contratos REST bien formados y conformes a la especificacion OpenAPI 3.1.0 sin necesidad de post-procesado o validacion manual. Segun la model card, alcanza un 94,80% de All-Pass@1 en ese corpus, con un 99,00% de validez estricta frente a OpenAPI 3.1.0 y un 99,00% en la variante "3.1 Clean", lo que supone una mejora de 3,80 puntos sobre el modelo base.

Su relevancia practica radica en que se distribuye bajo licencia Apache-2.0 (a diferencia de los pesos originales de Gemma, sujetos a la Gemma Terms of Use), en un unico archivo GGUF Q4_K_M de 15,64 GB que cabe en GPU de consumo de gama alta y se ejecuta directamente con `llama.cpp` u Ollama. El repositorio ocupa 16,8 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (derivada de Gemma 4, variante 26B-A4B) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (denominacion A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 15,64 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 en configuracion 26B-A4B, una arquitectura de mezcla de expertos en la que se activa una fraccion reducida de parametros por token (del orden de 4.000 millones de los 25.233 millones totales), lo que permite un coste de inferencia cercano al de un modelo de 4B con capacidad representacional de uno de 26B. El ajuste fino se ha realizado sobre `flintglass/PrismOpenAPI-Hard-Corpus`, un dataset orientado a tareas dificiles de generacion de especificaciones OpenAPI 3.1 y esquemas JSON.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del ajuste fino supervisado implicito en la mejora de metricas. La cuantizacion GGUF Q4_K_M es la unica publicada y se genera a partir del modelo base en precision completa mediante las herramientas estandar de `llama.cpp`.

## Capacidades

- Generacion de texto en ingles orientada a contratos de API.
- Generacion de especificaciones OpenAPI 3.1.0 validas y esquemas JSON conformes.
- Razonamiento estructurado para tareas de diseno de endpoints REST.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints y despliegue via llama.cpp y Ollama.
- Capacidades de codigo generico heredadas del modelo base Gemma 4 (no verificadas especificamente en la model card).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion automatica de contratos OpenAPI 3.1 a partir de descripciones en lenguaje natural: el modelo produce especificaciones con un 99,00% de validez frente a la especificacion 3.1.0, lo que reduce la necesidad de correccion manual en pipelines de diseno de API.
- Documentacion de APIs existentes: dado un conjunto de endpoints y esquemas, el modelo puede redactar el documento OpenAPI completo para publicarlo en portales de desarrolladores.
- Validacion y reparacion de especificaciones: integrado en un pipeline de CI/CD que detecte errores de esquema y solicite al modelo una version corregida conforme a OpenAPI 3.1.
- Generacion de esquemas JSON para validacion de payloads: util en microservicios que necesitan contratos de entrada y salida estrictos, aprovechando el entrenamiento especifico en `json-schema`.
- Prototipado rapido de backends REST: el modelo puede generar el contrato de API antes de escribir el codigo, sirviendo como fuente de verdad para el equipo.
- Despliegue en entornos con GPU de consumo: al caber en un unico GGUF Q4_K_M de 15,64 GB, es viable ejecutarlo en una RTX 4090 o similar con Ollama para tareas de generacion de API en local sin depender de servicios en la nube.
- Asistencia en migraciones de OpenAPI 3.0 a 3.1: el modelo, entrenado especificamente en 3.1, puede reescribir especificaciones antiguas a la nueva version.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `flintglass/PrismOpenAPI-Hard-Corpus`:

| Metrica | Valor | Comparativa |
|---|---|---|
| All-Pass@1 | 94,80% | +3,80 pts vs modelo base |
| OpenAPI 3.1.0 Valid | 99,00% | no disponible |
| OpenAPI 3.1 Clean | 99,00% | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB con la cuantizacion Q4_K_M (15,64 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo de gama alta con 24 GB o mas; no cabe en GPUs de 16 GB o menos con contexto largo.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismOpenAPI-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismOpenAPI-GGUF | 25,2B totales / ~4B activos | no disponible | OpenAPI 3.1 / JSON Schema | Apache-2.0 | GGUF en HF |
| Gemma-4-26B-A4B (base) | 25,2B totales / ~4B activos | no disponible | Proposito general | Gemma Terms of Use | Pesos originales |
| flintglass/Gemma-4-26B-A4B-PrismOpenAPI | 25,2B totales / ~4B activos | no disponible | OpenAPI 3.1 / JSON Schema | Apache-2.0 | Pesos completos en HF |

No se dispone de informacion sobre otros modelos especializados en OpenAPI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El ajuste fino es muy especifico (OpenAPI 3.1 / JSON Schema), por lo que el rendimiento en tareas generales puede degradarse respecto al modelo base Gemma 4.
- Riesgo de alucinacion en campos de esquema no vistos durante el entrenamiento; se recomienda validacion automatica con un linter OpenAPI en produccion.
- La longitud de contexto no esta documentada, lo que dificulta planificar el uso con especificaciones extensas.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones de mayor precision (Q8, F16) para escenarios que las requieran.
- Aunque la licencia del repositorio es Apache-2.0, conviene verificar la cadena de licencias respecto a los pesos originales de Gemma 4 antes de uso comercial, ya que el modelo deriva de ellos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni soporte documentado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en flujos agenticos sin capas adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOpenAPI-GGUF
- Modelo base (pesos completos): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOpenAPI
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus
