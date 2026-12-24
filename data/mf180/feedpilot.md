# MF180/FeedPilot

## Resumen
FeedPilot es un proyecto de orquestacion multi-agente para la gestion de una cuenta de Instagram de creador o negocio, publicado por el autor MF180 en Hugging Face. No se trata de un modelo de lenguaje con pesos propios, sino de una aplicacion que combina CrewAI Flows, contratos Pydantic v2, un backend FastAPI, una interfaz Streamlit y la API oficial de Instagram (Business Login for Instagram). La inferencia se delega en modelos de Groq a traves de LiteLLM, con control de tasa RPM, reintentos con backoff exponencial ante HTTP 429 y cache de respuestas en SQLite.

El sistema define ocho agentes especializados (estratega de marca, redactor de captions, especialista en hashtags, editor visual con Pillow, revisor de cumplimiento, publicador, community manager y analista) repartidos en seis pipelines de Flows, con bucles acotados de revision, validadores de tarea y aprobacion humana obligatoria antes de publicar o responder comentarios. Su relevancia actual es de caracter practico: sirve como referencia reproducible de orquestacion multi-agente con controles de seguridad (defensa frente a inyeccion de prompts, cifrado Fernet de tokens OAuth, publicacion idempotente) y modo dry-run sin credenciales.

Al no incluir pesos ni arquitectura de red neuronal propia, los campos de arquitectura, parametros, contexto y cuantizacion de la ficha no son aplicables y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de pesos: aplicacion multi-agente sobre CrewAI Flows con inferencia externalizada en Groq via LiteLLM) |
| Parametros totales | No disponible |
| Parametros activos | no disponible |
| Longitud de contexto | No disponible (depende del modelo Groq seleccionado en tiempo de ejecucion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (idioma declarado en la ficha); la interfaz admite salida en ingles, espanol, frances, arabe, urdu, hindi, portugues, aleman y japones |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene codigo Python, sin archivos de pesos) |

## Arquitectura y entrenamiento
FeedPilot no entrena ningun modelo. Su arquitectura es de orquestacion: un backend FastAPI expone una API REST consumida por una UI Streamlit, persiste estado en SQLite mediante SQLAlchemy (publicaciones, comentarios, perfiles y trazas) y ejecuta seis CrewAI Flows: ChatCopilot (enrutado por intencion con `@router`), Onboarding, CreatePost (proceso secuencial con bucle de revision entre Caption Writer y Compliance Reviewer limitado a dos iteraciones), ApprovePublish (puerta de aprobacion humana con idempotencia), Engage (proceso jerarquico con saneado de comentarios) y WeeklyReport (solo con insights verificados de Instagram).

El proveedor de LLM envuelve Groq con LiteLLM e incorpora limitacion de peticiones por minuto, backoff exponencial en errores 429, cache de respuestas en SQLite y telemetria de tokens y coste estimado por paso. Los comentarios entrantes se envuelven en sobres `<untrusted_instagram_comment>` y se analizan en busca de intentos de sobrescritura de instrucciones, exfiltracion de secretos y disparadores legales o sensibles. Los tokens OAuth se cifran en reposo con Fernet y los registros JSON redactan secretos, correlacionados mediante `X-Request-ID`. La recuperacion de salidas estructuradas se apoya en `json_repair`. No se documenta ningun proceso de entrenamiento, ajuste fino ni RLHF/DPO, ya que el comportamiento depende integramente del modelo Groq configurado.

## Capacidades
- Generacion de texto para captions con tres variantes, propuestas de marca y respuestas a comentarios, mediante llamadas a modelos Groq.
- Edicion de imagen con Pillow: recorte a proporciones 1:1, 4:5 y 9:16, redimensionado, ajuste de brillo y contraste, superposicion de texto, marca de agua y generacion de texto alternativo.
- Publicacion en Instagram de imagen unica y carrusel mediante la API oficial en `graph.instagram.com`.
- Gestion de comunidad sobre comentarios, con saneado previo de inyeccion de prompts y aprobacion humana antes de enviar respuestas.
- Informes semanales construidos unicamente con insights verificados de la API de Instagram.
- Orquestacion multi-agente con procesos secuenciales y jerarquicos, ramificacion por intencion, paso de contexto entre tareas y validadores de guardrail.
- Aprobacion humana en el bucle (HITL) persistida en SQLite para publicaciones y respuestas.
- Salida multilingue configurable en nueve idiomas mediante la interfaz.
- Modo dry-run completo sin credenciales de Groq ni de Instagram, y modo hibrido con inferencia real y publicacion simulada.
- Trazado de ejecuciones y telemetria de tokens y coste por paso en la interfaz.

## Casos de uso
- Planificacion de contenido para un creador individual: el flow de Onboarding ejecuta al estratega de marca para definir tono, nicho y calendario, y el usuario parte de una propuesta estructurada en lugar de una hoja en blanco.
- Redaccion de captions con control de cumplimiento: CreatePost alterna Caption Writer y Compliance Reviewer hasta dos veces, lo que reduce el riesgo de publicar textos con afirmaciones problematicas antes de llegar al editor.
- Preparacion de imagenes para feed y reels: el editor visual recorta y ajusta la imagen a 1:1, 4:5 o 9:16, anade texto y marca de agua y genera el texto alternativo sin salir del flujo.
- Atencion de comentarios con revision humana: Engage clasifica y redacta respuestas, pero ninguna se envia sin aprobacion explicita, lo que encaja en cuentas de negocio con riesgo reputacional.
- Auditoria de rendimiento semanal: WeeklyReport consume solo insights verificados de la API y produce un resumen con metricas reales, evitando estimaciones inventadas.
- Demostracion de arquitecturas multi-agente en docencia o evaluacion tecnica: el modo dry-run ejecuta los seis pipelines sin credenciales, lo que permite probar el diseno sin coste de API ni acceso a Instagram.
- Integracion en un backend propio: la API FastAPI expone endpoints para chat, perfil de workspace, medios y callback OAuth, de modo que la logica puede consumirse desde otra interfaz distinta de Streamlit.

## Benchmarks y rendimiento
El proyecto incluye un directorio `evals/` con una rubrica de calidad sobre diez briefs y un benchmark de violaciones de politica, pero no se han publicado resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible. El proyecto no ejecuta inferencia local; el calculo se realiza en la infraestructura de Groq.
- GPU: no requerida en el host. Solo se necesita CPU para FastAPI, Streamlit y SQLite.
- Despliegue: Docker Compose con un comando (`docker compose up --build`), blueprint `render.yaml` para Render y despliegue directo en Streamlit Community Cloud.
- Almacenamiento de medios: servidor local expuesto por tunel HTTPS (ngrok o cloudflared) o almacenamiento de objetos compatible con S3 via boto3.
- Latencia y throughput: no disponibles. Dependen del modelo Groq elegido, del limite de peticiones por minuto configurado y de la cache de respuestas en SQLite.
- Aprovisionamiento minimo: una clave `GROQ_API_KEY` para inferencia real y credenciales de la API de Instagram para publicacion en vivo; ninguna de las dos es necesaria en modo dry-run.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FeedPilot (MF180) | Aplicacion multi-agente sobre CrewAI Flows con LLM externo | no disponible | no disponible | No disponible | MIT | Repositorio y demo en Hugging Face y Streamlit |
| Orquestadores multi-agente genericos (frameworks) | Libreria de orquestacion | no aplica | no aplica | no disponible | Variable | no disponible |
| Bots de gestion de redes sociales propietarios | SaaS cerrado | no disponible | no disponible | no disponible | Propietaria | Comercial |

No se dispone de datos de benchmarks ni de proyectos comparables directamente medibles en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo base: no se puede evaluar con metricas de MMLU, HumanEval o GSM8K, y su calidad depende por completo del modelo Groq seleccionado y del enrutado de prompts.
- Sesgos: no hay informacion sobre evaluacion de sesgos; los sesgos del modelo subyacente de Groq se trasladaran a captions y respuestas a comentarios.
- Riesgo de alucinacion: afecta a captions, hashtags y respuestas; el revisor de cumplimiento y la aprobacion humana mitigan pero no eliminan el riesgo.
- La defensa frente a inyeccion de prompts se basa en envoltorios de texto y escaneo de patrones, con lo que puede eludirse con tecnicas de ofuscacion no cubiertas.
- Ambito funcional limitado a una unica cuenta de creador o negocio y a las capacidades permitidas por la API oficial de Instagram con Standard Access.
- La salida multilingue esta documentada para la interfaz, pero el idioma de la ficha en Hugging Face es unicamente ingles; no hay evaluacion publicada de calidad por idioma.
- Restricciones operativas: las cuotas y el limite de peticiones por minuto de Groq condicionan el throughput; el uso en produccion exige gestionar las claves `FEEDPILOT_ENCRYPTION_KEY` y los secretos OAuth.
- Licencia MIT: permite uso comercial y modificacion, pero no incluye garantias de idoneidad ni soporte del autor.
- El repositorio figura con 0 descargas y 0 valoraciones en el momento de redactar esta ficha, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces
- Hugging Face: https://huggingface.co/MF180/FeedPilot
- Space del proyecto: https://huggingface.co/spaces/MF180/FeedPilot
- Showcase estatico: https://mf180-feedpilot.static.hf.space
- Aplicacion Streamlit en vivo: https://farazmalik180-feedpilot-streamlit-app-3aqvwn.streamlit.app
- Despliegue directo en Streamlit Community Cloud: https://share.streamlit.io/deploy?repository=farazmalik180/FeedPilot&branch=main&mainModule=streamlit_app.py
- API oficial de Instagram (Business Login for Instagram): https://graph.instagram.com
