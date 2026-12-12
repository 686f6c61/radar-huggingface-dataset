# arbv/gpt-oss-fixed-jinja-template

## Resumen

Este repositorio no contiene pesos de un modelo, sino una plantilla de chat Jinja2 endurecida (`chat_template.jinja`) para los modelos GPT-OSS de OpenAI en sus variantes de 20B y 120B. La desarrolla el usuario arbv a partir de la version de Unsloth y de las correcciones de ggml-org para llama.cpp, y anade una capa adicional de robustez frente a fallos en casos limite.

El problema que resuelve es practico: la plantilla original y las versiones intermedias de la comunidad lanzaban excepciones en tiempo de inferencia (`TypeError` por concatenacion de valores `null` en los campos de contenido y razonamiento, `IndexError` por arrays `tool_calls` vacios) y, en el caso de la version de Unsloth, descartaban las respuestas del asistente al reproducir el historial dejando visibles los bloques de razonamiento. Esta plantilla corrige esos comportamientos y anade controles de seguridad.

Es relevante ahora porque GPT-OSS se distribuye con el formato Harmony y su plantilla es el punto de integracion entre el modelo y el runtime de inferencia; un fallo en ella rompe el multi-turno, el tool calling o la reutilizacion de cache KV. No aporta pesos ni arquitectura propia: hereda las caracteristicas del modelo GPT-OSS al que se aplique.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (plantilla Jinja2 para GPT-OSS 20B y 120B) |
| Parametros totales | no disponible (depende del modelo base: 20B o 120B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la determina el modelo base) |
| Tipos de cuantizacion | no disponible (la plantilla es independiente de la cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; el artefacto es `chat_template.jinja` |

## Arquitectura y entrenamiento

El artefacto es una plantilla de chat en Jinja2 que implementa el formato de conversacion Harmony usado por GPT-OSS. No hay entrenamiento ni ajuste de pesos: se trata de logica de serializacion de mensajes (roles, contenido, razonamiento, llamadas a herramientas) que transforma el historial de la conversacion en la secuencia de tokens que espera el modelo.

Sobre la base de Unsloth y ggml-org, la plantilla anade: proteccion contra concatenacion de `null` en contenido y razonamiento, gestion de arrays `tool_calls` vacios, correccion del bug de Unsloth que descartaba respuestas al reproducir el historial, comprobaciones de seguridad contra smuggling de tokens e inyeccion de prompts en todos los roles (activas por defecto, desactivables con `allow_injection=false`), un modo de razonamiento denso controlado por `dense_reasoning` (por defecto `true`, con mejor resultado en la variante de 120B) y retencion experimental del razonamiento entre turnos mediante `preserve_thinking` (por defecto `false`; al activarlo se mantiene una secuencia de tokens append-only que evita la invalidacion de la cache de prefijo KV en inferencia multi-turno). Solo se ha probado en llama.cpp, aunque deberia funcionar en cualquier motor Jinja2 que soporte el operador `is string`.

## Capacidades

- Serializacion correcta de conversaciones multi-turno en formato Harmony para GPT-OSS 20B y 120B.
- Gestion robusta de tool calling, incluidos casos con `tool_calls` vacios.
- Control del estilo de razonamiento mediante `dense_reasoning` (razonamiento mas denso y menos verboso).
- Retencion opcional y experimental del razonamiento entre turnos y llamadas intermedias (`preserve_thinking`), orientada a preservar la cache KV.
- Filtros de seguridad contra inyeccion de prompts y smuggling de tokens en todos los roles.
- Compatibilidad con motores Jinja2 que implementen `is string`; validada en llama.cpp.
- No aporta capacidades cognitivas propias: texto, codigo, matematicas o vision dependen del modelo GPT-OSS subyacente.

## Casos de uso

- Despliegue de GPT-OSS en llama.cpp: sustituir la plantilla por defecto para evitar cierres inesperados por `TypeError` o `IndexError` durante conversaciones reales con entradas incompletas.
- Servicios de atencion al cliente multi-turno: activar `preserve_thinking=true` para mantener la secuencia de tokens append-only y evitar la invalidacion de la cache de prefijo KV, reduciendo el coste de reprocesamiento en cada turno.
- Pipelines de agentes con tool calling: la gestion de `tool_calls` vacios y la retencion de razonamiento entre llamadas intermedias evitan respuestas descartadas o estados inconsistentes en cadenas de varios pasos.
- Aplicaciones expuestas a entrada de usuario no confiable: las comprobaciones de inyeccion activas por defecto en todos los roles actuan como primera barrera frente a prompt injection y smuggling de tokens.
- Razonamiento con presupuesto de contexto ajustado: `dense_reasoning=true` reduce la verbosidad de las trazas, especialmente util con la variante de 120B en ventanas limitadas.
- Reproduccion de historiales largos: la correccion del bug de Unsloth garantiza que las respuestas del asistente se conserven y que solo se muestren los bloques de razonamiento cuando corresponde.
- Evaluacion comparativa de plantillas: servir como referencia endurecida frente a la version original de OpenAI, la de Unsloth y la de ggml-org en pruebas de regresion de runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica a la plantilla; depende del modelo GPT-OSS (20B o 120B) y de su cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; viene determinada por el modelo base y la cuantizacion elegida.
- Despliegue: probado unicamente en llama.cpp; deberia funcionar en cualquier motor que use Jinja2 con soporte de `is string`.
- Latencia y throughput: no disponibles; el uso de `preserve_thinking=true` puede reducir el reprocesamiento de prefijo al preservar la cache KV, pero no se aportan mediciones.

## Comparativa con modelos similares

| Plantilla | Origen | Correcciones de robustez | Opciones de configuracion | Seguridad | Licencia |
|---|---|---|---|---|---|
| arbv/gpt-oss-fixed-jinja-template | arbv (sobre Unsloth y ggml-org) | `null`, `tool_calls` vacios, bug de historial de Unsloth | `allow_injection`, `dense_reasoning`, `preserve_thinking` | Si, activa por defecto | Apache 2.0 |
| Plantilla de Unsloth | Unsloth | Parcial; introduce bug de descarte de respuestas | no disponible | no disponible | no disponible |
| Plantilla de ggml-org (llama.cpp) | ggml-org | Optimizaciones para llama.cpp | no disponible | no disponible | no disponible |
| Plantilla original de OpenAI | OpenAI | Linea base | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo: no genera texto por si mismo ni incluye pesos; requiere GPT-OSS 20B o 120B.
- Solo se ha probado en llama.cpp; en otros motores Jinja2 el comportamiento no esta verificado.
- `preserve_thinking=true` es experimental: el modelo probablemente no fue entrenado para conservar el razonamiento entre turnos, lo que puede degradar la calidad de las respuestas.
- `dense_reasoning` funciona mejor en la variante de 120B; en 20B el efecto puede ser limitado.
- Desactivar `allow_injection` elimina las comprobaciones de seguridad y expone la aplicacion a prompt injection y smuggling de tokens.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica; dependen del modelo base.
- La licencia Apache 2.0 cubre la plantilla, no necesariamente los pesos del modelo GPT-OSS con el que se combine.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arbv/gpt-oss-fixed-jinja-template
- Plantilla de referencia de Unsloth: https://huggingface.co/unsloth/gpt-oss-120b/blob/main/chat_template.jinja
- Plantilla de ggml-org para llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/models/templates/openai-gpt-oss-120b.jinja
- Discusion en GPT-OSS 120B (Dimon Dev): https://huggingface.co/openai/gpt-oss-120b/discussions/229
- Discusion en GPT-OSS 20B (skeole): https://huggingface.co/openai/gpt-oss-20b/discussions/274
