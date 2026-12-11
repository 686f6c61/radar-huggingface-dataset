# elto7amy/studymate-deploy

## Resumen

StudyMate es un proyecto desplegado en Hugging Face Spaces por el usuario elto7amy bajo el identificador `elto7amy/studymate-deploy`. A pesar de su alojamiento en la plataforma de modelos, no se trata de un modelo de lenguaje: la model card describe una aplicación web autocontenida que combina un backend FastAPI y una interfaz web servida desde el mismo origen, con persistencia en SQLite. El repositorio corresponde a la "fase 1" de una demo de una plataforma educativa.

La fase 1 cubre la identidad y los roles de usuario, la jerarquía académica (universidad, facultad, departamento, asignatura y clase) y el catálogo que consume esa jerarquía. El despliegue se empaqueta como una imagen Docker con `sdk: docker` y `app_port: 7860`, pensada para ejecutarse en un único contenedor.

No hay información sobre arquitectura de red neuronal, parámetros, contexto ni datos de entrenamiento, porque el artefacto no es un modelo entrenado. La ficha se limita, por tanto, a documentar lo que la información disponible permite verificar, marcando como "no disponible" todo aquello que no se puede contrastar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es una aplicación web FastAPI + frontend con SQLite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el artefacto es una imagen Docker, no pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de modelo, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. El artefacto es una aplicación de software: un backend FastAPI que sirve tanto la API como la aplicación web compilada desde el mismo origen, con una base de datos SQLite en el disco de la instancia. La model card menciona que el esquema de producción objetivo está en PostgreSQL y que la carpeta `db/migrations/` contiene dicho esquema, pero el despliegue actual usa SQLite y carece de seguridad a nivel de fila (row-level security).

## Capacidades

- Gestión de identidad y roles de usuario en la fase 1 de la demo.
- Modelado de jerarquía académica: universidad, facultad, departamento, asignatura y clase.
- Catálogo que lee y expone la jerarquía académica.
- Servicio conjunto de API y aplicación web desde un mismo origen (FastAPI).
- Persistencia en SQLite sobre el disco de la instancia.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, por no tratarse de un modelo de lenguaje.

## Casos de uso

- Demo de gestión académica: la aplicación permite explorar la jerarquía universidad-facultad-departamento-asignatura-clase, útil como prototipo de un sistema de gestión educativa.
- Prueba de concepto de autenticación y roles: la fase 1 incluye identidad y roles, lo que permite validar flujos de inicio de sesión y permisos antes de migrar a producción.
- Evaluación de arquitectura de despliegue en un único contenedor: sirve para validar el patrón de servir API y frontend desde el mismo origen con FastAPI.
- Referencia de esquema de base de datos: la carpeta `db/migrations/` documenta el esquema PostgreSQL objetivo, útil como punto de partida para un despliegue productivo.
- Prototipado de catálogo académico: el catálogo que lee la jerarquía puede servir de base para un buscador de asignaturas o un plan de estudios.
- Demostración de despliegue en Hugging Face Spaces con SDK Docker: útil para equipos que quieran replicar el patrón de empaquetado en un solo contenedor con `app_port: 7860`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se dispone de requisitos de VRAM ni de GPU, porque el artefacto no es un modelo de inferencia.
- El despliegue descrito se ejecuta en una instancia gratuita de Hugging Face Spaces con SDK Docker, puerto 7860.
- La instancia gratuita se suspende cuando está inactiva y la primera petición posterior tarda aproximadamente un minuto, según la model card.
- El disco no es persistente en la instancia gratuita: la base de datos se reconstruye desde el seed al reiniciar, por lo que las cuentas registradas en una sesión se pierden.
- Opciones de despliegue: contenedor Docker con FastAPI y SQLite; la model card indica que PostgreSQL es el objetivo de producción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado alternativas comparables en la información proporcionada, ya que el artefacto no es un modelo de lenguaje sino una aplicación web de demo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como tal ni usarse para generación de texto, razonamiento o código.
- La instancia gratuita se suspende por inactividad y la primera petición tarda aproximadamente un minuto.
- El disco no es persistente en la instancia gratuita: los datos registrados se pierden al reiniciar y la base de datos se reconstruye desde el seed.
- La contraseña de las cuentas sembradas se establece mediante la variable de entorno `SEED_PASSWORD` y no se publica en la model card.
- No se siembra una cuenta de administrador en esta configuración (`SEED_ADMIN=0`), por lo que la superficie de administración no es accesible con una contraseña conocida.
- SQLite no ofrece seguridad a nivel de fila; el esquema PostgreSQL de producción está en `db/migrations/` pero no se aplica en esta demo.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda revisar el código antes de reutilizarlo en producción.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no aplica a este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/elto7amy/studymate-deploy
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
