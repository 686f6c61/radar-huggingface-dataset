# Lalithambikaitraders/AI_project_Hunter

## Resumen

AI_project_Hunter es un repositorio publicado en Hugging Face por el usuario Lalithambikaitraders que, segun su model card, no contiene un modelo de aprendizaje automatico sino una aplicacion web personal de gestion de proyectos freelance. La aplicacion descubre oportunidades en plataformas permitidas, las puntua frente a las habilidades declaradas por el usuario, redacta propuestas y espera aprobacion explicita antes de enviar nada.

El proyecto esta construido con Next.js y SQLite en local, y utiliza Ollama como proveedor de IA principal con opcional de Claude como respaldo, sin conmutacion silenciosa. No se trata, por tanto, de un modelo con pesos, arquitectura o checkpoints publicados: la model card describe unicamente el software y su estado de desarrollo.

Es relevante para desarrolladores que busquen automatizar la busqueda y preparacion de propuestas freelance con control humano y ejecucion local sin coste. Sin embargo, al no existir artefactos de modelo, pesos, licencia declarada ni datos de entrenamiento, la ficha debe tratar la mayoria de especificaciones tecnicas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio describe una aplicacion web Next.js + SQLite, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El contenido del repositorio corresponde a una aplicacion web con frontend y backend en Next.js (probado con Node.js 24.x y npm 12.x), base de datos SQLite gestionada mediante Prisma y pruebas con Vitest y Playwright. La capa de IA se integra mediante Ollama de forma local, con Claude como respaldo opcional y sin cambio silencioso entre proveedores. La aplicacion se organiza en cuatro secciones: Project Finder, Proposals, Platform Connections y Settings.

No se aporta informacion sobre arquitectura de red neuronal, volumen de tokens de entrenamiento, composicion del dataset, tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas propias de un modelo. Tampoco se publican pesos ni checkpoints.

## Capacidades

- Descubrimiento de proyectos en fuentes permitidas, sin scraping detras de inicios de sesion, CAPTCHAs o muros de pago.
- Puntuacion de oportunidades frente a habilidades confirmadas explicitamente por el usuario.
- Gestion de estados de proyecto: bandas de puntuacion, estado de verificacion y estado de solicitud.
- Generacion de propuestas, edicion, aprobacion o rechazo y envio a Freelancer.com tras confirmacion explicita.
- Conexion cifrada a Freelancer.com y consulta de las capacidades permitidas por cada plataforma.
- Ejecucion local con SQLite y Next.js, con copias de seguridad verificadas y restauracion.
- Integracion con Ollama como motor de IA principal y Claude como alternativa opcional.
- Ejecucion programada de fuentes de descubrimiento mediante script y tareas del sistema.
- Soporte de PWA con service worker y pagina de respaldo sin conexion.

## Casos de uso

- Busqueda automatizada de proyectos freelance: el script de descubrimiento recorre fuentes configuradas y registra oportunidades en SQLite, lo que permite revisar un volumen mayor de proyectos sin navegacion manual.
- Filtrado por habilidades: la puntuacion compara cada oportunidad con las habilidades confirmadas por el usuario, reduciendo el ruido de propuestas irrelevantes.
- Redaccion asistida de propuestas: el modelo de IA local genera borradores que el usuario puede editar antes de aprobar, manteniendo el control editorial.
- Envio controlado en Freelancer.com: la aplicacion solo envia tras confirmacion explicita, lo que evita publicaciones accidentales en produccion.
- Auditoria y trazabilidad: el registro de auditoria y el estado de verificacion permiten reconstruir que se propuso y que se envio.
- Operacion sin coste de API: con Ollama en local y SQLite, el sistema funciona sin servicios de pago, adecuado para uso individual.
- Copias de seguridad y recuperacion: los scripts de backup y restore permiten mantener integridad de los datos en un entorno domestico o VPS pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se publican requisitos de VRAM porque el repositorio no distribuye pesos de modelo.
- Requisitos de software indicados: Node.js 20 o superior (probado en 24.x), npm 10 o superior (probado en 12.x), en Windows, macOS o Linux.
- La inferencia con IA local depende de Ollama; la VRAM necesaria vendra determinada por el modelo que el usuario cargue en Ollama, no por este repositorio.
- Opciones de despliegue descritas: ejecucion local con Next.js, despliegue en VPS o mediante Tailscale, y ejecucion programada con el Programador de tareas de Windows o cron.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo de lenguaje propio, por lo que no es comparable con modelos de la misma categoria en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo entrenado; cualquier evaluacion como modelo de IA carece de sentido.
- No se declara licencia, lo que impide determinar condiciones de uso comercial o redistribucion.
- No se declaran idiomas soportados ni parametros tecnicos del supuesto modelo.
- La aplicacion depende de plataformas externas y de sus condiciones de uso; el descubrimiento solo funciona en fuentes permitidas.
- El envio de propuestas requiere confirmacion humana; automatizarlo sin revision puede incumplir terminos de las plataformas.
- El estado del proyecto indica fases 5 y 6 (pruebas y validacion final) aun planificadas, por lo que puede haber inestabilidad en produccion.
- El uso de Ollama implica que la calidad de las propuestas dependera del modelo local elegido por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Lalithambikaitraders/AI_project_Hunter
- Documentacion interna citada en la model card: docs/architecture/overview.md, docs/architecture/database.md, docs/architecture/security.md, docs/setup/installation.md, docs/setup/deployment.md, docs/setup/environment.md, docs/testing.md, docs/AUDIT.md, docs/integrations/matrix.md (rutas relativas dentro del repositorio)
- No se han encontrado papers, blogs, demos ni repositorios externos en la informacion disponible.
