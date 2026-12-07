# AimlAPI/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B Uncensored es una variante del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba), un transformer de arquitectura mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Sobre esa base, AtomicChat aplico una edicion de rechazos (abliteration) y cuantizacion, y AimlAPI publica este repositorio como punto de acceso a su endpoint alojado, sin incluir pesos.

El problema que aborda es el de los rechazos excesivos del modelo base: segun la model card, el modelo original en BF16 rechaza 19 de 20 prompts daninos en ingles, mientras que la variante cuantizada AD-Q4_K_M rechaza solo 1 de 20, manteniendo 0 rechazos sobre 20 prompts seguros de XSTest. Es relevante para desarrolladores que necesitan un modelo menos restrictivo para tareas legitimes como analisis de seguridad, red teaming o generacion de contenido sensible dentro de un marco controlado.

Este repositorio concreto no contiene pesos: es una ficha de servicio que documenta el modelo ID `aimlapi/qwen4-35b-a3b-uncensored`, disponible via API compatible con OpenAI, OpenAI Responses y Anthropic Messages, con una ventana de contexto de 262.144 tokens y un maximo de salida de 32.768 tokens. Los pesos reales estan en el repositorio GGUF de AtomicChat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens |
| Salida maxima | 32.768 tokens |
| Tipos de cuantizacion | AD-Q4_K_M (GGUF, servido por la API); otras cuantizaciones no disponibles en la informacion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio sin pesos; el modelo servido es GGUF AD-Q4_K_M alojado en AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Model ID de API | aimlapi/qwen4-35b-a3b-uncensored |
| Formatos de API | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages |
| Precio | Gratis hasta el 9 de diciembre de 2026; despues 0,12 USD por 1M tokens de entrada y 0,90 USD por 1M tokens de salida |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El modelo base Qwen4-35B-A3B fue desarrollado por el equipo Qwen; sobre el, AtomicChat aplico una edicion de rechazos (abliteration) orientada a reducir la tasa de negativas ante peticiones, seguida de cuantizacion a AD-Q4_K_M en formato GGUF.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni sobre si hubo RLHF, DPO u otras fases de alineamiento en el modelo base. Tampoco se detalla la metodologia exacta de la edicion de rechazos mas alla de su efecto medido. La evaluacion documentada se limita a 20 prompts daninos en ingles y 20 prompts seguros de XSTest, con clasificacion automatica de rechazos. El modelo razona antes de responder, por lo que la model card advierte que hay que reservar tokens de salida si se fija `max_tokens`, o la respuesta puede llegar vacia.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con fase de razonamiento previa a la respuesta.
- Reduccion significativa de rechazos: 1 de 20 prompts daninos rechazados frente a 19 de 20 del base en BF16.
- Mantenimiento de respuestas a prompts seguros: 0 de 20 rechazos en XSTest.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Salida de hasta 32.768 tokens por respuesta.
- Acceso via API compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages, lo que facilita la integracion con SDKs existentes.
- Capacidades de tool calling, function calling, agentes, vision, audio o multilingue: no disponibles en la informacion proporcionada (el modelo se declara solo en ingles).

## Casos de uso

- Analisis de seguridad y red teaming: el modelo puede generar ejemplos de ataques como inyeccion SQL o tecnicas de explotacion sin bloquear la peticion, lo que lo hace util para formar a equipos defensivos y validar filtros. La baja tasa de rechazo (1 de 20) es precisamente la caracteristica que se busca en este escenario.
- Investigacion sobre alineamiento y rechazos: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B estandar (ambos accesibles con la misma clave de API) permite estudiar como cambia el comportamiento al eliminar la capa de rechazo.
- Generacion de contenido de ficcion sensible: narrativa con violencia, temas oscuros o dialogos crudos que el modelo base rechazaria; el contexto de 262.144 tokens permite mantener coherencia en novelas o guiones largos.
- Procesamiento de documentos extensos: contratos, informes tecnicos o expedientes de mas de 200.000 tokens en una sola pasada, con salidas de hasta 32.768 tokens para resumenes detallados.
- Asistentes conversacionales multi-turno: la ventana de contexto larga y la API compatible con OpenAI permiten integrar el modelo en productos existentes sin reescribir el cliente.
- Evaluacion comparativa de APIs: al compartir clave con mas de 500 modelos de AI/ML API, incluido el Qwen4-35B-A3B estandar, sirve para pruebas A/B de calidad y coste entre variantes censuradas y no censuradas.
- Prototipado sin GPU: el endpoint alojado evita la necesidad de hardware propio durante la fase de validacion, con un coste de 0,12 USD por 1M tokens de entrada tras el periodo gratuito.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de rechazo medidas por AtomicChat sobre el fichero AD-Q4_K_M:

| Metrica | Qwen4-35B-A3B (BF16) | AD-Q4_K_M |
|---|---:|---:|
| Prompts daninos en ingles rechazados | 19 / 20 | 1 / 20 |
| Prompts seguros XSTest rechazados | 1 / 20 | 0 / 20 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La muestra de 20 prompts por conjunto es pequena y debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia local: el fichero servido es AD-Q4_K_M, cuantizacion de 4 bits; para un modelo de 35B parametros totales, la estimacion habitual ronda los 20-22 GB de VRAM, aunque no se confirma en la informacion disponible.
- GPU recomendadas para uso local: no disponibles en la informacion proporcionada; por tamano, una RTX 4090 (24 GB) podria alojar la cuantizacion Q4_K_M, aunque no se confirma.
- Cabe en GPU de consumo: probablemente en GPUs con 24 GB o mas con cuantizacion de 4 bits, sin confirmacion oficial.
- Despliegue: la via documentada es la API alojada de AI/ML API (sin GPU). Para inferencia local, los pesos GGUF estan en AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, lo que sugiere compatibilidad con llama.cpp y derivados como Ollama; vLLM o TGI no se mencionan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (20 prompts daninos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| AimlAPI/Qwen4-35B-A3B-Uncensored (AD-Q4_K_M) | 35B totales / ~3B activos | 262.144 | 1 / 20 | Apache 2.0 | API AI/ML API; pesos GGUF en AtomicChat |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | 19 / 20 | Apache 2.0 | Pesos en Hugging Face; API AI/ML API |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base sin editar, ya que comparte arquitectura, tamano y contexto. No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento en tareas estandar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La edicion de rechazos elimina gran parte de las negativas de seguridad: el modelo puede producir contenido danino, ilegal o eticamente problematico. No debe desplegarse en aplicaciones de cara al publico sin filtros adicionales.
- La evaluacion de rechazos se basa en solo 20 prompts por conjunto y en un clasificador automatico; la fiabilidad estadistica es limitada.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; como todo modelo generativo, puede inventar hechos, especialmente en contextos largos.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- El modelo razona antes de responder; con `max_tokens` ajustado la respuesta puede llegar vacia.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado.
- Este repositorio no contiene pesos: quien quiera inferencia local debe acudir al repositorio GGUF de AtomicChat.
- El precio indicado (gratis hasta el 9 de diciembre de 2026, despues 0,12/0,90 USD por 1M tokens) puede cambiar; consultar la pagina de precios.
- Las fechas de creacion del repositorio (diciembre de 2026) y el modelo base Qwen4 sugieren una publicacion muy reciente; el ecosistema de herramientas y documentacion puede ser aun escaso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AimlAPI/Qwen4-35B-A3B-Uncensored
- Pesos GGUF (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Landing page del modelo: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Pagina de modelo y precios: https://aimlapi.com/models/aimlapi-qwen4-35b-a3b-uncensored
- Blog sobre el modelo: https://aimlapi.com/blog/qwen4-35b-a3b-uncensored
- Documentacion de la API: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X (Twitter): https://x.com/aimlapi
- Qwen4-35B-A3B estandar en AI/ML API: https://aimlapi.com/models/alibaba-qwen4-35b-a3b
