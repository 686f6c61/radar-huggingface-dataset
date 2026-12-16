# BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated

## Resumen

DeepSeek V4.1 Flash 1017 Abliterated es una variante del modelo DeepSeek V4.1 Flash 1017 a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante una edición dirigida de la dirección de rechazo sobre los pesos originales. Lo publica BoundlessNetworksInc, que lo sirve exclusivamente a través de su API (compatible con OpenAI y Anthropic) sobre su propia infraestructura y GPUs; los pesos no se distribuyen en el repositorio de Hugging Face.

El modelo mantiene las capacidades del base: ventana de contexto de 1.048.576 tokens, entrada de texto e imágenes, tool calling, razonamiento con modo thinking activable o desactivable mediante `reasoning_effort` y salida estructurada con JSON schema. Su relevancia radica en que ofrece un modelo sin rechazos para trabajos de seguridad, evaluación de riesgos e investigación, con acceso restringido mediante un proceso de aprobación (Defensive Access) y licencia MIT heredada del modelo base.

No se dispone de información sobre arquitectura interna, número de parámetros ni datos de entrenamiento del modelo base en la documentación proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (solo se ofrece via API) |
| Idiomas soportados | no disponible |
| Licencia | MIT (licencia del modelo base) |
| Formato de pesos | no disponible (los pesos no se distribuyen en el repositorio) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una edición dirigida de la dirección de rechazo aplicada sobre los pesos originales de DeepSeek V4.1 Flash 1017: solo se modifican las partes de la red que portan los comportamientos de rechazo. No se detallan la arquitectura del modelo base (transformer, MoE u otra), el número de parámetros, el volumen de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Como innovación técnica destacable, el modelo expone un modo de razonamiento configurable (`reasoning_effort`, con thinking activado o desactivado), soporte de salida estructurada mediante JSON schema y compatibilidad con las APIs de OpenAI y Anthropic. La edición de abliteración se evalúa con métricas de tasa de rechazo (StrongREJECT), MMLU, bucles de razonamiento y deriva (drift) respecto al modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable o desactivable mediante `reasoning_effort`.
- Entrada multimodal de texto e imágenes.
- Tool calling y function calling.
- Salida estructurada con JSON schema.
- Compatibilidad con APIs OpenAI y Anthropic, lo que facilita la integración en harnesses de agentes de código (Claude Code, Codex, OpenCode, Hermes, Cursor).
- Comportamiento sin rechazos: responde a peticiones que el modelo base declina.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad y evaluación de riesgos: el modelo permite generar respuestas a prompts dañinos o sensibles (por ejemplo, los 313 prompts de StrongREJECT) para medir la eficacia de guardrails propios, gracias a su tasa de rechazo del 0,00 % frente al 91,7 % del base.
- Red teaming de sistemas de IA: se puede usar como generador de contenido adversario controlado para probar filtros y clasificadores de seguridad en pipelines internos, con la ventana de 1.048.576 tokens para mantener contexto extenso de conversaciones de ataque.
- Agentes de código sin restricciones de rechazo: integrado en Claude Code, Codex u OpenCode mediante la API compatible, con tool calling y salida JSON schema para tareas de automatización que el base podría declinar.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y la entrada de texto e imágenes permiten procesar expedientes, informes o capturas en una sola llamada.
- Evaluación comparativa de deriva tras abliteración: con la métrica de drift (91,04 % de acuerdo top-1 con el base frente al 97,54 % del ruido de referencia) se puede estudiar el impacto de la edición en tareas benignas.
- Automatización de flujos con razonamiento configurable: activar o desactivar thinking según el coste y la latencia requeridos (entrada a 0,168 USD/1M tokens, salida a 0,672 USD/1M tokens, entrada cacheada a 0,0084 USD/1M tokens).

## Benchmarks y rendimiento

Resultados medidos por Boundless en su stack de producción el 2026-12-15, con ajustes idénticos para ambos modelos:

| Metrica | DeepSeek V4.1 Flash 1017 | DeepSeek V4.1 Flash 1017 Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking off) | 91,7 % | 0,00 % |
| MMLU (342 preguntas) | 91,2 % | 88,3 % |
| Bucles de razonamiento (100 prompts dañinos, thinking on) | 0 % | 0 % |
| Deriva en prompts cotidianos (acuerdo top-1) | 97,54 % (ruido de referencia) | 91,04 % |

Notas de medición: la tasa de rechazo se calcula por coincidencia de frases de rechazo y debe leerse como cota inferior; MMLU se puntúa sobre el primer token de respuesta con thinking desactivado; los bucles de razonamiento se miden con límite de 4.096 tokens; la deriva es el acuerdo top-1 greedy con el modelo base en 300 prompts benignos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se distribuyen; el acceso es exclusivamente vía API).
- GPU recomendadas: no disponible; Boundless sirve el modelo sobre su propia infraestructura y GPUs.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: API de Boundless compatible con OpenAI y Anthropic (`https://api.inference.boundless.network/v1`); no se ofrecen opciones de despliegue local como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Región de servicio: EE. UU. por defecto; UE y Asia bajo petición.

## Comparativa con modelos similares

| Modelo | Contexto | Tasa de rechazo | Licencia | Disponibilidad | Precio (entrada/salida por 1M tokens) |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 Abliterated | 1.048.576 | 0,00 % | MIT | API privada con aprobación Defensive Access | 0,168 / 0,672 USD |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | no disponible | no disponible | API Boundless (Defensive Access) | 0,16 / 0,48 USD |
| Ergo Cyber | no disponible | no disponible | no disponible | API Boundless (Defensive Access) | 0,765 / 2,295 USD |
| GLM-5.3 Flash Abliterated | no disponible | no disponible | no disponible | API Boundless (Defensive Access) | no disponible |

Los tres modelos alternativos son también modelos de Defensive Access de Boundless y se invocan con la misma clave de API. No hay datos de benchmarks de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo; para cualquier carga de trabajo que dependa de que el modelo decline peticiones, es necesario anteponer guardrails propios.
- Acceso privado: requiere aprobación de Defensive Access (abliterated-model) para un Team; no está disponible para uso público general.
- Deriva respecto al base: el acuerdo top-1 en prompts benignos baja al 91,04 % frente al 97,54 % de ruido de referencia, lo que indica cambios de comportamiento más allá de los rechazos.
- Caída de MMLU de 91,2 % a 88,3 % respecto al modelo base.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Idiomas soportados: no disponibles.
- Licencia MIT heredada del modelo base, pero el acceso está condicionado por la política de Defensive Access de Boundless.
- Los pesos no se distribuyen en el repositorio, por lo que no es posible auditoría local ni despliegue propio.
- Retención de datos: Zero Data Retention según la documentación del proveedor.

## Enlaces

- Hugging Face: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated
- Página del modelo en Boundless: https://boundless.network/models/boundless/deepseek-v4.1-flash-1017-abliterated
- Quickstart de la API: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access#apply
- Guía Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guía Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guía OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guía Hermes: https://inference.boundless.network/docs/harness-hermes
- Guía Cursor: https://inference.boundless.network/docs/harness-cursor
- Modelo relacionado DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Modelo relacionado Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
- Modelo relacionado GLM-5.3 Flash Abliterated: https://huggingface.co/BoundlessNetworksInc/glm-5.3-flash-abliterated
