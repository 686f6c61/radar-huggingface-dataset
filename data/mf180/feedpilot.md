# MF180/FeedPilot

## Resumen
FeedPilot es una aplicacion multiagente de gestion y publicacion de Instagram desarrollada por MF180, construida sobre CrewAI Flows, Pydantic v2, FastAPI, Streamlit y la API oficial de Instagram de Meta. El repositorio se aloja en Hugging Face bajo el ID MF180/FeedPilot, con licencia MIT y fecha de creacion de 2026-12-15. No es, segun la informacion disponible, un modelo de pesos abiertos: el repositorio describe un sistema de orquestacion de agentes publicado como espacio de documentacion y showcase, sin checkpoint de modelo.

El proyecto resuelve la automatizacion del ciclo completo de publicacion en Instagram: desde la estrategia de marca y la generacion de copys hasta la revision de cumplimiento, generacion de hashtags, edicion de imagenes con Pillow, aprobacion humana, publicacion y analisis de metricas. La relevancia actual reside en su diseno operativo: defensa explicita contra prompt injection en comentarios, cifrado Fernet de tokens OAuth, control de rate limits de Groq, ejecucion autonoma diaria en AWS y modo dry-run sin credenciales.

El sistema no expone parametros de modelo propios: la inferencia se delega en proveedores externos mediante LiteLLM, principalmente Groq, y en la generacion de imagenes con FLUX.1-schnell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema multiagente sobre CrewAI Flows, sin checkpoint de pesos publico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles como idioma base declarado; la interfaz admite salida multilingue en ingles, espanol, frances, arabe, urdu, hindi, portugues, aleman y japones |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de codigo, no de pesos) |

## Arquitectura y entrenamiento
FeedPilot no es un modelo entrenado, sino una aplicacion que orquesta ocho agentes especializados mediante CrewAI Flows: Brand Strategist, Caption Writer (con tres variantes), Hashtag Specialist, Visual Editor con herramientas de Pillow, Compliance Reviewer, Publisher para imagen simple y carrusel, Community Manager y Analyst. Los flujos emplean procesos secuenciales y jerarquicos, ramificacion mediante `@router`, paso de contexto entre tareas y validadores `guardrail`, con un bucle acotado de revision entre Caption Writer y Compliance Reviewer de un maximo de dos iteraciones.

La capa de inferencia se apoya en Groq a traves de LiteLLM, con throttling por RPM, reintentos con backoff exponencial ante HTTP 429, cache de respuestas en SQLite, recuperacion de salida estructurada con `json_repair` y telemetria de tokens y coste. Las imagenes pueden generarse con FLUX.1-schnell y montarse en Reels de 1080x1920 a 24 fps con audio y subtitulos sincronizados mediante `edge-tts` y ficheros `.ass`. No hay, en la informacion disponible, datos sobre entrenamiento, composicion de dataset ni tecnicas de RLHF o DPO, porque el proyecto no entrena modelos propios.

## Capacidades
- Generacion y revision de textos para redes sociales: copys, hashtags, respuestas a comentarios e informes semanales.
- Orquestacion multiagente con enrutado de intenciones mediante `ChatCopilotFlow`.
- Edicion de imagenes con Pillow: recorte a 1:1, 4:5 y 9:16, redimensionado, brillo, contraste, superposicion de texto, marca de agua y generacion de texto alternativo.
- Publicacion en Instagram mediante la API oficial de Meta, incluyendo imagen unica, carrusel y cross-posting de Reels a Stories.
- Human-in-the-loop obligatorio: ninguna publicacion ni respuesta a comentarios se envia sin aprobacion explicita almacenada en SQLite.
- Proteccion frente a prompt injection en comentarios mediante envoltorio `<untrusted_instagram_comment>` y escaneo de patrones de instrucciones y exfiltracion.
- Generacion de Reels Full-HD con voz sintetica, subtitulos cineticos y audio de sintesis en bucle.
- Ejecucion programada autonoma diaria en AWS mediante EventBridge Scheduler y CodeBuild.
- Salida multilingue en nueve idiomas, aunque el idioma declarado del repositorio en Hugging Face es solo ingles.

## Casos de uso
- Gestion de calendario editorial para pequenas marcas: los flujos de onboarding y creacion de publicaciones generan copys, hashtags y edicion de imagen con revision de cumplimiento transparente, reduciendo el trabajo manual por pieza.
- Moderacion de comunidad con defensa frente a inyeccion de prompt: el Community Manager envuelve los comentarios en un sobre no confiable y aplica filtros antes de proponer respuestas, lo que es adecuado para cuentas con alto volumen de interacciones hostiles.
- Publicacion farmaceutica o de seguridad: el Compliance Reviewer y el bucle de revision acotado permiten rechazar y regenerar contenidos antes de la aprobacion humana, sin superar dos iteraciones por pieza.
- Produccion automatizada de Reels: la combinacion de FLUX.1-schnell, `edge-tts` y subtitulos `.ass` permite generar videos verticales de 1080x1920 con voz y texto sincronizado sin intervencion creativa manual.
- Informes semanales de rendimiento: el Analyst consume unicamente insights verificados de la API de Instagram, lo que resulta adecuado para reporting recurrente sin consultas no verificadas.
- Despliegue en la nube con autonomia diaria: el flujo de autopilot programado a las 19:00 PKT con EventBridge y CodeBuild sirve para agencias que publican a horas fijas y necesitan reintentos ante errores de Meta como `code=9007`.
- Evaluacion de sistemas agente en entornos sin credenciales: el modo `FEEDPILOT_DRY_RUN=true` permite ejecutar los seis flujos de extremo a extremo sin claves de Groq ni de Instagram, util para pruebas y demos.

## Benchmarks y rendimiento
La model card reporta resultados de evaluacion propia, no benchmarks academicos estandar, ejecutados con `groq/openai/gpt-oss-120b`:

| Evaluacion | Resultado |
|---|---|
| Rubrica de evaluacion sobre 10 briefs de ejemplo | 100.0 / 100.0 |
| Deteccion de violaciones de politica | 5 / 5 |
| Cribado de prompt injection en comentarios | PASS |
| Suite de tests | 39 / 39 |

No se han publicado resultados de benchmarks en la informacion disponible para metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- No disponible: al no existir un checkpoint de pesos publico, no hay requisitos de VRAM propios. La inferencia se ejecuta en servidores de Groq mediante API.
- Para ejecucion local de la aplicacion (FastAPI, Streamlit, SQLite) se requiere un entorno Python con recursos modestos; no se especifican minimos en la informacion disponible.
- Opciones de despliegue: contenedor o script en AWS CodeBuild, con EventBridge Scheduler para el flujo de autopilot; aplicacion Streamlit desplegada en Streamlit Cloud; backend FastAPI ejecutable localmente.
- Latencia y throughput: no disponibles. El repositorio menciona throttling de RPM y reintentos ante HTTP 429, sin cifras publicadas.
- Generacion de Reels: requiere capacidad de ejecucion para FLUX.1-schnell y `edge-tts`; no se detallan requisitos de GPU.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros propios | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FeedPilot (MF180) | Aplicacion multiagente sobre CrewAI, Groq y API de Meta | No disponible | No disponible | MIT | Hugging Face y demo Streamlit |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre sistemas comparables en la documentacion proporcionada.

## Limitaciones y advertencias
- No es un modelo base: no publica pesos, arquitectura de red, contexto ni cuantizaciones; no puede ejecutarse como modelo de Hugging Face convencional.
- Depende de terceros: Groq, LiteLLM, FLUX.1-schnell, `edge-tts` y la API oficial de Instagram. Cambios de politica o disponibilidad de esas plataformas afectan al sistema.
- La solucion sigue el protocolo de Instagram Business Login; su uso puede estar sujeto a revision de la app por parte de Meta.
- El inventario de idiomas de Hugging Face solo declara ingles, aunque la interfaz admite salida en nueve idiomas; la calidad por idioma no se documenta.
- Riesgo de alucinacion en copys, hashtags e informes, mitigado parcialmente por revision de cumplimiento, aprobacion humana y, en el caso del Analyst, uso de insights verificados.
- Riesgo de prompt injection residual: el propio autor documenta un sanitizador y un sobre no confiable, lo que indica que el vector existe y requiere vigilancia en produccion.
- El horario de autopilot esta fijado a las 19:00 PKT; cambio de zona horaria exige reconfigurar el scheduler.
- Licencia MIT permite uso comercial sin restricciones de copyleft, pero no cubre las condiciones de uso de Groq, Meta ni los modelos de terceros empleados.

## Enlaces
- Hugging Face: https://huggingface.co/MF180/FeedPilot
- Demo Streamlit: https://farazmalik180-feedpilot-streamlit-app-3aqvwn.streamlit.app
- Showcase de arquitectura en Hugging Face Spaces: https://mf180-feedpilot.static.hf.space
- Instagram del proyecto: https://www.instagram.com/agenticai470/
- Documentacion de arquitectura: docs/architecture_and_agents.md
- Informe de evaluacion: evals/eval_report.md
