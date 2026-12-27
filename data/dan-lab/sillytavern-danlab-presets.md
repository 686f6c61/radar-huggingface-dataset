# DAN-Lab/sillytavern-danlab-presets

## Resumen

DAN-Lab/sillytavern-danlab-presets no es un modelo de lenguaje, sino un repositorio de configuracion publicado por DAN-Lab en Hugging Face. Contiene presets de Chat Completion para SillyTavern (una interfaz de chat para LLM), una plantilla de conexion compatible con OpenAI y un CLI en Node.js sin dependencias (`fetch-live-models.mjs`) para consultar en vivo el catalogo de modelos, precios por millon de tokens y descuentos de Prompt Cache del gateway de DAN Lab.

El repositorio resuelve un problema operativo concreto: configurar SillyTavern contra un endpoint compatible con OpenAI (`https://api.danlab.tech/v1`) sin depender de listas estaticas de modelos ni de jailbreaks heredados de 2.000 tokens. Los presets incluidos desactivan el slot de jailbreak y activan el streaming SSE por defecto, lo que segun la model card mantiene la calidad de prosa y mejora las tasas de acierto de la cache de prefijo.

Su relevancia es acotada: no aporta pesos, arquitectura ni datos de entrenamiento, y su utilidad depende por completo de un servicio externo de pago gestionado por DAN Lab. A fecha de creacion del repositorio (27 de diciembre de 2026) registra 0 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de presets y utilidades CLI, no un modelo |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; la model card menciona rangos de 262K a 1M para los modelos del catalogo remoto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica: JSON de presets, plantilla de conexion JSON y script ESM `.mjs` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento: el repositorio distribuye artefactos de configuracion. El componente tecnico principal es `fetch-live-models.mjs`, un CLI escrito en ESM para Node.js 18 o superior, sin dependencias externas, que consulta `https://danlab.tech/api/pricing` para obtener modelos activos, tarifas por millon de tokens, descuentos de lectura de Prompt Cache y protocolos soportados. Opcionalmente valida la clave de API contra `https://api.danlab.tech/v1/models` mediante la bandera `--verify-key`.

Los presets son ficheros JSON de configuracion de Chat Completion de SillyTavern. La model card describe tres: `dan-rp-clean-no-jb.json` para roleplay largo con el slot de jailbreak desactivado, `dan-fast-budget-rp.json` con temperatura y longitud de respuesta mas ajustadas para dialogo de bajo coste, y `dan-cyber-research.json` con temperatura baja orientado a auditoria de codigo e ingenieria inversa. El CLI admite filtros (`--track dan`, `--cached-only`, `--tag nsfw`), seleccion de tier (`--tier pro-cache`), salida en Markdown (`--format markdown`) y regeneracion in situ de la plantilla de conexion (`--write-connection`).

## Capacidades

- Consulta en vivo del catalogo de modelos del gateway de DAN Lab, con precios por millon de tokens y descuentos de Prompt Cache.
- Filtrado de modelos por track, etiqueta (incluida `nsfw`) y disponibilidad de cache, con salida en texto, IDs o tabla Markdown.
- Verificacion de la clave de API contra el endpoint `/v1/models` del gateway.
- Generacion y refresco automatico de una plantilla de conexion compatible con OpenAI para SillyTavern.
- Presets de Chat Completion listos para importar en SillyTavern, con streaming SSE activado (`stream_openai: true`) y jailbreak desactivado.
- Ejemplos de invocacion directa mediante `curl` contra `/v1/models` y `/v1/chat/completions`.
- No incluye capacidades de inferencia local, tool calling, vision, audio ni razonamiento multi-paso: esas capacidades, si existen, pertenecen a los modelos remotos del catalogo y no al repositorio.

## Casos de uso

- Configuracion inicial de SillyTavern contra un endpoint compatible con OpenAI: la plantilla `templates/sillytavern-connection.template.json` y los pasos de la model card permiten conectar el cliente en dos pasos, apuntando a `https://api.danlab.tech/v1` y sustituyendo la clave de ejemplo.
- Automatizacion de la consulta de precios: `node fetch-live-models.mjs --format markdown` genera una tabla actualizada de tarifas y descuentos de cache para documentacion interna o notas de equipo, evitando listas de precios obsoletas.
- Seleccion de modelos para roleplay de formato largo: el preset `dan-rp-clean-no-jb.json` aplica una configuracion de prosa sin bloques de jailbreak, lo que reduce el coste de prompt y favorece los aciertos de cache de prefijo.
- Chat multi-turno de bajo coste: `dan-fast-budget-rp.json` fija temperatura y longitud de respuesta mas contenidas, adecuado para sesiones largas de dialogo donde el coste por token y la latencia importan.
- Auditoria de seguridad y revision de codigo: `dan-cyber-research.json` usa temperatura baja para tareas de analisis tecnico, sistemas y ingenieria inversa sobre modelos del catalogo como `deepseek-cyber` o `qwen4-cyber`.
- Integracion en pipelines de verificacion: `--verify-key` permite comprobar en CI que una clave de API sigue teniendo acceso a los modelos esperados antes de desplegar una aplicacion que dependa del gateway.
- Diagnostico de conectividad: los ejemplos con `curl` sobre `/v1/models` y `/v1/chat/completions` sirven para aislar fallos de red, autenticacion o streaming antes de abrir el cliente de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos ni evaluaciones propias; la model card solo cita de forma cualitativa descuentos de hasta el 85 % en lecturas de Prompt Cache y precios desde 0,03x respecto a la API oficial de los proveedores, sin cifras verificables en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no aplica. El repositorio no ejecuta modelos en local; la inferencia ocurre en el gateway remoto de DAN Lab.
- CPU y memoria: cualquier maquina capaz de ejecutar Node.js 18 o superior para el CLI, con huella minima por ser cero dependencias.
- GPU recomendadas: no aplica; no se requiere GPU para usar los presets ni el CLI.
- Cabe en GPU de consumo: si, trivialmente, porque no hay carga de inferencia local.
- Opciones de despliegue: SillyTavern como cliente de chat, Node.js 18+ para `fetch-live-models.mjs` y cualquier cliente HTTP compatible con OpenAI para los endpoints `/v1/models` y `/v1/chat/completions`.
- Latencia y throughput: no disponibles. La model card advierte de que las peticiones sin streaming que superen los 100 segundos en salidas largas pueden alcanzar timeouts del gateway perimetral, por lo que recomienda mantener el streaming activado.

## Comparativa con modelos similares

| Aspecto | DAN-Lab/sillytavern-danlab-presets | Presets oficiales de SillyTavern | Repositorios de presets de la comunidad |
|---|---|---|---|
| Tipo de artefacto | Presets JSON, plantilla de conexion y CLI Node.js | Presets de ejemplo incluidos en el cliente | Presets JSON compartidos en repos y foros |
| Parametros y contexto | No aplica | No aplica | No aplica |
| Dependencia de servicio externo | Si, gateway de DAN Lab con facturacion | No | Variable |
| Herramienta de consulta de precios | Si, CLI sin dependencias | No | No |
| Licencia | No disponible | Licencia del proyecto SillyTavern | Variable, a menudo sin especificar |
| Disponibilidad | Repositorio en Hugging Face con 0 descargas | Ampliamente distribuido | Dispersion heterogenea |

No se dispone de datos para comparar rendimiento, ya que ninguno de los elementos comparados es un modelo con benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni codigo de inferencia, por lo que no puede evaluarse como alternativa a un LLM.
- Dependencia total de un servicio de terceros: la funcionalidad depende del gateway `api.danlab.tech` y de sus condiciones comerciales, que pueden cambiar sin aviso; la propia model card recomienda consultar las tarifas en vivo.
- Licencia no especificada: el repositorio no declara licencia, lo que impide asumir permisos de uso comercial o de redistribucion.
- Riesgo de alucinacion: no aplica al repositorio en si, pero si a los modelos remotos que se invocan a traves de el; el contenido generado por modelos abliterated o sin censura puede incluir material inapropiado y requiere politicas de moderacion propias.
- Advertencia operativa sobre streaming: las peticiones no transmitidas que excedan los 100 segundos en salidas largas pueden provocar timeouts del gateway.
- Advertencia sobre jailbreaks: mantener bloques de jailbreak antiguos degrada la calidad de la prosa, incrementa el coste de prompt y reduce los aciertos de cache de prefijo, segun la model card.
- Ambiguedad en la documentacion: la model card cita modelos como `glm-5.3-abliterated`, `deepseek-cyber` y `qwen4-cyber`, cuyas caracteristicas y licencias no se detallan en la informacion disponible.
- Sin validacion independiente: el repositorio registra 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DAN-Lab/sillytavern-danlab-presets
- SillyTavern (repositorio): https://github.com/SillyTavern/SillyTavern
- DAN Lab: https://danlab.tech/sillytavern-api
- Precios en vivo de DAN Lab: https://danlab.tech/pricing
- Endpoint de precios del gateway: https://danlab.tech/api/pricing
- Endpoint compatible con OpenAI: https://api.danlab.tech/v1
