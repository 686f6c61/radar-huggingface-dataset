# mohitsaijith/ZebAI

## Resumen

ZebAI (publicado por el usuario mohitsaijith en Hugging Face) no es un modelo de lenguaje en sentido estricto, sino una aplicacion de agente de investigacion con entorno de ejecucion propio. Su arquitectura combina un frontend de una sola pagina (index.html) con un backend en Cloudflare Worker que invoca modelos de NVIDIA NIM (concretamente `nemotron-3.5-super-vl`) mediante tool calling nativo compatible con la API de OpenAI. El repositorio de Hugging Face actua como punto de distribucion del proyecto, no como un checkpoint de pesos.

El sistema resuelve el problema de construir un agente de investigacion autonomo con acceso a herramientas en vivo: busqueda web (Tavily), lectura de articulos completos (Firecrawl), datos meteorologicos (WeatherAPI), cotizaciones financieras (TwelveData y ExchangeRate-API), ejecucion de JavaScript en sandbox, renderizado de graficos SVG y generacion de ficheros descargables. Todo ello dentro de un bucle de streaming multi-ronda con reglas de ejecucion impuestas tanto en el prompt de sistema como en el backend.

Su relevancia actual radica en el patron de diseno: no entrena un modelo nuevo, sino que orquesta un modelo existente con vision y tool calling paralelo bajo reglas estrictas de verificacion (search-then-analyse obligatorio, herramientas dedicadas para datos en vivo, citas al final de frase). Es un ejemplo practico de ingenieria de agentes sobre infraestructura serverless.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: aplicacion de agente (frontend HTML + Cloudflare Worker) que orquesta NVIDIA NIM `nemotron-3.5-super-vl` |
| Parametros totales | no disponible (depende del modelo NIM subyacente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no aplica (no se publican pesos; el proyecto es codigo de aplicacion) |

## Arquitectura y entrenamiento

ZebAI no entrena ningun modelo. La arquitectura es una aplicacion cliente-servidor en dos capas: un frontend `index.html` de tema oscuro unico con modos Quick y Expert, rejilla de imagenes estilo WhatsApp con lightbox, tarjetas de fichero unificadas y renderizador de graficos; y un backend `worker.js` desplegado en Cloudflare Workers que gestiona el bucle de herramientas, la autenticacion, los limites de tasa, la persistencia en D1 y KV y la transmision SSE hacia el cliente.

El motor de inferencia es NVIDIA NIM sirviendo `nemotron-3.5-super-vl`, con tool calling nativo y llamadas paralelas habilitadas (`parallel_tool_calls`). No hay parseo de XML para extraer llamadas a herramientas. Las reglas de ejecucion se aplican en dos niveles: en el prompt de sistema y en el bucle del backend. Destacan el bloqueo search-then-analyse (toda busqueda debe ir seguida de al menos una llamada a `analyse` sobre una URL obtenida), el mandato de frescura (consultas con terminos como "latest", "current", "top N", "news" o nombres de paquetes disparan busqueda obligatoria), el encadenamiento multi-etapa (primero descubrir entidades, luego consultar finanzas o meteorologia sobre ellas) y las citas en linea colocadas al final de la frase que respaldan.

Las herramientas disponibles son ocho: `search` (Tavily), `analyse` (lector de URL completa via Firecrawl o fetch directo), `weather` (WeatherAPI, clima actual mas 3 dias de historial), `finance` (TwelveData para acciones y ExchangeRate-API para divisas), `run` (interprete JavaScript en sandbox con helpers matematicos y limites), `analysing` (recarga de ficheros subidos en turnos anteriores), `chart` (SVG en linea con 13 tipos: bar, hbar, stackedBar, line, area, stackedArea, pie, doughnut, polarArea, radar, scatter, bubble y gauge) y `downloadable` (tarjeta de fichero descargable).

## Capacidades

- Investigacion web en vivo con busqueda y lectura completa de articulos, con citas en linea al final de cada frase respaldada.
- Datos en tiempo real de meteorologia (actual mas 3 dias de historial) y de mercados (acciones, divisas, criptomonedas) mediante herramientas dedicadas, prohibiendo la busqueda para valores en vivo.
- Ejecucion de JavaScript en sandbox para aritmetica, porcentajes, conversiones y comparaciones, con prohibicion de calculo mental.
- Vision nativa: las imagenes se envian a Nemotron VL; los ficheros del turno actual se leen de forma nativa y los de turnos previos se recargan con `analysing`.
- Generacion de graficos SVG en linea con 13 tipos distintos.
- Generacion de ficheros descargables mostrados como tarjetas unificadas junto a los ficheros subidos por el usuario.
- Modo Expert con razonamiento extendido y chain-of-thought habilitado; modo Quick con respuestas rapidas y bucle de herramientas estandar.
- Llamadas a herramientas en paralelo cuando todas las entradas son conocidas y secuenciales cuando una herramienta depende de la salida de otra.
- Persistencia de sesion entre recargas y dispositivos: historial, indice de ficheros, bloques y blobs almacenados en Cloudflare D1 y KV.
- Generacion automatica de titulos de conversacion de 2 a 4 palabras con razonamiento desactivado para reducir latencia.
- Regeneracion con borrado en servidor del mensaje anterior para que solo permanezca la respuesta regenerada.
- Personalizacion visual: 10 paletas de color de acento y control de tamano de fuente de 12 a 22 px con ajuste responsive.

## Casos de uso

- Investigacion de mercado con datos en vivo: el agente descubre las empresas relevantes mediante `search` y `analyse`, identifica sus tickers y consulta `finance` para obtener cotizaciones actuales, encadenando las etapas segun la regla de multi-stage chaining.
- Analisis de articulos largos: el usuario pega una URL y el agente la lee completa con `analyse` (Firecrawl o fetch directo), resume y cita al final de cada afirmacion.
- Consultas meteorologicas con historial: preguntas sobre el tiempo de una ciudad se resuelven con `weather`, que devuelve el estado actual mas tres dias de historial, sin pasar por busqueda web.
- Calculo y conversion de unidades: cualquier operacion aritmetica, porcentaje o comparativa se ejecuta en el sandbox JavaScript de `run`, evitando errores de calculo mental del modelo.
- Generacion de informes con graficos: el agente produce graficos SVG en linea (lineas, areas apiladas, radar, gauge, etc.) integrados en la respuesta junto a tarjetas de ficheros descargables.
- Asistente multimodal con imagenes: el usuario sube imagenes que se envian nativamente a Nemotron VL y se muestran en una rejilla con lightbox; los ficheros de turnos anteriores se recuperan con `analysing` y los blobs persisten en D1/KV entre dispositivos.
- Flujos de investigacion con citas verificables: la regla de citas al final de frase y la prohibicion de enlaces si no hubo busqueda en el turno actual permiten auditar las fuentes de cada afirmacion.
- Automatizacion de titulacion de conversaciones: generacion de titulos de 2 a 4 palabras con razonamiento desactivado para mantener la latencia baja en interfaces de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica en el cliente: el frontend es un unico `index.html` que se ejecuta en el navegador.
- El backend se despliega en Cloudflare Workers, sin servidor propio ni GPU.
- La inferencia la realiza NVIDIA NIM con `nemotron-3.5-super-vl`; los requisitos de GPU son los del servicio NIM, no del proyecto.
- No se dispone de datos de VRAM, GPU recomendadas, latencia ni throughput en la informacion proporcionada.
- Opciones de despliegue: Cloudflare Workers (backend) mas NVIDIA NIM como proveedor de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. ZebAI no es un modelo de pesos abiertos, por lo que no es comparable en parametros, contexto o licencia con checkpoints como Llama, Qwen o Mistral. Como proyecto de agente, sus alternativas serian otros frameworks de agentes con tool calling (por ejemplo, implementaciones sobre OpenAI Assistants, LangChain o frameworks propios), pero no se proporcionan datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- No se publican pesos ni licencia: el campo de licencia figura como "no disponible", por lo que no se puede confirmar si el uso comercial esta permitido.
- El proyecto depende de servicios externos de pago o con cuotas: NVIDIA NIM, Tavily, Firecrawl, WeatherAPI, TwelveData y ExchangeRate-API; la disponibilidad y los costes dependen de esas APIs.
- La calidad de las respuestas depende del modelo subyacente `nemotron-3.5-super-vl` y de las reglas del prompt de sistema; no hay evaluacion publicada de su tasa de alucinacion.
- Las reglas de ejecucion (search-then-analyse, herramientas dedicadas, citas al final de frase) se imponen en prompt y backend, pero no se documenta una bateria de pruebas que verifique su cumplimiento en produccion.
- El tema es exclusivamente oscuro y los modos Quick y Expert quedan bloqueados por conversacion, lo que limita la flexibilidad de uso.
- No se especifican idiomas soportados; la model card esta en ingles y no hay datos sobre rendimiento multilingue.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, sin pipeline declarado, lo que sugiere un proyecto experimental sin validacion comunitaria.
- El contenido de la model card se corta en la seccion de reglas de ejecucion ("No gues..."), por lo que pueden faltar reglas adicionales no visibles.

## Enlaces

- Hugging Face: https://huggingface.co/mohitsaijith/ZebAI
- NVIDIA NIM (proveedor de inferencia mencionado): no se proporciona URL en la informacion disponible
- Tavily, Firecrawl, WeatherAPI, TwelveData, ExchangeRate-API, Cloudflare Workers y D1/KV: mencionados en la model card sin URL explicita en la informacion proporcionada
