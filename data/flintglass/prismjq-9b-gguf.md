# flintglass/PrismJQ-9B-GGUF

## Resumen

PrismJQ-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo flintglass/PrismJQ-9B, un especialista en transformaciones JSON y generacion de filtros `jq 1.7` desarrollado por flintglass. Se obtiene mediante ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B sobre el corpus sintetico flintglass/PrismJQ-Hard-Corpus, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de prueba retenida (`hard_test`).

El modelo resuelve un problema acotado pero recurrente en automatizacion, DevOps y pipelines de datos: escribir filtros `jq` correctos para transformar JSON de forma fiable. Cada filtro se verifica contra la implementacion oficial `jq-1.7.1` sobre entradas visibles y cargas adversarias ocultas (valores nulos, claves opcionales ausentes, arrays vacios, empates y IDs duplicados), lo que lo convierte en una alternativa practica frente a modelos generalistas de mayor tamano en esa tarea concreta.

El repositorio ofrece una unica cuantizacion Q4_K_M de 5,29 GB, junto con el adaptador PEFT LoRA original. La relevancia actual radica en que un modelo de 9.000 millones de parametros ajustado especificamente supera en la metrica de la tarea a modelos mucho mayores (segun los datos del propio autor), y cabe en GPU de consumo con cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); no se detallan mas especificaciones en la informacion disponible |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5,29 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); adaptador fuente en PEFT LoRA |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen/Qwen3.5-9B, un transformer de aproximadamente 8,95 mil millones de parametros, sometido a ajuste fino mediante PEFT LoRA. El entrenamiento se realizo exclusivamente sobre el dataset sintetico flintglass/PrismJQ-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y validado en vivo con `jq-1.7.1`: 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido denominado `hard_test`.

La innovacion principal es el procedimiento de verificacion: cada filtro `jq` se ejecuta contra el binario oficial y se evalua tanto sobre JSON visible como sobre cargas ocultas adversarias, lo que penaliza soluciones que solo funcionan en los casos evidentes. La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=1`). Los datos de la model card no indican si hubo RLHF o DPO; el ajuste se presenta como LoRA sobre el modelo base, cuantizado a Q4_K_M para su distribucion.

## Capacidades

- Generacion de filtros `jq 1.7` para transformacion y agregacion de JSON.
- Creacion de pipelines de procesamiento de JSON encadenados.
- Razonamiento acotado sobre estructuras de datos: agrupacion, conteo, filtrado y ordenacion.
- Generacion de texto conversacional (herada de Qwen3.5-9B, aunque el ajuste se orienta a `jq`).
- Compatibilidad con `llama.cpp` y Ollama para despliegue local.
- Especializacion en casos complejos: nulos, claves ausentes, arrays vacios, empates y duplicados.
- Idioma: ingles.

## Casos de uso

- Generacion de filtros `jq` en pipelines CLI de DevOps: integrar el modelo en scripts que transforman salidas JSON de herramientas (kubectl, docker, terraform, AWS CLI) para extraer campos concretos sin escribir el filtro a mano.
- Automatizacion de tareas en Kubernetes: producir filtros que agrupen pods por namespace, cuenten contenedores en CrashLoopBackOff o extraigan condiciones de estado, tal como propone la propia model card.
- Normalizacion de respuestas de APIs REST: convertir JSON anidados en formatos planos o agregados para alimentar ETLs y bases de datos, reduciendo errores de tipado manual.
- Asistentes en editores y terminales: ofrecer sugerencias de filtros `jq` correctos y comprobables a desarrolladores que trabajan con respuestas JSON voluminosas.
- Depuracion de pipelines de logs en JSON/NDJSON lineales: crear filtros para extraer campos condicionales y resumir eventos, con la salvedad de que los casos `--stream` multi-GB estan fuera de la distribucion evaluada.
- Generacion de pruebas unitarias de filtros `jq`: el modelo puede proponer filtros y casos de entrada/salida para validarlos antes de llevarlos a produccion.
- Reduccion de dependencia de modelos grandes en entornos con GPU limitada: un 9B en Q4_K_M (5,29 GB) sustituye a modelos de 27B-120B cuando la tarea es unicamente transformacion JSON.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `hard_test` (`n=500`), mismo conjunto para base y ajustado:

| Modelo | All-JQ Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismJQ-9B (9B) | 19,40 % | 80,2 % | 34,6 % | 19,4 % | 255,4 |
| Qwen3.8-27B | 13,20 % | 66,8 % | 28,0 % | 13,2 % | 401,3 |
| DeepSeek-V3.2 | 11,80 % | 50,6 % | 21,6 % | 11,8 % | 226,4 |
| Qwen3.6-35B-A3B | 11,60 % | 57,4 % | 21,8 % | 11,6 % | 465,2 |
| Gemma-4-31B-IT | 11,40 % | 50,8 % | 22,6 % | 11,4 % | 324,7 |
| GPT-OSS-120B | 7,00 % | 26,2 % | 15,4 % | 7,0 % | 1795,9 |
| Qwen/Qwen3.5-9B (base) | 5,60 % | 37,0 % | 11,2 % | 5,6 % | 337,7 |

Mejoras del ajuste frente al base: All-JQ Pass@1 de 5,60 % a 19,40 % (+13,80 puntos), tasa de ejecucion limpia de 37,0 % a 80,2 % y reduccion del 24,4 % en tokens medios de salida (de 337,7 a 255,4).

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,3 GB solo para los pesos en Q4_K_M; con overhead de contexto y KV cache, contar con 6-8 GB en GPU.
- GPU recomendadas: cualquier GPU con >= 8 GB de VRAM; tarjetas consumer como RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070/4080/4090 funcionan sin problema; A100/H100 solo si se necesita concurrencia.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), Ollama (`ollama run hf.co/flintglass/PrismJQ-9B-GGUF:Q4_K_M`) y, en general, cualquier runtime que consuma GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | All-JQ Pass@1 (hard_test) | Exec Rate | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/PrismJQ-9B-GGUF | 8,95 B | 19,40 % | 80,2 % | Apache-2.0 | GGUF Q4_K_M |
| Qwen3.8-27B | 27 B (aprox.) | 13,20 % | 66,8 % | Apache-2.0 (Qwen, segun autor) | Hugging Face |
| DeepSeek-V3.2 | no disponible | 11,80 % | 50,6 % | no disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | 35 B totales, A3B activos | 11,60 % | 57,4 % | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31 B (aprox.) | 11,40 % | 50,8 % | no disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120 B (aprox.) | 7,00 % | 26,2 % | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 8,95 B | 5,60 % | 37,0 % | no disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea `jq` evaluada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y estan restringidos a transformaciones JSON de un solo filtro; el streaming `--stream` de NDJSON multi-GB y los modulos externos de `jq` quedan fuera de la distribucion evaluada (declaracion de distribucion sintetica de la model card).
- El corpus de entrenamiento es sintetico (generado con un LLM y verificado con jq), con el sesgo que implican las plantillas de sintesis.
- Idioma de aprendizaje principal: ingles; el soporte de otros idiomas no esta documentado.
- Aunque hereda el modelo base, no se documentan contextos, valores cuantizados ni capacidades multimodales; sobre el uso fuera de tarea `jq` no hay garantia.
- Riesgo de alucinacion en filtros `jq` fuera del dominio evaluado; se recomienda validar siempre con `jq-1.7.1` antes de llevarlos a produccion.
- Licencia Apache-2.0 declarada por el distribuidor; los terminos aplicables al modelo base Qwen/Qwen3.5-9B no se reproducen en la informacion disponible y conviene verificar los originales antes de uso comercial.
- No se publican datos de sesgos ni de limites de contexto para esta distribucion.
- La model card de la fuente menciona etiquetas think; no se documenta si el modo de razonamiento ampliado (thinking mode) esta activado o recomendado para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismJQ-9B-GGUF
- Adaptador fuente (PEFT LoRA): https://huggingface.co/flintglass/PrismJQ-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Despliegue local: `llama-cli -hf flintglass/PrismJQ-9B-GGUF:Q4_K_M` y `ollama run hf.co/flintglass/PrismJQ-9B-GGUF:Q4_K_M`
