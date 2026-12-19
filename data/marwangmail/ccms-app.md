# marwangmail/ccms-app

## Resumen

El repositorio `marwangmail/ccms-app` no contiene un modelo de inteligencia artificial, sino una aplicación web de gestión de talleres de automoción (Car Center Management System, CCMS) desarrollada como proyecto académico para la asignatura INF 2101 de Análisis y Diseño de Sistemas. Se trata de una demo funcional construida con FastAPI, Jinja y SQLite que cubre seis procesos de negocio: clientes y vehículos, citas, órdenes de reparación, repuestos, facturación e informes.

La aplicación implementa autenticación basada en roles (recepción, técnico, almacén, cajero y gerente) con sesiones mediante cookies firmadas y una base de datos SQLite de archivo único que se crea y siembra automáticamente. No incluye pesos, arquitectura de red neuronal, tokenizador ni ningún artefacto propio de un modelo de lenguaje, por lo que no es evaluable como modelo de IA.

Es relevante únicamente como ejemplo de aplicación web de gestión con control de acceso por roles y como material docente; no debe considerarse un modelo desplegable ni una base para casos de uso de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; aplicación web FastAPI + Jinja + SQLite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (no contiene pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio contiene código de una aplicación web: `app/db.py` (esquema, hash de contraseñas y datos de demostración), `app/services.py` (reglas de negocio de los seis procesos), `app/main.py` (rutas FastAPI, sesiones y comprobaciones de rol), plantillas Jinja en `templates/`, hoja de estilos en `static/style.css` y una prueba de humo HTTP de extremo a extremo en `tests/smoke.py` con 59 comprobaciones.

No hay información sobre entrenamiento, datasets, RLHF, DPO ni innovaciones de inferencia, porque no existe ningún componente de aprendizaje automático en el proyecto. Requiere Python 3.10 o superior, se instala con `requirements.txt` y se ejecuta con Uvicorn en el puerto 8000.

## Capacidades

- Gestión de clientes y vehículos con registro, consulta y asociación entre ambos.
- Gestión de citas y check-in de vehículos.
- Creación y seguimiento de órdenes de reparación con asignación de técnico y horas estimadas.
- Solicitud y expedición de repuestos con descuento automático de stock.
- Facturación con registro de pagos totales o parciales.
- Informes y panel de control para el rol de gerente.
- Autenticación con contraseñas hasheadas y control de acceso por rol (recepción, técnico, almacén, cajero, gerente).
- Reinicio de datos de demostración desde la interfaz (solo gerente) o mediante `rm -f data/ccms.sqlite && python -m app.db`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Docencia de análisis y diseño de sistemas: el proyecto sirve como entrega funcional de la asignatura INF 2101, con los seis procesos documentados implementados de extremo a extremo.
- Demostración de flujos de negocio en talleres: permite recorrer una visita de servicio completa (recepción, asignación, trabajo técnico, expedición de repuesto, facturación e informes) en una única sesión.
- Pruebas de integración HTTP: `tests/smoke.py` ejecuta 59 comprobaciones contra un servidor en marcha, útil como ejemplo de pruebas de extremo a extremo con `requests`.
- Prototipado de aplicaciones con control de acceso por roles: el patrón de sesiones con cookies firmadas y comprobaciones de rol en `app/main.py` puede reutilizarse como plantilla didáctica.
- Evaluación de stacks ligeros de despliegue: FastAPI + Uvicorn + SQLite + Jinja permite levantar la aplicación en un portátil sin infraestructura adicional.
- Base para ampliaciones académicas: el código separa reglas de negocio (`app/services.py`) de rutas (`app/main.py`), lo que facilita añadir procesos o sustituir la capa de persistencia en ejercicios posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es una aplicación web Python sin inferencia de modelos.
- CPU: cualquier equipo capaz de ejecutar Python 3.10 o superior.
- Memoria: no se especifica; el almacenamiento es un único archivo SQLite en `data/ccms.sqlite`.
- Despliegue: Uvicorn (`uvicorn app.main:app --reload --port 8000`) y `pip install -r requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una demo académica, no un sistema de producción: no implementa tokens CSRF, no fuerza HTTPS y las sesiones son cookies firmadas.
- En la copia alojada, todos los visitantes comparten la misma base de datos.
- Todos los clientes, vehículos, repuestos y pagos son datos ficticios; no deben introducirse datos reales de clientes ni de pagos.
- Quedan fuera del alcance según la documentación: aplicaciones móviles, reclamaciones de seguros, diagnóstico con IA, pasarelas de pago externas, correo electrónico y SMS.
- La licencia no está declarada en el repositorio, por lo que no se puede confirmar el uso comercial.
- No hay información sobre idiomas soportados ni sobre sesgos, al no tratarse de un modelo de lenguaje.
- La prueba de humo asume por defecto `BASE_URL=http://127.0.0.1:8010`, distinto del puerto 8000 usado en las instrucciones de arranque.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marwangmail/ccms-app
