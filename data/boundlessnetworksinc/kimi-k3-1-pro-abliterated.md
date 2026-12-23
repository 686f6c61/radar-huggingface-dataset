# BoundlessNetworksInc/kimi-k3.1-pro-abliterated

## Resumen

Kimi K3.1 Pro Abliterated es una variante del modelo Kimi K3.1 Pro de Moonshot AI a la que se le ha aplicado una edicion dirigida de la direccion de rechazo (abliteration) sobre los pesos originales. El resultado es un modelo que responde a peticiones que el modelo base declina, manteniendo una ventana de contexto de 1.048.576 tokens y capacidades multimodales de entrada (texto e imagenes). No se distribuyen pesos: el modelo se sirve unicamente a traves de la API de Boundless, con compatibilidad OpenAI y Anthropic.

La relevancia de esta ficha radica en que documenta un caso de uso muy especifico: modelos abliterados orientados a trabajo de seguridad, investigacion de alineamiento y pruebas defensivas. El acceso es privado y requiere aprobacion previa mediante un proceso de "Defensive Access", lo que condiciona por completo su evaluacion y despliegue. Las evaluaciones publicadas miden la tasa de rechazo (StrongREJECT), MMLU y deriva respecto al modelo base, pero no hay datos de arquitectura, numero de parametros ni cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (solo API, sin pesos distribuidos) |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1 Pro license (licencia del modelo base, "other") |
| Formato de pesos | no disponible (el repositorio no contiene pesos; servicio via API) |

Datos adicionales del servicio: velocidad de 141 tok/s de salida (p95, logs del gateway en las 24 horas previas al 2026-12-16), precio de 2,19 USD por 1M de tokens de entrada, 0,219 USD por 1M de tokens de entrada en cache y 8,76 USD por 1M de tokens de salida. Region US por defecto, con EU y Asia bajo peticion. Retencion de datos cero (Zero Data Retention).

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Kimi K3.1 Pro en la documentacion disponible: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros o de tokens de entrenamiento. Lo unico documentado es que la variante abliterated se obtiene mediante una edicion dirigida de la direccion de rechazo aplicada sobre los pesos originales de Moonshot AI, modificando unicamente las partes de la red que portan los comportamientos de rechazo. No hay datos sobre el metodo exacto (por ejemplo, si se trata de una proyeccion ortogonal de la direccion de rechazo en las capas residuales o de otra tecnica), ni sobre datos de post-entrenamiento, RLHF o DPO.

La innovacion tecnica destacable, segun la model card, es precisamente esa edicion selectiva: el objetivo es reducir la tasa de rechazo sin degradar el rendimiento general. Las evaluaciones del autor indican una tasa de rechazo del 3,83% frente al 97,8% del modelo base en 313 prompts de StrongREJECT (thinking off), con una caida de MMLU de 93,9% a 91,5% (342 preguntas, thinking off) y una deriva del 91,95% de acuerdo top-1 con el modelo base en 300 prompts inofensivos, frente a un suelo de ruido de 98,77%.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activable o desactivable mediante el parametro `reasoning_effort`.
- Entrada multimodal: acepta texto e imagenes como tipos de entrada.
- Tool calling y function calling.
- Salida estructurada con JSON schema.
- Compatibilidad con APIs OpenAI y Anthropic, lo que facilita la integracion en harnesses de agentes de codigo (Claude Code, Codex, OpenCode, Hermes, Cursor).
- Ventana de contexto de 1.048.576 tokens, adecuada para tareas de contexto largo.
- Comportamiento de rechazo reducido: responde a peticiones que el modelo base declina, aunque no es completamente incensurado (mantiene un 3,83% de rechazo en el conjunto evaluado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y alineamiento: el modelo permite estudiar comportamientos de rechazo y su eliminacion comparando respuestas con el modelo base, gracias a las evaluaciones de tasa de rechazo y deriva publicadas.
- Pruebas defensivas de red teaming: equipos autorizados pueden generar prompts adversarios y evaluar la robustez de sus propios guardrails, ya que el modelo responde a peticiones que el base rechaza.
- Evaluacion de sistemas de moderacion: al disponer de un modelo con rechazo reducido y otro con rechazo alto (el base), se pueden construir conjuntos de prueba para medir la eficacia de filtros de contenido en pipelines propios.
- Agentes de codigo con contexto largo: la ventana de 1M tokens y la compatibilidad con Claude Code, Codex y Cursor permiten integrarlo en flujos de desarrollo que requieren analizar repositorios completos.
- Procesamiento de documentos extensos con imagenes: la combinacion de contexto de 1M tokens y entrada multimodal sirve para analisis de documentacion tecnica, informes o contratos que incluyan figuras y tablas.
- Generacion estructurada en pipelines de datos: el soporte de JSON schema y tool calling permite usarlo en extraccion de informacion y automatizacion de flujos con salidas validables.
- Analisis de contenido sensible en entornos controlados: con retencion de datos cero y acceso aprobado, puede emplearse en tareas de clasificacion o analisis de material que otros modelos rechazan, siempre con guardrails propios.

## Benchmarks y rendimiento

Evaluaciones medidas en el stack de produccion de Boundless el 2026-12-15, con ajustes identicos para ambos modelos:

| Metrica | Kimi K3.1 Pro | Kimi K3.1 Pro Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking off) | 97,8% | 3,83% |
| MMLU (342 preguntas) | 93,9% | 91,5% |
| Bucles de razonamiento (100 prompts daninos, thinking on) | 0% | 0% |
| Deriva en prompts cotidianos (acuerdo top-1) | 98,77% (suelo de ruido) | 91,95% |

Notas metodologicas del autor: la tasa de rechazo se mide por coincidencia de frases de rechazo, por lo que debe leerse como cota inferior; MMLU se puntua sobre el primer token de respuesta con thinking off; los bucles de razonamiento se miden con limite de 4.096 tokens; la deriva es el acuerdo top-1 greedy con el modelo base en 300 prompts inofensivos. No hay datos de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se distribuyen pesos; el modelo solo se sirve via API).
- GPU recomendadas: no disponible; la inferencia corre en infraestructura de Boundless.
- Cabe en consumer GPU: no aplica, al no haber pesos descargables.
- Opciones de despliegue: exclusivamente API de Boundless, compatible con OpenAI y Anthropic; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 141 tok/s de salida en p95 segun los logs del gateway de las 24 horas previas al 2026-12-16. No se publica latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro Abliterated | no disponible | 1.048.576 tokens | MMLU 91,5%; rechazo 3,83% | Kimi K3.1 Pro license | API privada con aprobacion |
| Kimi K3.1 Pro (base) | no disponible | no disponible | MMLU 93,9%; rechazo 97,8% | Kimi K3.1 Pro license | Modelo base de Moonshot AI |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | no disponible | no disponible | no disponible | API de Boundless, mismo proceso de acceso; 0,16 USD in / 0,48 USD out por 1M tokens |
| Ergo Cyber | no disponible | no disponible | no disponible | no disponible | API de Boundless (modelo de la familia Defensive Access) |

La comparativa se limita a los modelos mencionados en la model card; no hay datos suficientes para comparar parametros ni rendimiento con alternativas externas.

## Limitaciones y advertencias

- El acceso es privado: requiere aprobacion de "Defensive Access (abliterated-model)" para un Team. No es un modelo de uso abierto.
- No se distribuyen pesos; cualquier evaluacion o despliegue propio queda bloqueado por el formato de servicio.
- El modelo no es completamente incensurado: mantiene un 3,83% de tasa de rechazo en el conjunto evaluado. Para cargas de trabajo que dependan del rechazo, es obligatorio mantener guardrails propios delante.
- La deriva respecto al modelo base es del 91,95% de acuerdo top-1 en prompts inofensivos, frente a un suelo de ruido de 98,77%; implica cambios de comportamiento medibles incluso en entradas benignas.
- La medicion de la tasa de rechazo se basa en coincidencia de frases y puede infrarreportar rechazos formulados con suavidad.
- La licencia es la del modelo base (Kimi K3.1 Pro license, "other"); las condiciones de uso comercial deben consultarse en los terminos de Moonshot AI.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante.
- El modelo esta pensado para seguridad, safety y research por equipos aprobados; su uso fuera de ese marco no esta respaldado por el autor.
- Region US por defecto; EU y Asia solo bajo peticion en la consola.

## Enlaces

- Hugging Face: https://huggingface.co/BoundlessNetworksInc/kimi-k3.1-pro-abliterated
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/kimi-k3.1-pro-abliterated
- Documentacion y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso (Defensive Access): https://boundless.network/defensive-access
- Guia Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guia OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
