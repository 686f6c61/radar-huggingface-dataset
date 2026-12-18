# H0pelessR0mant1c/write-releases

## Resumen

Write es una aplicacion de notas de codigo abierto para Android y Windows, no un modelo de inteligencia artificial. El repositorio `H0pelessR0mant1c/write-releases` en Hugging Face actua exclusivamente como espejo de los instaladores de la aplicacion; no contiene pesos, checkpoints ni artefactos de un modelo entrenado. El proyecto lo desarrolla el usuario H0pelessR0mant1c y su codigo fuente se publica en GitHub bajo licencia GPL-3.0-or-later.

La aplicacion resuelve la gestion de notas, cuadernos, boveda de contrasenas, escritura manual, reconocimiento de texto (OCR) y sincronizacion entre dispositivos propios sin cuenta, sin servidor en la nube y sin analitica. El cifrado se realiza en el dispositivo con AES-256-GCM y derivacion de claves Argon2id, y las claves quedan custodiadas por el chip de seguridad del telefono o el TPM del PC.

Su relevancia actual radica en el enfoque de privacidad radical y funcionamiento offline, con sincronizacion punto a punto por Wi-Fi propio y cifrado de extremo a extremo. El repositorio ocupa 13,4 GB, lo que corresponde a los binarios de instalacion y recursos graficos de la aplicacion, no a parametros de un modelo. La ficha se redacta siguiendo la estructura solicitada, indicando "no disponible" en todos los campos propios de un modelo de IA que no aplican a este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion de notas para Android y Windows) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible (el repositorio contiene instaladores, no pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo de lenguaje ni ningun artefacto entrenado. Se trata de un repositorio de distribucion de binarios de una aplicacion de escritorio y movil. La arquitectura del software cliente no se detalla en la informacion proporcionada, aunque la model card menciona cifrado AES-256-GCM con derivacion de claves Argon2id, almacenamiento de claves en el chip de seguridad del telefono o en el TPM del PC, y sincronizacion entre dispositivos propios mediante Wi-Fi local con cifrado de extremo a extremo.

No hay datos de entrenamiento, dataset, RLHF, DPO ni innovaciones de inferencia porque no existe un modelo subyacente. El codigo fuente se aloja en GitHub con un commit por release y los binarios de Windows se compilan alli.

## Capacidades

- Gestion de notas y cuadernos con formato de libro (papel, tipografia y portada configurables).
- Boveda de contrasenas con segundo bloqueo, que almacena logins, redes Wi-Fi, tarjetas y PINs con comprobaciones de salud.
- Escritura manual y reconocimiento de texto (OCR) ejecutado en el dispositivo, sin servidor.
- Escaneo de paginas con enderezado automatico, conversion de eventos en recordatorios y lectura de codigos QR.
- Sincronizacion entre dispositivos propios por Wi-Fi local, con cifrado de extremo a extremo y sin servidor intermediario.
- Planificador diario con tareas, eventos y notas por dia, con parseo de lineas como "lunch with Ana 1pm" para crear eventos y recordatorios.
- Seguimiento de habitos y metricas (animo, agua, sueno, gasto, medicacion o personalizadas) con objetivos y limites.
- Separacion de contextos trabajo y personal con planificadores, recordatorios y trackers independientes.
- Copias de seguridad cifradas automaticas con verificacion de integridad.
- Proteccion de privacidad: notificaciones que ocultan titulos en pantalla de bloqueo, exclusion de la boveda y la pantalla de bloqueo en capturas y grabaciones, limpieza del portapapeles tras 30 segundos y eliminacion de metadatos de ubicacion en imagenes.
- Modo zurdo, movimiento reducido y ajuste de colores legibles.

## Casos de uso

- Gestion personal de notas offline: la aplicacion almacena notas y cuadernos cifrados en el dispositivo, sin cuenta ni nube, adecuada para usuarios que no quieren exponer su informacion a servidores de terceros.
- Custodia de credenciales en el dispositivo: la boveda de contrasenas con segundo bloqueo y claves en el chip de seguridad o TPM permite guardar logins, tarjetas y PINs sin depender de un gestor en la nube.
- Digitalizacion de documentos en papel: el OCR local con enderezado de paginas convierte textos escaneados en notas editables sin enviar imagenes a ningun servidor.
- Planificacion diaria y recordatorios: el planificador convierte lineas de texto en eventos y tareas, con recordatorios que pueden restringirse a horario laboral en el contexto de trabajo.
- Seguimiento de habitos y salud: los trackers de animo, agua, sueno, gasto o medicacion con objetivos y limites permiten llevar un registro privado que no sale del dispositivo.
- Sincronizacion entre telefono y PC sin nube: la sincronizacion por Wi-Fi local con cifrado de extremo a extremo permite mantener la biblioteca al dia entre dispositivos propios sin servidor intermediario.
- Escaneo de recibos y control de gasto: el escaneo de recibos que alimenta el tracker de gasto resulta util para llevar un registro financiero personal sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de IA).
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Plataformas de despliegue: aplicacion nativa para Android y Windows; los instaladores se distribuyen desde este repositorio y desde la pagina de Releases de GitHub.
- Almacenamiento: el repositorio ocupa 13,4 GB, correspondiente a los binarios de instalacion y recursos de la aplicacion.
- Latencia y throughput: no disponibles; el OCR y el cifrado se ejecutan en el dispositivo, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion recibida. Como referencia de categoria, la aplicacion compite con gestores de notas y bovedas de contrasenas de codigo abierto con cifrado local, pero no se dispone de datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto esta en fase beta: la propia model card advierte de que la aplicacion funciona en el dia a dia pero recomienda mantener copias de seguridad de lo que no se pueda perder.
- No es un modelo de IA: cualquier evaluacion como modelo de lenguaje, vision o agente no aplica.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft en la distribucion de versiones modificadas; conviene revisar su compatibilidad antes de integrarla en productos propietarios.
- El repositorio de Hugging Face solo aloja instaladores; la aplicacion no contacta con Hugging Face ni con ningun otro servidor, segun la model card.
- No se dispone de datos sobre sesgos, alucinacion o limitaciones de idioma porque no hay modelo subyacente.
- La sincronizacion depende de la red Wi-Fi local y del cifrado de extremo a extremo; no se documentan en la informacion proporcionada los mecanismos de recuperacion ante perdida de claves.
- El tamano del repositorio (13,4 GB) puede resultar elevado para descargas en conexiones limitadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/H0pelessR0mant1c/write-releases
- Codigo fuente en GitHub: https://github.com/H0pelessR0mant1c/Write_Public
- Releases en GitHub: https://github.com/H0pelessR0mant1c/Write_Public/releases
