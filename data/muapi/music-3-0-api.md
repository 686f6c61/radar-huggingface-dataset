# Muapi/Music-3.0-API

## Resumen

Music 3.0 API es un repositorio de integracion publicado por Muapi que documenta el acceso via REST a MiniMax Music 3.0, un modelo de generacion de musica a partir de texto operado como servicio alojado y de pago. El repositorio no contiene pesos del modelo: incluye ejemplos de codigo, configuracion de MCP y una especificacion OpenAPI para invocar el endpoint `POST /minimax-music-3.0`, que genera canciones completas con voz o pistas puramente instrumentales a partir de un prompt descriptivo y una letra estructurada.

La relevancia practica radica en que expone un modelo propietario de terceros mediante una API unificada con precios por peticion (0,20 USD por defecto, consultado el 30 de diciembre de 2026), lo que permite integrar generacion musical en aplicaciones sin gestionar infraestructura de inferencia. Muapi es un servicio independiente y no la API oficial de MiniMax. La ficha documenta unicamente la informacion disponible en el repositorio; los datos de arquitectura, parametros y entrenamiento del modelo subyacente no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario accesible solo via API) |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la letra admite hasta 3000 caracteres |
| Tipos de cuantizacion | no disponible (servicio alojado, sin cuantizacion expuesta) |
| Idiomas soportados | ingles (`en`) segun metadatos del repositorio |
| Licencia | MIT, limitada al codigo de ejemplo; el modelo y el servicio se rigen por los terminos de MuAPI y MiniMax |
| Formato de pesos | no disponible (no se distribuyen pesos; salida de audio en bitrates de 32000 a 256000 y frecuencias de 16000 a 44100 Hz) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente (tipo de red, parametros, mecanismo de generacion de audio) ni sobre su proceso de entrenamiento, datos utilizados o tecnicas de alineacion. El repositorio es exclusivamente una guia de integracion de una API alojada; cualquier detalle arquitectonico de MiniMax Music 3.0 queda fuera del alcance de la informacion disponible.

Lo unico verificable tecnicamente es la interfaz de la API: el endpoint `POST https://api.muapi.ai/api/v1/minimax-music-3.0` acepta los campos `prompt` (obligatorio), `lyrics` (obligatorio, maximo 3000 caracteres), `bitrate` (60000, 32000, 64000, 128000, 256000; por defecto 256000), `sample_rate` (16000, 24000, 32000, 44100; por defecto 44100) e `is_instrumental` (por defecto `false`). El resultado se recupera de forma asincrona mediante `GET /predictions/REQUEST_ID/result`.

## Capacidades

- Generacion de musica a partir de texto: canciones completas con voz a partir de un prompt de estilo y una letra estructurada.
- Generacion instrumental: modo `is_instrumental` para pistas sin voz.
- Control de la letra: hasta 3000 caracteres de letra estructurada por peticion.
- Control de calidad de salida: seleccion de bitrate (hasta 256000) y frecuencia de muestreo (hasta 44100 Hz).
- Integracion mediante REST API: autenticacion con clave en cabecera `x-api-key` y patron submit-and-poll con `request_id`.
- Soporte de MCP: servidor remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y token bearer, invocable desde clientes como Claude o Cursor.
- Estimacion de costes: endpoint `estimate-cost` para consultar el precio antes de ejecutar un lote.
- Sin capacidades documentadas de tool calling dentro del modelo, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Generacion de bandas sonoras para prototipos de videojuegos: enviar un prompt de estilo y letras por el endpoint y recuperar la pista en el bitrate y frecuencia deseados, sin mantener infraestructura de inferencia.
- Creacion de jingles y musica de fondo para marketing: las peticiones instrumentales (`is_instrumental: true`) permiten obtener pistas de uso rapido a un coste fijo de 0,20 USD por peticion, consultable antes via `estimate-cost`.
- Maquetas musicales para compositores: introducir la letra estructurada (hasta 3000 caracteres) junto a una descripcion de estilo para obtener versiones cantadas de forma iterativa.
- Integracion en asistentes basados en agentes: registrar el servidor MCP de MuAPI permite que un agente genere canciones bajo demanda desde una conversacion sin escribir codigo de red.
- Automatizacion editorial de contenido: generar musica original para podcasts o videos mediante un script en Python (`generate.py`) que envia la peticion y hace polling del resultado.
- Aplicaciones web de creacion musical: usar la API como backend y la especificacion `openapi.json` para generar clientes tipados y gestionar peticiones asincronas por `request_id`.
- Generacion por lotes con control de coste: consultar `estimate-cost` antes de lanzar ejecuciones grandes, dado que opciones adicionales o medios de referencia pueden incrementar el precio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: no aplica en local; el modelo se ejecuta en la infraestructura de Muapi y se consume via HTTPS.
- VRAM: no disponible (no hay pesos publicados ni despliegue propio).
- GPU: no aplica; cualquier equipo con conectividad HTTP puede llamar a la API.
- Cabe en GPU de consumo: no aplica, al ser un servicio alojado.
- Opciones de despliegue: llamadas REST al endpoint `https://api.muapi.ai/api/v1/minimax-music-3.0`; servidor MCP remoto en `https://api.muapi.ai/mcp`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput: no disponibles; el modelo funciona con patron asincrono (submit-and-poll sobre `request_id`), y la latencia concentra el coste de generacion. El throughput maximo depende de los limites del servicio, no documentados en el repositorio.

## Comparativa con modelos similares

| Aspecto | Muapi Music 3.0 API | APIs de texto-a-audio propietarias (p. ej. Suno, Udio) | Modelos abiertos de texto-a-audio (p. ej. MusicGen) |
|---|---|---|---|
| Tipo de acceso | API REST + MCP alojada | Servicio propietario | Pesos descargables, inferencia local |
| Parametros | no disponible | no disponible | no disponible en esta ficha |
| Contexto de entrada | Prompt + letra hasta 3000 caracteres | no disponible | no disponible |
| Precio | 0,20 USD por peticion (por defecto, consultado el 30-12-2026) | no disponible | coste de computo propio |
| Licencia | MIT solo para el codigo de ejemplo | propietaria | no disponible |
| Disponibilidad | Publica con clave de API | Publica | Descarga de pesos |

Los modelos comparables concretos no se detallan en la informacion proporcionada; la comparativa se limita a categorias de acceso y no compara calidad de audio ni resultados objetivos.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible ejecutarlo en local ni auditarlo.
- Muapi es un servicio independiente y no la API oficial de MiniMax; la disponibilidad, precios y condiciones dependen de Muapi.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del modelo y del servicio se rige por los terminos de Muapi y la legislacion aplicable.
- El soporte de idiomas declarado es solo ingles; el rendimiento con letras en castellano no esta documentado.
- Los precios pueden cambiar y las opciones adicionales (como medios de referencia) pueden incrementar el coste; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- No se publican datos de arquitectura, entrenamiento, sesgos ni alucinacion, por lo que no es posible evaluar riesgos tecnicos del modelo subyacente.
- La letra esta limitada a 3000 caracteres por peticion; las piezas mas largas requieren dividir la composicion.
- La salida generada (audio y letra) debe cumplir los terminos de Muapi y la normativa aplicable, incluidos derechos de autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Music-3.0-API
- Pagina del modelo en MuAPI: https://muapi.ai/minimax-music-3.0
- Playground: https://muapi.ai/playground/minimax-music-3.0
- Obtener clave de API: https://muapi.ai/access-keys
- Base de la API: https://api.muapi.ai/api/v1
- Servidor MCP: https://api.muapi.ai/mcp
