# marwangmail/ccms-app

## Resumen

El repositorio `marwangmail/ccms-app` no contiene un modelo de inteligencia artificial, sino una aplicación web de gestión para talleres mecánicos (Car Center Management System, CCMS) desarrollada como proyecto de la asignatura INF 2101 de Análisis y Diseño de Sistemas. Se trata de una demo académica construida sobre FastAPI, Jinja y SQLite que implementa seis procesos de negocio: clientes y vehículos, citas, órdenes de reparación, repuestos, facturación e informes, con control de acceso basado en roles (recepción, técnico, almacén, cajero y gerente).

El contenido del repositorio es código de aplicación y documentación de despliegue, no pesos de un modelo. No se ha publicado información sobre arquitectura de red neuronal, parámetros, contexto, dataset de entrenamiento ni proceso de alineación. La etiqueta `region:us` y la ausencia de pipeline confirman que el Hub lo trata como un artefacto genérico, no como un modelo.

Por tanto, esta ficha documenta lo que el repositorio contiene realmente y marca como "no disponible" todos los campos propios de una ficha de modelo. Cualquier uso en producción requeriría, además, resolver las carencias de seguridad señaladas por el propio autor (sin CSRF, sin HTTPS, base de datos compartida entre visitantes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; aplicación web FastAPI + Jinja + SQLite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código Python, plantillas Jinja y CSS) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. La arquitectura del artefacto es una aplicación web con backend FastAPI (`app/main.py`), reglas de negocio en `app/services.py`, esquema y datos de ejemplo en `app/db.py`, plantillas Jinja por pantalla y una hoja de estilos responsive. La persistencia es un único fichero SQLite (`data/ccms.sqlite`) que se crea y siembra automáticamente al arrancar.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de RLHF o DPO, porque no existe fase de entrenamiento. El autor indica que todos los clientes, vehículos, repuestos y pagos son datos de ejemplo ficticios.

## Capacidades

- Gestión de clientes y vehículos: alta, consulta y asociación vehículo-cliente.
- Gestión de citas: reserva y check-in del vehículo.
- Órdenes de reparación: creación, asignación de técnico y tiempo estimado, inicio de trabajo, registro de horas reales y marcado como completada.
- Gestión de repuestos: solicitud desde la orden, emisión desde almacén con descuento de stock.
- Facturación: generación de factura desde una orden completada y registro de pagos totales o parciales.
- Informes y panel de control para el rol de gerente.
- Autenticación con roles (recepción, técnico, almacén, cajero, gerente) mediante cookies firmadas y contraseñas con hash.
- Restablecimiento de datos de demo (solo gerente).
- Suite de pruebas de humo HTTP con 59 comprobaciones sobre todos los roles.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia de análisis y diseño de sistemas: el repositorio sirve como entrega ejecutable del proyecto INF 2101, con los seis procesos documentados y trazabilidad entre documentación y código.
- Demostración de flujo end-to-end en talleres: recorrer un ciclo completo (recepción, asignación, trabajo técnico, emisión de repuesto, facturación e informes) para ilustrar la coordinación entre roles.
- Prototipo de referencia para prácticas de FastAPI: el código muestra rutas, sesiones, control de roles y separación entre `services.py` y `main.py`.
- Ejercicio de pruebas de integración: `tests/smoke.py` valida los 59 checks contra un servidor en ejecución, útil como base para prácticas de testing HTTP.
- Ejemplo de esquema relacional para un dominio de taller: el fichero `app/db.py` contiene el modelo de datos de clientes, vehículos, citas, órdenes, repuestos y facturas, reutilizable como punto de partida en ejercicios de bases de datos.
- Demo local de bajo coste: al ejecutarse con SQLite y Python 3.10 o superior, se puede levantar en un portátil sin infraestructura adicional para sesiones de clase o revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta que la suite `tests/smoke.py` ejecuta 59 comprobaciones HTTP contra un servidor en marcha, sin métricas de latencia ni throughput.

## Requisitos de hardware

- No requiere GPU: es una aplicación web, no un modelo de inferencia.
- CPU y memoria suficientes para ejecutar Python 3.10 o superior, FastAPI y SQLite; un portátil convencional es suficiente.
- Almacenamiento mínimo para el entorno virtual, dependencias de `requirements.txt` y el fichero `data/ccms.sqlite`.
- Despliegue local con `uvicorn app.main:app --reload --port 8000`; no se documentan opciones como contenedores, vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput no disponibles; dependen del hardware y del tamaño de la base de datos de demo.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el artefacto no es un modelo de IA. Como referencia de categoría, podría compararse con otras aplicaciones de demo académicas del mismo dominio (gestión de talleres), pero no se dispone de datos de dichas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es incorrecta.
- Demo, no producción: el autor advierte de la ausencia de tokens CSRF, de imposición de HTTPS y de que las sesiones son cookies firmadas.
- Base de datos compartida: todos los visitantes de la copia alojada comparten el mismo fichero SQLite, con el riesgo de colisión y exposición de datos entre usuarios.
- Datos ficticios: clientes, vehículos, repuestos y pagos son de ejemplo; no deben introducirse datos reales de clientes ni de pago.
- Fuera de alcance declarado: aplicaciones móviles, reclamaciones de seguros, diagnósticos con IA, pasarelas de pago externas, correo electrónico y SMS.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución sin consultar al autor.
- Credenciales de demo públicas en el README: deben cambiarse antes de cualquier despliegue accesible desde red.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marwangmail/ccms-app
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
