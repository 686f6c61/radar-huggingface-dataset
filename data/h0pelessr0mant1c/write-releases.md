# H0pelessR0mant1c/write-releases

## Resumen

Write es una aplicacion de notas de codigo abierto y orientada a la privacidad para Android y Windows, desarrollada por el autor H0pelessR0mant1c. El repositorio `H0pelessR0mant1c/write-releases` no contiene un modelo de IA, sino los instaladores binarios de la aplicacion; el codigo fuente se publica en GitHub bajo licencia GPL-3.0-or-later. La propuesta del proyecto es ofrecer notas, cuadernos, una caja fuerte de contrasenas, escritura a mano, reconocimiento de texto (OCR) y sincronizacion entre dispositivos propios sin cuenta, sin servidor en la nube y sin analitica.

Todo el contenido se cifra en el dispositivo con AES-256-GCM y derivacion de claves con Argon2id, y la clave puede quedar custodiada por el chip de seguridad del telefono o el TPM del PC, con desbloqueo mediante huella dactilar o Windows Hello. La aplicacion funciona sin conexion para OCR y lectura de documentos, y la sincronizacion se realiza unicamente entre dispositivos del usuario por su propia red Wi-Fi con cifrado extremo a extremo.

Es relevante ahora porque el proyecto acaba de publicar su version beta a finales de 2026 y propone un modelo de soberania de datos completo para escritura personal: sin telemetria, sin dependencia de terceros y con funciones de productividad (planificador, seguimiento de habitos, escaneo de recibos, gestor de contrasenas) integradas en una unica app. El repositorio de releases ocupa 15,6 GB, lo que refleja el conjunto de instaladores y recursos multiplataforma, no pesos de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: aplicacion nativa de notas para Android y Windows |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible (el repositorio aloja instaladores binarios, no pesos) |

## Arquitectura y entrenamiento

No aplica en el sentido de un modelo entrenado: Write es una aplicacion cliente multiplataforma (Android y Windows) con cifrado local AES-256-GCM, derivacion de claves Argon2id, almacenamiento de la clave en el chip de seguridad del telefono o en el TPM del PC, OCR ejecutado en el dispositivo y sincronizacion peer-to-peer cifrada extremo a extremo sobre la red Wi-Fi del usuario. No hay datos publicados sobre arquitectura interna, tokens de entrenamiento, dataset ni proceso de ajuste, porque no se trata de un modelo de lenguaje.

La innovacion tecnica destacable es de producto y de privacidad: ausencia total de cuentas, servidores y analitica; OCR local sin llamadas a servicios externos; modo simple frente a modo completo con planificador, caja fuerte y trackers; y elaboracion automatica de eventos o recordatorios a partir de una linea de texto como "lunch with Ana 1pm". No hay informacion disponible sobre decodificacion especulativa, atencion lineal ni otras tecnicas propias de modelos.

## Capacidades

- Notas y cuadernos con presentacion tipo libro (paginas, papel, tipografia y cubiertas configurables).
- Escritura a mano y dibujo sobre notas y planificadores.
- Reconocimiento de texto (OCR) en el dispositivo: deteccion y enderezado de paginas, extraccion de texto, conversion de eventos en recordatorios y lectura de codigos QR.
- Caja fuerte de contrasenas con una segunda capa de bloqueo: logins, Wi-Fi, tarjetas y PINs, con comprobaciones de salud.
- Sincronizacion entre dispositivos propios por Wi-Fi local con cifrado extremo a extremo, sin servidor intermediario.
- Planificador diario y mensual: tareas, eventos, nota del dia, anillos de progreso, seguimiento de animo, habitos con rachas y vista anual por casillas.
- Trackers configurables (animo, agua, sueno, gasto, medicacion o propios) con objetivos y limites, y separacion entre ambito laboral y personal.
- Escaneo de recibos que se registran en la seccion de gasto.
- Copias de seguridad cifradas automaticas a una carpeta local desde Ajustes.
- Modo simple centrado en notas y tareas, con la misma cifrado, sincronizacion, historial y copias que el modo completo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni capacidades de agente propias de un LLM.

## Casos de uso

- Gestion de notas personales privadas: el usuario escribe notas, listas y cuadernos que quedan cifrados en el dispositivo con AES-256-GCM; adecuado para informacion sensible que no debe salir del terminal.
- Custodia de credenciales: la caja fuerte almacena logins, redes Wi-Fi, tarjetas y PINs tras una segunda capa de bloqueo, con la clave custodiada por el chip de seguridad o el TPM.
- Digitalizacion de documentos en papel: el OCR local detecta y endereza paginas, extrae texto y conserva los QR sin enviar imagenes a ningun servidor, util en entornos sin conexion.
- Planificacion diaria y seguimiento de habitos: el planificador convierte una linea como "lunch with Ana 1pm" en evento y recordatorio, y registra animo, sueno, agua o gasto con objetivos y rachas.
- Control de gasto con recibos: el escaneo de un recibo lo registra en la seccion de gasto, util para llevar un control domestico sin apps conectadas.
- Sincronizacion entre movil y PC sin nube: la sincronizacion por la Wi-Fi propia con cifrado extremo a extremo permite mantener Android y Windows al dia sin cuentas ni servidores intermediarios.
- Entorno laboral con separacion de contextos: el ambito laboral y el personal tienen planificadores, trackers y recordatorios independientes, y los recordatorios laborales pueden limitarse al horario de trabajo.
- Escritura manual y dibujo: la app permite escribir o dibujar a mano sobre notas y planificadores, util para bocetos y apuntes rapidos con lapiz o dedo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de GPU: no es un modelo de IA y no requiere aceleracion grafica para inferencia.
- Plataformas soportadas: Android (telefono) y Windows (PC).
- En Android, el desbloqueo usa la huella dactilar y el chip de seguridad del dispositivo; en Windows, Windows Hello y el TPM del equipo.
- El OCR se ejecuta en el dispositivo, por lo que el rendimiento dependera del CPU del terminal; no se publican latencias ni throughput.
- No hay opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI porque no procede.
- El repositorio de releases ocupa 15,6 GB, correspondiente a instaladores y recursos, no a pesos de modelo.

## Comparativa con modelos similares

No disponible: Write no es un modelo de IA, por lo que no existe comparativa con modelos de lenguaje. Como referencia de categoria (apps de notas privadas), no se han proporcionado datos de alternativas en la informacion disponible.

## Limitaciones y advertencias

- Es una version beta: el propio autor advierte de que conviene mantener copias de seguridad de lo que no se pueda perder (Ajustes > Backup permite guardar copias cifradas automaticas a una carpeta).
- No es un modelo de IA: no genera texto, no razona, no ejecuta codigo ni ofrece tool calling; cualquier expectativa en ese sentido es incorrecta.
- No se publican datos sobre sesgos, alucinacion, idiomas soportados ni calidad del OCR.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft si se redistribuye o modifica la aplicacion; conviene revisarlas antes de un uso comercial derivado.
- El repositorio de Hugging Face solo aloja instaladores; el codigo fuente y los builds de Windows estan en GitHub, con un commit por release.
- La sincronizacion depende de la red Wi-Fi local de los dispositivos del usuario; no hay servidor intermedio ni infraestructura de terceros.
- No se dispone de informacion sobre auditorias de seguridad independientes del cifrado ni del OCR local.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy temprana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/H0pelessR0mant1c/write-releases
- Codigo fuente en GitHub: https://github.com/H0pelessR0mant1c/Write_Public
- Releases en GitHub: https://github.com/H0pelessR0mant1c/Write_Public/releases
