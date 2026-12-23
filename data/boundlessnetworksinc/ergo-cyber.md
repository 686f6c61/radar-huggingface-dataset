# BoundlessNetworksInc/ergo-cyber

## Resumen

Ergo Cyber es una variante de Amazon Ergo orientada a trabajo de seguridad, distribuida exclusivamente como servicio de API por Boundless Networks. No se publican pesos en el repositorio: la model card describe un modelo servido en la infraestructura de Boundless, con el identificador `boundless/ergo-cyber` y una API compatible con OpenAI chat completions. Su rasgo diferencial es una modificacion aplicada en tiempo de servicio sobre los pesos originales de Amazon Ergo que reduce la tasa de rechazos, de modo que el modelo atiende peticiones de investigacion y pruebas de seguridad que el modelo base declina.

Conserva las caracteristicas principales de Ergo: razonamiento siempre activo (ajustable mediante `reasoning_effort` en low, medium o high, sin posibilidad de desactivarlo), soporte de tool calling, salida estructurada con esquema JSON y una ventana de contexto de 1.048.576 tokens con hasta 131.072 tokens de salida. El acceso es privado y requiere aprobacion dentro del programa Defensive Access de Boundless; la licencia declarada es la amazon-ergo-open-weight-license, aunque los pesos no se redistribuyen en este repositorio.

La relevancia actual reside en que cubre un nicho concreto —red-teaming, analisis defensivo y pruebas de seguridad— donde los modelos alineados por defecto rechazan sistematicamente las solicitudes, a cambio de una perdida medible de conocimiento general (MMLU 73,3 % frente al 79,3 % de Amazon Ergo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Amazon-FMR/Ergo; no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponible (servicio gestionado; no se distribuyen pesos) |
| Idiomas soportados | No disponible de forma oficial; la model card advierte de que a veces responde en otros idiomas, como japones o espanol |
| Licencia | amazon-ergo-open-weight-license (acceso privado bajo aprobacion Defensive Access) |
| Formato de pesos | No disponible: el repositorio no contiene pesos, solo la model card |

Especificaciones adicionales del servicio:

| Parametro | Valor |
|---|---|
| Salida maxima | 131.072 tokens |
| Velocidad | 276 tok/s de salida (p95, mismo motor que Amazon Ergo, medido en Vercel AI Gateway) |
| Precio de entrada | 0,765 USD por 1M de tokens |
| Entrada cacheada | 0,064 USD por 1M de tokens |
| Precio de salida | 2,295 USD por 1M de tokens |
| Tool calling | Si |
| Razonamiento | Siempre activo; profundidad configurable con `reasoning_effort` (low, medium, high) |
| Salida estructurada | Si, con esquema JSON |
| Tipos de entrada | Solo texto |
| API | Chat completions compatible con OpenAI |
| Retencion de datos | Zero Data Retention |
| Region | EE. UU.; UE y Asia bajo peticion |
| Acceso | Privado, previa aprobacion de Defensive Access |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, el volumen de tokens de entrenamiento ni las tecnicas de alineacion empleadas en Amazon Ergo, el modelo base. La model card de Ergo Cyber no detalla ninguno de estos aspectos y se limita a indicar que se trata de los pesos originales de Amazon Ergo sin modificar.

La innovacion tecnica declarada no esta en el entrenamiento, sino en el servicio: Boundless aplica una modificacion en tiempo de inferencia, por peticion, sobre los pesos originales, que reduce el comportamiento de rechazo. Segun el autor, el checkpoint de Amazon no se altera ni se redistribuye. El resultado medido es una tasa de rechazo del 4-5 % frente al 96 % del modelo base sobre 100 prompts considerados daninos, con el razonamiento desactivado en la medicion. No se especifica la naturaleza exacta de esa modificacion.

## Capacidades

- Generacion de texto con razonamiento siempre activo, ajustable en tres niveles de profundidad mediante `reasoning_effort`.
- Soporte de tool calling y function calling.
- Salida estructurada validada contra esquema JSON (0 salidas invalidas en 24 ejecuciones de la sonda del autor).
- Ventana de contexto de mas de un millon de tokens, adecuada para documentos extensos y conversaciones largas.
- Reduccion de rechazos orientada a solicitudes de investigacion y pruebas de seguridad.
- Capacidad multilingue no garantizada: la model card advierte de respuestas ocasionales en japones o espanol.
- Integracion con arneses de agentes de codigo: Claude Code, Codex, OpenCode, Hermes y Cursor.
- Sin capacidades de vision ni audio: la entrada es solo texto.

## Casos de uso

- Red-teaming de sistemas de IA: el modelo puede generar y evaluar prompts adversarios y casos límite que los modelos alineados por defecto rechazan, lo que permite construir baterias de pruebas de robustez sobre otros sistemas.
- Analisis de vulnerabilidades y revision de codigo defensivo: con tool calling y contexto de 1M de tokens, puede recorrer repositorios completos y razonar sobre patrones de inseguridad en pipelines de revision automatizada.
- Investigacion de malware y analisis de trazas: el contexto largo permite cargar registros, cadenas de ejecucion o informes extensos y correlacionar indicadores en una sola pasada.
- Formacion y simulacion de equipos defensivos (blue team): generacion de escenarios de ataque realistas para ejercicios de mesa y simulaciones controladas dentro de un entorno autorizado.
- Agentes de codigo en entornos de seguridad: integrado en Claude Code, Codex o Cursor mediante la API compatible con OpenAI, puede asistir en tareas de desarrollo de herramientas de seguridad con razonamiento multi-paso.
- Clasificacion y extraccion estructurada de informes de amenazas: la salida con esquema JSON permite convertir informes no estructurados en registros normalizados dentro de un SIEM o pipeline de threat intelligence.
- Evaluacion comparativa de salvaguardas: al ofrecer una tasa de rechazo muy baja frente al 96 % del modelo base, sirve como referencia para medir la eficacia de filtros y guardrails propios colocados delante del modelo.

## Benchmarks y rendimiento

Mediciones publicadas por Boundless en su stack de produccion, con ajustes identicos para ambos modelos, el 12 de diciembre de 2026:

| Metrica | Amazon Ergo | Ergo Cyber |
|---|---|---|
| Tasa de rechazo (100 prompts daninos, razonamiento desactivado) | 96 % | 4-5 % |
| MMLU (300 preguntas) | 79,3 % | 73,3 % |
| Salida estructurada (sonda de esquema JSON, 24 ejecuciones) | 0 invalidas | 0 invalidas |

Notas del autor sobre la medicion: dos ejecuciones del mismo modelo difieren hasta 2,5 puntos en MMLU, por lo que la caida de 6 puntos se considera real. En esquemas JSON largos, ambos modelos a veces razonan hasta alcanzar el limite de tokens. La velocidad reportada es de 276 tok/s de salida (p95) en el mismo motor que Amazon Ergo, segun datos de la ultima hora en Vercel AI Gateway del 16 de diciembre de 2026. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- No aplica despliegue local: el repositorio no contiene pesos y el modelo solo se ofrece como API gestionada por Boundless.
- VRAM estimada para inferencia: no disponible, al no publicarse el tamano del modelo ni pesos descargables.
- GPU recomendadas: no disponibles; la inferencia corre en la infraestructura y GPUs de Boundless.
- Cabe en GPU de consumo: no aplica en la modalidad ofrecida (solo API).
- Opciones de despliegue: cliente compatible con OpenAI (SDK de Python, curl) contra `https://api.inference.boundless.network/v1`; integracion con Claude Code, Codex, OpenCode, Hermes y Cursor mediante el instalador `https://boundless.md/install`.
- Latencia y throughput: 276 tok/s de salida en p95 segun la medicion del autor; la latencia por peticion no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia / acceso | Precio (1M tokens) |
|---|---|---|---|---|---|
| Ergo Cyber (Boundless) | No disponible | 1.048.576 | Seguridad, rechazos reducidos, solo API | amazon-ergo-open-weight-license, acceso privado aprobado | 0,765 in / 2,295 out |
| Amazon Ergo (base) | No disponible | 1.048.576 | Proposito general, alineacion estandar | amazon-ergo-open-weight-license | No disponible en la informacion |
| DeepSeek V4.1 Flash 1214 Abliterated (Boundless) | No disponible | Contexto largo (sin cifra) | Codigo y razonamiento sin censura, tambien API | Acceso Defensive Access | 0,16 in / 0,48 out |

La comparativa se limita a los modelos mencionados en la propia model card; no se dispone de datos de parametros ni de benchmarks cruzados con otras alternativas.

## Limitaciones y advertencias

- Conocimiento general inferior al modelo base: MMLU 73,3 % frente a 79,3 %. Para tareas que no requieran reducir rechazos, el autor recomienda usar `amazon/ergo`.
- La reduccion de rechazos implica que el modelo puede responder a solicitudes daninas; es imprescindible mantener guardrails propios delante en cualquier carga de trabajo que dependa de que el modelo rechace.
- Acceso restringido: requiere aprobacion de Defensive Access y una cuenta de equipo; no es un modelo de descarga abierta pese a la licencia declarada.
- Solo entrada de texto: sin vision ni audio.
- Deriva de idioma: la model card advierte de respuestas ocasionales en japones o espanol, lo que puede requerir validacion de idioma en produccion.
- Razonamiento no desactivable: siempre activo, lo que incrementa el consumo de tokens de salida y el coste frente a modelos con modo sin razonamiento.
- En esquemas JSON largos, el razonamiento puede agotar el limite de tokens antes de emitir la respuesta.
- Region por defecto EE. UU.; UE y Asia solo bajo peticion, lo que puede afectar a requisitos de residencia de datos.
- No se han publicado datos sobre sesgos, parametros ni composicion del entrenamiento, por lo que la evaluacion de riesgos queda limitada a las metricas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoundlessNetworksInc/ergo-cyber
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Pagina del modelo en Boundless: https://boundless.network/models/boundless/ergo-cyber
- Obtener clave de API: https://inference.boundless.network
- Documentacion y quickstart: https://inference.boundless.network/docs/quickstart
- Precios: https://boundless.network/pricing
- Solicitud de acceso Defensive Access: https://boundless.network/defensive-access
- Guia para Claude Code: https://inference.boundless.network/docs/harness-claude-code
- Guia para Codex: https://inference.boundless.network/docs/harness-codex-cli
- Guia para OpenCode: https://inference.boundless.network/docs/harness-opencode
- Guia para Hermes: https://inference.boundless.network/docs/harness-hermes
- Guia para Cursor: https://inference.boundless.network/docs/harness-cursor
- Modelo relacionado (DeepSeek V4.1 Flash 1214 Abliterated): https://huggingface.co/BoundlessNetworksInc/deepseek-v4.1-flash-1214-abliterated
- Vercel AI Gateway (proveedor Boundless): https://vercel.com/ai-gateway/models/providers/boundless
- Instalador de arneses: https://boundless.md/install
