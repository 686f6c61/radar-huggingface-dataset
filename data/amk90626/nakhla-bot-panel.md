# amk90626/nakhla-bot-panel

## Resumen

`amk90626/nakhla-bot-panel` es un repositorio alojado en Hugging Face que, pese a su identificador y ubicación, no contiene un modelo de inteligencia artificial sino una aplicación web de gestión de bots de Discord. El autor es el usuario `amk90626` y el artefacto se publicó como un Space de tipo Docker (puerto 3000), no como un modelo con pesos entrenados. Su función es proporcionar un panel desde el navegador para registrar tokens de bots de Discord, arrancarlos en el servidor, y configurar sus comandos y respuestas sin tocar código.

La aplicación permite ver la lista de bots con su estado (conectado, detenido, con problemas), número de servidores y de comandos, además de botones para iniciar, detener, reiniciar y eliminar. Incluye un formulario de alta de bot que valida el token contra Discord, lo cifra con AES-256-GCM y arranca el bot de inmediato. El panel también permite definir comandos con palabra de activación, tipo de coincidencia (mensaje completo, empieza por, contiene) y respuesta, admitiendo marcadores como `{user}`, `{username}`, `{server}` y `{channel}`.

Es relevante ahora únicamente como referencia de herramienta de automatización comunitaria, no como modelo. No hay arquitectura de red neuronal, parámetros, contexto, cuantización ni licencia declarada. La model card está redactada en árabe y describe el despliegue local con `npm install` y `npm start`, variables de entorno (`PORT`, `ADMIN_PASSWORD`, `SECRET_KEY`, `DATA_DIR`, `KEEP_ALIVE_URL`) y la necesidad de activar el privilegio Message Content Intent en el portal de desarrolladores de Discord.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion web Node.js empaquetada como Space Docker) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta en arabe; la interfaz no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el artefacto es codigo de aplicacion) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni una arquitectura transformer, MoE, SSM o híbrida. Se trata de una aplicación de servidor escrita en JavaScript/Node.js (se deduce de los comandos `npm install` y `npm start` y de la configuración `sdk: docker`, `app_port: 3000`) que actúa como orquestador de clientes de Discord. Persiste su estado en `db.json` dentro de `DATA_DIR`, cifra los tokens con AES-256-GCM usando una clave de 64 caracteres hexadecimales almacenada en `data/secret.key` o inyectada mediante `SECRET_KEY`, y protege el acceso con una contraseña de administrador impresa en el log la primera vez o definida en `ADMIN_PASSWORD`.

No hay datos de entrenamiento, número de tokens, composición de dataset, RLHF, DPO ni innovaciones de inferencia que documentar. La única lógica destacable es la validación del token contra la API de Discord antes de persistirlo, el cifrado en reposo y la exposición únicamente de los últimos cuatro caracteres del token en la interfaz.

## Capacidades

- Registro de bots de Discord mediante token, con validación contra la API de Discord antes de guardarlo.
- Arranque, parada, reinicio y eliminación de bots desde el panel, con estado en vivo (conectado, detenido, con problemas).
- Configuración de comandos por bot: palabra de activación, tipo de coincidencia (mensaje completo, empieza por, contiene) y texto de respuesta.
- Sustitución de marcadores en las respuestas: `{user}`, `{username}`, `{server}` y `{channel}`.
- Persistencia y reactivación automática de los bots tras un reinicio del servidor.
- Cifrado de tokens en reposo con AES-256-GCM y no exposición del token completo al navegador.
- Autenticación del panel mediante contraseña de administrador.
- Soporte de `KEEP_ALIVE_URL` para que el propio servicio se envíe una petición cada 10 minutos y evitar el apagado en alojamientos gratuitos.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Administración de una comunidad pequeña de Discord: un moderador registra el token de su bot desde el navegador y lo arranca sin necesidad de desplegar código ni mantener un servidor propio; el panel valida el token y lo cifra antes de guardarlo.
- Automatización de respuestas fijas en canales de soporte: se definen comandos con coincidencia por "empieza por" o "contiene" para responder a preguntas frecuentes, usando `{user}` y `{channel}` para personalizar la respuesta.
- Gestión de múltiples bots desde una única interfaz: la vista "mis bots" muestra estado, número de servidores y número de comandos de cada uno, lo que permite alternar entre ellos y reiniciarlos de forma individual.
- Recuperación tras caídas del alojamiento: gracias a la reactivación automática al reiniciar el servidor y a `KEEP_ALIVE_URL`, los bots vuelven a conectarse sin intervención manual en planes gratuitos que suspenden instancias.
- Despliegue en un Space de Hugging Face con SDK Docker: el archivo de configuración declara `sdk: docker` y `app_port: 3000`, de modo que el panel puede publicarse como demo accesible por URL con contraseña.
- Entornos de pruebas de bots: un desarrollador puede levantar el panel en local con `npm install` y `npm start`, probar comandos y respuestas, y descartar el estado borrando `db.json` en `DATA_DIR`.
- Formación de nuevos administradores: la interfaz guía la activación del privilegio Message Content Intent y avisa si falta, lo que reduce errores de configuración en el portal de Discord.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de latencia, throughput ni evaluaciones, y al no ser un modelo de IA no procede comparación de rendimiento de inferencia.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de modelo. El consumo es el de un proceso Node.js y sus clientes de Discord, típicamente en el orden de decenas a pocos cientos de megabytes de RAM según el número de bots conectados (no confirmado en la documentación).
- GPU: no se requiere ninguna GPU (A100, H100, RTX 4090 u otras no aplican).
- Consumer GPU: no aplica.
- Despliegue: Node.js con `npm install` y `npm start` en local; como Space Docker en Hugging Face con puerto 3000; requiere un volumen persistente montado en `DATA_DIR` para conservar `db.json`, `secret.key` y `admin-password.txt` entre reinicios.
- Latencia y throughput: no disponibles; dependen de la conexión a la pasarela de Discord y del número de bots y comandos configurados.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables de la misma categoría (paneles de gestión de bots de Discord), y el artefacto no es un modelo de lenguaje, por lo que no procede comparar parámetros, contexto ni licencia con modelos de IA.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no responde preguntas ni procesa lenguaje natural. Cualquier expectativa de uso como LLM es incorrecta.
- La licencia no está declarada, lo que impide determinar si se permite uso comercial, redistribución o modificación.
- La documentación está íntegramente en árabe y no se declaran idiomas de interfaz; la usabilidad para equipos hispanohablantes requiere traducción manual.
- Requiere activar el privilegio Message Content Intent en Discord Developer Portal; sin él, los bots no leen mensajes y el panel solo muestra un aviso.
- Los tokens se cifran con AES-256-GCM, pero la seguridad depende de la protección de `SECRET_KEY` y de `ADMIN_PASSWORD`; una clave filtrada compromete todos los tokens almacenados.
- El panel está protegido por una única contraseña de administrador, sin control de roles ni auditoría de acciones documentada.
- En alojamientos que borran el sistema de archivos al redesplegar, es obligatorio vincular `DATA_DIR` a un disco persistente o se pierden bots, comandos y claves.
- No hay información sobre sesgos, alucinación o límites de contexto porque no hay modelo; esos riesgos no aplican, pero sí el riesgo operativo de que un bot mal configurado envíe respuestas incorrectas a los usuarios finales.
- No se documentan pruebas de carga, límites de bots simultáneos ni comportamiento ante rate limits de Discord.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amk90626/nakhla-bot-panel
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código independientes ni demos adicionales.
