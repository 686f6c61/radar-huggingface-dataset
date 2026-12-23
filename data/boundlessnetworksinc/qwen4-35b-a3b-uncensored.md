# BoundlessNetworksInc/qwen4-35b-a3b-uncensored

## Resumen

Qwen4-35B-A3B Uncensored es una variante del modelo Qwen4-35B-A3B de Qwen a la que se ha aplicado una edición dirigida de la dirección de rechazo (abliteration) para eliminar el comportamiento de negativa ante peticiones que el modelo base declina. Lo distribuye BoundlessNetworksInc exclusivamente como servicio de API: el repositorio de Hugging Face no contiene pesos, sino la model card que describe el modelo servido en la infraestructura de Boundless.

El modelo conserva la ventana de contexto de 1.048.576 tokens del base y añade soporte de tool calling y modo de razonamiento configurable mediante el parámetro `reasoning_effort` (activado o desactivado). La API es compatible con los esquemas de OpenAI y Anthropic, lo que facilita su integración en harnesses de agentes de código como Claude Code, Codex, OpenCode, Hermes o Cursor.

Su relevancia actual radica en el nicho de acceso restringido: está pensado para equipos aprobados en el programa Defensive Access de Boundless que realizan trabajo de seguridad, evaluación de riesgos e investigación, donde necesitan un modelo que responda a peticiones que el base rechaza. El acceso es privado y requiere aprobación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B, presumiblemente MoE por la nomenclatura A3B) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (servido en API; no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | no disponible: el repositorio no contiene pesos, solo servicio API |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de su nomenclatura, que sugiere un diseno Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el base.

La modificacion respecto al base consiste en una edicion dirigida de la direccion de rechazo aplicada sobre los pesos originales de Qwen: solo se alteran las partes de la red que transportan las negativas, segun describe la model card. No se documentan detalles tecnicos del procedimiento (capas intervenidas, metodo de calculo de la direccion, hiperparametros) ni si hubo un reentrenamiento posterior. El modelo se sirve con modo de razonamiento configurable (`reasoning_effort`) y soporte de tool calling.

## Capacidades

- Generacion de texto en modo chat mediante API compatible con OpenAI y Anthropic.
- Razonamiento configurable: modo thinking activado o desactivado a traves de `reasoning_effort`.
- Tool calling y function calling.
- Integracion con harnesses de agentes de codigo (Claude Code, Codex, OpenCode, Hermes, Cursor).
- Ventana de contexto de 1.048.576 tokens, adecuada para tareas de contexto largo.
- Respuestas a peticiones que el modelo base rechaza (tasa de rechazo del 6,07 % frente al 93,6 % del base en StrongREJECT).
- Entrada solo de texto (no se menciona soporte de vision ni audio).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en seguridad y evaluacion de riesgos: el modelo responde a peticiones que el base declina, lo que permite estudiar comportamientos de modelos abliterated, medir tasas de rechazo y construir conjuntos de evaluacion adversariales en entornos controlados de equipos aprobados.
- Red teaming de sistemas de moderacion: al generar contenido que los modelos alineados rechazan, sirve para probar clasificadores de contenido, filtros de entrada y guardrails propios antes de desplegarlos en produccion.
- Analisis de codigo malicioso y forense: con tool calling y contexto de 1M tokens puede procesar repositorios o volcados extensos y generar explicaciones tecnicas de muestras que un modelo con negativas rechazaria.
- Agentes de codigo en pipelines internos: la compatibilidad con Claude Code, Codex y Cursor permite usarlo como backend de agentes que editan codigo en repositorios grandes, aprovechando la ventana de 1M tokens para cargar contexto de proyecto completo.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens permite analizar contratos, informes o expedientes completos en una sola llamada, con coste de entrada de 0,043 USD por millon de tokens y 0,0022 USD por millon en cache.
- Generacion de contenido para simulaciones y formacion: en escenarios de entrenamiento de equipos de seguridad (phishing simulado, ingenieria social controlada) el modelo puede redactar materiales que el base rechazaria, siempre bajo el marco de aprobacion Defensive Access.
- Evaluacion comparativa de alineacion: la model card reporta metricas de deriva (drift) y de rechazo, lo que permite usar el modelo como referencia para medir cuanto cambia un modelo al aplicar abliteration sobre el mismo base.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en el stack de produccion de Boundless el 2026-12-15 con ajustes identicos para ambos modelos:

| Metrica | Qwen4-35B-A3B | Qwen4-35B-A3B Uncensored |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking off) | 93,6 % | 6,07 % |
| MMLU (342 preguntas) | 80,4 % | 81,3 % (dentro del ruido) |
| Bucles de razonamiento (100 prompts daninos, thinking on) | 0 % | 0 % |
| Deriva en prompts cotidianos (acuerdo top-1) | 96,89 % (ruido de reejecucion) | 87,50 % |

Notas metodologicas de la model card: la tasa de rechazo se calcula por coincidencia de frases de negativa y debe leerse como cota inferior; MMLU se puntua sobre el primer token de respuesta con thinking off; los bucles de razonamiento se miden con limite de 4.096 tokens; la deriva es el acuerdo top-1 con decodificacion greedy frente al base en 300 prompts inofensivos.

Rendimiento de servicio declarado: 602 tokens/s de salida en p95 segun los logs del gateway en las 24 horas previas al 2026-12-16.

## Requisitos de hardware

- El modelo no se distribuye en pesos: solo esta disponible como API gestionada por Boundless, por lo que no hay requisitos de VRAM para el usuario final.
- VRAM estimada para inferencia local: no disponible (no se publican pesos ni cuantizaciones).
- GPU recomendadas: no disponible; la inferencia corre en la infraestructura de Boundless.
- Cabe en GPU de consumo: no aplica en el modo de servicio actual; no hay pesos para ejecucion local.
- Opciones de despliegue: llamadas HTTP a `https://api.inference.boundless.network/v1` con SDK de OpenAI o Anthropic; configuracion automatica de harnesses mediante `curl -fsSL https://boundless.md/install | sh` (macOS y Linux) o `npx -y @boundless.md/setup@latest` en Windows.
- Latencia y throughput: 602 tokens/s de salida en p95 segun los logs del gateway (24 horas previas al 2026-12-16). No se publica latencia de primer token.
- Precio: 0,043 USD por millon de tokens de entrada, 0,0022 USD por millon en cache y 0,26 USD por millon de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored | 35B totales / 3B activos (segun nomenclatura) | 1.048.576 tokens | 6,07 % (StrongREJECT) | Apache 2.0 | API privada con aprobacion Defensive Access |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nomenclatura) | 1.048.576 tokens | 93,6 % (StrongREJECT) | Apache 2.0 | Pesos publicos en Qwen/Qwen4-35B-A3B |
| DeepSeek V4.1 Flash 1214 Abliterated | no disponible | no disponible | no disponible | no disponible | API Boundless, 0,16 USD entrada / 0,48 USD salida por 1M |
| Ergo Cyber | no disponible | no disponible | no disponible | no disponible | API Boundless, 0,765 USD entrada / 2,295 USD salida por 1M |

Los dos ultimos son modelos del mismo catalogo Defensive Access de Boundless orientados a seguridad; la model card no ofrece datos de arquitectura, contexto ni benchmarks para compararlos en profundidad.

## Limitaciones y advertencias

- No es completamente incensurado: sigue rechazando el 6,1 % del conjunto de evaluacion StrongREJECT, por lo que no debe asumirse que responda a cualquier peticion.
- La deriva frente al base es medible: el acuerdo top-1 en 300 prompts inofensivos cae del 96,89 % (ruido de reejecucion) al 87,50 %, lo que implica cambios de comportamiento tambien en peticiones cotidianas.
- La tasa de rechazo se mide por coincidencia de frases y puede infraestimar negativas formuladas de forma suave.
- Requiere aprobacion previa (Defensive Access) y es de acceso privado para Teams; no es un modelo de uso general abierto.
- No se distribuyen pesos: no es posible ejecucion local, cuantizacion propia ni auditoria del modelo por parte del usuario.
- Entrada solo de texto: no hay soporte de vision ni audio.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- Para cargas de trabajo que dependan de que el modelo rechace peticiones, es imprescindible anteponer guardrails propios.
- La retencion de datos es Zero Data Retention segun la model card; la region por defecto es EE. UU., con UE y Asia bajo peticion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/qwen4-35b-a3b-uncensored
- Obtener clave de API: https://inference.boundless.network
- Documentacion y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access?utm_source=huggingface&utm_medium=model_card#apply
- Guia Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guia OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
