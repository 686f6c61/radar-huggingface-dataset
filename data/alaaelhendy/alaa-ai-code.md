# alaaelhendy/alaa-ai-code

## Resumen

Alaa AI es un proyecto de agente personal publicado en Hugging Face bajo el identificador `alaaelhendy/alaa-ai-code`. No se trata de un modelo de lenguaje con pesos entrenados, sino de un repositorio de codigo que implementa un orquestador de agentes sobre proveedores externos (OpenAI-compatible, Anthropic, Google Gemini y un modelo de prueba sin conexion). El autor lo describe como una version minima viable (MVP) de un asistente personal con tres interfaces: un bot de Telegram, un panel web para movil y una aplicacion complementaria de Android.

El repositorio no contiene informacion sobre arquitectura de red neuronal, numero de parametros, contexto ni datos de entrenamiento. La model card esta redactada integramente en arabe y describe capacidades funcionales del agente (planificacion, ejecucion de herramientas, memoria persistente en SQLite, permisos por herramienta, busqueda web, gestion de correo y calendario, automatizacion de navegador con Playwright y ejecucion de comandos en el telefono mediante un servicio de accesibilidad de Android).

Por su naturaleza, el interes de este repositorio no reside en el rendimiento de un modelo, sino en el diseno del sistema de agentes y en las decisiones de seguridad que documenta: puerta de aprobacion explicita para acciones de alto riesgo (pagos, compras, compromisos legales, borrado), lista de usuarios permitidos en Telegram y almacenamiento cifrado de credenciales. La ficha se limita a reflejar lo que el autor declara; no hay datos verificables de benchmarks ni de calidad de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo neuronal; es un orquestador de agentes en Python sobre APIs externas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del proveedor externo seleccionado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la model card (la documentacion esta en arabe; el agente depende del idioma del proveedor) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de codigo, no pesos; ejecutable con Python 3.10+) |

## Arquitectura y entrenamiento

No existe entrenamiento propio. El sistema es un motor de agente con un bucle de planificacion, ejecucion de herramientas, manejo de errores, reintentos con alternativas y verificacion final. Se apoya en proveedores externos mediante claves de API del usuario: endpoints compatibles con OpenAI, Anthropic, Google Gemini y un "modelo experimental sin conexion" (stub) que el autor incluye para pruebas. La seleccion de modelo se hace por tarea desde la interfaz.

La persistencia se resuelve con SQLite (memoria permanente con pantalla de visualizacion, edicion, borrado, exportacion e importacion) y un registro de ejecuciones. Las herramientas cubren busqueda web (DuckDuckGo gratuito o Tavily/Brave con clave), lectura de paginas, sistema de archivos en un directorio de trabajo aislado, correo (IMAP para lectura, SMTP para envio), calendario via ficheros ICS, Gmail y Google Calendar mediante OAuth, automatizacion de navegador real con Playwright (clic, escritura, subida/descarga, capturas, sesion persistente) y lectura/escritura de Excel, Word y PDF con librerias opcionales. El sistema de permisos clasifica cada herramienta como permitida, con pregunta previa o prohibida, y anade una puerta de alta criticidad para pagos, compras, compromisos legales y borrado. El autor menciona un modo de autonomia total.

## Capacidades

- Planificacion y ejecucion de tareas multi-paso con herramientas, manejo de errores y verificacion final.
- Seleccion de proveedor y modelo por tarea entre OpenAI-compatible, Anthropic, Gemini y un stub sin conexion.
- Memoria persistente en SQLite con exportacion e importacion.
- Busqueda web y lectura de paginas (DuckDuckGo, Tavily o Brave).
- Gestion de correo electronico: lectura por IMAP, envio por SMTP y respuesta dentro del mismo hilo.
- Calendario mediante ficheros ICS y, con OAuth configurado, Gmail y Google Calendar oficiales.
- Automatizacion de navegador con Playwright: apertura, clic, escritura, subida y descarga de archivos, capturas de pantalla y sesion persistente.
- Lectura y escritura de Excel y Word, y lectura de PDF (con librerias opcionales); conversion a PDF requiere equipo remoto o LibreOffice.
- Flujo de reservas: busqueda, formulario, reserva, pago y confirmacion, con numero de referencia aportado por el proveedor.
- Bot de Telegram con lista de usuarios permitidos, envio de textos, archivos, imagenes y audio, botones de aprobacion y progreso en directo.
- Aplicacion complementaria de Android (Java, sin dependencias externas) con servicio de accesibilidad, intents y acceso a archivos.
- Interfaz web accesible desde movil con autenticacion por contrasena almacenada con PBKDF2.

## Casos de uso

- Asistente personal en Telegram: el bot recibe mensajes de texto, archivos, imagenes y audio, y ejecuta tareas con el motor de agente; la lista de usuarios permitidos restringe el acceso a una sola persona, lo que encaja en un uso estrictamente personal.
- Automatizacion de tramites web: con Playwright el agente puede abrir un portal, rellenar formularios, subir documentos y descargar justificantes, manteniendo la sesion entre ejecuciones; util para tareas repetitivas que no ofrecen API.
- Gestion de bandeja de entrada: lectura por IMAP, clasificacion y respuesta por SMTP dentro del mismo hilo, con la puerta de aprobacion para envios sensibles.
- Reservas con pago: el flujo documentado cubre busqueda, formulario, reserva y pago, exigiendo confirmacion explicita y numero de referencia del proveedor antes de marcar la reserva como confirmada.
- Busqueda y sintesis de informacion: combinacion de busqueda web y lectura de paginas para elaborar resumenes o extraer datos concretos, con memoria persistente para conservar el contexto entre sesiones.
- Procesamiento de documentos ofimaticos: lectura de PDF y edicion de Excel y Word para extraer datos, generar informes o transformar hojas de calculo dentro del directorio de trabajo aislado.
- Control del telefono Android: la aplicacion complementaria usa el servicio de accesibilidad para leer la pantalla, pulsar por codigo o coordenadas y escribir texto, lo que permite automatizar aplicaciones moviles sin API.
- Despliegue en servidor propio: el Dockerfile incluido permite ejecutar el motor en Render, Koyeb, Oracle Cloud Always Free o un VPS de Hetzner o Contabo, con HTTPS mediante Caddy o Nginx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de calidad del agente ni metricas de exito en tareas.

## Requisitos de hardware

- El motor basico no requiere librerias externas y funciona con Python 3.10+; el consumo de RAM depende del proveedor remoto, no de pesos locales.
- Render Free: 512 MB de RAM y disco temporal, con hibernacion tras unos 15 minutos sin visitas y arranque en frio de 30 a 60 segundos.
- Playwright y el navegador Chromium requieren al menos 1 GB de RAM segun el autor; no caben en el plan gratuito de 512 MB.
- Oracle Cloud Always Free: VM ARM permanente con RAM amplia y disco persistente; requiere tarjeta para verificacion sin cargo.
- VPS economicos (Hetzner CX22, Contabo) por 4-6 dolares al mes: servidor completo, disco persistente, sin hibernacion y capacidad para Playwright.
- Vercel, Netlify, Cloudflare Pages y Cloudflare Workers no son adecuados porque no ejecutan un servidor Python permanente ni un bot de larga duracion.
- PythonAnywhere Free y Replit Free no sirven para el bot: el primero bloquea conexiones externas en el plan gratuito y el segundo hiberna.
- Coste de inferencia: el stub es gratuito; Gemini tiene una capa gratuita limitada; Claude o GPT en uso medio se estiman en 10-25 dolares mensuales segun el autor.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y la informacion proporcionada no incluye comparaciones con otros frameworks de agentes (por ejemplo, LangChain, AutoGen o CrewAI) ni con asistentes empaquetados.

## Limitaciones y advertencias

- No es un modelo entrenado: toda la calidad de respuesta depende de los proveedores externos configurados con claves del usuario.
- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- El autor advierte que la aplicacion de Android tiene el codigo completo y compilacion automatica en GitHub, pero no se ha compilado ni ejecutado en el entorno del autor.
- El equipo remoto (ejecucion de programas de escritorio y conversion a PDF) esta sin configurar y devuelve un mensaje de error explicito.
- La integracion con Gmail y Google Calendar requiere que el usuario aporte `client_id` y `secret` de OAuth.
- El bot de Telegram necesita token de BotFather y el identificador numerico del propietario; no arranca sin ambos.
- En Render Free el disco es temporal y los datos se pierden en cada despliegue; el autor recomienda exportar la memoria periodicamente o migrar a un servidor con disco persistente.
- Riesgo de alucinacion y de acciones erroneas inherente a cualquier agente que ejecuta herramientas; el diseno mitiga con permisos por herramienta y aprobacion explicita en operaciones de pago, compra, compromiso legal o borrado.
- La documentacion esta integramente en arabe, lo que limita su adopcion por equipos no araboparlantes.
- El repositorio registra 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- El servicio de accesibilidad de Android concede al agente control sobre la interfaz del telefono; es una superficie de riesgo relevante que exige revision del codigo antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alaaelhendy/alaa-ai-code
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al proyecto.
