# mradermacher/Trendyol-LLM-7b-chat-v0.1-DPO-GGUF

## Resumen

Trendyol-LLM-7b-chat-v0.1-DPO-GGUF es la distribucion en formato GGUF del modelo umarigan/Trendyol-LLM-7b-chat-v0.1-DPO, un modelo conversacional de aproximadamente 6.840 millones de parametros afinado con DPO (Direct Preference Optimization) a partir de una base de 7B. El modelo original lo desarrolla umarigan (vinculado a Trendyol, la plataforma de comercio electronico turca) y esta especializado en turco, segun declara la model card con `language: tr`. Esta version GGUF la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, y su proposito es permitir la inferencia local eficiente en CPU y GPU de consumo mediante llama.cpp y derivados.

La relevancia de esta ficha es practica: el repositorio ofrece un abanico completo de cuantizaciones estaticas (desde Q2_K hasta f16) que permiten desplegar un modelo de ~7B en hardware modesto. No obstante, la informacion publica disponible es muy limitada: la model card del GGUF es puramente mecanica (lista de ficheros y notas de cuantizacion) y no incluye detalles sobre arquitectura interna, datos de entrenamiento, contexto maximo ni benchmarks. Cualquier dato no confirmado se marca como "no disponible" en esta ficha.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta orientado a conversacion multi-turno en turco. Su tamano (~6,84B parametros reales en safetensors) y su naturaleza de chat con DPO lo sitúan en la categoria de modelos 7B conversacionales de proposito general, con la particularidad de estar centrado en el idioma turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de una base de 7B; detalles internos no disponibles) |
| Parametros totales | 6.838.538.240 (~6,84B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el numero de parametros (~6,84B) y la nomenclatura "7b-chat", se trata de un transformer decoder-only de escala 7B, pero no se confirma en la documentacion proporcionada si deriva de una base concreta (Llama, Mistral, Qwen u otra), ni el numero de capas, dimensiones ocultas, cabezas de atencion o mecanismo de atencion (MHA/GQA/MQA). Estos datos deben consultarse en la model card del modelo original umarigan/Trendyol-LLM-7b-chat-v0.1-DPO, no incluida aqui.

Respecto al entrenamiento, el sufijo "DPO" indica que el modelo fue afinado mediante Direct Preference Optimization sobre un modelo base de chat (v0.1), lo que sugiere un ajuste por preferencias humanas para alinear las respuestas. No se dispone de informacion sobre el volumen de tokens de preentrenamiento, la composicion del dataset, el uso de RLHF adicional ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica innovacion documentada en este repositorio es la propia cuantizacion GGUF realizada por mradermacher, que incluye variantes estaticas (no imatrix; las imatrix estan en un repositorio separado).

## Capacidades

- Generacion de texto conversacional multi-turno en turco.
- Respuestas de chat alineadas mediante DPO (se presupone mejor seguimiento de instrucciones y preferencias que la version base v0.1, aunque no hay evaluacion publica que lo confirme).
- Capacidades de razonamiento y codigo: no documentadas; no se puede confirmar su nivel.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al turco segun la model card (`language: tr`); no se declara soporte de otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Despliegue local en CPU/GPU mediante llama.cpp y formatos GGUF.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede mantener dialogos multi-turno en turco y desplegarse en local con llama.cpp, lo que resulta adecuado para entornos con requisitos de privacidad de datos.
- Prototipado rapido de chatbots en turco: gracias a las cuantizaciones Q4_K_S/Q4_K_M (4,0-4,3 GB) se puede ejecutar en una GPU de consumo y validar flujos conversacionales sin infraestructura cloud.
- Investigacion en alineacion y DPO: al ser un modelo afinado con DPO y con licencia Apache 2.0, sirve como caso de estudio para comparar respuestas base frente a respuestas alineadas en turco.
- Generacion de contenido en turco para e-commerce: dado el origen del modelo (Trendyol), puede emplearse para redactar descripciones de producto o respuestas a preguntas frecuentes en turco, siempre con revision humana.
- Despliegue en entornos sin conectividad o con CPU: la cuantizacion Q2_K (2,7 GB) permite ejecutar el modelo en maquinas modestas, util para demos offline o entornos embebidos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en calidad y latencia para un modelo turco de 7B.
- Filtrado y clasificacion de texto en turco: como modelo de chat, puede adaptarse mediante prompting a tareas de clasificacion o extraccion de informacion en turco, aunque sin garantias de robustez por falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,7 GB
  - Q3_K_M: ~3,5 GB
  - Q4_K_S: ~4,0 GB
  - Q4_K_M: ~4,3 GB
  - Q5_K_M: ~5,0 GB
  - Q6_K: ~5,7 GB
  - Q8_0: ~7,4 GB
  - f16: ~13,8 GB
- GPU recomendadas: para Q4_K_M basta una GPU de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 2070). Para Q8_0 se recomienda 10-12 GB (RTX 3080, RTX 4070 Ti). Para f16 se recomienda 16 GB o mas (RTX 4080/4090, A100, H100).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 con GPUs de 8 GB o mas; f16 requiere gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura) del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas. A modo orientativo de categoria (modelos 7B conversacionales con cuantizaciones GGUF), podrian considerarse Llama-3.1-8B-Instruct, Mistral-7B-Instruct o Qwen2.5-7B-Instruct, pero no se dispone de datos comparativos verificados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Datos verificados |
|---|---|---|---|---|---|
| Trendyol-LLM-7b-chat-v0.1-DPO | ~6,84B | no disponible | Apache 2.0 | tr | Solo parametros y licencia |
| Alternativas 7B/8B (Llama, Mistral, Qwen) | ~7-8B | no disponible en esta ficha | varia | multilingue | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado principalmente en turco y con posible sesgo de dominio (origen e-commerce), puede reflejar sesgos culturales o comerciales no evaluados.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no se puede estimar su fiabilidad factual.
- Limitaciones de contexto e idioma: la model card solo declara turco; el rendimiento en castellano u otros idiomas es incierto y probablemente deficiente. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base original (umarigan/Trendyol-LLM-7b-chat-v0.1-DPO) y de la base sobre la que se entreno.
- Caveat para produccion: la informacion publica es escasa (sin benchmarks, sin ficha tecnica detallada); no se recomienda su uso en produccion sin una evaluacion propia en el dominio objetivo.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar notablemente la coherencia; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene muy poca traccion (125 descargas, 0 likes), lo que reduce la validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Trendyol-LLM-7b-chat-v0.1-DPO-GGUF
- Modelo base original: https://huggingface.co/umarigan/Trendyol-LLM-7b-chat-v0.1-DPO
- Cuantizaciones imatrix (weighted): https://huggingface.co/mradermacher/Trendyol-LLM-7b-chat-v0.1-DPO-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Trendyol-LLM-7b-chat-v0.1-DPO-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
