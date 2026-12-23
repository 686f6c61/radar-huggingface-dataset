# Aivibemaroc/aivibemaroc-ai-manager

## Resumen

Aivibemaroc/aivibemaroc-ai-manager es un repositorio publicado en Hugging Face por el usuario Aivibemaroc que, segun su model card, no contiene un modelo de lenguaje con pesos entrenados, sino una aplicacion Node.js completa: un agente autonomo de gestion de canales de YouTube orientado a musica marroqui (rai, chaabi, amazigh, covers y tendencias de Africa del Norte). El sistema integra la API de datos de YouTube v3, OAuth 2.0 de Google, una base de datos SQLite persistente, tareas programadas en segundo plano, generacion de informes diarios y semanales, notificaciones y un flujo de publicacion controlado por aprobaciones explicitas.

El proyecto se presenta como un sistema en produccion, no como una demo, con busqueda real de tendencias cada seis horas, monitorizacion de competidores, sincronizacion de analiticas cada cuatro horas y un paquete diario de oportunidades con puntuacion. Su relevancia radica en que ejemplifica un patron de agente aplicado (tool calling sobre APIs externas, planificacion de tareas y memoria persistente) construido sin dependencia obligatoria de un LLM: el sistema funciona con un generador de letras interno y solo usa OpenAI o Gemini de forma opcional.

No se dispone de informacion sobre arquitectura de red neuronal, numero de parametros, longitud de contexto ni licencia, ya que la model card describe exclusivamente el software del agente y no un checkpoint de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: aplicacion Node.js con agente basado en tareas programadas y APIs externas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (interfaz RTL por defecto, con conmutador a ingles), dariya marroqui y amazigh en la generacion de letras e informes |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de codigo fuente, no de pesos) |

## Arquitectura y entrenamiento

El sistema se organiza como un servidor Node.js (`server.js`) que expone una interfaz web en el puerto 4173 y ejecuta en paralelo un worker de agente en segundo plano (`src/agent/worker.js`). La capa de datos es SQLite (`src/db.js`) y almacena tendencias, competidores, oportunidades, tareas, informes y tokens cifrados. La capa de integracion externa se divide en `src/youtube/api.js` (YouTube Data API v3 con gestion de cuota y reintentos), `src/youtube/oauth.js` (Google OAuth 2.0 y YouTube Analytics API) y `src/youtube/upload.js` (subida de video con aprobaciones y comentarios).

El motor de decision (`src/engine/`) combina cinco modulos: investigacion de tendencias con calculo de velocidad de crecimiento a partir de capturas sucesivas reales, descubrimiento y seguimiento de competidores, generacion y ranking del paquete diario de oportunidades con memoria de 90 dias para evitar repeticiones, generacion creativa de prompts para Suno y letras en dariya o amazigh, y SEO con titulos, descripciones, hashtags, Shorts y calendario de publicacion. No se indica ningun proceso de entrenamiento, dataset ni ajuste por RLHF o DPO, porque el componente no es un modelo entrenado.

Las innovaciones tecnicas destacables son de ingenieria de sistemas: presupuesto diario de cuota de YouTube (por defecto 8.000 de las 10.000 unidades oficiales, con corte automatico antes del limite), reanudacion automatica de tareas tras reinicio del servidor, trazabilidad de cada dato con marca de origen (verificado por API, estimacion marcada o dato de demostracion) y limpieza automatica de prompts para impedir la imitacion de artistas por nombre.

## Capacidades

- Orquestacion de un agente autonomo con tareas programadas: investigacion de tendencias cada 6 horas, monitorizacion de competidores diaria a las 07:30, paquete de oportunidades a las 08:00, sincronizacion de analiticas cada 4 horas, informe diario a las 20:00, informe semanal los sabados a las 21:00 y comprobacion de alertas cada 2 horas.
- Integracion real con YouTube Data API v3 y YouTube Analytics API mediante OAuth 2.0, con gestion de cuota y reintentos.
- Busqueda geolocalizada de tendencias en Marruecos, Argelia y Africa del Norte, con medicion de velocidad de crecimiento de visualizaciones.
- Descubrimiento y seguimiento de los 20 canales competidores principales, con analisis de tasa de interaccion.
- Generacion de prompts para Suno, letras en dariya y amazigh y propuestas de distribucion.
- Generacion de metadatos SEO: titulos, descripciones, hashtags, formatos Shorts y calendario de publicacion.
- Publicacion controlada por lista de aprobacion y presupuesto diario; la publicacion automatica esta desactivada por defecto.
- Integracion opcional con OpenAI o Gemini para mejorar letras y respuestas a comentarios; el sistema funciona sin LLM.
- Notificaciones opcionales por bot de Telegram y por webhook generico.
- Interfaz web bilingue con arabe en RTL por defecto y conmutador a ingles.
- Memoria persistente de 90 dias para no repetir recomendaciones.

## Casos de uso

- Gestion operativa de un canal musical de YouTube: el agente ejecuta la investigacion de tendencias y la sincronizacion de analiticas de forma continua, de modo que el creador recibe cada manana un paquete priorizado de diez videos en tendencia, diez ideas de canciones y tres acciones marcadas como "producir ahora".
- Planificacion editorial semanal: el informe del sabado a las 21:00 resume que ha funcionado y que no, identifica estilos emergentes y propone el plan de la semana siguiente, lo que reduce el trabajo manual de analisis comparativo entre canales.
- Investigacion de mercado musical regional: la busqueda geolocalizada en Marruecos, Argelia y Africa del Norte con medicion de velocidad de visualizaciones permite detectar estilos en ascenso antes de que se saturen, usando datos reales de la API y no estimaciones.
- Generacion asistida de contenido: el modulo creativo produce prompts para Suno, letras en dariya o amazigh y propuestas de distribucion; si se configura una clave de OpenAI o Gemini, se pueden refinar las letras y redactar respuestas a comentarios.
- Automatizacion de publicacion con control humano: el flujo de subida exige lista de aprobacion y presupuesto diario, y la publicacion automatica permanece desactivada por defecto, lo que permite usarlo en produccion sin riesgo de publicar contenido no revisado.
- Monitorizacion competitiva continua: el seguimiento diario de los veinte canales principales con tasa de interaccion y deteccion de videos acelerados sirve para ajustar la estrategia de publicacion y el calendario de Shorts.
- Despliegue en infraestructura propia: el proyecto incluye Docker Compose, configuracion de PM2 para VPS y compatibilidad con Render o Railway, con persistencia de SQLite en un volumen dedicado, lo que facilita mantenerlo en ejecucion 24/7 con el servidor encendido o apagado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el sistema no ejecuta inferencia de un modelo de pesos en local. Si se activa la integracion opcional con OpenAI o Gemini, la inferencia ocurre en la nube del proveedor.
- CPU y memoria: no se especifican requisitos minimos en la documentacion; el componente es un servidor Node.js con SQLite, por lo que el consumo depende del volumen de datos y de la frecuencia de las tareas programadas.
- GPU: no requerida.
- Opciones de despliegue: Docker Compose (`docker compose up -d --build`), VPS con PM2 (`ecosystem.config.js`), o cualquier plataforma Node como Render o Railway con el comando `npm start` y un directorio `data/` persistente.
- Servicios externos obligatorios: clave de YouTube Data API v3 para la busqueda y credenciales de Google OAuth 2.0 para analiticas y publicacion.
- Latencia y throughput: no disponibles; dependen de la cuota diaria de la API de YouTube (10.000 unidades, con presupuesto configurable por defecto en 8.000 y coste de 100 unidades por busqueda).

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje y no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria (agentes de gestion de canales de YouTube con integracion de la API de YouTube y tareas programadas).

## Limitaciones y advertencias

- El repositorio no incluye un modelo de lenguaje con pesos: no debe evaluarse como un LLM ni usarse esperando capacidades de generacion de texto de proposito general.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- Dependencia critica de la cuota de YouTube Data API v3: 10.000 unidades diarias, con un coste de 100 unidades por busqueda; el sistema corta antes del limite oficial y reanuda despues, lo que puede retrasar tareas.
- Requiere credenciales de Google OAuth 2.0 y un URI de redireccion configurado con HTTPS para las funciones de analitica y publicacion.
- La publicacion automatica esta desactivada por defecto y exige lista de aprobacion y verificacion de derechos de autor; activarla sin revision humana introduce riesgo de publicar contenido no deseado.
- Las puntuaciones de SEO y de oportunidades son estimaciones algoritmicas marcadas como tales, no mediciones verificadas.
- Los datos de demostracion deben etiquetarse como tales y eliminarse antes de usar el sistema en produccion.
- La generacion de letras sin LLM externo depende de un generador interno nativo, con calidad inferior a la de un modelo de lenguaje grande; para resultados superiores hay que configurar OpenAI o Gemini.
- Riesgo de alucinacion en las respuestas a comentarios si se habilita la integracion con un LLM externo; la model card declara una regla de no invencion de estadisticas aplicada en el codigo, pero no detalla mecanismos de verificacion de texto generado.
- La interfaz y los informes estan orientados al arabe, el dariya y el amazigh; el soporte en castellano no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aivibemaroc/aivibemaroc-ai-manager
- Documentacion de configuracion de OAuth de Google incluida en el proyecto: `docs/GOOGLE_OAUTH_SETUP.md` (ruta interna del repositorio)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
