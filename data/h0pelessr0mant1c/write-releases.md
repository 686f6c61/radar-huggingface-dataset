# H0pelessR0mant1c/write-releases

## Resumen

Write es una aplicacion de notas de codigo abierto, privada y orientada a la escritura, disponible para Android y Windows. La desarrolla H0pelessR0mant1c y su codigo fuente se publica bajo licencia GPL-3.0-or-later en GitHub. El repositorio de Hugging Face descrito aqui no aloja pesos de un modelo de inteligencia artificial, sino los instaladores binarios de la aplicacion (14,5 GB en total), que se actualizan con cada version.

El problema que resuelve es la gestion de notas, libretas, boveda de contrasenas, escritura a mano, reconocimiento de texto (OCR) y sincronizacion entre dispositivos propios sin cuenta, sin servidor en la nube y sin analitica. Todo el contenido se cifra en el dispositivo con AES-256-GCM y Argon2id, y la clave se guarda en el chip de seguridad del telefono o en el TPM del PC. La sincronizacion se realiza por Wi-Fi propio con cifrado extremo a extremo.

Es relevante porque propone un modelo de privacidad por diseno: la aplicacion no contacta con Hugging Face ni con ningun otro servidor. No contiene un modelo de lenguaje ni una arquitectura de red neuronal como objeto principal, aunque incluye reconocimiento de texto local. El estado actual es beta y no se han asociado idiomas, pipeline ni metricas al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicacion de notas; no es un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (el repositorio contiene instaladores para Android y Windows) |

## Arquitectura y entrenamiento

No hay informacion sobre una arquitectura de modelo, parametros, datos de entrenamiento, tokens procesados ni tecnicas de ajuste como RLHF o DPO. La model card describe una aplicacion de notas con cifrado AES-256-GCM y derivacion de claves mediante Argon2id, autenticacion con huella dactilar o Windows Hello, y sincronizacion cifrada extremo a extremo por Wi-Fi local. El OCR se ejecuta en el dispositivo sin servidor, lo que implica un componente local de reconocimiento de texto, pero no se especifica su arquitectura ni su modelo subyacente.

El repositorio de Hugging Face solo aloja los instaladores generados en el repositorio GitHub de origen, con un commit por version. No hay informacion sobre el tamano de los binarios por plataforma ni sobre el proceso de compilacion.

## Capacidades

- Gestion de notas y libretas con paginacion tipo libro, papel, tipografia y cubierta personalizables.
- Boveda de contrasenas con una segunda capa de bloques: inicios de sesion, Wi-Fi, tarjetas y PIN, con comprobaciones de salud locales.
- Escritura a mano y dibujo sobre las notas.
- Escaneo de texto con OCR local: deteccion, enderezado de paginas y lectura de texto sin servidor.
- Conversion de eventos escaneados en recordatorios y lectura de codigos QR.
- Planificador diario con tareas, eventos, notas, habitos, seguimiento de estado de animo, agua, sueno, gastos y medicacion.
- Sincronizacion entre dispositivos propios por Wi-Fi con cifrado extremo a extremo y sin servidor intermedio.
- Copias de seguridad cifradas automaticas a una carpeta local.
- Modo simple para escribir notas y tareas sin configuracion adicional.
- Separacion de contextos laboral y personal, con recordatorios que pueden limitarse a horas de trabajo.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de vision generales, salvo el OCR.

## Casos de uso

- Notas personales cifradas: el usuario guarda notas y diarios en el dispositivo con AES-256-GCM y Argon2id, sin que los datos salgan del telefono o del PC.
- Gestion de contrasenas: la boveda con segunda bloquea almacena inicios de sesion, redes Wi-Fi, tarjetas y PIN con comprobaciones de salud ejecutadas localmente.
- Digitalizacion de documentos en papel: el OCR local endereza paginas escaneadas y extrae texto, util para recibos, apuntes o etiquetas sin enviar imagenes a la nube.
- Planificacion diaria y seguimiento de habitos: el planificador convierte lineas como "lunch with Ana 1pm" en eventos con recordatorio y permite registrar estado de animo, agua, sueno, gastos o medicacion.
- Sincronizacion entre telefono y PC: el usuario sincroniza sus libretas por su propia Wi-Fi con cifrado extremo a extremo, evitando servidores de terceros.
- Entorno laboral con separacion de datos: cada lado (trabajo y personal) tiene su propio planificador, rastreadores y recordatorios, y los recordatorios laborales pueden esperar a horas de oficina.
- Escritura a mano y dibujo en notas: util para bocetos, firmas o apuntes manuscritos que se conservan dentro de la misma libreta cifrada.
- Copias de seguridad automaticas: la opcion de backup cifrado a una carpeta local permite recuperar el contenido ante perdida del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos minimos en la informacion proporcionada.
- Plataformas soportadas: Android y Windows, segun los instaladores del repositorio y la model card.
- Autenticacion biometrica: requiere huella dactilar en Android o Windows Hello en PC; el cifrado usa el chip de seguridad del telefono o el TPM del PC.
- Espacio en disco: el repositorio completo ocupa 14,5 GB, aunque es el conjunto de instaladores, no el tamano de una instalacion individual.
- No hay datos de VRAM, GPU recomendadas, latencia, throughput ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, porque no se trata de un modelo de lenguaje.

## Comparativa con modelos similares

| Producto | Tipo | Privacidad | Licencia | Plataformas | Notas |
|---|---|---|---|---|---|
| Write | Aplicacion de notas con OCR local | Cifrado en dispositivo, sin nube ni analitica | GPL-3.0 | Android y Windows | Beta; sincronizacion por Wi-Fi propio |
| Alternativas de notas cifradas | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

No hay modelos de IA comparables en la informacion disponible, ya que el repositorio contiene una aplicacion y no un modelo con parametros.

## Limitaciones y advertencias

- Estado beta: la propia model card advierte de que la aplicacion esta en beta y recomienda mantener copias de seguridad de lo que no se pueda perder.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni tool calling; quien busque un LLM debe acudir a otro recurso.
- No se han publicado datos sobre sesgos, alucinacion, idiomas soportados ni calidad del OCR.
- La licencia GPL-3.0 impone obligaciones de copyleft si se redistribuye o modifica el software; no es una licencia permisiva para integracion propietaria.
- Dependencia de hardware de seguridad: el cifrado con clave en chip de seguridad o TPM puede no estar disponible en todos los dispositivos.
- La sincronizacion requiere que ambos dispositivos esten en la misma red Wi-Fi; no hay servidor intermedio ni sincronizacion por internet.
- El repositorio de Hugging Face solo contiene instaladores; el codigo fuente y los binarios de Windows se publican en GitHub.
- No hay informacion sobre auditorias de seguridad externas del cifrado ni del OCR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/H0pelessR0mant1c/write-releases
- Codigo fuente en GitHub: https://github.com/H0pelessR0mant1c/Write_Public
- Releases en GitHub: https://github.com/H0pelessR0mant1c/Write_Public/releases
