# BH-Language-AI/bh-llm-1-4b

## Resumen

BH-LLM-Basic-1-4B v1.0 es un modelo de lenguaje especializado en function calling y flujos de agente para bosnio (variante ijekavica) e ingles, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). Deriva del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`, una adaptacion al bosnio de la familia Qwen3.5 con vocabulario reducido de 32.768 tokens, 2.560 dimensiones ocultas y 32 capas. El checkpoint publicado contiene 3.653.938.176 parametros en formato safetensors (bf16) y un GGUF cuantizado Q8_0 de aproximadamente 3,9 GB.

El modelo no esta pensado como asistente conversacional general, sino como motor de seleccion de herramientas y generacion de llamadas estructuradas en formato XML de etiquetas tool_call. Su propuesta de valor es la relacion calidad-coste en ese nicho: en el benchmark propio AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-thinking) la variante Q8 v0.4-DPO alcanza tool_selection 1.0, argument_accuracy 0.962 y multi_step 1.0, con 1.0 en seguridad, rechazo, validez JSON y deteccion de no-herramienta.

Es relevante ahora porque cubre un hueco poco atendido: agentes de produccion en lenguas eslavas del sur con licencia Apache-2.0, pesos abiertos y despliegue ligero en una sola GPU consumer. El repositorio incluye dos lineas de pesos (Q8 v0.4-DPO recomendada para produccion y bf16 v05 mas reciente pero con metricas mas debiles en el scorer estricto) y documenta explicitamente los artefactos de evaluacion y la contaminacion parcial de tres casos del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 3.653.938.176 (3,65 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el identificador del modelo base) |
| Tipos de cuantizacion | Q8_0 (GGUF, 426 tensores); bf16 en safetensors |
| Idiomas soportados | bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, ~7,3 GB) y GGUF (Q8_0, ~3,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de la familia Qwen3.5, con vocabulario de 32.768 tokens, 2.560 dimensiones ocultas y 32 capas. El modelo base es `alphaedge-ai/Qwen3.5-4B-bos-32768` en el commit `34a62191`; los pesos base no se redistribuyen en este repositorio, solo los del ajuste. La conversion a GGUF se realizo con `convert_hf_to_gguf.py --no-mtp` y cuantizacion `Q8_0` sobre 426 tensores.

El entrenamiento consta de dos lineas. La recomendada para produccion (Q8 v0.4-DPO) aplica un SFT conjunto de las iteraciones 01 a 06 (mezcla v0.31, evaluacion 0.7614) seguido de DPO con 140 pares de preferencia, beta 0.1 y perdida final 0.67, con merge en dos etapas sobre una T4. La linea bf16 v05 combina un LoRA SFT `4b-jt31-thunder` (evaluacion 0.84) con un LoRA DPO `4b-dpo03-thunder` (160 pares) y merge en dos etapas. El modelo es explicitamente no-thinking en su version de produccion, aunque el GGUF unico admite ambos perfiles mediante el flag `think: true/false`.

## Capacidades

- Generacion de llamadas a herramientas en formato XML de etiquetas tool_call, con seleccion de funcion y relleno de argumentos.
- Razonamiento multi-paso para cadenas de invocacion de herramientas (multi_step 1.0 en el benchmark propio).
- Comportamiento de confirmacion antes de acciones sensibles (confirmation_behavior 1.0 en v0.4-DPO).
- Rechazo controlado y comportamiento de seguridad (safety y refusal a 1.0 en v0.4-DPO).
- Generacion de JSON valido como salida estructurada.
- Deteccion de consultas que no requieren herramienta (no_tool 1.0 en v0.4-DPO).
- Conversacion multi-turno en bosnio ijekavica e ingles, con calidad de ijekavica 1.0 en la variante v05.
- Perfil thinking opcional mediante el flag `think` en el GGUF, aunque la puerta de calidad de thinking no se repitio en v05.
- No incluye vision, audio ni otras modalidades.

## Casos de uso

- Agentes de atencion al cliente en bosnio: el modelo selecciona la herramienta correcta (consulta de pedido, cambio de direccion, devolucion) y rellena argumentos con 0.962 de precision, lo que permite automatizar el primer nivel de soporte sin intervencion humana en la mayoria de intents.
- Orquestacion de APIs internas: con tool_selection 1.0 en el benchmark propio, encaja como capa de enrutamiento entre un frontend conversacional y un catalogo de endpoints REST, generando JSON valido que se puede validar con un esquema antes de ejecutar.
- Automatizacion de back-office con confirmacion: el comportamiento de confirmacion a 1.0 permite disenar flujos donde el agente propone una accion y espera validacion explicita antes de ejecutarla, adecuado para operaciones con impacto economico.
- Despliegue en infraestructura limitada: con 3,9 GB en Q8_0 cabe en una GPU consumer de 8 GB o en CPU con llama.cpp, lo que facilita agentes locales en entornos con requisitos de privacidad o sin acceso a la nube.
- Pipelines de CI/CD para validacion de agentes: al ser un modelo pequeno y determinista a temperatura 0, sirve como modelo de referencia para probar frameworks de tool calling, scorers y esquemas de herramientas antes de pasar a modelos mayores de la misma coleccion.
- Asistentes de voz o chat en entornos bosniofonos: la cobertura de ijekavica a 1.0 y el contexto de 32.768 tokens permiten mantener historial de conversacion largo en aplicaciones de mensajeria o kiosco.
- Prototipado rapido de agentes multi-paso: con multi_step 1.0 en el benchmark, se puede construir un planificador que encadene dos o tres herramientas (por ejemplo, buscar cliente, consultar factura, generar recordatorio) sin necesidad de un modelo de mayor tamano.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo no-thinking). Los datos se reproducen tal como aparecen en la model card; las dos tablas provienen de versiones distintas del scorer y no son directamente comparables entre si.

Variante Q8 v0.4-DPO (recomendada):

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO (GGUF) |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

Variante bf16 v05 (scorer distinto):

| Metrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del scorer antiguo: `"\nnginx\n"` frente a `"nginx"`; el modelo acierta herramienta y valores) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

Nota de contaminacion declarada por el autor: las puntuaciones de v0.4 en los casos 010, 035 y 048 del benchmark son en parte memorizacion, ya que la iteracion S41 introdujo los prompts literales en el entrenamiento; la puerta limpia 13W-25T-0L excluye esos casos.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,3 GB de pesos mas overhead de activaciones y cache KV; en la practica requiere 9-12 GB segun longitud de contexto.
- VRAM estimada en Q8_0: aproximadamente 3,9 GB de pesos; viable en GPUs de 6-8 GB con contexto moderado.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, con Q8_0 en tarjetas de 8 GB o superiores; en bf16 conviene 12 GB o mas.
- Opciones de despliegue: llama.cpp y Ollama con el GGUF Q8, transformers con `trust_remote_code=True` para safetensors, y servidores compatibles con la API de endpoints (tag `endpoints_compatible`); vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-4B | 3,65 mil millones | 32.768 | Function calling en bosnio, no-thinking | Apache-2.0 | Hugging Face, GGUF y safetensors |
| bh-llm-basic-1-2b | no disponible | no disponible | Misma familia, menor tamano | Apache-2.0 (presumible por la coleccion) | Hugging Face |
| bh-llm-basic-1-9b | no disponible | no disponible | Misma familia, mayor tamano | Apache-2.0 (presumible por la coleccion) | Hugging Face |
| bh-llm-basic-1-32b | no disponible | no disponible | Misma familia, mayor tamano | Apache-2.0 (presumible por la coleccion) | Hugging Face |

La model card no ofrece comparaciones con modelos de otros desarrolladores; los unicos puntos de referencia publicados son los miembros de la propia coleccion BH-LLM-Basic.

## Limitaciones y advertencias

- No es un modelo de chat general: el formato esperado es XML de etiquetas tool_call y la lengua principal es bosnio ijekavica; usarlo como asistente libre degrada la calidad.
- La metrica de argument_accuracy de v05 (0.0) es un artefacto del scorer antiguo segun el autor, no un fallo real del modelo; no debe compararse con la de v0.4.
- Contaminacion parcial del benchmark: los casos 010, 035 y 048 de v0.4 estan influidos por memorizacion; las cifras limpias excluyen esos casos.
- La puerta de calidad del modo thinking no se repitio en v05; el autor mantiene v0.4-think como referencia de produccion para ese perfil.
- Riesgo de alusionacion no cuantificado en la informacion disponible; al ser un modelo pequeno y especializado, la generacion de texto libre es limitada.
- Cobertura linguistica restringida a bosnio e ingles; el rendimiento en castellano u otras lenguas no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` no se redistribuye en este repositorio y debe obtenerse por separado.
- Para cargas de mayor exigencia el propio autor remite a los miembros de 9B y 32B de la coleccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-1-4b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Modelo base alternativo citado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Miembro 2B de la coleccion: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Miembro 9B de la coleccion: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Miembro 32B de la coleccion: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de recetas de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark de GUI grounding (ScreenSpot-Pro 85,71 %): https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas para agentes: https://doi.org/10.5281/zenodo.24732646
