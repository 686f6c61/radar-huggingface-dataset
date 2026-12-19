# algrse/khadgar

## Resumen

Khadgar es un widget de escritorio para Windows con estética de World of Warcraft Classic que actúa como asistente personal y de juego para *World of Warcraft: Forever*. Lo desarrolla el usuario algrse como proyecto personal y se distribuye a través de un repositorio de Hugging Face que funciona como canal de descarga y actualización, no como un modelo de lenguaje en sentido estricto.

Técnicamente no es un modelo de IA: es una aplicación de escritorio escrita en PowerShell (interfaz WPF) con un servicio local en Node.js que se conecta a APIs de terceros (ChatGPT o Gemini) para ofrecer chat con IA. Incluye además un addon para WoW llamado KhadgarCompanion, que lee datos del juego mediante la API oficial y los guarda al hacer `/reload` o al salir, sin automatizar acciones ni modificar el cliente del juego.

Su relevancia es limitada fuera de su nicho: se trata de una herramienta de usuario final para jugadores de WoW en Windows, no de un modelo entrenado ni de infraestructura reutilizable por desarrolladores o investigadores. No publica arquitectura, parámetros, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; aplicacion de escritorio PowerShell WPF + servicio Node.js que consume APIs externas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende de la API de ChatGPT o Gemini configurada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz y la documentacion estan en castellano) |
| Licencia | other |
| Formato de pesos | no disponible (se distribuyen scripts, JSON de version y archivos de la aplicacion y del addon) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: Khadgar es una aplicacion cliente. La interfaz es un widget de escritorio implementado en PowerShell con WPF y un servicio local en Node.js. La capa de IA se delega en proveedores externos: ChatGPT (cliente oficial instalado via el paquete npm `@openai/codex`) como opcion por defecto y Gemini como alternativa mediante una clave gratuita de Google AI Studio.

No se ha realizado entrenamiento de ningun modelo. El repositorio contiene `version.json` (version, novedades y SHA256 de cada archivo), la carpeta `app/` con el widget y el servicio, y la carpeta `addon/KhadgarCompanion/` con el addon de WoW. El addon utiliza exclusivamente la API oficial del juego y persiste los datos al hacer `/reload` o al salir, sin automatizar acciones.

El instalador (`Instalar-Khadgar.cmd`) copia la aplicacion a `%LOCALAPPDATA%\Khadgar`, descarga Node.js portable si falta verificando su SHA256, instala el cliente de ChatGPT si no esta presente, detecta la carpeta de WoW: Forever e instala el addon. Las actualizaciones se comprueban al arrancar y cada 4 horas, con verificacion de SHA256 y copia de seguridad previa.

## Capacidades

- Chat con IA sobre World of Warcraft: Forever mediante ChatGPT o Gemini, orientado a subida de nivel, misiones, equipo y mercado.
- Mantenimiento ligero del PC desde el widget de escritorio.
- Lectura de datos del juego a traves del addon KhadgarCompanion usando la API oficial, con persistencia al hacer `/reload` o al salir.
- Gestion de cuentas de IA: inicio de sesion con ChatGPT, importacion de sesion y almacenamiento cifrado de claves de GPT y Gemini ligadas al usuario de Windows.
- Actualizacion automatica con verificacion de integridad (SHA256) y copia de seguridad.
- Migracion desde instalaciones antiguas de Khadgar con confirmacion del usuario, conservando historial, notas, claves cifradas, posicion de ventanas y carpeta de WoW.
- Desinstalacion con opcion de conservar o borrar datos personales y el addon.
- No automatiza acciones dentro del juego ni modifica el cliente de WoW.

## Casos de uso

- Asistencia durante la subida de nivel en WoW: Forever: el jugador consulta al widget rutas de leveo, orden de zonas y misiones recomendadas, con el addon aportando datos del personaje leidos de la API oficial.
- Consulta de misiones y progresion: el addon registra el estado de misiones y el chat con IA responde preguntas concretas sobre requisitos, recompensas o cadenas de misiones pendientes.
- Gestion de equipo y comparativas: el jugador pregunta por mejoras de equipo y el modelo externo responde a partir de los datos que el addon ha volcado del personaje.
- Seguimiento del mercado: consultas sobre precios y oportunidades de compra o venta en la casa de subastas usando el contexto que el jugador o el addon proporcionan.
- Mantenimiento ligero del PC: el widget ofrece tareas basicas de limpieza y mantenimiento del sistema Windows sin requerir permisos de administrador en la instalacion.
- Integracion en el flujo de escritorio de un jugador: accesos directos en Escritorio y menu Inicio, inicio automatico y tarea programada de mantenimiento, con actualizaciones desactivables mediante `no-autoupdate.txt`.
- Despliegue en equipos compartidos o personales: las claves de API se cifran solo para el usuario de Windows, y la desinstalacion permite conservar o eliminar datos personales de forma explicita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no se ejecuta ningun modelo localmente, la inferencia se delega en las APIs de ChatGPT o Gemini.
- GPU recomendadas: no aplica.
- Cabe en cualquier PC con Windows que pueda ejecutar el widget WPF y Node.js; no requiere GPU dedicada.
- Opciones de despliegue: instalador `Instalar-Khadgar.cmd` desde el repositorio de Hugging Face; ejecucion como widget de escritorio con servicio local en Node.js; addon KhadgarCompanion instalado en la carpeta de WoW: Forever.
- Latencia y throughput: no disponibles; dependen de la latencia de las APIs de ChatGPT o Gemini y de la conexion del usuario.
- Requiere conexion a internet para el chat con IA y para la comprobacion de actualizaciones cada 4 horas.

## Comparativa con modelos similares

No disponible. Khadgar no es un modelo de lenguaje y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: cualquier evaluacion como modelo (parametros, contexto, benchmarks) carece de sentido. La calidad de las respuestas depende integramente de ChatGPT o Gemini.
- Dependencia de servicios externos: sin conexion a internet o sin sesion de ChatGPT ni clave de Gemini, el chat con IA no funciona.
- El instalador solicita ejecutar un `.cmd` descargado de internet y pide confirmar avisos de Windows; conviene verificar el SHA256 publicado en `version.json` antes de ejecutar.
- El instalador descarga Node.js portable y el paquete npm `@openai/codex` de terceros; la seguridad depende de la integridad de esas fuentes.
- La licencia es `other` sin texto visible en la informacion proporcionada; no se conocen los terminos exactos para uso comercial o redistribucion.
- Proyecto personal sin relacion con Blizzard Entertainment; World of Warcraft es una marca de Blizzard. No hay soporte ni garantias.
- El addon solo lee datos con la API oficial y no automatiza nada; cualquier uso que intente automatizar el juego queda fuera del alcance declarado y podria infringir las condiciones de Blizzard.
- Sin datos de sesgos, alucinacion o cobertura idiomatica propios, al no existir modelo entrenado.
- Las actualizaciones automaticas descargan archivos del repositorio cada 4 horas; se pueden desactivar creando `no-autoupdate.txt` en la carpeta de Khadgar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/algrse/khadgar
- Instalador directo: https://huggingface.co/algrse/khadgar/resolve/main/Instalar-Khadgar.cmd?download=true
- Claves de Gemini (Google AI Studio): https://aistudio.google.com/apikey
- Node.js (descarga portable oficial referenciada por el instalador): https://nodejs.org
