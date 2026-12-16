# abr00kx/taper

## Resumen

Taper no es un modelo de lenguaje: es un protocolo de mensajería efímera cifrada de extremo a extremo, publicado por el usuario abr00kx en Hugging Face bajo el identificador `abr00kx/taper`. La ficha se presenta como una bifurcación endurecida y no compatible de Matrix, con servidor de referencia en Node.js, cliente web sin paso de compilación y aplicación de escritorio para GNU/Linux orientada a Tor. El repositorio tiene un tamaño de 0,0 GB y no contiene pesos de modelo, por lo que no existe inferencia, arquitectura de red neuronal ni parámetros que describir.

Aunque la entrada aparece en el catálogo de modelos, la documentación describe un sistema de mensajería: versión de sala 13 con resolución de estado v2.1, cifrado Olm/Megolm obligatorio mediante vodozemac, autenticación OPAQUE (RFC 9807) con Argon2id en cliente, retención de 21 días con destrucción criptográfica de claves, relleno de tramas Padmé y presupuestos anti-scraping. Su relevancia actual radica en el enfoque de seguridad por defecto frente a problemas conocidos de Matrix, como el ataque de reinicio de estado (CVE-2025-49090) o la inyección de claves de cifrado.

El propio autor advierte de que el proyecto es experimental y no ha pasado una auditoría de seguridad independiente, y que la federación está incompleta (sin medios entre servidores, sin colas de reintento de entrega saliente ni backfill).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: protocolo de mensajería (no es un modelo de IA). Servidor de referencia en Node.js, cliente web y cliente de escritorio GTK4 |
| Parametros totales | No disponible (no es un modelo de lenguaje; repositorio de 0,0 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay pesos; el repositorio contiene código, especificaciones y activos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. La "arquitectura" del proyecto es un protocolo derivado de la especificación Matrix con compatibilidad eliminada: versión de sala 13, resolución de estado v2.1, cifrado Olm/Megolm obligatorio con vodozemac, autenticación OPAQUE sobre WebSocket con Argon2id (64 MiB, 3 pasadas, 4 carriles) en el cliente y FIDO2/WebAuthn opcional para acciones sensibles. El servidor de referencia está escrito en Node.js, con almacenamiento en SQLite y truncado de WAL (`PRAGMA wal_checkpoint(TRUNCATE)`).

Las innovaciones técnicas destacadas son de seguridad y privacidad: retención máxima de 21 días con claves de envoltura AES-256-GCM diarias que se destruyen al caducar, relleno de tramas Padmé, rechazo de campos en claro en sobres cifrados, metadatos de sala obligatoriamente cifrados, límites de reclamación de claves de un solo uso por dispositivo y comprobación de firma cruzada del dispositivo emisor en cada descifrado de sala. La federación implementa uniones verificadas, soft-fail, límites de profundidad y fijación de claves de pares.

## Capacidades

- Mensajería grupal cifrada de extremo a extremo con caducidad de mensajes, archivos y copias de seguridad a los 21 días.
- Cifrado Olm/Megolm obligatorio mediante vodozemac; no existe modo de mensajes sin cifrar.
- Autenticación OPAQUE (RFC 9807) en la que la contraseña nunca sale del dispositivo, con Argon2id en cliente.
- FIDO2/WebAuthn opcional para verificación reforzada y revocación de dispositivos (`t.devices.list`, `t.devices.delete`).
- Protección frente a inyección de claves e impersonación: sin reenvío de claves en banda, requisito `TrustRequirement.CrossSigned`, enlace de 128 bits dentro y fuera del criptograma, comprobación de coincidencia de ID de sala y comprobaciones de replay por emisor.
- Retención configurable por administradores de sala (nivel de poder 100) mediante `t.room.retention`, con mínimo de 1 minuto por defecto.
- Ejecución sobre Tor con servicio onion y aplicación de escritorio GTK4 solo para GNU/Linux.
- Federación experimental entre servidores con resolución de estado v2.1 y fijación de claves de pares.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente, al no ser un modelo de IA.

## Casos de uso

- Mensajería personal con caducidad automática: el protocolo elimina mensajes, medios y copias de claves a los 21 días mediante destrucción criptográfica, lo que resulta adecuado para conversaciones que no deben persistir en el servidor ni en los clientes.
- Despliegue autoalojado para equipos pequeños: el servidor de referencia en Node.js y el cliente web sin compilación permiten montar una instancia propia sin dependencias de servicios en la nube.
- Comunicaciones sobre Tor: la aplicación de escritorio GTK4 está diseñada para operar exclusivamente a través de servicios onion, útil en entornos donde se quiere ocultar la dirección IP del servidor y del cliente.
- Evaluación de protocolos de mensajería: la especificación de sala v13 y la resolución de estado v2.1 sirven como material de referencia para investigadores que estudian mitigaciones de ataques de reinicio de estado como CVE-2025-49090.
- Entornos con requisito de no exposición de contraseñas: OPAQUE con Argon2id en cliente evita que el servidor vea credenciales, adecuado para organizaciones con políticas estrictas de manejo de secretos.
- Pruebas de seguridad y fuzzing: el repositorio incluye suites de pruebas de servidor, navegador, escritorio, fuzzing e inspección de memoria, útiles como base para auditorías propias antes de un despliegue real.
- Prototipos de federación con privacidad reforzada: aunque la federación es experimental, permite experimentar con uniones verificadas y fijación de claves de pares en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM ni GPU: no hay pesos ni inferencia de modelo.
- Servidor de referencia en Node.js con SQLite: puede ejecutarse en una máquina virtual modesta; no se especifican requisitos mínimos de CPU, RAM o disco en la documentación disponible.
- Cliente web sin paso de compilación: ejecutable en navegador estándar; no se detallan versiones mínimas.
- Cliente de escritorio GTK4 para GNU/Linux: requiere un entorno de escritorio con GTK4 y conectividad a través de Tor.
- Opciones de despliegue: servidor Node.js autoalojado, cliente web servido por el propio homeserver y aplicación de escritorio GTK4. No se mencionan contenedores, orquestadores ni imágenes preconstruidas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La entrada no es un modelo de IA, por lo que la comparación se realiza con protocolos y servidores de mensajería cifrada.

| Proyecto | Tipo | Cifrado E2EE | Retención de mensajes | Autenticación | Federación | Licencia |
|---|---|---|---|---|---|---|
| Taper | Protocolo derivado de Matrix, servidor Node.js, cliente web y GTK4 | Olm/Megolm obligatorio (vodozemac) | 21 días por defecto, configurable a la baja | OPAQUE (RFC 9807) + WebAuthn opcional | Experimental e incompleta | Apache 2.0 |
| Matrix (spec oficial) | Protocolo y ecosistema de servidores | Olm/Megolm opcional por sala | Sin límite por defecto | Contraseña y tokens; OPAQUE no obligatorio | Madura | Apache 2.0 |
| Signal Protocol | Protocolo de mensajería | Double Ratchet | Configurable por el usuario | Basada en números de teléfono | No federado | GPLv3 (implementaciones) |
| XMPP con OMEMO | Protocolo y servidores | OMEMO (doble ratchet) | Depende del servidor | SASL y SCRAM | Federada y madura | Variable según implementación |

## Limitaciones y advertencias

- El autor indica explícitamente que el proyecto no ha pasado una auditoría de seguridad independiente y desaconseja confiar en él para la seguridad personal hasta completarla.
- La federación es experimental: faltan medios entre servidores, colas de reintento de entrega saliente y backfill.
- Es una bifurcación no compatible con Matrix, por lo que no interopera con clientes ni servidores Matrix estándar.
- La retención de 21 días es una propiedad del diseño; los administradores de sala pueden acortarla, pero no ampliarla más allá del límite del servidor.
- El cliente de escritorio está limitado a GNU/Linux con GTK4 y el uso de Tor es parte del diseño, lo que restringe escenarios de despliegue.
- El idioma documentado es únicamente inglés.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de auditoría y el estado experimental de la federación suponen un riesgo relevante en producción.
- No hay datos de rendimiento, latencia ni escalabilidad publicados.
- La entrada figura en Hugging Face con etiquetas de modelo, pero no contiene pesos ni artefactos de inferencia; quien busque un modelo de lenguaje debe descartarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abr00kx/taper
- Especificación de Matrix: https://spec.matrix.org
- vodozemac (biblioteca de cifrado Olm/Megolm): https://github.com/matrix-org/vodozemac
- RFC 9807 (OPAQUE): https://www.rfc-editor.org/rfc/rfc9807
- CVE-2025-49090 (ataque de reinicio de estado en Matrix): https://nvd.nist.gov/vuln/detail/CVE-2025-49090
- Artículo sobre inyección de claves en Matrix (Albrecht et al., IEEE S&P 2023): https://eprint.iacr.org/2022/1222
- Lista de verificación de la versión 1.0: docs/release-checklist.md (ruta dentro del repositorio)
