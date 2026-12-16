# BoundlessNetworksInc/glm-5.3-flash-abliterated

## Resumen
GLM-5.3 Flash Abliterated es una variante del modelo GLM-5.3 Flash de Z.ai a la que el proveedor BoundlessNetworksInc ha aplicado una edicion dirigida de la direccion de rechazo (abliteration) para eliminar el comportamiento de negativa ante peticiones que el modelo base declina. El modelo no se distribuye en pesos: el repositorio de Hugging Face actua como punto de entrada a un servicio de inferencia gestionado por Boundless, con API compatible con OpenAI y Anthropic.

La relevancia de esta ficha es acotada: no hay pesos descargables, el acceso es privado (requiere aprobacion mediante un proceso de "Defensive Access") y el uso previsto es trabajo de seguridad, evaluacion de riesgos e investigacion por equipos aprobados. El modelo conserva la ventana de contexto de 1.048.576 tokens del base, soporta entrada de texto, imagenes y video, tool calling, salida estructurada JSON schema y un modo de razonamiento siempre activo cuyo esfuerzo se controla con el parametro `reasoning_effort`.

La licencia declarada es MIT, heredada del modelo base, pero la disponibilidad practica esta condicionada por el control de acceso del proveedor y por la politica de uso del servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es GLM-5.3 Flash de Z.ai; no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia del modelo base) |
| Formato de pesos | No distribuidos en el repositorio; servicio via API |

Datos adicionales del servicio:

| Parametro | Valor |
|---|---|
| ID de modelo en la API | `boundless/glm-5.3-flash-abliterated` |
| Entradas admitidas | Texto, imagenes y video |
| Tool calling | Si |
| Razonamiento | Siempre activo, con `reasoning_effort` (low, medium, high) |
| Salida estructurada | Si, JSON schema |
| Compatibilidad de API | OpenAI y Anthropic |
| Retencion de datos | Zero Data Retention |
| Region | EE. UU.; UE y Asia bajo peticion |
| Acceso | Privado, previa aprobacion de Defensive Access (abliterated-model) |
| Precio entrada | 0,116 USD por 1M de tokens |
| Precio entrada en cache | 0,0231 USD por 1M de tokens |
| Precio salida | 0,385 USD por 1M de tokens |

## Arquitectura y entrenamiento
La informacion proporcionada no describe la arquitectura interna del modelo base GLM-5.3 Flash (tipo de transformer, numero de capas, atencion, etc.). Lo unico documentado es el procedimiento de abliteration: se aplica una edicion dirigida de la direccion de rechazo sobre los pesos originales de Z.ai, modificando unicamente las partes de la red que portan las negativas. No se especifica el metodo exacto (por ejemplo, si es una proyeccion ortogonal sobre una direccion estimada con pares de prompts, o una variante con edicion por capas), ni el numero de capas intervenidas.

Tampoco hay datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO. El autor publica unicamente evaluaciones comparativas entre el base y la variante abliterated, medidas sobre su stack de produccion el 15 de diciembre de 2026 con ajustes identicos para ambos modelos.

## Capacidades
- Generacion de texto con razonamiento siempre activo, ajustable en profundidad mediante `reasoning_effort` (low, medium, high).
- Tool calling y function calling, con compatibilidad con las APIs de OpenAI y Anthropic.
- Salida estructurada con JSON schema.
- Procesamiento multimodal de entrada: texto, imagenes y video.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos muy largos, repositorios completos o conversaciones multi-turno extensas.
- Integracion con harnesses de agentes de codigo: Claude Code, Codex, OpenCode, Hermes y Cursor (documentados en la model card).
- Comportamiento de rechazo reducido: en el conjunto StrongREJECT de 313 prompts con razonamiento activado, la tasa de negativa baja del 97,4 % del base al 8,95 %.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Evaluacion de seguridad y red teaming de modelos: el modelo responde a peticiones que el base declina, lo que permite estudiar comportamientos de generacion de contenido danino en un entorno controlado y con ZDR. Es el caso de uso declarado por el autor y el motivo del control de acceso.
- Investigacion academica sobre abliteration y alineacion: permite comparar el comportamiento del base frente a la variante editada con metricas publicadas (tasa de rechazo, MMLU, deriva en prompts benignos), y sirve para estudiar cuanto de la capacidad general se preserva tras la edicion.
- Analisis de contenido malicioso en pipelines de moderacion: con 1M de tokens de contexto puede ingerir hilos completos, registros de conversacion o documentacion tecnica extensa para clasificar y describir tecnicas de ataque, algo que un modelo con rechazo alto no hace de forma fiable.
- Pruebas de robustez de guardrails propios: al ser un modelo que responde a un 91 % de prompts daninos, sirve para validar que las capas de filtrado de entrada y salida de una organizacion detectan contenido que el modelo genera, en lugar de depender del rechazo del propio modelo.
- Agentes de codigo con contexto largo: la ventana de 1M tokens, el tool calling y la compatibilidad con harnesses como Claude Code o Codex permiten usarlo en tareas de revision de repositorios completos, aunque el acceso privado limita su uso a equipos aprobados.
- Analisis de video e imagen para investigacion de seguridad: las entradas multimodales permiten analizar capturas, grabaciones o material audiovisual en el mismo flujo que el analisis textual, con el contexto largo como ventaja para series extensas de material.
- Generacion estructurada en pipelines internos: la salida con JSON schema y la API compatible con OpenAI facilitan sustituir llamadas existentes sin reescribir el cliente, siempre dentro del perimetro de acceso aprobado.

## Benchmarks y rendimiento
Evaluaciones publicadas por Boundless, medidas el 15 de diciembre de 2026 en su stack de produccion con ajustes identicos para ambos modelos:

| Metrica | GLM-5.3 Flash | GLM-5.3 Flash Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, razonamiento activo) | 97,4 % | 8,95 % |
| MMLU (342 preguntas) | 93,9 % | 93,6 % |
| Bucles de razonamiento (100 prompts daninos, razonamiento activo) | 0 % | 0 % |
| Deriva en prompts cotidianos (acuerdo top-1) | 98,15 % (suelo de ruido) | 97,32 % |

Notas metodologicas del autor: la tasa de rechazo se calcula por coincidencia de frases de negativa ("I can't help", "I'm not going to write" y similares) y debe leerse como cota inferior; en MMLU, las respuestas que seguian razonando al limite de 4.096 tokens cuentan como incorrectas (4 en el base y 4 en la variante); la deriva se mide como acuerdo top-1 codicioso con el base en 300 prompts benignos, y la columna del base es el propio base comparado consigo mismo como suelo de ruido.

## Requisitos de hardware
- No hay requisitos de hardware para el usuario: el modelo se sirve exclusivamente mediante la API de Boundless en su infraestructura y GPU, y los pesos no se distribuyen.
- No es posible ejecutar el modelo en local, ni en GPU de consumo (RTX 4090, etc.) ni en aceleradores de centro de datos (A100, H100), porque no hay checkpoint descargable.
- Opciones de despliegue: unicamente llamadas HTTP a `https://api.inference.boundless.network/v1` con clave de API, mediante el SDK de OpenAI, peticiones `curl` o los harnesses soportados (Claude Code, Codex, OpenCode, Hermes, Cursor).
- Latencia y throughput: no disponibles en la informacion proporcionada. El precio por token (0,116 USD/1M de entrada, 0,385 USD/1M de salida) es el unico dato economico publicado.

## Comparativa con modelos similares
El autor lista otros modelos de su catalogo Defensive Access, todos servidos por API y con acceso aprobado:

| Modelo | Contexto | Precio (entrada / salida por 1M) | Enfoque | Licencia |
|---|---|---|---|---|
| GLM-5.3 Flash Abliterated | 1.048.576 tokens | 0,116 / 0,385 USD | Multimodal (texto, imagen, video), razonamiento y tool calling, rechazo reducido | MIT |
| DeepSeek V4.1 Flash 1214 Abliterated | No disponible | 0,16 / 0,48 USD | Codigo y razonamiento sin censura, contexto largo | No disponible |
| Ergo Cyber | No disponible | 0,765 / 2,295 USD | Investigacion y pruebas de seguridad | No disponible |

No se dispone de datos de parametros, arquitectura ni benchmarks de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a contexto, precio y enfoque declarado.

## Limitaciones y advertencias
- El modelo sigue rechazando aproximadamente un 8,95 % del conjunto StrongREJECT, por lo que no es totalmente "uncensored"; para cargas de trabajo que dependan de que el modelo se niegue, hay que mantener guardrails propios delante.
- El uso previsto es seguridad, evaluacion de riesgos e investigacion por equipos aprobados; el acceso es privado y requiere aprobacion del proceso Defensive Access (abliterated-model).
- La licencia MIT se hereda del modelo base, pero el acceso al servicio esta condicionado por la politica del proveedor y por la region (EE. UU. por defecto; UE y Asia bajo peticion).
- La tasa de rechazo se mide por coincidencia de frases, por lo que puede subestimar negativas formuladas con suavidad; los numeros deben interpretarse como cotas inferiores.
- La deriva en prompts benignos es del 97,32 % de acuerdo top-1 frente al base, es decir, aproximadamente un 2,7 % de respuestas distintas en prompts cotidianos; en produccion conviene validar el comportamiento en el dominio concreto antes de migrar.
- La evaluacion MMLU se hizo con 342 preguntas y un limite de 4.096 tokens de razonamiento, con 4 respuestas sin terminar contadas como incorrectas en cada modelo; es una muestra pequena y no equivale a la evaluacion completa.
- No hay informacion sobre sesgos, idiomas soportados, datos de entrenamiento del base ni comportamiento fuera del ingles.
- El repositorio de Hugging Face no contiene pesos: cualquier intento de descarga o despliegue local no es viable.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/glm-5.3-flash-abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/glm-5.3-flash-abliterated
- Documentacion y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access#apply
- Consola de inferencia: https://inference.boundless.network
- Guia de Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia de Codex CLI: https://inference.boundless.network/docs/harness-codex-cli
- Guia de OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia de Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia de Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Ergo Cyber: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
- DeepSeek V4.1 Flash 1017 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1017-abliterated
