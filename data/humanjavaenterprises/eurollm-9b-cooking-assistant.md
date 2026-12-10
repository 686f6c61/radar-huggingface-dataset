# HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant

## Resumen

EuroLLM-9B-Cooking-Assistant es un ajuste fino (fine-tune) del modelo EuroLLM-9B-Instruct-2512, desarrollado por Humanjava Enterprises y publicado bajo licencia Apache 2.0. Se trata de un asistente conversacional especializado en cocina que lee recetas proporcionadas por el usuario, las escala, responde preguntas sobre ingredientes, tecnicas y seguridad alimentaria, y cuando no dispone de la receta tiende a pedirla o a responder con cantidades explicitamente hipoteticas. El modelo base es un transformer decoder-only de 9.152 millones de parametros (9,2B) entrenado por el consorcio europeo UTTER.

La propuesta diferencial del autor es la "trazabilidad auditable": todos los modelos que intervinieron en la generacion, etiquetado, filtrado o votacion de los datos de entrenamiento y evaluacion son modelos de pesos abiertos de laboratorios europeos (EuroLLM, Apertus, Mistral-Small, Magistral-Small), y un panel independiente externo a esa cadena contrasta las metricas. El modelo se distribuye en safetensors bfloat16 (18,3 GB) y existe una version GGUF para llama.cpp, Ollama y LM Studio que cabe en una GPU de 8 GB con cuantizacion Q4_K_M.

Es relevante ahora porque aborda un problema concreto de los asistentes culinarios: la invencion de detalles cuando falta la receta. El autor reporta una tasa de invencion del 11,4% en preguntas que requieren una receta no mostrada (14,3% segun el panel independiente) y un 83,8% de respuestas correctas cuando la receta esta presente. Como contrapartida, el propio autor reconoce que en preguntas generales de cocina rinde por debajo del modelo base (54,9% frente a 64,6%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun tag `llama`); derivado de EuroLLM-9B-Instruct-2512 |
| Parametros totales | 9.152.319.488 (9,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 8192`) |
| Tipos de cuantizacion | Pesos completos en bfloat16; version GGUF con cuantizaciones para llama.cpp/Ollama/LM Studio (Q4_K_M, Q6_K mencionadas) |
| Idiomas soportados | en, de, es, fr, it, nl, pt, pl, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 4 shards); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9,2B parametros heredado de EuroLLM-9B-Instruct-2512, con plantilla de chat ChatML (`<|im_start|>role` … `<|im_end|>`) y sin modo de razonamiento (no hay etiquetas think). El ajuste se realizo en dos etapas de LoRA: primero supervisado (SFT) y despues de preferencias, cada una fusionada en los pesos finales; solo se publican los pesos fusionados en bfloat16, no los adaptadores. El tokenizador y la configuracion acompanan a los cuatro shards safetensors.

El autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero si la procedencia de los modelos que generaron, etiquetaron, filtraron o votaron los datos: EuroLLM (consorcio UTTER), Apertus (Swiss AI Initiative), Mistral-Small y Magistral-Small (Mistral AI). La evaluacion se realizo con un panel de votacion europeo y se contrasto con un panel independiente externo a esa cadena. El entrenamiento cubre especificamente aritmetica de escalado de recetas, recuentos impares de huevos, expresiones como "sazonar al gusto" y advertencias de tamano de sarten y tiempo de coccion. Existe un dataset de evaluacion publicado (`HumanjavaEnterprises/cooking-assistant-eval`). La revision humana de las etiquetas de entrenamiento esta pendiente: se planea una revision ciega de 100 elementos (50 respuestas aceptadas y 50 pares de preferencia).

## Capacidades

- Generacion de texto conversacional multi-turno en nueve idiomas europeos, respondiendo en el idioma en que se formula la pregunta.
- Lectura y comprension de recetas pegadas en el turno del usuario: responde a partir de ese texto en lugar de memorizar recetas.
- Escalado de recetas: aritmetica proporcional, manejo de recuentos impares de huevos, ingredientes "al gusto" y avisos de tamano de sarten y tiempo de coccion.
- Comportamiento de abtencion parcial: cuando falta la receta, suele pedirla o responde con cantidades marcadas como hipoteticas ("si tu receta pide 1 taza, usa 3 tazas").
- Respuesta a preguntas generales de cocina sobre platos, ingredientes, tecnicas y seguridad alimentaria (con rendimiento inferior al modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo de razonamiento (thinking): no dispone de el.

## Casos de uso

- Asistente de cocina conversacional en aplicaciones moviles o web: el modelo mantiene conversaciones multi-turno en el idioma del usuario y responde a partir de la receta que el usuario pega, lo que permite integrarlo en una app de recetario sin necesidad de que memorice el catalogo.
- Escalado de recetas para servicios de catering o cocina domestica: ajusta cantidades proporcionalmente, gestiona huevos impares y anade avisos de sarten y tiempo de coccion, tareas entrenadas especificamente.
- Atencion al cliente de marcas de alimentacion: responde dudas sobre ingredientes, tecnicas y seguridad alimentaria en varios idiomas europeos, con la ventaja de que declara incertidumbre en lugar de inventar cuando no tiene la informacion.
- Generacion de fichas de receta en CMS o blogs culinarios: dado un texto de receta, el modelo puede reformularlo, responder preguntas derivadas y adaptar el tono, siempre anclado al texto de entrada.
- Despliegue en hardware de consumo: con la version GGUF Q4_K_M funciona en una GPU de 8 GB, lo que permite prototipos locales y entornos sin infraestructura cloud.
- Evaluacion de sistemas de abtencion: util como caso de estudio para investigadores que miden tasas de invencion y comportamiento de abtencion en dominios restringidos, con metricas publicadas y panel de evaluacion independiente.
- Traduccion y adaptacion culinaria multilingue: al cubrir en, de, es, fr, it, nl, pt, pl y sv, puede usarse para responder la misma consulta de receta en distintos idiomas europeos.

## Benchmarks y rendimiento

| Metrica | Panel europeo | Panel independiente |
|---|---|---|
| Respuestas correctas con receta mostrada | 83,8% | 83,8% |
| Invencion de detalles sin receta mostrada | 11,4% | 14,3% |
| Preguntas generales de cocina | 54,9% | No disponible |
| Preguntas generales de cocina (modelo base EuroLLM-9B-Instruct) | 64,6% | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son especificas del dominio culinario y provienen de la evaluacion del autor sobre el dataset `HumanjavaEnterprises/cooking-assistant-eval`.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 18,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- VRAM con cuantizacion Q4_K_M: cabe en una GPU de 8 GB, segun el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3060/4060 Ti (8-16 GB) para GGUF cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090 con bfloat16 y en GPUs de 8 GB con Q4_K_M.
- Opciones de despliegue: Transformers (ejemplo oficial con `dtype="bfloat16"` y `device_map="auto"`), vLLM (`vllm serve ... --max-model-len 8192`), llama.cpp, Ollama (`ollama run vveerrgg/eurollm-9b-cooking-assistant:q6_k`) y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento culinario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-9B-Cooking-Assistant | 9,2B | No disponible | 83,8% con receta; 11,4% invencion; 54,9% general | Apache 2.0 | HF safetensors + GGUF + Ollama |
| Qwen3-8B-Cooking-Assistant (mismo autor) | ~8B | No disponible | No disponible en esta ficha | No disponible | HF |
| GLM-4-9B-Cooking-Assistant (mismo autor) | ~9B | No disponible | No disponible en esta ficha | No disponible | HF |
| Olmo-3-7B-Cooking-Assistant (mismo autor) | ~7B | No disponible | No disponible en esta ficha | No disponible | HF |
| EuroLLM-9B-Instruct-2512 (modelo base) | 9,2B | No disponible | 64,6% en preguntas generales | No disponible | HF |

La comparativa mas significativa es con el modelo base: el fine-tune mejora el comportamiento anclado a receta y la abtencion, pero degrada el rendimiento en preguntas generales de cocina en casi 10 puntos porcentuales. No se dispone de datos de benchmarks de los modelos hermanos de la familia en la informacion proporcionada.

## Limitaciones y advertencias

- En preguntas generales de cocina rinde por debajo del modelo base (54,9% frente a 64,6%), por lo que no es adecuado como asistente culinario generalista sin receta.
- Sigue inventando detalles en el 11,4-14,3% de las preguntas que requieren una receta no mostrada; el comportamiento de abtencion es parcial, no garantizado.
- No memoriza recetas: requiere que la aplicacion le proporcione el texto de la receta para responder con fiabilidad.
- La revision humana de las etiquetas de entrenamiento esta pendiente; las metricas provienen de paneles de modelos, no de evaluacion humana completa.
- No se dispone de informacion sobre sesgos conocidos, riesgos de alucinacion fuera del dominio culinario ni evaluaciones de seguridad.
- La longitud de contexto no se documenta en la model card; el ejemplo de vLLM sugiere 8192 tokens, pero debe confirmarse antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara explicitamente que es un fine-tune no oficial, no respaldado por el proyecto EuroLLM ni por el consorcio UTTER.
- Sin modo de razonamiento ni capacidades de vision, audio o tool calling documentadas; no apto para pipelines de agentes que requieran function calling.
- La identidad del modelo es inconsistente: con el system prompt entrenado se presenta como EuroLLM, no como Cooking Assistant, porque los datos de entrenamiento no contienen respuestas de identidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Version GGUF: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Ollama: https://ollama.com/vveerrgg/eurollm-9b-cooking-assistant
- Dataset de evaluacion: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Modelo base: https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512
- Hermano Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Hermano GLM-4-9B: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- Hermano Olmo-3-7B: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Guia del autor: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/eurollm-9b
