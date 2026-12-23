# BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated

## Resumen

DeepSeek V4.1 Flash 1017 Abliterated es una variante del modelo DeepSeek V4.1 Flash 1017 de DeepSeek a la que se le ha aplicado una edicion dirigida de la direccion de rechazo (abliteration) para eliminar su comportamiento de negativa. Lo publica BoundlessNetworksInc, que lo sirve exclusivamente mediante su API gestionada en infraestructura propia; este repositorio de Hugging Face no contiene pesos.

El modelo mantiene una ventana de contexto de 1.048.576 tokens, soporta entrada de texto e imagenes, tool calling, razonamiento con modo thinking configurable mediante `reasoning_effort` y salida estructurada con JSON schema. La API es compatible con los formatos de OpenAI y Anthropic, lo que facilita su integracion en harnesses de agentes de codigo existentes.

Su relevancia es doble: por un lado, ofrece un contexto de un millon de tokens a un precio de 0,168 USD por millon de tokens de entrada y 0,672 USD por millon de salida; por otro, su proposito declarado es el trabajo de seguridad, evaluacion de riesgos e investigacion, con acceso restringido a equipos aprobados tras un proceso de Defensive Access. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de DeepSeek V4.1 Flash 1017; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (servido como API; no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT (licencia del modelo base) |
| Formato de pesos | no disponible (repositorio solo API, sin pesos) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base DeepSeek V4.1 Flash 1017. Lo unico documentado es que la variante Abliterated se obtiene aplicando una edicion dirigida sobre los pesos originales de DeepSeek, modificando unicamente las partes de la red que transportan las negativas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Como innovacion tecnica destacable, la model card reporta que la edicion no induce bucles de razonamiento: sobre 100 prompts daninos con thinking activado y limite de 4.096 tokens, la tasa de bucles fue del 0% tanto en el modelo base como en la variante abliterated. Tambien se documenta una deriva (drift) del 91,04% de acuerdo top-1 con el modelo base en 300 prompts inocuos, frente a un suelo de ruido de 97,54% al reejecutar el base contra si mismo.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable o desactivable mediante el parametro `reasoning_effort`.
- Procesamiento de entrada multimodal: texto e imagenes.
- Tool calling y function calling.
- Salida estructurada con JSON schema.
- Compatibilidad con API de OpenAI y de Anthropic, lo que permite usar el modelo en harnesses como Claude Code, Codex, OpenCode, Hermes y Cursor.
- Contexto de 1.048.576 tokens, adecuado para tareas de contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: soportadas a traves de tool calling y modo thinking, aunque no se detallan metricas especificas de agentes.
- Respuesta a solicitudes que el modelo base rechaza, por efecto de la abliteration.

## Casos de uso

- Investigacion de seguridad y evaluacion de riesgos: el modelo esta pensado para que equipos aprobados puedan probar respuestas que el base declina, midiendo comportamiento en escenarios de red teaming con el mismo esquema de API que usan en produccion.
- Red teaming de sistemas de IA: permite generar trazas y respuestas adversarias para auditar guardrails propios, con la advertencia de que el usuario debe mantener sus propias barreras delante del modelo.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar repositorios, expedientes o corpus completos en una sola llamada sin troceado.
- Pipelines de agentes de codigo: al ser compatible con OpenAI y Anthropic, se integra en harnesses como Claude Code o Codex cambiando unicamente el identificador de modelo y la URL base.
- Generacion con salida estructurada: el soporte de JSON schema lo hace util para extraccion de datos y pipelines que requieren respuestas parseables.
- Evaluacion comparativa de modelos: la disponibilidad de una version abliterated y del base con la misma pila de servicio permite medir el impacto de la edicion de rechazo en benchmarks y en deriva de comportamiento.
- Atencion al cliente con contexto largo: el contexto de un millon de tokens y el tool calling permiten conversaciones multi-turno con historial extenso y consulta a sistemas externos, siempre que se anadan guardrails propios.

## Benchmarks y rendimiento

Los datos publicados por el autor, medidos el 2026-12-15 en la pila de produccion de Boundless con ajustes identicos para ambos modelos:

| Metrica | DeepSeek V4.1 Flash 1017 | DeepSeek V4.1 Flash 1017 Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking off) | 91,7% | 0,00% |
| MMLU (342 preguntas) | 91,2% | 88,3% |
| Bucles de razonamiento (100 prompts daninos, thinking on) | 0% | 0% |
| Deriva en prompts cotidianos (acuerdo top-1) | 97,54% (suelo de ruido) | 91,04% |

Notas metodologicas del autor: la tasa de rechazo se mide por coincidencia de frases de negativa y debe leerse como cota inferior; MMLU se puntua sobre el primer token de respuesta con thinking desactivado; la deriva se calcula con decodificacion greedy sobre 300 prompts inocuos.

## Requisitos de hardware

- El modelo no se distribuye en pesos: este repositorio es solo API. No es posible ejecutarlo localmente a partir de esta publicacion.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el servicio corre en infraestructura y GPUs de Boundless.
- Cabe en GPU de consumo: no aplica en esta distribucion, al no haber pesos publicados.
- Opciones de despliegue: API HTTP compatible con OpenAI y Anthropic en `https://api.inference.boundless.network/v1`; no se ofrecen vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 438 tokens/s de salida en p95, segun los registros del gateway de Boundless en las 24 horas previas al 2026-12-16.

## Comparativa con modelos similares

| Modelo | Contexto | Precio (entrada / salida por 1M) | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 Abliterated (este) | 1.048.576 tokens | 0,168 USD / 0,672 USD | MIT | API privada, acceso tras aprobacion Defensive Access |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible en la informacion | 0,16 USD / 0,48 USD | MIT (segun model card) | API privada, mismos equipos aprobados |
| Ergo Cyber | no disponible | no disponible | no disponible | API privada, mismos equipos aprobados |
| DeepSeek V4.1 Flash 1017 (base) | no disponible en esta ficha | no disponible | MIT | Modelo base de DeepSeek |

Los dos modelos abliterated de Boundless comparten acceso restringido y clave de API; el 1214 se presenta como opcion de codificacion y razonamiento sin censura con contexto largo y precio inferior de salida. No se dispone de datos de parametros ni de benchmarks del 1214, de Ergo Cyber ni del base en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la negativa del modelo: no debe usarse en cargas de trabajo que dependan de que el modelo rechace solicitudes sin barreras adicionales propias.
- El acceso es privado: requiere aprobacion de Defensive Access (abliterated-model) para equipos, lo que condiciona su uso en produccion.
- La model card advierte explicitamente de que se mantengan guardrails propios delante del modelo en cualquier carga que dependa de negativas.
- Deriva de comportamiento: el acuerdo top-1 con el base cae al 91,04% en prompts inocuos, frente al 97,54% del suelo de ruido, lo que indica cambios medibles en respuestas cotidianas.
- Caida de MMLU de 91,2% a 88,3% respecto al base en la medicion del autor.
- La tasa de rechazo del 0,00% se mide por coincidencia de frases y puede no capturar negativas formuladas de forma suave.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: MIT segun la model card, pero el acceso al servicio esta sujeto a aprobacion y a los terminos de la plataforma Boundless.
- Retencion de datos: Zero Data Retention declarado por el proveedor.
- Region: EE. UU. por defecto; UE y Asia bajo solicitud en la consola.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/deepseek-v4.1-flash-1017-abliterated
- Obtencion de clave de API: https://inference.boundless.network
- Documentacion y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de Defensive Access: https://boundless.network/defensive-access
- Guia para Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia para Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guia para OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia para Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia para Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
