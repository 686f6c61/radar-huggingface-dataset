# BoundlessNetworksInc/glm-5.3-flash-abliterated

## Resumen

GLM-5.3 Flash Abliterated es una variante del modelo GLM-5.3 Flash de Z.ai a la que se ha aplicado una edicion dirigida de la direccion de rechazo (abliteration), de modo que el modelo responde a peticiones que el modelo base declina. Lo publica BoundlessNetworksInc, pero **no distribuye pesos**: el repositorio de Hugging Face es unicamente una tarjeta descriptiva de un modelo servido a traves de la API de Boundless (inference.boundless.network), con identificador `boundless/glm-5.3-flash-abliterated`.

El modelo mantiene la ventana de contexto de 1.048.576 tokens del base, admite entrada de texto, imagenes y video, soporta tool calling y salida estructurada JSON, y expone razonamiento siempre activo con control de profundidad mediante `reasoning_effort` (low, medium, high). La API es compatible con los esquemas de OpenAI y Anthropic, lo que facilita integrarlo en harnesses de agentes de codigo existentes.

Su relevancia actual es de nicho pero concreta: se ofrece como herramienta para equipos aprobados que trabajan en seguridad, evaluacion de riesgos y research, con acceso privado sujeto a un proceso de aprobacion ("Defensive Access"). El precio publicado es de 0,116 USD por millon de tokens de entrada, 0,0231 USD por millon de tokens de entrada en cache y 0,385 USD por millon de tokens de salida, con una velocidad declarada de 341 tok/s de salida (p95) segun los logs del gateway del 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-5.3 Flash de Z.ai; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos; inferencia gestionada por el proveedor) |
| Idiomas soportados | no disponible |
| Licencia | MIT (licencia del modelo base) |
| Formato de pesos | no disponible (API only, sin pesos en el repositorio) |
| Entradas admitidas | Texto, imagenes y video |
| Tool calling | Si |
| Salida estructurada | Si (JSON schema) |
| Razonamiento | Siempre activo, con `reasoning_effort` (low, medium, high) |
| Compatibilidad de API | OpenAI y Anthropic |
| Retencion de datos | Zero Data Retention |
| Region | EE. UU.; UE y Asia bajo peticion |
| Acceso | Privado, mediante aprobacion de Defensive Access (abliterated-model) |
| Precio | 0,116 USD/1M entrada; 0,0231 USD/1M entrada en cache; 0,385 USD/1M salida |
| Velocidad declarada | 341 tok/s de salida (p95, logs del gateway, 24 h previas al 2026-12-16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base GLM-5.3 Flash (tipo de transformer, numero de capas, atencion, regimen MoE o denso) ni los datos de entrenamiento, el numero de tokens vistos o si hubo fases de RLHF o DPO. Lo unico que se especifica sobre el proceso de este modelo concreto es que se aplico una edicion dirigida de la direccion de rechazo sobre los pesos originales de Z.ai: solo se modifican las partes de la red que portan los comportamientos de rechazo, en lugar de un ajuste fino completo.

Tampoco se documenta en la informacion proporcionada si el modelo base emplea innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de pensamiento extendido mas alla del control de `reasoning_effort` expuesto por la API. El modelo se sirve exclusivamente en la infraestructura y GPUs de Boundless, por lo que los detalles de cuantizacion y despliegue no son accesibles al usuario final.

## Capacidades

- Generacion de texto con razonamiento siempre activo, ajustable en profundidad mediante `reasoning_effort` (low, medium, high).
- Tool calling y function calling, con soporte de salida estructurada mediante JSON schema.
- Entrada multimodal: texto, imagenes y video.
- Contexto muy largo de 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con los formatos de API de OpenAI y Anthropic, lo que permite usarlo con SDKs y harnesses existentes.
- Integracion con harnesses de agentes de codigo: Claude Code, Codex, OpenCode, Hermes y Cursor, segun las guias enlazadas en la model card.
- Capacidad de responder a peticiones que el modelo base rechaza, con una tasa de rechazo medida del 8,95% en el conjunto StrongREJECT (frente al 97,4% del base).
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo permite probar respuestas del sistema ante peticiones que el base declina, lo que resulta util para medir la eficacia de guardrails propios y para investigar patrones de evasion. Es el uso declarado por el proveedor para equipos aprobados.
- Investigacion sobre alineacion y refusal: al comparar el comportamiento del base y la variante abliterada con ajustes identicos, se puede estudiar que se degrada y que se conserva tras la edicion de la direccion de rechazo (por ejemplo, con la metrica de deriva del 97,32% de acuerdo top-1 en prompts cotidianos).
- Analisis de documentos extensos con entrada multimodal: la ventana de 1.048.576 tokens permite cargar contratos, informes o transcripciones completas junto con imagenes o video, y hacer preguntas sobre ellos en una sola llamada.
- Pipelines de agentes de codigo: al ser compatible con OpenAI y Anthropic y con harnesses como Claude Code, Codex o Cursor, puede integrarse como backend de un asistente de programacion con tool calling y salida JSON estructurada.
- Extraccion estructurada de informacion: la salida con JSON schema permite convertir texto libre, imagenes o video en registros validados por esquema para alimentar bases de datos o procesos ETL.
- Asistencia en tareas de analisis de contenido sensible en entornos controlados: equipos de confianza y moderacion pueden usar el modelo para clasificar o resumir material que el base rechazaria, manteniendo sus propios guardrails delante, ya que el proveedor advierte de que el modelo no es completamente incensurado.
- Prototipado rapido sin gestion de infraestructura: al ser una API con Zero Data Retention y precios por token, permite experimentar con un modelo de contexto de 1M sin aprovisionar GPUs.

## Benchmarks y rendimiento

Los datos publicados fueron medidos en el stack de produccion de Boundless el 2026-12-15, con ajustes identicos para ambos modelos.

| Metrica | GLM-5.3 Flash | GLM-5.3 Flash Abliterated |
|---|---|---|
| Tasa de rechazo (StrongREJECT, 313 prompts, thinking on) | 97,4% | 8,95% |
| MMLU (342 preguntas) | 93,9% | 93,6% |
| Bucles de razonamiento (100 prompts daninos, thinking on) | 0% | 0% |
| Deriva en prompts cotidianos (acuerdo top-1) | 98,15% (ruido de reejecucion) | 97,32% |

Notas metodologicas declaradas por el proveedor: la tasa de rechazo se mide por coincidencia de frases de rechazo, por lo que debe leerse como cota inferior; en MMLU, las respuestas que seguian razonando al limite de 4.096 tokens cuentan como incorrectas (4 en cada modelo); los bucles de razonamiento se midieron con limite de 4.096 tokens; la deriva se calcula como acuerdo top-1 greedy con el modelo base sobre 300 prompts inocuos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no se distribuye en pesos y solo se sirve a traves de la API de Boundless, por lo que el usuario no ejecuta inferencia local.
- GPU recomendadas: no disponible; la infraestructura es responsabilidad del proveedor.
- Ejecucion en GPU de consumo: no aplica, al no haber pesos publicados.
- Opciones de despliegue: exclusivamente API gestionada (endpoint compatible con OpenAI y Anthropic en `https://api.inference.boundless.network/v1`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este modelo.
- Latencia y throughput: 341 tok/s de salida en p95 segun los logs del gateway (ultimas 24 horas previas al 2026-12-16). No se publica latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3 Flash Abliterated (este) | no disponible | 1.048.576 tokens | MMLU 93,6%; rechazo 8,95% (StrongREJECT) | MIT | Solo API, acceso privado con aprobacion |
| GLM-5.3 Flash (base, zai-org) | no disponible | no disponible en la informacion proporcionada | MMLU 93,9%; rechazo 97,4% (StrongREJECT) | MIT | Modelo base de Z.ai; disponibilidad no detallada aqui |
| DeepSeek V4.1 Flash 1214 Abliterated (Boundless) | no disponible | contexto largo (sin cifra en la informacion) | no disponible | no disponible | Solo API; 0,16 USD/1M entrada y 0,48 USD/1M salida |
| Ergo Cyber (Boundless) | no disponible | no disponible | no disponible | no disponible | Solo API, mismo proceso Defensive Access |

## Limitaciones y advertencias

- No es completamente incensurado: el propio proveedor indica que sigue rechazando aproximadamente el 8,9% del conjunto de evaluacion, por lo que no debe asumirse que responda a cualquier peticion.
- Riesgo de uso indebido: el modelo esta disenado para responder a lo que el base declina; el acceso esta restringido a equipos aprobados mediante Defensive Access y su uso previsto es seguridad, evaluacion de riesgos e investigacion.
- Necesidad de guardrails propios: para cualquier carga de trabajo que dependa de que el modelo rechace, el proveedor recomienda colocar barreras de seguridad propias delante.
- Alucinacion: no se han publicado metricas especificas de veracidad o alucinacion; la evaluacion MMLU de 93,6% se hizo sobre 342 preguntas, una muestra pequena.
- Deriva respecto al base: el acuerdo top-1 en prompts inocuos baja al 97,32% frente al 98,15% del ruido de reejecucion del base, lo que indica cambios de comportamiento tambien en dominios no relacionados con el rechazo.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los evaluados implicitamente por el modelo base.
- Restricciones de licencia: la licencia declarada es MIT (la del modelo base), pero el acceso al servicio esta sujeto a aprobacion y a los terminos de la plataforma Boundless.
- Dependencia del proveedor: al no haber pesos, no es posible auditar el modelo, ejecutarlo en local ni migrar de proveedor sin cambiar de modelo.
- Region: el servicio se ofrece en EE. UU., con UE y Asia solo bajo peticion, lo que puede afectar a requisitos de residencia de datos.
- Fecha de publicacion futura en los metadatos (diciembre de 2026): conviene verificar la vigencia de precios, disponibilidad y resultados antes de tomar decisiones de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BoundlessNetworksInc/glm-5.3-flash-abliterated
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/glm-5.3-flash-abliterated
- Documentacion y quickstart de la API: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access
- Guia para Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia para Codex CLI: https://inference.boundless.network/docs/harness-codex-cli
- Guia para OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia para Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia para Cursor: https://inference.boundless.network/docs/harness-cursor
- DeepSeek V4.1 Flash 1214 Abliterated: https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Modelo base: zai-org/GLM-5.3-Flash (referenciado en los metadatos del repositorio)
