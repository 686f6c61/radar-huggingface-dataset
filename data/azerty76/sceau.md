# Azerty76/sceau

## Resumen

Azerty76/sceau es un repositorio de Hugging Face que, segun su model card, no contiene un modelo de lenguaje o de aprendizaje automatico, sino el codigo y la documentacion de una aplicacion de mensajeria y llamadas cifradas de extremo a extremo denominada Sceau 2.0. La aplicacion cifra cada mensaje en el telefono del emisor con OpenPGP para el destinatario, de modo que el servidor actua como mero intermediario que no puede leer el contenido. El proyecto se presenta como de uso privado entre personas cercanas, con autenticacion mediante codigos de acceso y frases secretas, y con un despliegue pensado para la oferta gratuita de Render en la region de Europa.

El repositorio no proporciona ningun dato sobre arquitectura de red neuronal, parametros, contexto o entrenamiento, porque no es un modelo fundacional. La informacion disponible se limita a caracteristicas de la aplicacion: modelo de seguridad, variables de entorno del servidor, pruebas automatizadas (11 tests del servidor y 22 pasos end-to-end con Playwright) y limites conocidos como la ausencia de confidencialidad persistente o la exposicion de metadatos. No se han publicado descargas ni likes, y la licencia no esta indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion de mensajeria cifrada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo Node.js y documentacion, no pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no describe una arquitectura de red neuronal ni un proceso de entrenamiento. Segun la model card, el sistema es una aplicacion web con servidor en Node.js (con scripts `npm start`, `npm test` y pruebas end-to-end con Playwright y Chromium) que cifra los mensajes con OpenPGP en el dispositivo del emisor. Las claves privadas se generan en el dispositivo y no lo abandonan salvo en la copia de seguridad cifrada con la frase secreta.

El modelo de seguridad descrito incluye firma de cada mensaje con emisor, destinatario, identificador unico y hora, verificacion de identidad mediante firma de un desafio aleatorio y fijacion del emisor por parte del servidor, y llamadas peer-to-peer con DTLS-SRTP cuya senalizacion va cifrada y firmada en PGP. La infraestructura se apoya en la oferta gratuita de Render, con mecanismos de relanzamiento automatico en tres niveles (servidor, proveedor y un guardian externo que comprueba `/healthz` cada hora).

## Capacidades

- Mensajeria cifrada de extremo a extremo con OpenPGP entre usuarios emparejados mediante codigos de acceso.
- Llamadas de voz y video peer-to-peer con DTLS-SRTP y senalizacion cifrada y firmada.
- Verificacion de contactos mediante huella ("Empreinte") y generacion de invitaciones ("Mon invitation").
- Copia de seguridad descargable cifrada con la frase secreta.
- Gestion de hasta dos dispositivos por codigo de acceso (telefono y ordenador), configurable con `DEVICES_PER_CODE`.
- Reenvio automatico de mensajes no entregados tras reinicios del servidor, con deduplicacion en el destinatario.
- Limitacion de tasa por conexion (`MSG_PER_SECOND` / `MSG_BURST`), limites de intentos de autenticacion por IP (`AUTH_FAIL_MAX` / `AUTH_FAIL_WINDOW_MIN`) y de conexiones simultaneas (`MAX_CONN_PER_IP`).
- Soporte de servidores STUN/TURN configurables mediante `ICE_SERVERS` para llamadas en redes restrictivas.
- No se mencionan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Mensajeria privada entre familiares o amigos: la aplicacion cifra cada mensaje en el dispositivo del emisor con OpenPGP, de modo que el servidor solo ve quien escribe a quien y cuando, nunca el contenido.
- Llamadas de voz y video entre dos personas: las llamadas van peer-to-peer con DTLS-SRTP y la senalizacion se cifra y firma en PGP; con un servidor TURN configurado en `ICE_SERVERS` funcionan tambien en redes de empresa u operadores moviles restrictivos.
- Despliegue personal autoalojado: el servidor se puede ejecutar en la oferta gratuita de Render o en Docker con `restart: always`, con variables de entorno para codigos de acceso, cuotas de cola y limites de memoria.
- Gestion de un grupo reducido de usuarios: se generan codigos con `npm run codes 5`, se anaden a `ACCESS_CODES` y se retiran borrando el codigo correspondiente, con hasta dos dispositivos por codigo por defecto.
- Verificacion de identidad de contactos: el boton "Empreinte" permite comparar huellas de claves para detectar suplantaciones antes de intercambiar mensajes sensibles.
- Recuperacion ante caidas del servidor: el relanzamiento automatico en tres niveles y el reenvio de mensajes no entregados permiten mantener la conversacion aunque el servicio gratuito se duerma tras 15 minutos de inactividad.
- Auditoria y pruebas antes de actualizar: `npm test`, `node test/redemarrage-a-vide.mjs` y `node test/e2e.mjs` permiten validar el servidor y el flujo completo en dos navegadores antes de cada despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No aplica VRAM ni GPU: el sistema es una aplicacion web Node.js y un cliente web instalable (PWA) en Android con Chrome o en iPhone con Safari.
- Servidor: la model card indica un limite de memoria de 420 MB (`MEM_LIMIT_MB`) tras el cual el servidor se relanza de forma limpia; la oferta gratuita de Render es el entorno previsto.
- Cliente: navegador moderno con soporte de WebRTC y almacenamiento local; en iPhone es obligatorio instalar la aplicacion en la pantalla de inicio porque Safari borra los datos de sitios no instalados.
- Despliegue: Render (region Europa) o Docker con `restart: always`; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no hay modelo que servir.
- Latencia y throughput: no disponibles; la model card solo indica que el servidor se despierta en menos de un minuto tras el reposo y que la cola de mensajes tiene plazos y cuotas configurables (`QUEUE_TTL_DAYS`, `QUEUE_MAX_MB`, `QUEUE_PER_USER_MB`, `QUEUE_PER_SENDER_MB`).

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de IA, por lo que no hay modelos comparables en la misma categoria; las alternativas serian aplicaciones de mensajeria cifrada (Signal, Matrix, SimpleX), pero la informacion proporcionada no incluye datos de comparacion.

## Limitaciones y advertencias

- No hay confidencialidad persistente: si un atacante obtiene a la vez el dispositivo y la frase secreta, puede leer el historial almacenado.
- Metadatos expuestos: el servidor conoce quien escribe a quien, cuando y el tamano de los mensajes, aunque no su contenido.
- Aplicacion web: quien controle el servidor podria distribuir una version manipulada de la aplicacion; la model card recomienda activar doble autenticacion en Render y en Hugging Face.
- Llamadas: cada interlocutor ve la direccion IP del otro salvo que el trafico pase por un servidor TURN.
- Un solo pestano abierto por cuenta y dispositivo; no hay grupos ni envio de archivos.
- El servidor gratuito de Render se duerme tras 15 minutos sin visitas y olvida su cola al despertar, aunque la aplicacion compensa ambos comportamientos.
- La opcion `OPEN=1` permite uso sin codigo y la propia documentacion la desaconseja porque cualquiera podria entrar.
- Licencia no disponible: no consta autorizacion explicita para uso comercial ni para redistribucion.
- El repositorio no declara idiomas soportados ni pipeline; la documentacion esta en frances.
- No se han publicado datos de rendimiento, seguridad auditada ni evaluaciones independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Azerty76/sceau
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
