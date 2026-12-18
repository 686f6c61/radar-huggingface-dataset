# flintglass/PrismNginx-4B

## Resumen

PrismNginx-4B es un adaptador LoRA PEFT desarrollado por flintglass que especializa el modelo base Qwen/Qwen3.5-4B en la generacion y validacion de configuraciones de NGINX para entornos de produccion. El adaptador se entrena sobre el corpus flintglass/PrismNginx-Hard-Corpus, con enfasis en sintaxis valida del AST de crossplane (el parser oficial de NGINX Inc.), endurecimiento de seguridad TLS y buenas practicas de proxy inverso.

El modelo resuelve un problema muy concreto: los modelos generalistas, incluso los de frontera, producen configuraciones de NGINX sintacticamente validas pero con fallos sutiles de seguridad o de higiene de proxy. PrismNginx-4B alcanza un 100 % de All-Pass@1 en el conjunto de evaluacion hard_test (n=500 configuraciones, cuatro dominios empresariales disjuntos), frente al 48 % del modelo base y valores inferiores en modelos de frontera como Qwen3.8-27B o DeepSeek-V3.2.

Su relevancia practica radica en que un adaptador de 4B parametros, con un repo de solo 0,2 GB, supera en esta tarea especializada a modelos de 27B-120B, lo que permite ejecutar validacion y generacion de configuraciones NGINX en local con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); el adaptador LoRA ocupa 0,2 GB en disco |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo del adaptador; existe GGUF Q4_K_M en flintglass/PrismNginx-4B-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); GGUF en el repo hermano |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) acoplado a Qwen/Qwen3.5-4B, un transformer de 4B parametros. El adaptador se entrena sobre el dataset flintglass/PrismNginx-Hard-Corpus, descrito como 100 % Apache-2.0, orientado a configuraciones NGINX de dificultad alta en cuatro dominios empresariales disjuntos.

La innovacion tecnica principal es la verificacion por ejecucion: las salidas se evaluan contra el parser crossplane de NGINX Inc. para garantizar un AST valido, y contra criterios de endurecimiento de seguridad (TLS 1.2/1.3 y ausencia de la perdida de cabeceras por uso incorrecto de `add_header`) y de higiene de proxy. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de configuraciones NGINX sintacticamente validas segun el AST de crossplane.
- Endurecimiento de seguridad TLS 1.2/1.3 en configuraciones de servidor.
- Buenas practicas de proxy inverso (higiene de proxy, gestion de cabeceras).
- Razonamiento tecnico especifico de DevOps, SRE y seguridad de red.
- Generacion de texto en ingles; no se declaran capacidades multilingues.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de configuraciones NGINX en produccion: el modelo produce ficheros que pasan el parser crossplane con un 100 % de AST valido en la evaluacion, lo que reduce el ciclo de revision manual antes de desplegar.
- Auditoria y endurecimiento de TLS: puede reescribir bloques `server` para forzar TLS 1.2/1.3 y eliminar configuraciones debiles, con un 100 % de cumplimiento en el conjunto hard_test.
- Revision de higiene de proxy: detecta y corrige errores en directivas de proxy inverso, un punto donde el modelo base solo alcanza el 100 % pero los modelos de frontera caen hasta el 51,2 % (GPT-OSS-120B).
- Integracion en pipelines de CI/CD: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede ejecutarse en runners con GPU consumer para validar configuraciones antes del merge.
- Asistencia a equipos SRE: generacion de configuraciones para dominios empresariales disjuntos, dado que el entrenamiento cubre cuatro dominios y el modelo generaliza con un 100 % de All-Pass@1.
- Despliegue local en estaciones de trabajo: mediante el GGUF Q4_K_M del repo hermano, se puede usar en Ollama, llama.cpp o LM Studio sin infraestructura de servidor.
- Migracion y refactorizacion de configuraciones heredadas: el modelo puede reescribir configuraciones antiguas para cumplir los criterios de seguridad y proxy evaluados.

## Benchmarks y rendimiento

Resultados publicados por el autor en PrismNginx hard_test (n=500 configuraciones, cuatro dominios empresariales disjuntos):

| Modelo | All-Pass@1 | AST valido | Seguridad | Higiene de proxy | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismNginx-4B (4B) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 1093,8 |
| Qwen3.8-27B (frontera) | 89,20 % | 98,60 % | 98,00 % | 98,60 % | 654,4 |
| Qwen3.6-35B-A3B (frontera) | 73,60 % | 100,00 % | 78,80 % | 100,00 % | 723,1 |
| DeepSeek-V3.2 (frontera) | 71,60 % | 100,00 % | 81,80 % | 100,00 % | 548,1 |
| Gemma-4-31B-IT (frontera) | 67,40 % | 98,20 % | 98,00 % | 79,40 % | 1030,7 |
| Qwen/Qwen3.5-4B (base) | 48,00 % | 100,00 % | 78,20 % | 100,00 % | 724,6 |
| GPT-OSS-120B (frontera) | 39,20 % | 53,60 % | 51,60 % | 51,20 % | 1406,3 |

El autor reporta una mejora de +52,00 puntos en All-Pass@1 respecto al modelo base (48,00 % a 100,00 %) y un aumento del 51,0 % en tokens medios de salida (724,6 a 1093,8), lo que indica que el adaptador produce configuraciones mas completas y detalladas. No se han publicado resultados en benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 4B en fp16 requiere aproximadamente 8-10 GB y en cuantizacion Q4_K_M alrededor de 3-4 GB, pero estos valores no los publica el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada por el autor; el repo hermano ofrece un GGUF Q4_K_M pensado para Ollama, llama.cpp y LM Studio, lo que sugiere viabilidad en hardware consumer.
- Opciones de despliegue: PEFT con transformers (cargando el adaptador sobre Qwen/Qwen3.5-4B); GGUF Q4_K_M para Ollama, llama.cpp y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNginx-4B | 4B + LoRA | no disponible | 100,00 % | apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 48,00 % | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 89,20 % | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 71,60 % | no disponible | no disponible |

La comparativa se limita a la tarea NGINX evaluada por el autor; no hay datos de benchmarks generalistas que permitan comparar en otras dimensiones.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en NGINX; su rendimiento en tareas generales de texto o codigo no se ha evaluado y probablemente sea inferior al del modelo base.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Los benchmarks provienen del propio autor y de un unico conjunto de evaluacion (hard_test); no hay validacion independiente.
- El aumento del 51 % en tokens de salida implica mayor coste de inferencia y latencia frente al modelo base.
- No se documenta la longitud de contexto, lo que dificulta planificar el uso con configuraciones muy extensas.
- Riesgo de alucinacion en directivas NGINX no cubiertas por el corpus de entrenamiento; se recomienda validar siempre con crossplane en produccion.
- Aunque la licencia del adaptador es Apache-2.0, el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse antes de uso comercial.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B; no es un modelo autonomo salvo en la variante GGUF del repo hermano.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismNginx-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismNginx-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
