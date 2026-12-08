# hurghada-directory/hurghada-directory

## Resumen

El repositorio `hurghada-directory/hurghada-directory` alojado en Hugging Face no contiene un modelo de inteligencia artificial, sino el código fuente de una plataforma web de directorio de negocios y servicios locales para la ciudad egipcia de Hurghada. El autor publica bajo el identificador `hurghada-directory` una aplicación completa construida con Node.js, Express, EJS y SQLite, pensada para listar restaurantes, hoteles, excursiones marítimas, centros de buceo, salones, clínicas, talleres, inmobiliaria y comercios locales, con vocación de expandirse al resto de Egipto.

La plataforma es Arabic-first con espejo en inglés, instalable como aplicación de teléfono mediante PWA y diseñada para funcionar sin servicios de pago: un único proceso, un único fichero de base de datos y ningún paso de compilación. Incluye tres roles (visitante, propietario de negocio y administrador), listados con galería de imágenes, búsqueda con FTS5 y normalización del árabe, reseñas, panel de propietario, panel de administración con gestión de suscripciones y publicidad, SEO con JSON-LD y sitemap dinámico, y medidas de seguridad como hash de contraseñas con scrypt, tokens CSRF por sesión y CSP estricta con nonce.

No se trata, por tanto, de un modelo entrenado con parámetros, pesos ni ventana de contexto: no hay arquitectura transformer, no hay tokenizador y no hay benchmarks de razonamiento, código o matemáticas. La ficha que sigue documenta el artefacto tal y como está publicado, indicando de forma explícita "no disponible" en todos aquellos campos propios de un modelo de IA que no aplican a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicación web Node.js + Express + EJS + SQLite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (principal, RTL) e inglés (espejo), con etiquetas `hreflang` |
| Licencia | no disponible |
| Formato de pesos | no disponible (código fuente y fichero SQLite `data/app.db`) |
| Stack técnico | Node.js, Express, EJS, SQLite con `better-sqlite3` |
| Pipeline declarado en Hugging Face | no disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-07 |
| Última actualización | 2026-12-07 |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. El artefacto es una aplicación monolítica de servidor: un proceso Node.js que sirve plantillas EJS renderizadas en servidor y persiste el estado en un único fichero SQLite gestionado con `better-sqlite3`. No hay paso de compilación ni servicios externos obligatorios, lo que reduce el coste de operación a un único servicio web gratuito o una única máquina virtual gratuita. La primera ejecución crea el esquema, las categorías, los planes de precios y los listados de demostración.

Entre las decisiones técnicas destacables están el uso de SQLite FTS5 con normalización del árabe (conversión de أ/إ/آ a ا, ة a ه, ى a ي y eliminación de diacríticos) para que búsquedas como "غوص" encuentren "مركز شعاب للغوص", con respaldo mediante `LIKE` para palabras parciales; el uso de propiedades lógicas CSS para que una sola hoja de estilos sirva tanto a la disposición RTL como a la LTR; y un modelo de datos que cubre suscripciones, posiciones destacadas y anuncios, con cálculo de ingresos a partir de filas de la tabla `payments` en lugar de cifras introducidas a mano. La seguridad se apoya en hash de contraseñas con scrypt, cookies de sesión `httpOnly` con `SameSite`, token CSRF por sesión validado también tras el parseo multipart, CSP estricta con nonce, comprobación de roles por ruta en el servidor, SQL parametrizado en todas las consultas, escape de salida y validación de subidas por MIME y por bytes mágicos con límite de 5 MB.

## Capacidades

- Gestión de tres roles con control de acceso en el servidor: visitante (navegar y reseñar), propietario de negocio (sus propios listados, fotos, estadísticas y suscripción) y administrador (todo).
- Creación, edición y borrado de listados con imagen de portada y galería, categoría, zona, dirección, teléfono, WhatsApp, sitio web, coordenadas de mapa y rango de precios; los listados nuevos y editados pasan a estado `pending` y solo un administrador puede publicarlos.
- Búsqueda con FTS5 y normalización del árabe, filtros por categoría, zona, valoración mínima y ordenación por relevancia, valoración, novedad o destacados, con paginación.
- Reseñas con una por persona y negocio (editable), valoración de 1 a 5 estrellas, recálculo de la media y prohibición de que un propietario reseñe su propio listado.
- Botones de llamada y WhatsApp que pasan por `/go/call/:id` y `/go/whatsapp/:id`, registran la consulta y redirigen a `tel:` o `wa.me`, sin comisión ni intermediario.
- Panel de propietario con vistas totales, últimos 7 días, consultas, reseñas, valoración, plan, estado, historial de suscripción y cambio de plan.
- Panel de administración con totales (usuarios, listados, visitas, anuncios activos, suscripciones de pago, MRR, ingresos del mes y del año, consultas), cola de aprobación, moderación de listados, gestión de usuarios, categorías, niveles de precios editables, anuncios con impresiones y clics, suscripciones con registro de pago y activación, libro de ingresos y ajustes de marca.
- Internacionalización árabe RTL e inglés en todas las páginas, con alternates `hreflang` y conmutador de idioma.
- SEO con títulos y descripciones por página, URLs canónicas, Open Graph, JSON-LD (`LocalBusiness` con `aggregateRating`, `WebSite` con `SearchAction`, `ItemList` en búsqueda), `sitemap.xml` dinámico en ambos idiomas, `robots.txt`, slugs limpios y `noindex` en los paneles.
- PWA con manifiesto generado desde los ajustes de marca, iconos de 192, 512 y maskable, service worker con página offline y botón de instalación.
- Suite de 30 pruebas end-to-end sobre HTTP real y generación de capturas mediante Chrome headless.

## Casos de uso

- Directorio local de negocios de Hurghada: la plataforma permite publicar y descubrir restaurantes, hoteles, centros de buceo, excursiones, salones, clínicas y talleres con búsqueda en árabe normalizado, lo que la hace directamente desplegable como portal de la ciudad.
- Portal turístico bilingüe: gracias a la internacionalización árabe-inglés con `hreflang` y JSON-LD `LocalBusiness`, un visitante anglófono y un residente arabófono pueden encontrar el mismo negocio y los motores de búsqueda indexan ambas versiones sin trabajo adicional.
- Captación de leads sin comisión: los botones de llamada y WhatsApp registran cada consulta en la base de datos antes de redirigir, de modo que el propietario ve cuántas consultas recibe y el operador del directorio no cobra comisión por intermediación.
- Monetización por suscripción y publicidad: el panel de administración permite crear niveles de precios, registrar pagos manuales (Vodafone Cash o transferencia bancaria), activar planes con fecha de caducidad, destacar listados en búsqueda y vender anuncios con seguimiento de impresiones y clics.
- Despliegue de bajo coste en una única instancia: al no requerir servicios externos ni paso de compilación, el proyecto cabe en un servicio web gratuito o una VM gratuita, lo que resulta adecuado para validar un directorio local antes de invertir en infraestructura.
- Aplicación instalable sin tienda de aplicaciones: la PWA con service worker y página offline ofrece la experiencia de "app en el teléfono" sin necesidad de cuenta de desarrollador de Google Play ni paquete firmado.
- Expansión a otras ciudades de Egipto: el modelo de datos con categorías, zonas y ajustes de marca editables permite reutilizar la misma instancia para otras localidades cambiando la configuración de marca y las categorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de rendimiento, latencia, throughput ni comparaciones con otros sistemas; únicamente declara una suite de 30 pruebas end-to-end sobre HTTP real y la generación de capturas mediante Chrome headless.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, no es un modelo de IA.
- GPU recomendadas: no aplica; el artefacto se ejecuta en CPU.
- Cabe en hardware de consumo: sí, al tratarse de un proceso Node.js con SQLite; el requisito real es un entorno con Node.js instalado y espacio en disco para el fichero `data/app.db` y las imágenes subidas (límite de 5 MB por imagen).
- Opciones de despliegue: servicio web gratuito o máquina virtual gratuita con Node.js; ejecución local mediante `npm install` y `npm start` en el puerto 3000 por defecto.
- Latencia y throughput estimados: no disponible; dependen del hardware y del volumen de datos, y no se publican cifras.
- Variables de entorno relevantes: `PORT`, `DB_PATH`, `SITE_URL`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `IP_SALT` y `COOKIE_SECURE`.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos de IA ni proyectos comparables de la misma categoría; el artefacto es una aplicación web de directorio y no un modelo con parámetros, contexto o benchmarks que permitan una comparación técnica de ese tipo.

## Limitaciones y advertencias

- El pago con tarjeta en línea no está conectado: los propietarios solicitan un plan y el administrador registra un pago manual (Vodafone Cash o transferencia bancaria) y lo activa; integrar Paymob o Stripe requiere cuenta de comerciante, claves de API y endpoint de webhook, ninguno de los cuales existe todavía.
- No hay correo electrónico: ni verificación, ni restablecimiento de contraseña, ni notificaciones; haría falta un proveedor SMTP o una clave de API.
- Los mapas usan el embed de OpenStreetMap, que no requiere clave; Google Maps exigiría una clave de API con facturación habilitada.
- No están construidas las comisiones por reservas y pedidos ni las "páginas de negocio" de pago del plan de ingresos; el modelo de datos cubre solo suscripciones, posiciones destacadas y anuncios.
- No hay builds para tiendas de aplicaciones: la PWA cubre la instalación en el teléfono, pero una ficha en Play Store requiere cuenta de desarrollador (25 dólares únicos) y un paquete firmado.
- No hay procesamiento de imágenes: las fotos se almacenan tal cual se suben (máximo 5 MB), sin redimensionado ni conversión a WebP.
- No hay copia de seguridad automática.
- Las cuentas de demostración vienen sembradas con credenciales conocidas (`admin@hurghada.directory` / `Admin@Hurghada1`, entre otras) y deben cambiarse antes de publicar el sitio, configurando `ADMIN_EMAIL` y `ADMIN_PASSWORD` antes del primer arranque o modificando la contraseña en la base de datos.
- Todos los listados de demostración están marcados con `is_demo = 1` y usan números de teléfono de relleno; deben eliminarse desde el panel de administración antes del lanzamiento.
- La licencia no está declarada en la información disponible, por lo que no puede confirmarse si el uso comercial está permitido.
- La CSP estricta con nonce y la validación por MIME y bytes mágicos reducen la superficie de ataque, pero el proyecto no declara auditoría de seguridad externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hurghada-directory/hurghada-directory
- Hurghada en Wikipedia (inglés): https://en.wikipedia.org/wiki/Hurghada
- Hurghada en Wikipedia (francés): https://fr.wikipedia.org/wiki/Hurghada
- Guía de Hurghada en Generation Voyage: https://generationvoyage.fr/visiter-hurghada-faire-voir/
- Guía de Hurghada en Petit Futé: https://www.petitfute.com/v42268-hurghada/actualite/m17-top-10-insolites-voyage/a49517-que-faire-que-visiter-a-hurghada-les-11-incontournables.html
- Guía de Hurghada en Les Paresseux Curieux: https://lesparesseuxcurieux.fr/destinations/hurghada-egypte/
