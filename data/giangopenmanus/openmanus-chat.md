# giangopenmanus/openmanus-chat

## Resumen

OpenManus Web Chat es un repositorio de código fuente publicado en Hugging Face por el usuario `giangopenmanus`. No se trata de un modelo de lenguaje en sentido estricto, sino de la fuente de construcción de una imagen Docker para una interfaz web de chat con contraseña sobre el agente OpenManus, el framework de agentes open source mantenido por FoundationAgents. El propio autor lo describe como "build source" de una imagen Docker que no contiene claves de API ni secretos: estos se inyectan en el arranque del contenedor mediante variables de entorno.

La aplicación escucha en el puerto TCP 8080, utiliza SQLite como almacén de historial de chat en `/data/chat.db` y delega la inferencia en un endpoint compatible con OpenAI que apunta al modelo Gemini `gemini-3.5-flash-lite`, con un fallback opcional a `deepseek-chat` cuando Gemini falla o devuelve un error 429. Incluye herramientas de agente como navegación con Playwright, correo temporal, generación de sitios estáticos y PHP/WordPress, y un sistema de automejora de la interfaz mediante borradores que un administrador aplica o revierte.

Su relevancia es acotada: no aporta pesos de modelo ni arquitectura propia, sino un empaquetado de agente conversacional orientado a despliegues de bajo consumo (techo de 512 MB en el plan gratuito de blitz.cloud). Cualquier evaluación de capacidades del "modelo" debe remitirse al modelo subyacente (Gemini o DeepSeek), no a este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de aplicación (agente OpenManus sobre FastAPI/uvicorn), no un modelo con pesos propios |
| Parámetros totales | No disponible (no contiene pesos; la inferencia la realiza un modelo externo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo subyacente Gemini/DeepSeek) |
| Tipos de cuantización | No disponible (no aplica) |
| Idiomas soportados | No disponible en la información proporcionada; la interfaz y los comandos del agente aparecen parcialmente en vietnamita |
| Licencia | No disponible |
| Formato de pesos | No disponible (no contiene pesos; el artefacto es un Dockerfile y código de servidor) |

## Arquitectura y entrenamiento

El repositorio no define un modelo entrenado. Su arquitectura es la de una aplicación web: un servidor `uvicorn` que expone `server:app` en `0.0.0.0:8080`, con endpoint WebSocket `/ws/chat` tras autenticación por contraseña (`APP_PASSWORD`) y firma de cookies (`APP_SECRET`). El entrypoint del contenedor genera `config/config.toml` a partir de `GEMINI_API_KEY` y arranca el servidor con `--proxy-headers`. La persistencia se resuelve con SQLite en `/data/chat.db`, y el estado de la interfaz y de las extensiones se guarda en `/data/ui_draft` y `/data/ext_draft`.

El agente se apoya en el framework OpenManus y en un enrutador que decide entre chat rápido y modo agente según la petición (por ejemplo, peticiones de nuevas funciones, micrófono o voz van a modo agente con 25 pasos; las tareas de creación de sitios web reciben 35 pasos). Incluye herramientas propias: `render` (SVG/HTML a PNG), `ui_asset`, `ui_check` (validación de JavaScript en Chromium headless), `site_preview`, `env_info`, `browser` (Playwright headless), `temp_mail` (mail.tm con fallback a guerrillamail) y un mecanismo de automejora que edita borradores de UI y extensiones que el administrador aplica o revierte. No hay datos de entrenamiento, RLHF ni DPO porque no se entrena ningún modelo.

## Capacidades

- Chat conversacional multi-turno con historial persistente en SQLite y continuación de contexto en respuestas de seguimiento breves.
- Modo agente con razonamiento multi-paso (hasta 25 o 35 pasos según el tipo de tarea) para construir sitios web, extensiones y borradores de interfaz.
- Generación de sitios estáticos y PHP/WordPress en `/data/siteroot/sites/<name>/`, servidos públicamente con sandbox CSP.
- Ejecución de PHP 8.3 CLI con extensiones sqlite/pdo_sqlite, mbstring, xml, curl, gd y zip; WordPress sobre SQLite mediante el plugin oficial sqlite-database-integration y WP-CLI.
- Navegación web automatizada con Playwright headless (goto, click, fill, press, select, check, scroll, captura de pantalla).
- Correo temporal para flujos de registro o verificación.
- Carga de archivos de hasta 20 MB con arrastrar y soltar o pegar; las imágenes se envían a la visión de Gemini.
- Panel de administración `/admin` con chats, skills, archivos, correo, agentes, usuarios, claves y actualizaciones.
- Fallback automático de Gemini a DeepSeek ante errores, 429 o timeout, con insignia que indica el modelo que respondió.
- Automejora de la interfaz mediante borradores aplicables y reversibles por el administrador.
- Conciencia del entorno: resumen de host, SO, CPU, RAM, disco y binarios disponibles en el prompt de sistema.

## Casos de uso

- Asistente conversacional privado para un equipo pequeño: el despliegue con contraseña, cookies firmadas y secretos inyectados en el arranque permite ofrecer un chat interno sin exponer claves de API en el repositorio, con historial persistente en SQLite.
- Generación de sitios web sencillos por encargo: el modo agente crea sitios estáticos o PHP en `/data/siteroot/sites/`, los previsualiza con capturas de móvil y escritorio y los publica en `/sites/<name>/`, lo que sirve para prototipos y páginas de aterrizaje.
- Despliegue de WordPress ligero sin MySQL: la imagen incluye PHP 8.3 y WP-CLI con SQLite, adecuado para entornos con recursos muy limitados donde no se quiere mantener un servidor de base de datos.
- Automatización de tareas web con navegador: la herramienta `browser` sobre Playwright permite rellenar formularios, extraer texto de páginas y tomar capturas en flujos de verificación o scraping ligero.
- Pruebas de registro y verificación de cuentas: la herramienta `temp_mail` con mail.tm y fallback a guerrillamail facilita validar flujos de alta sin usar buzones reales.
- Iteración de interfaz asistida: el ciclo de borradores de UI con `ui_check`, mockups y botones de aplicar, revertir o descartar permite que un administrador valide cambios de interfaz generados por el agente antes de publicarlos.
- Despliegue de bajo coste en planes gratuitos: el diseño sin Playwright ni Chromium en la imagen base y el uso de SQLite mantienen el consumo cerca del techo de 512 MB de blitz.cloud, útil para demos y entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio no ejecuta inferencia local: el consumo de GPU depende del proveedor del modelo subyacente (Gemini o DeepSeek), no de esta imagen.
- Memoria del contenedor: el autor recomienda 512 MB reservados con ráfaga hasta 1,5 GB en blitz.cloud; el plan "small" por defecto resulta ajustado.
- Almacenamiento: reserva de 1 GB para la carpeta persistente `/data`.
- CPU: sin requisitos publicados; el proceso PHP en reposo consume unos 25 MB y alrededor de 50 MB tras servir páginas de WordPress.
- GPU recomendadas: no aplica para esta imagen; para el modelo subyacente, no disponible.
- Cabe en GPU de consumo: no aplica (no hay pesos que cargar).
- Opciones de despliegue: Docker o Podman con `--env-file` para los secretos, y despliegue gestionado en blitz.cloud apuntando al Dockerfile raíz.
- Latencia y throughput: no disponibles; el plan gratuito de blitz.cloud duerme la aplicación tras 15 minutos sin visitas de navegador y la despierta en unos 10 segundos, y los pings programáticos no la reactivan.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Modelo subyacente | Licencia | Despliegue |
|---|---|---|---|---|
| OpenManus Web Chat (este repositorio) | Aplicación web de agente empaquetada en Docker | Gemini `gemini-3.5-flash-lite` con fallback a `deepseek-chat` | No disponible | Docker, blitz.cloud |
| OpenManus (FoundationAgents) | Framework de agentes open source | Configurable por el usuario | No disponible en la información proporcionada | Local, según configuración |
| Interfaces de chat genéricas autoalojadas | Aplicación web de chat | Configurable | Variable según proyecto | Docker, VPS |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos, tokenizador ni arquitectura de red neuronal; evaluarlo como modelo carece de sentido.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de un despliegue productivo.
- Dependencia crítica de servicios externos: sin `GEMINI_API_KEY` válida el chat no funciona, y el fallback a DeepSeek requiere `DEEPSEEK_API_KEY`.
- El plan gratuito de blitz.cloud duerme la aplicación tras 15 minutos de inactividad y solo la despierta una visita de navegador, lo que rompe integraciones programáticas.
- El techo de 512 MB es ajustado; el propio autor advierte que el tamaño "small" por defecto queda justo y que Playwright y Chromium se excluyen de la imagen base por ese motivo.
- La documentación de cambios está parcialmente en vietnamita (comandos como "áp dụng", "khôi phục", "hủy", "tiếp tục"), lo que puede dificultar su uso a equipos no familiarizados con ese idioma.
- El agente puede instalar herramientas por sí mismo en `/data/bin` y `/data/pylib` y ejecutar comandos de shell, lo que amplía la superficie de ataque; el aislamiento depende de la configuración del contenedor.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin pipeline ni idiomas declarados, lo que indica ausencia de validación por parte de la comunidad.
- Riesgo de alucinación y sesgos: heredados del modelo subyacente (Gemini o DeepSeek), no documentados en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/giangopenmanus/openmanus-chat
- OpenManus (FoundationAgents) en GitHub: https://github.com/FoundationAgents/OpenManus
- Panel de despliegue blitz.cloud: https://dashboard.blitz.cloud
- API de DeepSeek: https://api.deepseek.com
