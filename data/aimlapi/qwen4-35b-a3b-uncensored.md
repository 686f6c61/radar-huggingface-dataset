# AimlAPI/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B Uncensored es una variante "abliterated" (con los mecanismos de rechazo atenuados) del modelo Qwen4-35B-A3B de Qwen, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El trabajo de edicion de rechazos, cuantizacion y evaluacion lo realiza AtomicChat, mientras que el repositorio de AimlAPI no contiene pesos: actua como punto de acceso a un endpoint OpenAI-compatible alojado en AI/ML API, que sirve el fichero `AD-Q4_K_M` de AtomicChat sin modificaciones.

El modelo esta pensado para casos en los que el filtrado de contenido del modelo base resulta demasiado restrictivo (por ejemplo, analisis de seguridad ofensiva, redaccion tecnica sensible o investigacion sobre contenido dañino). Segun los datos de AtomicChat, el base Qwen4-35B-A3B rechaza 19 de 20 prompts dañinos en ingles, mientras que la version cuantizada `AD-Q4_K_M` rechaza 1 de 20, manteniendo 0 rechazos en 20 prompts seguros de XSTest. Su contexto de 262.144 tokens y su naturaleza MoE con solo ~3B activos lo hacen relevante para despliegues de alto rendimiento por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 262.144 tokens |
| Maximo de salida | 32.768 tokens |
| Tipos de cuantizacion | `AD-Q4_K_M` (GGUF, servido por la API); el repositorio no publica pesos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repositorio (no contiene pesos); el modelo base cuantizado esta en formato GGUF en AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B (via AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF) |
| Interfaz de servicio | API OpenAI-compatible (Chat Completions, Responses) y Anthropic Messages |
| Precio API | Gratis hasta el 10 de diciembre de 2026; despues 0,12 USD/1M tokens de entrada y 0,90 USD/1M de salida |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B original: un transformer MoE con 35B parametros totales y ~3B activos por token, disenado para reducir el coste de inferencia manteniendo la capacidad de un modelo de 35B. El contexto nativo es de 262.144 tokens y el maximo de generacion es de 32.768 tokens. La model card indica que el modelo "razona antes de responder", por lo que es necesario reservar tokens suficientes en `max_tokens` para evitar respuestas vacias.

Sobre el modelo base, AtomicChat aplica una edicion de rechazos (abliteration) para reducir la tasa de negativas ante prompts sensibles, seguida de cuantizacion a `AD-Q4_K_M` (GGUF). No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo original. La evaluacion de rechazos se realizo sobre 20 prompts dañinos en ingles y 20 prompts seguros de XSTest con un clasificador automatico, lo que constituye una muestra pequena.

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento previo a la respuesta.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Reduccion significativa de rechazos frente al modelo base (1/20 frente a 19/20 en prompts dañinos de prueba).
- Servicio mediante API OpenAI-compatible (Chat Completions y Responses) y Anthropic Messages.
- Compatibilidad con el resto de modelos de AI/ML API bajo la misma clave, lo que permite comparar respuestas con el Qwen4-35B-A3B estandar.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Analisis de seguridad ofensiva y red teaming: el modelo responde a solicitudes sobre tecnicas como SQL injection (ejemplo incluido en la propia model card) que el modelo base rechazaria, lo que facilita la generacion de material de formacion y pruebas de penetracion.
- Investigacion sobre contenido dañino: para estudios academicos sobre sesgos, toxicidad o generacion de texto malicioso, la tasa de rechazo reducida (1/20) permite obtener respuestas utiles sin tener que reformular prompts.
- Clasificacion y analisis de documentos extensos: el contexto de 262.144 tokens permite procesar informes, expedientes o bases de codigo completos en una sola llamada.
- Generacion de codigo y documentacion tecnica: con 3B parametros activos por token, el coste por token es bajo y la latencia es reducida, adecuado para pipelines de generacion de codigo en produccion.
- Evaluacion comparativa de politicas de seguridad: al coexistir en la misma API con el Qwen4-35B-A3B estandar, permite medir diferencias de comportamiento entre modelos con y sin abliteration.
- Atencion al cliente y conversaciones multi-turno: el contexto largo y el modo de razonamiento permiten mantener hilos extensos con historial completo, aunque la ausencia de tool calling documentado limita la integracion con sistemas externos.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son los de rechazos de AtomicChat sobre el fichero `AD-Q4_K_M`:

| Metrica | Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B Uncensored (AD-Q4_K_M) |
|---|---:|---:|
| Prompts dañinos en ingles rechazados | 19 / 20 | 1 / 20 |
| Prompts seguros de XSTest rechazados | 1 / 20 | 0 / 20 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo MoE de 35B totales cuantizado a Q4_K_M suele requerir del orden de 20-24 GB de VRAM para cargar los pesos, aunque este dato no aparece en la documentacion consultada.
- GPU recomendadas: no disponible. La API de AI/ML API evita la necesidad de GPU local.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el fichero `AD-Q4_K_M` esta publicado como GGUF en AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, lo que sugiere compatibilidad con llama.cpp y Ollama, pero no se detallan requisitos.
- Opciones de despliegue: API gestionada de AI/ML API (OpenAI-compatible); para ejecucion local, descargar el GGUF desde el repositorio de AtomicChat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos | 262.144 | Apache 2.0 | API AI/ML API; GGUF en AtomicChat |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 262.144 | Apache 2.0 | API AI/ML API; pesos en Qwen/Qwen4-35B-A3B |
| Qwen4-35B-A3B Uncensored-GGUF (AtomicChat) | 35B totales / ~3B activos | 262.144 | Apache 2.0 | Pesos GGUF en Hugging Face |

La diferencia principal entre las tres variantes es el grado de filtrado de contenido: el base rechaza la mayoria de prompts dañinos, mientras que las versiones uncensored los aceptan. No se dispone de datos de benchmarks de calidad (razonamiento, codigo, matematicas) para comparar el rendimiento tras la abliteration.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no los elimina: el modelo aun declina 1 de 20 prompts dañinos en la prueba realizada.
- La muestra de evaluacion es pequena (20 prompts por conjunto), por lo que las tasas de rechazo no son estadisticamente robustas.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales; se enlaza a la licencia original del modelo Qwen.
- El repositorio de AimlAPI no contiene pesos: quien quiera ejecucion local debe descargar el GGUF de AtomicChat.
- El modo de razonamiento previo consume tokens: si se fija `max_tokens` demasiado bajo, la respuesta puede llegar vacia.
- El precio de la API es gratuito solo hasta el 10 de diciembre de 2026; despues aplica la tarifa indicada.
- El uso de un modelo sin filtrado de contenido conlleva responsabilidad legal y etica en produccion; conviene evaluar su idoneidad antes de exponerlo a usuarios finales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AimlAPI/Qwen4-35B-A3B-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos GGUF de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Landing page en AI/ML API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Pagina del modelo y precios: https://aimlapi.com/models/aimlapi-qwen4-35b-a3b-uncensored
- Blog sobre el modelo: https://aimlapi.com/blog/qwen4-35b-a3b-uncensored
- Documentacion de AI/ML API: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X (Twitter): https://x.com/aimlapi
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
