# kietlaptrinh/wordpress-woocommerce-docker-redis-ai-recommender

## Resumen

El recurso publicado bajo el ID `kietlaptrinh/wordpress-woocommerce-docker-redis-ai-recommender` en Hugging Face no es un modelo de inteligencia artificial, sino un repositorio de documentacion tecnica (en vietnamita) que describe como desplegar una tienda WordPress + WooCommerce con Docker Compose, MariaDB 10.11, Redis 7 como object cache y un endpoint REST propio (`store-ai/v1/recommend`) que delega las recomendaciones de producto en un microservicio externo basado en Python (FastAPI + Sentence-Transformers).

El documento cubre la estructura de directorios del proyecto, un `docker-compose.yml` completo con cuatro servicios, un mu-plugin PHP que cachea las respuestas del servicio AI en Redis durante 1800 segundos con timeout de 2,5 s y fallback vacio, y una seccion de errores frecuentes (bucles de redireccion tras reverse proxy, limites de subida de archivos y activacion del plugin Redis Object Cache).

Su relevancia es limitada para el ecosistema de modelos: no contiene pesos, tokenizador, configuracion de arquitectura ni resultados de evaluacion. Se trata de material de integracion de infraestructura que menciona de forma generica el uso de Sentence-Transformers para embeddings, sin especificar que modelo concreto se emplea en el microservicio de recomendacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es documentacion de despliegue WordPress/WooCommerce con Docker) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no incluye pesos; solo `docker-compose.yml`, `.env.example`, `php/uploads.ini` y `wp-content/mu-plugins/ai-recommender-endpoint.php`) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: no existe un modelo entrenado en este repositorio. La "arquitectura" descrita es la de un stack de despliegue compuesto por cuatro servicios en Docker Compose: `mariadb:10.11` con healthcheck `healthcheck.sh --connect --innodb_initialized`, `redis:7-alpine` configurado con `--maxmemory 256mb --maxmemory-policy allkeys-lru`, `wordpress:6.7-php8.2-apache` expuesto en el puerto 8080 y un microservicio AI externo (FastAPI/Sentence-Transformers) accesible en `http://host.docker.internal:8001`.

La integracion se realiza mediante un Must-Use Plugin que registra la ruta REST `store-ai/v1/recommend/(?P<product_id>\d+)`, consulta primero `wp_cache_get` sobre el grupo `store_ai`, llama al servicio AI con `wp_remote_get` y timeout de 2,5 segundos, y en caso de error o codigo distinto de 200 devuelve un array vacio con `source: fallback`. Las respuestas correctas se almacenan en Redis con TTL de 1800 segundos. No hay datos de entrenamiento, dataset, RLHF/DPO ni innovaciones de modelado porque no hay modelo.

## Capacidades

- Documentar un `docker-compose.yml` funcional con MariaDB 10.11, Redis 7 y WordPress 6.7 sobre PHP 8.2.
- Proporcionar un mu-plugin PHP que expone un endpoint REST de recomendaciones de producto con cache en Redis y fallback tolerante a fallos.
- Describir la configuracion de Redis como object cache de WordPress mediante las constantes `WP_REDIS_HOST`, `WP_REDIS_PORT` y `WP_CACHE`.
- Recoger errores frecuentes de WordPress en Docker: `ERR_TOO_MANY_REDIRECTS` tras reverse proxy (manejo de `HTTP_X_FORWARDED_PROTO`), limites de subida superiores a 2 MB (`upload_max_filesize = 64M`, `post_max_size = 64M`, `memory_limit = 256M`) y activacion manual del plugin Redis Object Cache.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues propias: el servicio AI de recomendacion se menciona de forma generica sin identificar el modelo que lo alimenta.

## Casos de uso

- Prototipado de tiendas WooCommerce en entornos academicos: el repositorio sirve como plantilla reproducible de `docker-compose.yml` para que varios miembros de un equipo levanten el mismo stack sin depender de XAMPP o Laragon.
- Demostracion de recomendaciones de producto con cache: el mu-plugin delega en un microservicio FastAPI y cachea durante 30 minutos las respuestas en Redis, de modo que la pagina de producto no se bloquea si el servicio AI falla.
- Reduccion de latencia en WooCommerce con catalogos de miles de referencias: la configuracion de Redis con politica `allkeys-lru` y 256 MB de memoria maxima evita el crecimiento descontrolado de transients.
- Integracion de embeddings sin tocar el nucleo de WordPress: el patron de mu-plugin mantiene la logica AI separada del tema y sobrevive a cambios de plantilla.
- Guia de resolucion de incidencias en despliegues detras de Nginx o Cloudflare Tunnel: la seccion de errores documenta el ajuste de `$_SERVER['HTTPS'] = 'on'` y los limites de subida de PHP.
- Punto de partida para un pipeline de recomendacion basado en Sentence-Transformers: aunque el modelo concreto no se identifica, el contrato HTTP (`GET /recommend?product_id=...` con respuesta `{"items": [...]}`) queda definido y es reutilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable ni cifras de MMLU, HumanEval, GSM8K u otras. Los unicos parametros numericos presentes son de infraestructura: `--maxmemory 256mb` en Redis, TTL de cache de 1800 s, timeout de 2,5 s en la llamada al servicio AI, y limites de PHP de 64 MB para subida y 256 MB de memoria.

## Requisitos de hardware

- No hay requisitos derivados de un modelo: no existen pesos que cargar en VRAM.
- El stack completo (MariaDB 10.11, Redis 7 con 256 MB maximo, WordPress 6.7 sobre PHP 8.2 Apache) se ejecuta en un host con Docker Compose y puede correr en un portatil o en una instancia pequena; no se especifican minimos de CPU, RAM o disco en la documentacion.
- El microservicio AI externo (FastAPI/Sentence-Transformers) se ejecuta fuera de los contenedores descritos, en el puerto 8001 del host; sus requisitos de GPU o VRAM no se detallan.
- Opciones de despliegue: Docker Compose con las imagenes `mariadb:10.11`, `redis:7-alpine` y `wordpress:6.7-php8.2-apache`.
- Latencia y throughput: no disponibles. El unico dato de diseno es el limite de 2,5 segundos antes de caer al fallback vacio.

## Comparativa con modelos similares

No disponible. El recurso no es un modelo de lenguaje, por lo que no hay comparacion significativa en parametros, contexto, rendimiento ni licencia frente a modelos de la misma categoria. Como alternativas funcionales a nivel de infraestructura de recomendacion en WooCommerce, la propia documentacion no cita proyectos concretos mas alla de Sentence-Transformers como tecnologia generica del microservicio.

## Limitaciones y advertencias

- No es un modelo: el ID de Hugging Face corresponde a documentacion de despliegue, por lo que no debe tratarse como material de evaluacion de IA.
- La licencia no esta declarada en la ficha de Hugging Face; no debe asumirse uso comercial libre sin contactar con el autor.
- El contenido esta redactado en vietnamita y contiene enlaces promocionales a un servicio de diseno web de terceros (`codesinhvien.vn`), por lo que conviene tratarlo con cautela como fuente tecnica.
- La documentacion esta truncada en la ultima seccion ("Quen bat Redis Object Cache...") y no presenta el archivo completo.
- El contrato del microservicio AI (`GET /recommend?product_id=...`) no especifica formato de respuesta detallado ni versionado, y el modelo de embeddings usado no se identifica.
- El uso de `permission_callback => '__return_true'` expone el endpoint REST sin autenticacion; en produccion seria necesario anadir control de acceso y limitacion de tasa.
- La imagen `wordpress:6.7-php8.2-apache` fija versiones concretas que quedaran obsoletas; no se documenta politica de actualizaciones ni parches de seguridad.
- No hay pruebas, tests ni datos de carga que respalden las afirmaciones de rendimiento del cache.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/kietlaptrinh/wordpress-woocommerce-docker-redis-ai-recommender
- Enlace promocional citado en la model card: https://codesinhvien.vn/dich-vu-sinh-vien/thiet-ke-web-wordpress-sinh-vien/
- No se han encontrado otros enlaces (papers, repositorios de codigo, demos) en la informacion disponible.
