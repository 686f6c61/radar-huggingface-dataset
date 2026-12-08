# akeys3rd/scantrace-docs

## Resumen

ScanTrace-docs es un repositorio alojado en Hugging Face por el usuario akeys3rd que, segun el contenido de su model card, no contiene un modelo de inteligencia artificial sino la documentacion y el prototipo de una aplicacion web llamada ScanTrace. La aplicacion gestiona codigos QR impresos en folletos, carteles y expositores de mesa, y traza cada escaneo hasta una direccion fisica concreta. El sistema se presenta como una aplicacion de un unico archivo HTML sin dependencias, acompanada de un backend en Node.js que utiliza el modulo nativo `node:sqlite`.

El repositorio no expone pesos, arquitectura de red neuronal, tokenizador ni pipeline de inferencia. No hay informacion sobre parametros, contexto, cuantizacion ni licencia. Por tanto, esta ficha no puede describir un modelo de lenguaje: describe un artefacto de documentacion de software. Se advierte al lector de que cualquier expectativa de uso como modelo generativo no esta respaldada por el contenido disponible.

La relevancia del repositorio es, en todo caso, como ejemplo de documentacion de producto: detalla flujos de autenticacion, roles de personal y cliente, precios de impresion, gestion de pedidos y una API REST basica. No obstante, no constituye un modelo open source evaluable bajo los criterios habituales de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion web de un solo archivo HTML con backend Node.js) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene documentacion y codigo de aplicacion, no pesos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal ni sobre proceso de entrenamiento, ya que el artefacto no es un modelo. La model card describe una aplicacion compuesta por un unico archivo HTML que se ejecuta en el navegador y un servidor `server.js` que requiere Node 22.5 o superior para usar `node:sqlite` integrado. El backend crea una base de datos SQLite en `data/scantrace.db` y siembra dos organizaciones de demostracion, seis codigos, cuatro emplazamientos, aproximadamente 210 escaneos y dos pedidos.

La aplicacion define una API REST con rutas como `POST /api/auth/register`, `PATCH /api/settings` y `POST /api/orders`, e incluye logica de negocio para el calculo de precios de impresion en el servidor, de modo que el cliente no puede enviar su propio total. No hay innovaciones tecnicas de IA que destacar: no se mencionan decodificacion especulativa, atencion lineal, mezcla de expertos ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Gestion de codigos QR: generacion y descarga en SVG y PNG para impresion.
- Seguimiento de escaneos: registro de ciudad, coordenadas, precision y origen (dispositivo o pixel).
- Visualizacion en mapa de los escaneos recibidos.
- Registro y verificacion de emplazamientos fisicos de los codigos.
- Consola de personal con acceso a todas las cuentas de cliente y cambio de contexto.
- Portal de cliente con vista restringida a sus propios datos.
- Tienda de impresion con seleccion de cantidad, tipo de papel, doble cara, envio urgente y calculo de precios en servidor.
- Pausa de nuevos pedidos con motivo y duracion, con respuesta HTTP 409 `ordering_paused` en la API.
- Registro de clientes con validacion de campos y creacion de campana por defecto.
- Registro de eventos de pixel de Meta con estados `preview`, `sent` y `failed`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Prototipo de demostracion para equipos de producto: el archivo HTML unico permite abrir la interfaz en un navegador sin compilacion y recorrer los flujos de personal y cliente en minutos.
- Formacion de personal de imprenta: la consola de personal y la simulacion de escaneos permiten practicar la verificacion de emplazamientos y la gestion de pedidos sin necesidad de telefonos reales.
- Validacion de logica de precios: el calculo en servidor de costes por folleto, suplementos de papel reciclado, doble cara, urgencia, envio e impuesto del 8,875 % sirve como referencia para implementar una pasarela de pedidos.
- Documentacion de API para integraciones: las rutas descritas (`/api/auth/register`, `/api/settings`, `/api/orders`) sirven de contrato inicial para conectar un frontend externo o un sistema de gestion de pedidos.
- Demostracion de control de acceso por roles: la separacion entre personal y cliente, con cambio de contexto para el personal, es un ejemplo reutilizable en aplicaciones multiinquilino.
- Base para un panel de analitica de campanas: el seguimiento de escaneos por ciudad, rango temporal y campana puede adaptarse a un panel real de marketing offline.
- Referencia para la gestion de interrupciones de servicio: el mecanismo de pausa de pedidos con motivo visible al cliente y expiracion automatica es un patron aplicable a otros flujos transaccionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM ni GPU: el artefacto no es un modelo de IA y no requiere aceleracion por hardware.
- Para el frontend: cualquier navegador moderno capaz de ejecutar el archivo HTML y, si se usa la API, servir la carpeta por HTTP para permitir el envio de cookies.
- Para el backend: Node.js 22.5 o superior, con el modulo `node:sqlite` integrado y sin dependencias externas.
- Almacenamiento: un archivo SQLite en `data/scantrace.db`, recreado al borrarlo para resembrar los datos de demostracion.
- Despliegue: `node server.js` en el puerto 8787 por defecto, configurable con las variables `PORT` y `DB_PATH`; el frontend puede servirse con `python3 -m http.server 8080`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos de IA comparables, ya que el artefacto no es un modelo.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no debe evaluarse como generador de texto ni integrarse en pipelines de inferencia.
- No se declara licencia, lo que impide determinar si el uso comercial del codigo o la documentacion esta permitido.
- No se declaran idiomas soportados ni pipeline en la ficha de Hugging Face.
- El prototipo usa credenciales de demostracion en texto plano (`team@scantrace.io` / `ops-2024`, contrasenas de cliente `demo1234`, `demo` o `password`), inaceptables en produccion.
- El backend esta descrito como almacen de demostracion con datos sembrados; no se documentan medidas de seguridad, cifrado, copias de seguridad ni escalado.
- El estado del pixel de Meta permanece en `preview` hasta configurar un identificador y un token reales en el servidor.
- El calculo de impuestos usa una tasa fija del 8,875 %, no valida fuera de la jurisdiccion correspondiente.
- No hay informacion sobre sesgos, alucinacion ni limites de contexto porque no aplican a un modelo de lenguaje; cualquier uso del termino "modelo" aqui es administrativo, no tecnico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akeys3rd/scantrace-docs
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.
