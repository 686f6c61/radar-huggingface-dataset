# 326X/show-what-ive-app

## Resumen

Show What I'VE (identificador `326X/show-what-ive-app` en Hugging Face) no es un modelo de pesos, sino el repositorio de una aplicación web empaquetada en Docker, construida con FastAPI en el backend y con arquitectura PWA (Progressive Web App) en el cliente. Según la model card, se trata de un estudio personal de vocabulario y comprensión auditiva de coreano ("Korean Vocabulary & Listening Studio"). Es decir, el repositorio publica el código y la configuración de la aplicación, no un checkpoint entrenado.

Los datos y secretos de usuario se suministran exclusivamente a través de variables de entorno y se sincronizan de forma privada segun la model card, lo que indica un diseño pensado para despliegue propio (self-hosting) en un contenedor Docker, evitando almacenar credenciales en el repositorio. El repositorio no proporciona información sobre el motor de IA subyacente, su arquitectura, parámetros o licencia.

Su relevancia es limitada desde el punto de vista de evaluación de modelos: no hay pesos descargables, no hay pipeline declarado y no se documentan capacidades de inferencia. Se trata, por tanto, de un artefacto de desarrollo aplicado que puede servir como ejemplo de empaquetado Docker de una PWA de estudio de idiomas, pero no como modelo evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de pesos; aplicacion FastAPI + PWA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (aplicacion orientada al estudio de coreano) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de aplicacion en Docker; no se publican pesos) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo entrenado, sino una aplicación web de dos componentes. El backend se implementa con FastAPI (framework Python para APIs HTTP) y se distribuye en un contenedor Docker, lo que permite desplegarla en cualquier entorno con Docker sin instalar dependencias manualmente. El cliente es una PWA, es decir, una aplicación web que puede instalarse en el dispositivo, cachear recursos y funcionar de forma parcialmente offline según la implementación del service worker (no detallada en la información disponible).

La configuración sensible (claves de API y datos del usuario) se inyecta mediante variables de entorno y se sincroniza de forma privada, lo que separa los secretos del código fuente. No se documentan en la model card los datos de entrenamiento, el motor de IA que pueda consumir la aplicación, ni procesos de alineación como RLHF o DPO, ya que el repositorio no publica un modelo de lenguaje propio.

## Capacidades

- Interfaz web con soporte PWA para estudio de vocabulario y comprensión auditiva de coreano.
- Backend HTTP basado en FastAPI, desplegable en contenedor Docker.
- Gestión de secretos y datos mediante variables de entorno con sincronización privada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento (etiquetas think), al no tratarse de un modelo de pesos.

## Casos de uso

- Autoaprendizaje de coreano: la aplicación puede ejecutarse en un portátil o mini-PC mediante Docker y usarse como cliente personal para repasar vocabulario y práctica auditiva, sin depender de servicios de terceros si las claves se configuran localmente.
- Despliegue en un servidor propio o NAS: al estar empaquetada en Docker y separar los secretos en variables de entorno, puede alojarse en un homelab con acceso protegido y sincronizar los datos del usuario de forma privada.
- Plantilla para desarrolladores: su combinación de FastAPI y PWA sirve como referencia de estructura para aplicaciones de aprendizaje de idiomas con backend propio y frontend instalable.
- Prototipo de estudio de idiomas offline: al ser una PWA, el servicio worker (si está implementado) puede cachear recursos estáticos y vocabulario para consultas sin conexión en movilidad.
- Base para integración de un LLM externo: el backend FastAPI permite conectar una API de modelos de lenguaje mediante variables de entorno para generar ejercicios o corregir respuestas, aunque esa integración no se describe en la información disponible.
- Tutorial de Dockerización: los Dockerfiles y la configuración de FastAPI sirven como ejemplo reproducible de empaquetado de aplicaciones Python con secretos externalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no publicarse un modelo de pesos ni métricas de evaluación, no existen resultados comparables de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM para inferencia: no aplica, pues no se publica modelo de pesos en el repositorio.
- GPU recomendadas: no aplica para la aplicación; solo sería necesaria una GPU si se conecta a un modelo de lenguaje externo, lo que no está documentado.
- Ejecución en GPU de consumo: no aplica al componente de aplicación; requeriría una API de modelos aparte.
- Opciones de despliegue: Docker (principal mecanismo documentado en la model card); servidor ASGI con Uvicorn para FastAPI (no confirmado en la información disponible); PWA instalable en navegadores compatibles.
- Latencia y throughput: no disponibles; al no tratarse de un modelo, no hay cifras de inferencia.

## Comparativa con modelos similares

| Característica | Show What I'VE (326X) | Modelo de pesos típico en Hugging Face | Aplicación de estudio de idiomas open source |
|---|---|---|---|
| Tipo de artefacto | Aplicación FastAPI + PWA en Docker | Checkpoint o safetensors/GGUF | Repositorio de código (cliente o servidor) |
| Parámetros | no disponible (no es modelo) | Habitualmente publicados | no disponible |
| Licencia | no disponible | Habitualmente declarada | no disponible |
| Descargas / likes | 0 / 0 | Variables | Variables |
| Uso directo en producción | Requiere claves y configuración | Requiere infraestructura de inferencia | Requiere claves y configuración |
| Evaluación de capacidades | no disponible | Benchmarks publicados | no disponible |

No se dispone de datos para identificar aplicaciones comparables concretas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no se pueden evaluar capacidades de generación, razonamiento o multilingüismo, y no se publican pesos descargables.
- La licencia no está declarada en el repositorio, por lo que no se garantiza el uso comercial ni la redistribución sin contacto previo con el autor.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de revisión externa y de mantenimiento verificable.
- La model card menciona sincronización privada de datos y secretos mediante variables de entorno, pero no detalla el mecanismo, la seguridad del canal ni las medidas de cifrado; en producción habría que auditar cómo se almacenan y transmiten las claves.
- No se documentan los idiomas soportados más allá de la referencia al estudio de coreano; la interfaz podría tener alcance distinto, no disponible.
- No hay fecha ni información de integración con modelos de IA concretos, por lo que no se puede garantizar el comportamiento si se conecta a un LLM externo ni el coste asociado.
- La página de la ficha de Hugging Face no muestra pipeline ni etiquetas de idioma; los filtros y recomendaciones automáticos de la plataforma no serán útiles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/326X/show-what-ive-app
- Resultado web aparecido en la búsqueda sobre NFT invisibles (no relacionado con el repositorio): https://nftnewstoday.com/2026/05/01/invisible-nfts-explained-hidden-metadata-secret-nfts-reveal-mechanics
- Artículo de ayuda de OpenSea sobre imágenes pre-reveal (no relacionado con el repositorio): https://support.opensea.io/en/articles/9626763-what-is-a-pre-reveal-image
