# DropletAI/localsynth

## Resumen

LocalSynth es una herramienta de privacidad desarrollada por DropletAI que se interpone entre un agente de IA (como Claude Code) y el servicio de IA remoto para sustituir datos personales por valores ficticios antes de que salgan del ordenador. El modelo subyacente es Droplet Mask, un modelo de token-classification de 11 MB que detecta información personal identificable (PII) y trabaja junto a patrones fijos y lectores de tablas, JSON y ficheros de configuración.

Su relevancia radica en que permite usar agentes de IA sobre ficheros reales sin exponer nombres, correos, teléfonos, direcciones, fechas de nacimiento, documentos de identidad, tarjetas, contraseñas y claves. El sistema mantiene la coherencia de los sustitutos dentro de una conversación y los revierte antes de que las herramientas del agente actúen sobre datos reales.

Técnicamente se distribuye como un paquete npm que requiere Node 24 o superior, con un motor de inferencia ONNX de aproximadamente 300 MB. El repo de Hugging Face del proyecto ocupa 0.0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de token-classification (Droplet Mask); arquitectura interna no disponible |
| Parametros totales | No disponible (tamano del modelo base: 11 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base cuantizado (base_model:quantized:DropletAI/droplet-mask); formatos concretos no disponibles |
| Idiomas soportados | Ingles (en); cobertura parcial de arabe mediante patrones de etiquetas y numeros |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base Droplet Mask ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card indica unicamente que es un modelo pequeno de deteccion de 11 MB que se ejecuta localmente en formato ONNX, y que se combina con patrones fijos y lectores de tablas, JSON y ficheros de configuracion dentro del motor de LocalSynth.

La innovacion principal del sistema reside en el mecanismo de sustitucion: cada detalle privado recibe siempre el mismo valor ficticio dentro de una conversacion (los numeros de tarjeta pasan el digito de control, los telefonos conservan el pais y los correos usan un dominio reservado). Ademas, las herramientas del agente se ejecutan sobre los valores reales, revirtiendo los sustitutos antes de escribir ficheros o lanzar comandos, y los turnos anteriores de la conversacion no se alteran para no romper la validacion de historial de los modelos Claude mas recientes. Todo el trafico pasa por un gateway en 127.0.0.1:10250 y las peticiones que no se pueden leer se rechazan.

## Capacidades

- Deteccion de informacion personal identificable (PII) mediante clasificacion de tokens: nombres, correos, telefonos, direcciones, fechas de nacimiento, numeros de identificacion, tarjetas, contraseñas y claves.
- Integracion con agentes de IA que usan el formato OpenAI chat completions (configura el OPENAI_BASE_URL).
- Soporte especifico para Claude Code, con lanzamiento mediante el comando localsynth run claude.
- Envoltorio de servidores MCP (Model Context Protocol) mediante localsynth wrap.
- Gestion de listas propias de palabras a ocultar (localsynth word "Project Falcon").
- Inspeccion previa de lo que veria la IA (localsynth try "texto").
- Panel de control para comparar lo que vio la IA frente a lo que ve el usuario (localsynth open).
- Lectura de codificaciones Base64 y volcados de bytes para evitar fugas en texto codificado.
- Revision de peticiones web, comandos de subida y herramientas externas que podrian llevar datos reales.

## Casos de uso

- Desarrollo con Claude Code sobre ficheros de clientes reales: el agente trabaja sobre sustitutos coherentes y las herramientas escriben los valores reales al ejecutarse, de modo que el codigo o los ficheros generados son correctos sin exponer PII.
- Atencion al cliente con registros reales: se pueden pegar conversaciones o tickets con datos de usuarios ya que nombres, correos y telefonos se sustituyen antes de enviarse a la API remota.
- Integracion de servidores MCP de terceros: mediante localsynth wrap se interpone LocalSynth entre el agente y el servidor MCP, permitiendo usar herramientas externas sobre datos que de otro modo no podrian compartirse.
- Analisis de ficheros de configuracion y JSON con credenciales: el lector de ajustes y JSON detecta claves y contraseñas antes de pasar el contenido al modelo.
- Auditoria de lo que los agentes ven: el panel localsynth open permite revisar lado a lado el contenido original y el enmascarado para validar que no se han ocultado datos utiles ni quedado expuestos datos sensibles.
- Pruebas de seguridad y evaluacion de fugas: el comando localsynth try permite comprobar que texto concreto quedaria enmascarado antes de usarlo en produccion.
- Flujos con herramientas externas: localsynth trust permite autorizar a una herramienta concreta el envio de datos reales, util cuando una integracion necesita el valor original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de pesos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las mediciones del sistema descritas en la model card son:

| Medicion | Resultado |
|---|---|
| Dos sesiones reales de Claude Code sobre ficheros de clientes ficticios | 0 de 34 detalles privados salieron del ordenador (en texto plano o como bytes) |
| 300.000 palabras de codigo y documentos de codigo abierto | 86 elementos ocultos, la mayoria nombres reales de personas |
| Sobrecoste de latencia del primer mensaje de sesion | Aproximadamente 2 segundos (lectura de las instrucciones largas del agente) |
| Sobrecoste de latencia posterior | Milisegundos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo base ocupa 11 MB y el motor que lo ejecuta aproximadamente 300 MB, por lo que se espera un consumo reducido sin datos concretos de VRAM.
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para ejecutarse en CPU.
- GPU de consumo: no hay requisitos especificados; por tamano (11 MB el modelo, 300 MB el motor) deberia funcionar en cualquier equipo moderno.
- Opciones de despliegue: ejecucion local mediante el paquete npm de LocalSynth con motor ONNX y Node 24 o superior; no se listan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: entorno a 2 segundos adicionales en el primer mensaje de sesion y milisegundos en los mensajes posteriores, segun las mediciones del autor.
- Plataformas probadas: macOS con Claude Code; Linux y Windows deberian funcionar pero no estan probados segun la model card.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Las alternativas mas cercanas en la categoria de deteccion de PII (por ejemplo modelos NER de token-classification tipo Presidio, BERT NER o similares) no aparecen mencionadas en la model card, por lo que no se dispone de datos para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LocalSynth (Droplet Mask) | No disponible (11 MB) | No disponible | Apache 2.0 | Hugging Face y npm |
| Alternativas de deteccion de PII | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La deteccion no es perfecta: un detalle que el modelo no reconoce sale tal cual. El modelo lee ingles y solo cubre arabe cuando una etiqueta o un patron numerico lo delata.
- Un detalle no detectado en un turno permanece en esa conversacion; un sustituto posterior para el puede confundir a la IA, por lo que se recomienda iniciar una conversacion nueva.
- No se ocultan importes de dinero, nombres de empresas ni datos de salud salvo que se anadan como palabras propias.
- Si la IA altera un sustituto de forma no prevista (por ejemplo, invirtiendo la ortografia o acortandolo), el usuario ve el sustituto en lugar del valor real.
- La IA no puede hacer calculos ni verificaciones sobre numeros ocultos, y evalua el valor sustituto, no el real.
- Las imagenes y los PDF escaneados se retienen por defecto; se leen Base64 y volcados de bytes, pero no otras codificaciones.
- La revision de subidas lee el comando y los ficheros que menciona; un script que envie datos por su cuenta no se detecta.
- Los valores reales y sus sustitutos se guardan en ~/.localsynth/vault.jsonl, legible solo por la cuenta del usuario pero sin cifrar; el historial de chat del agente en el equipo tambien contiene los datos reales.
- El sistema reduce lo que el servicio de IA ve, pero no constituye una garantia legal de anonimato.
- La model card reporta que una version anterior dejo salir seis detalles cuando el agente imprimio un fichero byte a byte; ahora se leen volcados de bytes y Base64.
- Solo se cubre el formato OpenAI chat completions, no la Responses API mas reciente.
- La cobertura de plataformas probadas se limita a macOS con Claude Code.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor solicita que los fallos de deteccion se reporten con ejemplos ficticios, nunca con datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/DropletAI/localsynth
- Modelo base (perfil): https://huggingface.co/DropletAI
- Paquete npm: https://huggingface.co/DropletAI/localsynth/resolve/main/localsynth.tgz
- Repositorio Git: https://huggingface.co/DropletAI/localsynth
- Node.js: https://nodejs.org
- Contacto del autor: founder@droplet.ai
