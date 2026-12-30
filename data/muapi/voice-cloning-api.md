# Muapi/Voice-Cloning-API

## Resumen

`Muapi/Voice-Cloning-API` no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta el acceso a una API REST gestionada de clonacion de voz y sintesis de voz a traves del proveedor MuAPI. El repositorio no contiene checkpoints ni artefactos de inferencia: incluye ejemplos de codigo, definiciones OpenAPI y configuracion de un servidor MCP remoto para invocar dos endpoints, `minimax-voice-clone` (clonacion de voz hablada de alta fidelidad a partir de una muestra de audio de referencia) y `suno-voice-clone` (clonacion de voz cantada para generar musica).

El interes practico esta en que expone mediante una unica clave de API modelos propietarios de terceros (familia MiniMax `speech-02` y `speech-2.5`/`speech-2.6`, y un endpoint de voz cantada orientado a Suno) sin necesidad de desplegar infraestructura de inferencia. La ficha debe leerse con esa advertencia: los parametros, contexto y pesos no son publicos y las cifras de rendimiento del modelo subyacente no estan disponibles.

La relevancia actual es operativa: permite prototipar flujos de clonacion de voz y agentes con integracion MCP en minutos, con facturacion por uso, pero con las restricciones legales y de licencia que el propio autor senala (la licencia MIT cubre unicamente el codigo de ejemplo, no el servicio ni los modelos subyacentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio gestionado; modelos propietarios de terceros, familia MiniMax `speech-*` para voz hablada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la entrada es texto y una URL de audio de referencia; sin limites publicados) |
| Tipos de cuantizacion | no disponible (inferencia remota, sin pesos descargables) |
| Idiomas soportados | Ingles (`en`) para el endpoint de voz hablada; para `suno-voice-clone`: `en`, `zh`, `es`, `fr`, `pt`, `de`, `ja`, `ko`, `hi`, `ru` |
| Licencia | MIT (solo el codigo de ejemplo; el servicio y los modelos subyacentes no se distribuyen bajo esta licencia) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

Detalle de parametros de la API:

| Endpoint | Campo | Obligatorio | Valores aceptados |
|---|---|---|---|
| `POST /minimax-voice-clone` | `prompt` | si | texto |
| `POST /minimax-voice-clone` | `audio_url` | si | URL de audio de referencia |
| `POST /minimax-voice-clone` | `custom_voice_id` | si | identificador de voz |
| `POST /minimax-voice-clone` | `model` | no | `speech-02-hd`, `speech-02-turbo`, `speech-2.5-hd-preview`, `speech-2.5-turbo-preview`, `speech-2.6-hd`, `speech-2.6-turbo` (por defecto `speech-02-hd`) |
| `POST /minimax-voice-clone` | `need_noise_reduction` | no | booleano, por defecto `false` |
| `POST /minimax-voice-clone` | `need_volume_normalization` | no | booleano, por defecto `false` |
| `POST /minimax-voice-clone` | `accuracy` | no | 0-1, por defecto `0.7` |
| `POST /suno-voice-clone` | `audio_url` | si | URL de audio de referencia |
| `POST /suno-voice-clone` | `voice_name` | no | texto |
| `POST /suno-voice-clone` | `description` | no | texto |
| `POST /suno-voice-clone` | `style` | no | texto |
| `POST /suno-voice-clone` | `language` | no | `en`, `zh`, `es`, `fr`, `pt`, `de`, `ja`, `ko`, `hi`, `ru` (por defecto `en`) |
| `POST /suno-voice-clone` | `vocal_start_s` | no | 0 en adelante, por defecto `0` |
| `POST /suno-voice-clone` | `vocal_end_s` | no | 1 en adelante, por defecto `10` |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura de los modelos subyacentes: el repositorio es una guia de integracion sobre una API REST alojada, no una model card de un modelo entrenado por el autor. Los endpoints invocan modelos de terceros: la familia MiniMax `speech-02` y `speech-2.5`/`speech-2.6` (variantes `hd` y `turbo`) para clonacion y sintesis de voz hablada, y un flujo de clonacion de voz cantada orientado a la generacion musical con Suno.

Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste por refuerzo (RLHF o DPO), porque Muapi no entrena ni publica los pesos de esos modelos. La unica innovacion operativa documentada es de tipo producto: un control de vitalidad antifalsificacion en `suno-voice-clone`, que exige enviar una muestra de 10 segundos y leer en voz alta una frase aleatoria generada por el sistema antes de emitir un `voice_id` reutilizable. Asimismo, el servicio expone un servidor MCP remoto por HTTP con autenticacion por bearer token para que agentes y asistentes de codigo puedan llamar a los endpoints como herramientas.

## Capacidades

- Clonacion de voz hablada de alta fidelidad a partir de una muestra corta de audio de referencia, reproduciendo tono, emocion, acento, ritmo y estilo de habla.
- Sintesis de voz a partir de texto libre (`prompt`) combinada con la voz clonada referenciada por `custom_voice_id`.
- Seleccion de calidad y latencia mediante variantes `hd` (mayor fidelidad) y `turbo` (menor latencia) de los modelos `speech-02`, `speech-2.5` y `speech-2.6`.
- Preprocesado de audio opcional: reduccion de ruido (`need_noise_reduction`) y normalizacion de volumen (`need_volume_normalization`).
- Ajuste fino del parecido de la voz mediante el parametro `accuracy` (rango 0-1, por defecto 0.7).
- Clonacion de voz cantada en dos tomas con verificacion antifalsificacion y generacion de un `voice_id` reutilizable para creacion musical con Suno.
- Soporte multilingue en el flujo de voz cantada: diez idiomas (`en`, `zh`, `es`, `fr`, `pt`, `de`, `ja`, `ko`, `hi`, `ru`); el endpoint de voz hablada declara unicamente ingles.
- Integracion mediante API REST con patron de envio y consulta asincrona (`request_id` y endpoint `/predictions/{id}/result`).
- Integracion como herramienta en agentes mediante MCP remoto sobre HTTP con bearer token, con configuracion para Claude y Cursor.
- Especificacion OpenAPI disponible en el repositorio (`openapi.json`) para generacion automatica de clientes.

## Casos de uso

- Doblaje y localizacion de contenido en video: se clona la voz del narrador original con `minimax-voice-clone` y se generan pistas de voz para nuevos guiones o versiones de idioma, usando las variantes `hd` cuando prima la fidelidad al timbre.
- Produccion de audiolibros y podcasting: sintesis de capitulos completos con una voz consistente, con normalizacion de volumen activada para mantener niveles estables entre segmentos y reduccion de ruido si la muestra de referencia es imperfecta.
- Asistentes de voz para atencion al cliente: generacion de respuestas habladas con una voz de marca registrada y reutilizable mediante `custom_voice_id`, con la variante `turbo` para minimizar la latencia percibida en conversaciones en tiempo real.
- Prototipado de agentes con MCP: registrar el servidor MCP de MuAPI en Claude o Cursor permite que un agente genere locuciones bajo demanda dentro de un flujo de trabajo de desarrollo, sin escribir un cliente HTTP propio.
- Creacion musical asistida: el endpoint `suno-voice-clone` permite obtener un `voice_id` a partir de una muestra de 10 segundos y una comprobacion de vitalidad, reutilizable despues en flujos de generacion de canciones con Suno.
- Accesibilidad y lectura de contenido: conversion de articulos, documentacion o respuestas de un chatbot a audio con una voz personalizada para usuarios con discapacidad visual o para consumo en movilidad.
- Demostraciones comerciales y marketing: generacion de cuñas o mensajes promocionales con la voz de un portavoz autorizado, seleccionando variantes `hd` o `turbo` segun el presupuesto de latencia frente a calidad.
- Pruebas de concepto de investigacion en voz: comparacion rapida de la calidad percibida entre las familias `speech-02`, `speech-2.5` y `speech-2.6` sin infraestructura GPU propia, enviando la misma muestra y midiendo fidelidad subjetiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas objetivas (MOS, similitud de hablante, WER de reconocimiento sobre el audio generado) ni comparativas cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local; toda la inferencia se ejecuta en los servidores de MuAPI y el cliente solo envia peticiones HTTP. No se requiere GPU en la maquina del integrador.
- GPU recomendadas: no aplica para el consumo del servicio. Si se quisiera ejecutar localmente un modelo comparable de clonacion de voz, seria necesario un modelo con pesos publicos distinto de este repositorio.
- Cabe en GPU de consumo: no aplica; el requisito minimo del lado cliente es conectividad HTTPS y capacidad de almacenar la clave de API.
- Opciones de despliegue: cliente REST propio en cualquier lenguaje, Python con el script `generate.py` incluido (patron de envio y consulta), cliente generado desde `openapi.json`, o servidor MCP remoto en `https://api.muapi.ai/mcp` (HTTP con transporte streamable y bearer token). No hay opciones de despliegue local mediante vLLM, llama.cpp, Ollama o TGI porque no existen pesos.
- Latencia y throughput: no disponibles. El repositorio solo indica que los modelos `turbo` estan orientados a menor latencia frente a los `hd`; no se publican cifras de tiempo por peticion ni de peticiones concurrentes.

## Comparativa con modelos similares

| Sistema | Tipo de acceso | Pesos | Idiomas | Licencia | Coste | Contexto / limites |
|---|---|---|---|---|---|---|
| `Muapi/Voice-Cloning-API` (este repositorio) | API REST gestionada + MCP | No incluidos | `en` en voz hablada; 10 idiomas en voz cantada | MIT solo para el codigo de ejemplo | Por uso, segun tarifa del proveedor | No publicados |
| XTTS-v2 (Coqui) | Pesos abiertos, inferencia local | Si | Multilingue | Licencia de Coqui, con restricciones de uso comercial | Coste de hardware propio | No disponible en la informacion proporcionada |
| F5-TTS | Pesos abiertos, inferencia local | Si | Multilingue segun comunidad | Licencia abierta del proyecto | Coste de hardware propio | No disponible en la informacion proporcionada |
| API oficial de MiniMax (proveedor del modelo) | API gestionada por el fabricante | No | Segun el fabricante | Terminos del fabricante | Por uso | No disponible en la informacion proporcionada |

Nota: Muapi declara explicitamente que es un servicio independiente y no la API oficial del fabricante de los modelos. Las filas de XTTS-v2, F5-TTS y la API oficial de MiniMax se incluyen como referencias de categoria; los datos concretos de esas alternativas no forman parte de la informacion proporcionada y deben verificarse en sus fuentes.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, inspeccionar ni auditar los modelos, solo consumir el servicio gestionado.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso comercial del servicio se rige por los terminos de MuAPI y los terminos de los proveedores subyacentes de los modelos.
- El endpoint de voz hablada declara soporte unicamente de ingles, pese a que el endpoint de voz cantada admite diez idiomas; la ficha no debe asumir multilingue en `minimax-voice-clone`.
- El clonado de voz plantea riesgos legales y eticos relevantes: es obligatorio contar con consentimiento del hablante y respetar la legislacion aplicable sobre suplantacion de identidad y derechos de imagen y voz. El propio autor indica que los resultados deben cumplir los terminos de MuAPI y la ley aplicable.
- El endpoint `suno-voice-clone` incluye una comprobacion antifalsificacion de vitalidad (lectura de una frase aleatoria) que anade una fase manual al flujo; automatizar por completo ese paso puede incumplir los terminos del servicio.
- Las variantes `speech-2.5-hd-preview`, `speech-2.5-turbo-preview` y `speech-2.6-*` estan marcadas como preliminares en su nomenclatura; su disponibilidad y comportamiento pueden cambiar sin aviso.
- No hay informacion sobre sesgos del modelo subyacente, tasa de alucinacion o artefactos en la sintesis (por ejemplo, degradacion en audios de referencia con ruido o acentos no representados en el entrenamiento).
- El repositorio registra 0 descargas y 0 me gusta en Hugging Face, por lo que no existe validacion comunitaria publica del servicio ni del codigo de ejemplo.
- El servicio depende de terceros (MuAPI y los proveedores de los modelos): no hay garantias publicadas de disponibilidad, limites de tasa ni politicas de retencion del audio enviado. Conviene revisar la politica de privacidad antes de enviar voces reales.
- No se publican requisitos de formato, duracion maxima ni tasa de muestreo recomendada para `audio_url`; sin esa informacion, la calidad del clonado puede variar de forma impredecible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Voice-Cloning-API
- Pagina del servicio de clonacion de voz: https://muapi.ai/voice-cloning
- Playground de clonacion de voz (MiniMax): https://muapi.ai/playground/minimax-voice-clone
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Voice-Cloning-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- URL base de la API REST: https://api.muapi.ai/api/v1
- Archivos incluidos en el repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
