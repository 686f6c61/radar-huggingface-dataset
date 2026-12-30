# ahmed-m-azees/iso-portal

## Resumen

El repositorio `ahmed-m-azees/iso-portal` no contiene un modelo de inteligencia artificial, sino una aplicación web Flask orientada a la gestión documental bajo la norma ISO 7101. La pieza central es un portal que expone un árbol de documentos organizado por los apartados 4 a 10 de la norma, con control de visibilidad por empleado, formularios electrónicos que se bloquean de forma definitiva tras el envío y un panel de administración que consolida todas las respuestas.

El proyecto está desarrollado por el usuario ahmed-m-azees y se publica como Space de Hugging Face con SDK Docker y puerto de aplicación 7860. Técnicamente se apoya en Flask y SQLite/Postgres, con interfaz en árabe con dirección RTL y sin bibliotecas de frontend externas. No hay pesos, tokenizador, arquitectura neuronal ni dataset asociado: la model card describe pantallas, despliegue en Windows local, guía de publicación en Render y Neon, y el esquema JSON para declarar nuevos formularios.

Su relevancia para este blog es nula en clave de modelos: se trata de un artefacto de software aplicado, con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 30 de diciembre de 2026. Las secciones siguientes documentan el contenido real disponible y marcan como "no disponible" todo lo que no aplica o no está publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación web Flask (Python 3.12) con SQLite en local y Postgres en producción; no es una red neuronal |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Interfaz en árabe con dirección RTL (no se declaran otros idiomas de la aplicación); el repositorio no declara idiomas de modelo |
| Licencia | no disponible |
| Formato de pesos | no disponible; el artefacto se distribuye como código fuente y contenedor Docker (SDK `docker`, `app_port` 7860) |

Otros datos del repositorio: tarea (`pipeline`) no disponible, etiquetado `region:us`, 0 descargas y 0 likes. Dependencias declaradas en la guía: `requirements.txt` con Flask y Gunicorn para el despliegue.

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni entrenamiento. El artefacto es una aplicación con tres piezas: capa web Flask, base de datos relacional (SQLite en local vía directorio `instance`, Postgres gestionado en Neon en la nube) y definiciones de formularios en ficheros JSON dentro de `forms/`. La autenticación se realiza por cuenta de empleado con contraseña cifrada y límite de intentos de acceso; en la guía se piden variables `SECRET_KEY`, `ADMIN_PASSWORD`, `DATABASE_URL`, `PYTHON_VERSION` y `COOKIE_SECURE` para el despliegue.

La característica funcional más destacable es la inmutabilidad de los envíos: según la model card, el registro se cierra de forma definitiva tras el envío y no admite edición ni borrado "ni en la interfaz ni en la base de datos". Las versiones de formulario se generan al guardar cambios en el diseño de campos obligatorios/opcionales, y el JSON de formulario admite secciones, campos de tipo `text`, `select` y `radio` con valores y puntuaciones (`score`) para el cálculo automático de la puntuación total, verificada en servidor.

El despliegue documentado usa Gunicorn con `--workers 1 --threads 4 --timeout 120` y `$PORT`, y un `Procfile` como alternativa. La guía recomienda Neon sobre Render Postgres porque el plan gratuito de este último caduca a los 30 días, mientras Neon ofrece 1 GB de almacenamiento sin límite temporal y suspensión por inactividad con reactivación automática.

## Capacidades

- Gestión de inicio de sesión por empleado, con contraseña cifrada, cambio obligatorio en el primer acceso y límite de intentos.
- Árbol documental estructurado en los apartados 4 a 10 de ISO 7101, con visibilidad segmentada: el administrador ve todos los documentos y el empleado solo los asignados a su cuenta.
- Formularios electrónicos declarativos definidos en JSON (secciones, campos `text`, `select` y `radio`, obligatoriedad por campo y puntuación por opción).
- Validación en servidor con cálculo automático de la puntuación total.
- Cierre irreversible de envíos: sin edición ni borrado tras la entrega.
- Panel de administración con estadísticas, filtrado por usuario, formulario y fecha, apertura de envíos en modo solo lectura y función de impresión.
- Gestión de usuarios: alta, suspensión o reactivación y restablecimiento de contraseña.
- Gestión de documentos: alta de documento, vinculación a un apartado ISO y a un formulario, y asignación de usuarios con permiso de lectura.
- Versionado de formularios al modificar la obligatoriedad de los campos.
- Exportación a impresión/PDF en A4 con cabecera oficial del formulario.
- Copias de seguridad mediante botón en el panel y comando de terminal (`backup.bat` o `python app.py --backup`).
- Ejecución local sin conexión en Windows (Python 3.12 + `start.bat` + `.venv`) y ejecución en red local con acceso desde otros equipos del centro.
- Despliegue en la nube con Render y Neon, incluido un `render.yaml` para el flujo de Blueprint.
- Extensión sin código: añadir un JSON a `forms/` y reiniciar el servidor.
- Interfaz en árabe con disposición RTL y sin dependencias de frontend externas.
- Opciones de arranque: puerto configurable (`python app.py --port 8080`) y reconstrucción de la base de datos eliminando el directorio `instance`.

No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes, porque el artefacto no es un modelo generativo.

## Casos de uso

- Gestión documental de calidad hospitalaria: el portal organiza documentos en un árbol de apartados 4 a 10 de ISO 7101 y restringe cada documento a los usuarios designados, de modo que cada empleado trabaja solo con la documentación que le corresponde. Es adecuado porque el control de visibilidad se aplica por asignación explícita en el alta o edición del documento.
- Interlocución en centros con personal arabófono: la interfaz está redactada en árabe con disposición RTL y sin bibliotecas de frontend externas, lo que reduce el coste de soporte y evita conflictos de renderizado en navegadores del centro.
- Registro auditable de incidencias en papel electrónico: formularios como el ejemplo de error de medicación (`NIMS-QMS-FOR-07`) recogen datos del incidente, departamento y gravedad con puntuación calculada, y quedan bloqueados tras el envío, lo que produce una traza verificable para auditorías de calidad.
- Supervisión y seguimiento por parte de la dirección: el panel de administración consolida envíos con estadísticas y filtros por usuario, formulario y fecha, permite abrir cada envío en solo lectura y sacar copia imprimible en A4 con cabecera oficial.
- Test de formularios y evaluación de conformidad: los campos calculan una puntuación total validada en servidor, de modo que el sistema sirve como base para instrumentos puntuados (listas de verificación, escalas de gravedad) sin escribir código.
- Operación en centros sin conectividad: el arranque local con `start.bat` crea la virtualización y levanta el servidor escuchando también en la interfaz LAN, útil en centros pequeños o con redes aisladas que no pueden exponer datos a internet.
- Publicación de bajo coste en entorno externo: la combinación de Render Free con Neon documenta una vía de publicación HTTPS sin tarjeta, pensada para equipos que necesitan acceso desde el exterior sin infraestructura propia.
- Integración en un proceso de calidad con formularios versionados: al modificar la obligatoriedad de los campos se crea una versión nueva, lo que permite conservar la integridad de los envíos históricos frente a cambios posteriores del formulario.
- Respaldo y restauración: la copia de seguridad se ejecuta con botón o con `python app.py --backup`, y la reinstalación limpia se logra eliminando `instance`; esto encaja con tesauro sencillo de mantenimiento en centros con personal no técnico.
- Base para sistemas de gestión documental ISO en otros sectores: el mapeo de documentos a apartados de norma y la matriz usuario-documento son reutilizables para cualquier sistema de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye mediciones de rendimiento, latencia ni throughput. Los únicos datos operativos documentados son de configuración: `gunicorn app:app --workers 1 --threads 4 --timeout 120 --bind 0.0.0.0:$PORT`, tiempo de construcción de la instancia de Render estimado en 2 a 4 minutos, suspensión de la instancia gratuita tras 15 minutos sin visitas con aproximadamente un minuto de arranque en la siguiente petición, y un `app_port` de 7860 declarado en la cabecera del Space.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es un modelo neuronal; no hay pesos que cargar).
- Aceleradores (GPU): no disponibles ni necesarios según la documentación.
- Orientación de consumo: la ejecución local planteada es en CPU sobre Windows con Python 3.12; no se declaran requisitos mínimos de memoria ni de almacenamiento.
- Opciones de despliegue documentadas: servidor local Flask (`python app.py`, con `--port` opcional), scripts `start.bat` y `backup.bat` para Windows, Gunicorn en producción y Render Web Service con `render.yaml`/Blueprint.
- Base de datos: SQLite en local (directorio `instance`) y Postgres en Neon para producción, con cadena de conexión en modo `Pooled connection` y `sslmode=require`.
- Latencia y throughput: no disponibles. Las únicas cifras publicadas son del plan gratuito de Render (suspensión a los 15 minutos de inactividad, reanudación en torno a un minuto) y del almacenamiento gratuito de Neon (1 GB).

## Comparativa con modelos similares

No se han publicado resultados de benchmarks en la informacion disponible y la ficha no dispone de datos de otros artefactos comparables. A título orientativo, la aplicación se autodefine por su alcance funcional frente a alternativas no cubiertas por la información suministrada:

| Aspecto | iso-portal | Gestor documental comercial | Formularios en hoja de cálculo |
|---|---|---|---|
| Alcance | Traza documental ISO 7101 con apartados 4-10 | No disponible | No disponible |
| Inmutabilidad de envíos | Cierre definitivo tras el envío (según la model card) | No disponible | No disponible |
| Control de visibilidad por usuario | Asignación explícita documento-usuario | No disponible | No disponible |
| Idiomas de interfaz | Árabe RTL | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Despliegue | Local (Windows/SQLite) y Render + Neon | No disponible | No disponible |
| Requisitos de hardware | CPU, sin GPU | No disponible | No disponible |

Los valores de las alternativas no provienen de la información disponible, por lo que deben considerarse no disponibles y no comparables en cifras.

## Limitaciones y advertencias

- El repositorio no incluye licencia, por lo que no se puede determinar si el uso comercial está permitido ni bajo qué condiciones.
- No se ha publicado información sobre sesgos; al no existir modelo de lenguaje ni dataset, no aplican sesgos de entrenamiento, pero no hay declaración alguna al respecto.
- No hay indicación de mecanismos de seguridad más allá de contraseña cifrada, límite de intentos y cookie `Secure` en Render; no se documenta verificación en dos pasos ni gestión de sesiones expiradas.
- Las credenciales iniciales documentadas (`admin` / `Admin@1234` y `reception` / `Staff@1234`) son valores por defecto publicados; la propia model card advierte de que el usuario de prueba debe desactivarse o cambiar de contraseña tras la prueba, y que `reception` no se crea en la versión en la nube.
- En la instancia gratuita de Render el almacenamiento del servidor es temporal y la instancia se suspende a los 15 minutos de inactividad: las copias deben descargarse manualmente, según reconoce la propia documentación.
- La guía advierte además de que la versión en la nube no debe servirse por HTTP, porque las cookies están configuradas como `Secure` por defecto.
- La ejecución en la nube depende de que el `DATABASE_URL` apunte a Neon en lugar de a Render Postgres, cuyo plan gratuito caduca a los 30 días.
- La inmutabilidad de los envíos se plantea como característica y no ofrece mecanismo de rectificación documentado; no hay referencia a flujos de corrección o sustitución de registros cerrados.
- No hay documentación sobre escalado a varios workers, migraciones de esquema ni sobre la concurrencia de la configuración monoproceso de Gunicorn indicada.
- No hay información sobre políticas de privacidad, tratamiento de datos de pacientes (el ejemplo de formulario recoge `patient_name`) ni cumplimiento normativo de protección de datos, lo que resulta relevante dado el uso sanitario descrito.
- La documentación está íntegramente en árabe; no se declaran traducciones ni soporte de otros idiomas.
- No se han publicado pruebas, CI ni cobertura de tests.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahmed-m-azees/iso-portal
- Descarga de Python 3.12 para Windows (requisito de ejecución local): https://www.python.org/downloads/windows/
- Neon (base de datos Postgres gratuita): https://neon.com
- Render (plataforma de despliegue): https://render.com
- Documentación de referencia de ISO 7101: no disponible en la información proporcionada
- Paper, blog técnico, repositorio de código fuente independiente y demo pública: no disponibles
