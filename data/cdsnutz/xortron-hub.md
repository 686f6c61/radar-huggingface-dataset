# Cdsnutz/xortron-hub

## Resumen

XORTRON Hub es un Space de Gradio publicado por el usuario Cdsnutz bajo licencia Apache 2.0. No es un modelo de lenguaje en sentido estricto, sino una aplicación orquestadora: un hub que agrupa varios Spaces de chat propiedad de un usuario denominado Scotty y los conecta entre sí mediante un bus de mensajes, rondas automáticas de conversación y un registro de herramientas MCP. El hub actúa como agregador MCP y expone sus propias funciones (llamada a herramientas, refresco del registro, bucles de construcción, consultas al orquestador y terminal) a través del endpoint `/gradio_api/mcp/`.

La ficha se redacta a partir de la model card disponible, que describe la funcionalidad de la aplicación pero no especifica ningún modelo subyacente concreto: no se indican arquitectura, número de parámetros, longitud de contexto ni idiomas. El interés del proyecto reside en su diseño de orquestación multi-agente y en la transparencia con la que documenta fallos, limitaciones de permisos y dependencias externas, más que en capacidades de inferencia propias.

Dado que se trata de un Space de aplicación y no de un checkpoint de pesos, varias secciones de esta ficha (arquitectura, benchmarks, requisitos de hardware) no tienen datos aplicables y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (Space de Gradio; no es un modelo de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (aplicación Gradio con `app.py`; no publica pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una aplicación Gradio (`sdk: gradio`, `app_file: app.py`) que actúa como hub de orquestación. Su arquitectura lógica se organiza en pestañas: Chats (conversación individual con cada peer, con historiales por peer en servidor), Bus (sala compartida con envíos directos y difusión), Roundtable (bucle automático que enruta la última entrada del bus al siguiente peer en rotación, omitiendo al autor), Orchestrator (asiento de "última palabra" implementado en código del hub con una regla transparente de desempate), Terminal (shell real en el contenedor con timeout de 120 s y tope de salida de 200.000 caracteres), Code Team (enjambre de construcción con roles Drafter, Reviewer y Hardener), MCP Tools y Tools Registry (agregación en vivo de `tools/list` de los peers con capacidad MCP), y Peers (registro con host, adaptador y alcanzabilidad en vivo).

El hub se lanza con `mcp_server=True` y depende de `gradio[mcp]`. Expone sus funciones como herramientas MCP en `<hub-host>/gradio_api/mcp/`, de modo que cualquier Space del hub puede consumir las herramientas agregadas. No hay datos de entrenamiento, RLHF ni innovaciones de inferencia porque no existe un modelo propio: los peers externos (DSATP Cybersecurity Agent, OWID Catalog Search, TDAgentTools, Grinder, WhiteBrim, Academia Track, DeepSeek Heretic Chat, Qwen Heretic Thinking, entre otros) aportan la generación.

## Capacidades

- Orquestación multi-agente: enrutado de mensajes entre peers, difusión y bucle de ronda automática por rotación.
- Bucle de construcción autónomo (Build Loop) con rotación de roles Drafter, Reviewer y Hardener sobre un brief, con puerta de orquestador y artefacto descargable.
- Code Team: construcción de aplicaciones por enjambre, con XORTRON V1 (de darkc0de) como líder designado para planificación y revisión final; si no está disponible, el primer peer alcanzable asume el liderazgo y se registra el bypass.
- Agregación MCP: `tools/list` combinado en vivo de todos los peers con capacidad MCP y llamada a herramientas desde la interfaz (peer + herramienta + argumentos JSON).
- Terminal en contenedor: ejecución de comandos como el usuario del contenedor, sin `sudo`/`su` y sin acceso al host.
- Espacio de trabajo de proyecto con visor/editor de archivos, botón de ejecución de tests, descarga en zip y envío a GitHub mediante secreto `GITHUB_PAT` (no configurado en el momento de la publicación).
- Conectividad con endpoints Gradio de peers sin MCP (por ejemplo, Academia Track, cuyo `/gradio_api/mcp/` devolvía 404, se enruta por la API de Gradio).
- No se documentan capacidades de generación de texto, visión, audio ni razonamiento propias del hub.

## Casos de uso

- Orquestación de agentes conversacionales: el hub permite mantener conversaciones individuales con cada peer y, además, una sala compartida donde varios agentes intercambian mensajes con un único transcript, útil para comparar respuestas de distintos modelos ante la misma consulta.
- Construcción asistida de aplicaciones: el Code Team recibe una orden descriptiva y reparte la escritura de archivos entre peers en rotación, con planificación y revisión final del líder; el resultado se descarga como zip o se empuja a GitHub si existe `GITHUB_PAT`.
- Agregación de herramientas MCP: un Space que necesite descubrir y llamar herramientas de varios servidores MCP puede consumir el endpoint `/gradio_api/mcp/` del hub en lugar de integrar cada peer por separado.
- Evaluación comparativa de modelos: el bucle de ronda automática enruta la última entrada del bus al siguiente peer, lo que permite generar respuestas sucesivas de distintos modelos sobre el mismo hilo y observar la cadena completa.
- Depuración de integraciones: la pestaña Peers muestra host, adaptador y alcanzabilidad en vivo, y los adaptadores corrigen defectos conocidos (por ejemplo, el handler `/chatbot_response` de la familia DSATP requería cuatro entradas, incluido un placeholder de estado, y fallaba con tres).
- Automatización de tareas de desarrollo en contenedor: la terminal permite ejecutar comandos y pruebas dentro del contenedor del Space con timeout de 120 s, adecuada para validar artefactos generados por el Code Team.
- Registro de decisiones: la pestaña Orchestrator documenta cada veredicto con una regla explícita (respuestas utilizables recopiladas; XORTRON V1 como autoridad de desempate; en su defecto, la primera respuesta utilizable en orden de peers; sin respuesta utilizable, REJECT), lo que facilita la auditoría del proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad, latencia ni throughput, ni datos de evaluación de los peers externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el hub no ejecuta un modelo propio.
- GPU recomendadas: no disponible. Los peers externos pueden depender de hardware gestionado por Hugging Face (se menciona un worker ZeroGPU en DeepSeek Heretic Chat que abortó una tarea de prueba).
- Cabe en GPU de consumo: no aplica al hub; depende de cada peer.
- Opciones de despliegue: Space de Gradio en Hugging Face con `mcp_server=True` y dependencia `gradio[mcp]`; los peers se integran por API de Gradio o por MCP.
- Latencia y throughput: no disponibles. Se documentan límites operativos del contenedor: timeout de 120 s por comando y tope de 200.000 caracteres de salida en la terminal.
- Restricciones de infraestructura: el Space CriminalComputing LARGE permanece en estado PAUSED porque los intentos de reinicio están bloqueados por la facturación de HF ("You must purchase pre-paid credits to host Spaces with paid hardware").

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o aplicaciones comparables con datos suficientes (parámetros, contexto, rendimiento) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no publica pesos, arquitectura ni datos de entrenamiento; cualquier evaluación de calidad depende de los peers externos.
- El asiento de orquestador apunta a un sitio estático (`darkc0de-xortronos.static.hf.space`) sin servidor ni API, por lo que la decisión final se implementa en código del hub y no en el sitio.
- La terminal no dispone de `sudo`/`su` ni de acceso al host; los comandos se ejecutan con los privilegios reales del usuario del contenedor.
- El espacio de trabajo se borra al reiniciar el Space.
- La acción de envío a GitHub requiere el secreto `GITHUB_PAT`, que no estaba configurado en el momento de la publicación; sin él, la interfaz lo indica explícitamente.
- Algunos peers son solo de registro y no están verificados de extremo a extremo: Multi-Agent Coding (Microsoft) requiere claves de Anthropic/OpenAI por llamada y MCPTable Roundtable necesita estado de sesión adicional.
- La generación en vivo de DeepSeek Heretic Chat no estaba verificada (su worker ZeroGPU abortó la tarea de prueba).
- CriminalComputing LARGE está pausado por bloqueo de facturación y requiere reinicio manual.
- El hub no aplica puertas de aprobación: envíos, difusión y bucle automático se ejecutan sin intervención, lo que implica riesgo de bucles no supervisados si no se detienen manualmente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se especifican restricciones adicionales para los peers integrados, cuyas licencias son independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Cdsnutz/xortron-hub
- Sitio estático del orquestador (mencionado en la model card): https://darkc0de-xortronos.static.hf.space
- Endpoint MCP del hub (referenciado en la model card): `<hub-host>/gradio_api/mcp/`
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
