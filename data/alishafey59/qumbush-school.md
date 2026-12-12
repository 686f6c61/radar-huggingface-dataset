# alishafey59/qumbush-school

## Resumen

El repositorio `alishafey59/qumbush-school` no contiene un modelo de inteligencia artificial, sino el codigo fuente de una aplicacion web de gestion escolar. Se trata de un sistema de administracion para un centro de educacion secundaria (denominado "Qumbush" en el titulo original) con interfaz en arabe y direccion de texto RTL, que cubre los roles de director, profesorado, alumnado y familias. El autor publica el proyecto bajo el identificador de Hugging Face indicado, aunque la plataforma esta pensada para alojar modelos y datasets, no aplicaciones completas.

El sistema implementa autenticacion con sesiones en servidor y contrasenas hasheadas con scrypt, un ciclo de vida de calificaciones (borrador, envio, aprobacion o devolucion, publicacion) y control de acceso basado en Row Level Security (RLS) de PostgreSQL. Segun la model card, el limite de seguridad se situa en la propia base de datos mediante 66 politicas RLS sobre 27 tablas, en lugar de depender de comprobaciones en JavaScript.

No se dispone de informacion sobre arquitectura de red neuronal, parametros, contexto, licencia ni idiomas soportados, porque el artefacto no es un modelo de lenguaje. La ficha se completa con los datos tecnicos disponibles del proyecto y se marcan como "no disponible" los campos propios de un modelo de IA que no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion web cliente-servidor: Express + TypeScript (backend), React + TypeScript + Tailwind (frontend RTL), PostgreSQL con RLS |
| Parametros totales | no disponible (no es un modelo de IA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | interfaz en arabe (RTL); no se documentan otros idiomas |
| Licencia | no disponible |
| Formato de pesos | no disponible (codigo fuente y migraciones SQL, no pesos) |

## Arquitectura y entrenamiento

El proyecto no incluye entrenamiento de ningun tipo. La arquitectura es una aplicacion de tres capas: un servidor Express en TypeScript que expone rutas HTTP, una base de datos PostgreSQL con dos roles diferenciados (`app_user` para operaciones de negocio y `app_auth` exclusivo para login) y un frontend React con Tailwind configurado para escritura de derecha a izquierda. Cada peticion ejecuta `set local role app_user` junto con `set_config('app.profile_id', ..., true)` dentro de la misma transaccion, de modo que la identidad del usuario se propaga a la base de datos y las politicas RLS filtran las filas accesibles.

La capa de datos se organiza en dos migraciones: `001_schema.sql` (tablas, restricciones, indices y disparadores) y `002_security.sql` (roles, RLS y las 66 politicas). El proyecto incluye un script de pruebas (`tests/proof.ts`) con 59 comprobaciones que lanzan peticiones HTTP reales y consultas directas para verificar el aislamiento entre roles. El modo de base de datos se selecciona con la variable `DB_MODE`: `pglite` para desarrollo y `postgres` para produccion mediante `DATABASE_URL`.

## Capacidades

- Autenticacion con cuatro roles (director, profesor, alumno, familia) mediante sesiones en servidor con cookie httpOnly y contrasenas hasheadas con scrypt.
- Acceso de alumnado mediante codigo de estudiante mas PIN de seis digitos, con bloqueo de 15 minutos tras cinco intentos fallidos y revocacion inmediata de codigos reemitidos.
- Panel de direccion con estadisticas reales, revision y publicacion de calificaciones, gestion de alumnos, profesores y familias, registro de auditoria y ajustes.
- Panel de profesor limitado a sus propios cursos y asignaturas, con examenes, estado de cada conjunto de calificaciones, horario y anuncios.
- Panel de alumno con calificaciones publicadas, asistencia, tareas, horario y notificaciones.
- Panel de familia con acceso unicamente a los hijos vinculados y a sus calificaciones publicadas y asistencia.
- Flujo de aprobacion de calificaciones en cuatro estados con notificaciones internas.
- Registro de asistencia por sesion con restriccion de unicidad y notificacion a la familia solo tras el guardado correcto.
- Subida y descarga de archivos con tipos y tamanos limitados y verificacion de permisos en cada peticion.
- Registro de auditoria de operaciones sensibles sin almacenar contrasenas ni codigos.

## Casos de uso

- Digitalizacion de un centro de secundaria: el sistema centraliza calificaciones, asistencia y comunicaciones de un instituto con cuatro perfiles diferenciados, sustituyendo hojas de calculo por una base de datos relacional con control de acceso por fila.
- Despliegue en infraestructura propia o en un VPS: al ejecutarse con Node.js y PostgreSQL, puede alojarse en un servidor modesto o incluso en un telefono Android mediante Termux, lo que facilita pruebas y pilotos con presupuesto reducido.
- Cumplimiento de segregacion de funciones: el flujo borrador, envio, aprobacion y publicacion impide que un profesor publique calificaciones sin revision, lo que encaja con procedimientos internos de calidad educativa.
- Comunicacion con familias: la notificacion automatica tras registrar asistencia permite avisar a tutores legales de ausencias sin exponer datos de otros alumnos, gracias a las politicas RLS.
- Auditoria y trazabilidad: el registro de operaciones sensibles resulta util en entornos donde se exige saber quien modifico una calificacion o reemitió un codigo de acceso.
- Base para desarrollos derivados: al estar estructurado en migraciones SQL y modulos TypeScript separados, sirve como punto de partida para anadir mensajeria, importacion CSV o exportacion de informes, funcionalidades que la model card identifica como pendientes.
- Entorno de formacion en seguridad de aplicaciones: el conjunto de pruebas con 59 comprobaciones sobre RLS puede usarse como ejemplo didactico de defensa en profundidad en bases de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que `npm test` ejecuta 59 comprobaciones de permisos con peticiones HTTP reales y consultas directas a la base de datos, sin aportar metricas de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el proyecto no ejecuta un modelo de IA.
- GPU recomendadas: no aplica.
- Ejecucion en hardware de consumo: si, el proyecto esta pensado para ejecutarse en un ordenador personal o en un telefono Android mediante Termux, segun la model card.
- Requisitos de software: Node.js con npm, PostgreSQL (o PGlite en desarrollo), variables `DB_MODE`, `SESSION_SECRET` y `COOKIE_SECURE`.
- Opciones de despliegue: servidor Node.js propio, base de datos gestionada (Neon o Supabase) en produccion; la model card advierte explicitamente de no usar PGlite en alojamientos con disco efimero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No procede una comparativa con modelos de IA, ya que el artefacto es una aplicacion de gestion escolar. Como alternativas funcionales del mismo ambito podrian citarse plataformas de codigo abierto como Moodle o OpenSIS, pero no se dispone de datos en la informacion proporcionada para establecer una comparacion tecnica rigurosa.

| Criterio | qumbush-school | Moodle | OpenSIS |
|---|---|---|---|
| Tipo de artefacto | Aplicacion web de gestion escolar | Plataforma de aprendizaje (LMS) | Sistema de informacion escolar |
| Datos disponibles en esta ficha | Solo model card | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto no es un modelo de IA: no genera texto, no razona y no admite inferencia; etiquetarlo o buscarlo como modelo en Hugging Face puede inducir a error.
- La licencia no esta declarada, por lo que no puede confirmarse el uso comercial ni la redistribucion del codigo.
- La model card advierte de que las credenciales de demostracion son ficticias y deben eliminarse antes de cualquier uso real, ejecutando `npm run create-admin` para generar un administrador con contrasena aleatoria.
- Persisten funcionalidades sin construir: la gestion de tareas, anuncios, archivos y horarios solo se muestra, no se administra desde la interfaz; la mensajeria entre alumno y profesor carece de interfaz; no hay importacion CSV/Excel ni exportacion de informes.
- La ruta de Supabase (Auth y Storage) no esta probada, segun reconoce el propio autor.
- El uso de PGlite en alojamientos con disco temporal provoca perdida de datos en cada despliegue; en produccion debe usarse una base de datos gestionada.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma porque no aplican a este tipo de software; la interfaz esta unicamente en arabe.
- Para produccion se exige `SESSION_SECRET` aleatorio y largo, `COOKIE_SECURE=true` tras HTTPS y una revision de la politica de privacidad y retencion de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alishafey59/qumbush-school
