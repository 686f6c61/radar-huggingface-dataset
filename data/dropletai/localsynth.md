# DropletAI/localsynth

## Resumen

LocalSynth es una herramienta de privacidad para agentes de IA que se ejecuta localmente entre el agente y el servicio de IA externo. Desarrollada por DropletAI, intercepta las peticiones salientes, sustituye los datos personales identificativos (nombres, correos, telefonos, direcciones, fechas de nacimiento, numeros de identificacion, tarjetas, contrasenas y claves) por valores ficticios coherentes y restaura los valores reales en las respuestas antes de que lleguen al usuario o a las herramientas locales.

El componente de deteccion es Droplet Mask, un modelo pequeno de clasificacion de tokens (token-classification) de 11 MB, distribuido en formato ONNX y combinado con patrones fijos y lectores de tablas, JSON y ficheros de configuracion. El repositorio contiene tanto el modelo como el motor en Node.js (24 o superior) y un gateway local en `127.0.0.1:10250` que actua como unico punto de salida.

Es relevante ahora porque los agentes de codigo (Claude Code, servidores MCP, clientes compatibles con OpenAI chat completions) manejan cada vez mas ficheros reales con datos sensibles de clientes. LocalSynth propone una capa de anonimizacion reversible y determinista sin modificar el flujo de trabajo del agente. El modelo esta etiquetado en ingles (`en`), con licencia Apache 2.0 y publicado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de clasificacion de tokens (token-classification) sobre el modelo base DropletAI/droplet-mask; detector pequeno de entidades PII |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base cuantizado (`base_model:quantized:DropletAI/droplet-mask`); formato ONNX |
| Idiomas soportados | Ingles (`en`); el arabe solo se cubre parcialmente mediante etiquetas y patrones numericos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tamano del modelo de deteccion: 11 MB; tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

LocalSynth no es un modelo generativo, sino un sistema de deteccion y sustitucion de entidades. El nucleo de deteccion es Droplet Mask, un modelo pequeno de token-classification de 11 MB que corre en local mediante ONNX Runtime, complementado con expresiones regulares fijas y parsers de tablas, JSON y ficheros de configuracion. Las etiquetas de la model card indican que se trata de un modelo derivado del modelo cuantizado `DropletAI/droplet-mask`.

El sistema de sustitucion garantiza que un mismo dato reciba siempre el mismo valor ficticio dentro de una conversacion, de modo que el agente puede mantener la coherencia referencial. Los numeros de tarjeta generados superan el digito de control, los telefonos conservan el prefijo de pais y los correos usan un dominio reservado inexistente. Cuando el agente escribe un fichero o ejecuta un comando, los valores reales se restauran antes de la ejecucion. Los turnos anteriores de la conversacion no se modifican, porque los modelos Claude recientes rechazan historiales editados. No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni la existencia de RLHF o DPO.

## Capacidades

- Deteccion y anonimizacion de datos personales: nombres, correos electronicos, telefonos, direcciones, fechas de nacimiento, numeros de identificacion, tarjetas, contrasenas y claves.
- Sustitucion reversible: los valores ficticios se restauran antes de que el usuario o las herramientas locales vean la respuesta.
- Coherencia determinista de valores ficticios: el mismo dato siempre produce el mismo sustituto.
- Lectura de tablas, JSON, ficheros de configuracion, volcados en Base64 y volcados de bytes.
- Gateway local en `127.0.0.1:10250` que rechaza cualquier peticion que no pueda leer y cierra otras direcciones de subida.
- Integracion con agentes que usan el formato OpenAI chat completions mediante `OPENAI_BASE_URL`; no cubre la Responses API.
- Envoltorio de servidores MCP con `localsynth wrap -- <server command>`.
- Filtro de palabras personalizadas con `localsynth word "..."`.
- Modo de prueba previa con `localsynth try "text"`.
- Lista de confianza por herramienta con `localsynth trust <tool>`.
- Panel de control (`localsynth open`) que muestra lo que vio la IA frente a lo que ve el usuario.
- Despliegue como sidecar en Kubernetes con imagen Docker, chart de Helm y modulo de Terraform (carpeta `deploy/`).

## Casos de uso

- Atencion al cliente con agentes de IA: un agente que lee fichas de clientes y redacta respuestas puede anonimizar nombres, telefonos y correos antes de enviar la peticion al servicio de IA, manteniendo la utilidad de la conversacion gracias a la sustitucion determinista.
- Desarrollo de codigo asistido con Claude Code sobre repositorios con datos reales: `localsynth run claude` inicia la sesion con el gateway activo, de modo que los volcados de configuracion con credenciales no salen en claro hacia el servicio externo.
- Integracion de servidores MCP de terceros: `localsynth wrap` coloca el servidor MCP detras del gateway para aplicaciones que no permiten reconfigurar la URL de destino.
- Cumplimiento y auditoria de envios: `localsynth try "text"` permite ver exactamente lo que recibiria el servicio de IA antes de enviarlo, util para validar politicas de datos.
- Despliegue en clusters Kubernetes: el mapa `deploy/` permite ejecutar LocalSynth como sidecar junto al agente, con LocalSynth custodiando la clave de la API de IA para que el agente no pueda saltarse el filtro.
- Proteccion de palabras clave internas: `localsynth word "Project Falcon"` oculta nombres en clave o identificadores de proyecto de forma permanente en todas las conversaciones.
- Flujos con herramientas externas controladas: `localsynth trust <tool>` define excepciones puntuales para herramientas que necesitan valores reales, manteniendo el resto del trafico anonimizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo de deteccion de entidades y no de un modelo generativo.

Metricas internas reportadas por el autor:

| Prueba | Resultado |
|---|---|
| Dos sesiones reales de Claude Code con ficheros de cliente ficticios (version actual) | 0 de 34 datos privados salieron del equipo, en texto plano ni como bytes |
| Version anterior, agente imprimiendo un fichero byte a byte | 6 datos privados filtraron (motivo por el que ahora se leen volcados de bytes y Base64) |
| 300.000 palabras de codigo y documentos open source | 86 elementos ocultados, la mayoria nombres reales de personas |
| Latencia | Aproximadamente 2 segundos extra en el primer mensaje de la sesion (lectura de las instrucciones largas del agente); despues, unos pocos milisegundos |

## Requisitos de hardware

- Modelo de deteccion: 11 MB en formato ONNX, ejecutable en CPU sin GPU dedicada.
- Motor en tiempo de ejecucion: aproximadamente 300 MB.
- Requiere Node.js 24 o superior.
- No necesita VRAM de GPU; la inferencia del detector es lo suficientemente ligera para ejecutarse en cualquier portatil actual.
- Despliegue: ejecucion local con `npm install -g` y `localsynth run <agente>`; como sidecar en Kubernetes mediante la carpeta `deploy/` (imagen Docker, chart de Helm, modulo de Terraform).
- Latencia: unos 2 segundos anadidos en el primer mensaje de cada sesion y milisegundos en los siguientes.
- Probado en macOS con Claude Code; Linux y Windows no estan verificados segun el autor.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la informacion disponible. LocalSynth combina un detector PII pequeno con un gateway local de sustitucion reversible; el modelo base citado (`DropletAI/droplet-mask`) es del mismo autor y no se detallan alternativas de terceros en la model card.

## Limitaciones y advertencias

- La deteccion no es perfecta: un dato no reconocido sale tal cual.
- El modelo lee ingles; el arabe solo se cubre donde una etiqueta o un patron numerico lo delatan.
- Un dato omitido una vez permanece en esa conversacion, y un sustituto posterior puede confundir a la IA; el autor recomienda iniciar una conversacion nueva.
- No se ocultan importes de dinero, nombres de empresas ni datos de salud salvo que se anadan como palabras personalizadas con `localsynth word`.
- Si la IA modifica un sustituto de forma no prevista (invertir la ortografia, acortarlo), el usuario vera el sustituto.
- La IA no puede hacer calculos ni comprobaciones sobre numeros ocultos y evalua el valor ficticio, no el real.
- Las imagenes se retienen por defecto, incluidos los PDF escaneados; solo se leen Base64 y volcados de bytes, no otras codificaciones.
- La comprobacion de subidas lee el comando y los ficheros nombrados en el; un script que envie datos por su cuenta no se detecta.
- Los valores reales y sus sustitutos se guardan en `~/.localsynth/vault.jsonl`, legible solo por la cuenta del usuario pero sin cifrar; el historial de chat local del agente tambien contiene los datos reales.
- No cubre la API Responses de OpenAI, solo el formato chat completions.
- El autor declara explicitamente que esto reduce lo que ve un servicio de IA, pero no es una garantia legal de anonimato.
- El despliegue en Kubernetes se ha probado en un cluster local, no en produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; no se detallan clausulas adicionales en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DropletAI/localsynth
- Modelo base: https://huggingface.co/DropletAI/droplet-mask
- Organizacion del autor: https://huggingface.co/DropletAI
- Paquete de instalacion (npm tarball): https://huggingface.co/DropletAI/localsynth/resolve/main/localsynth.tgz
- Node.js (requisito): https://nodejs.org
- Contacto para fallos de deteccion: founder@droplet.ai
