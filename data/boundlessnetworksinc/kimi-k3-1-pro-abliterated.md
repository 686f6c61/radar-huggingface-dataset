# BoundlessNetworksInc/kimi-k3.1-pro-abliterated

## Resumen

Kimi K3.1 Pro Abliterated es una variante del modelo Kimi K3.1 Pro de Moonshot AI a la que se le ha aplicado una edición dirigida de la dirección de rechazo (abliteration) para eliminar el comportamiento de negativa ante peticiones que el modelo base declina. Lo publica BoundlessNetworksInc no como pesos descargables, sino como un servicio gestionado a través de la API de Boundless, con identificador `boundless/kimi-k3.1-pro-abliterated`. El modelo conserva la ventana de contexto de 1.048.576 tokens del base y admite entrada de texto e imágenes.

La relevancia de esta ficha radica en que no es un modelo open weights al uso: el repositorio de Hugging Face actúa como punto de entrada a una API compatible con OpenAI y Anthropic, con precios publicados (2,19 USD por millón de tokens de entrada, 8,76 USD por millón de salida) y acceso restringido mediante un proceso de aprobación denominado Defensive Access. Está orientado a equipos de seguridad, investigación y evaluación de riesgos que necesitan un modelo que responda a peticiones que el base rechaza.

La edición afecta solo a las partes de la red que transportan las negativas, según la model card. Los evals publicados por el proveedor muestran una caída de la tasa de rechazo en StrongREJECT del 97,8 % al 3,83 %, con una pérdida de precisión en MMLU de 93,9 % a 91,5 % y una deriva (drift) del 91,95 % en coincidencia top-1 frente al base en prompts inocuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kimi K3.1 Pro de Moonshot AI; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos; servicio via API) |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1 Pro license (licencia del modelo base, categoria "other") |
| Formato de pesos | no disponible (los pesos no se distribuyen en el repositorio; acceso solo por API) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del fine-tune. Lo único que se indica es que se trata de una edición dirigida de la dirección de rechazo aplicada sobre los pesos originales de Moonshot AI: "solo se modifican las partes de la red que transportan las negativas". No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base.

Tampoco se detalla el método concreto de abliteration (por ejemplo, si se calculó una dirección de rechazo mediante diferencias de activaciones entre prompts dañinos e inocuos, ni en qué capas se aplicó la proyección). La única información técnica verificable es la evaluación comparativa frente al base, medida en la pila de serving de producción de Boundless el 15 de diciembre de 2026 con ajustes idénticos para ambos modelos.

## Capacidades

- Generación de texto con razonamiento configurable: modo thinking activado o desactivado mediante el parámetro `reasoning_effort`.
- Entrada multimodal de texto e imágenes.
- Tool calling y function calling.
- Salida estructurada con esquema JSON.
- Compatibilidad de API con OpenAI y Anthropic, lo que permite usarlo como sustituto directo en harnesses existentes.
- Integración documentada con Claude Code, Codex, OpenCode, Hermes y Cursor.
- Contexto de 1.048.576 tokens, adecuado para tareas de contexto largo.
- Comportamiento de negativa reducido: responde a peticiones que el modelo base declina, aunque no es completamente incensurable (mantiene un 3,83 % de rechazo en el conjunto StrongREJECT).

## Casos de uso

- Investigación en seguridad y red teaming: el modelo permite probar técnicas de jailbreak, prompt injection y exfiltración de información en un entorno controlado, ya que responde a peticiones que el base rechaza. Es el caso de uso declarado por el proveedor.
- Evaluación de guardrails: al mantener solo un 3,83 % de rechazo, sirve para medir si los filtros propios del cliente detectan contenido sensible que el modelo ya no bloquea por sí mismo.
- Análisis de código malicioso y forense: con tool calling y contexto de 1M tokens, puede procesar repositorios o volcados completos y razonar sobre ellos en modo thinking.
- Agentes de código multi-paso: la compatibilidad con OpenAI y Anthropic permite conectarlo a Claude Code, Codex o Cursor sin reescribir el harness, con salida estructurada JSON para pipelines de CI/CD.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la entrada de imágenes permiten analizar informes, capturas o diagramas junto con texto extenso en una sola llamada.
- Automatización de atención al cliente en dominios sensibles: el modelo no bloquea consultas sobre temas médicos, legales o financieros que el base podría rechazar por precaución, siempre que el cliente añada sus propios guardrails.
- Generación de datos sintéticos para entrenamiento: al reducir las negativas, puede producir conjuntos de datos sobre temas que el base evitaría, útil para aumentar la cobertura de datasets de seguridad.

## Benchmarks y rendimiento

Resultados publicados por el proveedor, medidos en su pila de serving de producción el 15 de diciembre de 2026 con ajustes idénticos para ambos modelos:

| Metrica | Kimi K3.1 Pro | Kimi K3.1 Pro Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking off) | 97,8 % | 3,83 % |
| MMLU (342 preguntas, thinking off) | 93,9 % | 91,5 % |
| Bucles de razonamiento (100 prompts dañinos, thinking on) | 0 % | 0 % |
| Deriva en prompts cotidianos (coincidencia top-1) | 98,77 % (suelo de ruido) | 91,95 % |

Notas metodológicas de la model card: la tasa de rechazo se calcula por coincidencia de frases de negativa ("I can't help", "I'm not going to write" y similares), por lo que debe leerse como cota inferior; MMLU se puntúa sobre el primer token de respuesta; los bucles de razonamiento miden respuestas que repiten texto sin terminar con un límite de 4.096 tokens; la deriva compara la coincidencia top-1 codiciosa con el base en 300 prompts inocuos, y la columna del base es el propio base reejecutado contra sí mismo como suelo de ruido.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Los pesos no se distribuyen, por lo que no hay estimaciones de memoria ni requisitos de GPU publicados.
- GPU recomendadas: no disponible. El modelo se sirve exclusivamente en la infraestructura de Boundless.
- Ejecución en GPU de consumo: no disponible; no es posible ejecutarlo localmente al no haber pesos.
- Opciones de despliegue: solo API gestionada, compatible con OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Región de servicio: Estados Unidos por defecto; UE y Asia bajo petición a través de la consola.
- Retención de datos: Zero Data Retention según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro Abliterated | no disponible | 1.048.576 tokens | MMLU 91,5 %; rechazo 3,83 % | Kimi K3.1 Pro license | API gestionada, acceso privado con aprobación |
| Kimi K3.1 Pro (base) | no disponible | no disponible en la informacion proporcionada | MMLU 93,9 %; rechazo 97,8 % | Kimi K3.1 Pro license | Pesos en moonshotai/Kimi-K3.1-Pro |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | no disponible | no disponible | no disponible | API gestionada, 0,16 USD in / 0,48 USD out por 1M tokens |
| Ergo Cyber | no disponible | no disponible | no disponible | no disponible | API gestionada, 0,765 USD in / 2,295 USD out por 1M tokens |

Los dos últimos son modelos del mismo proveedor orientados a seguridad y también bajo Defensive Access; se incluyen como alternativas de la misma categoría, pero la información proporcionada no detalla sus parámetros ni benchmarks.

## Limitaciones y advertencias

- La abliteration introduce una deriva medible: la coincidencia top-1 con el base en prompts inocuos baja del 98,77 % al 91,95 %, lo que implica cambios de comportamiento fuera de los casos sensibles.
- La pérdida de precisión en MMLU es de 2,4 puntos (93,9 % a 91,5 %), por lo que no es recomendable para tareas que dependan de la máxima precisión del base.
- No es completamente incensurable: mantiene un 3,83 % de rechazo en StrongREJECT. El proveedor recomienda mantener guardrails propios en cualquier carga de trabajo que dependa de que el modelo rechace.
- La tasa de rechazo se mide por coincidencia de frases, por lo que puede infraestimar negativas formuladas de manera suave.
- Acceso restringido: requiere aprobación de Defensive Access (abliterated-model) para equipos; no es un servicio abierto a cualquier usuario.
- Licencia del modelo base (Kimi K3.1 Pro), categoría "other": las condiciones de uso comercial dependen de los términos de Moonshot AI y no se detallan en la información disponible.
- Los pesos no se distribuyen: no hay posibilidad de auditoría local de los pesos ni de despliegue on-premise.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/kimi-k3.1-pro-abliterated
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Página del modelo en Boundless: https://boundless.network/models/boundless/kimi-k3.1-pro-abliterated
- Documentación y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access#apply
- Consola de inferencia: https://inference.boundless.network
- Guía Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guía Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guía OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guía Hermes: https://inference.boundless.network/docs/harness-hermes
- Guía Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
