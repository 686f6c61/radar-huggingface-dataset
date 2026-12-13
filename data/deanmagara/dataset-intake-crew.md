# deanmagara/dataset-intake-crew

## Resumen

`deanmagara/dataset-intake-crew` no es un modelo de lenguaje, sino un repositorio de codigo que implementa un flujo multiagente construido con CrewAI. El autor, deanmagara, lo publica como entrega de la asignatura DSC 565 (Assignment 1, basado en la actividad de clase 11). El sistema orquesta dos agentes que evaluan si un dataset es apto para que un equipo construya sobre el: un Data Intake Analyst que revisa el dataset contra una checklist y emite una recomendacion (adoptar, adoptar con condiciones o rechazar) y un Dataset Card Writer que audita los nombres de columna y redacta una dataset card en `output/dataset_card.md`.

El caso de uso incluido en el repositorio revisa la NOAA Storm Events Database para un proyecto de semestre que predice danos materiales por tormentas. El valor practico del repositorio es servir como plantilla reproducible de un pipeline de intake de datos con agentes, busqueda web y herramientas personalizadas, no como artefacto de inferencia.

El repositorio tiene un tamano de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia, idiomas ni pipeline. Toda la informacion disponible proviene de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo multiagente sobre CrewAI (dos agentes: Data Intake Analyst y Dataset Card Writer) |
| Parametros totales | no disponible (no es un modelo de pesos; delega la inferencia en un LLM externo via `GEMINI_API_KEY`) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica (repositorio de codigo Python; artefactos de salida en Markdown y texto) |

## Arquitectura y entrenamiento

El repositorio implementa un patron de orquestacion multiagente con CrewAI. Dos agentes comparten herramientas y se coordinan secuencialmente: el analista lista la carpeta `checklists/`, selecciona la checklist que corresponde al tipo de dataset (tabular, corpus de texto o imagenes), revisa el dataset contra ella y cierra con una recomendacion; el redactor lee la misma checklist, ejecuta los nombres de columna por la herramienta `ColumnNameAuditTool`, puede consultar al analista sobre puntos abiertos y genera la dataset card.

Las herramientas se dividen en tres clases: `SerperDevTool` (busqueda web integrada de CrewAI, usada por ambas tareas), `DirectoryReadTool` y `FileReadTool` (lectores de ficheros apuntados a `checklists/`) y `ColumnNameAuditTool`, una herramienta personalizada construida sobre `BaseTool`. Esta ultima recibe una lista de nombres de columna separados por comas y marca como fallo cada nombre que no este en minusculas, contenga caracteres distintos de letras, digitos y guiones bajos, empiece por un digito o supere los 30 caracteres, devolviendo una linea por regla incumplida. No hay entrenamiento, ajuste fino ni datos de preentrenamiento propios: el comportamiento linguistico depende del modelo Gemini configurado mediante `GEMINI_API_KEY`.

## Capacidades

- Revision de datasets contra checklists estructuradas en tres dominios: tabulares (CSV, Parquet, hojas de calculo), corpus de texto e imagenes.
- Emision de una recomendacion binaria con matiz: adoptar, adoptar con condiciones o rechazar.
- Auditoria automatizada de nombres de columna con cuatro reglas de validacion y salida linea a linea por regla incumplida.
- Busqueda web opcional mediante `SerperDevTool` para contrastar informacion del dataset (requiere `SERPER_API_KEY`).
- Lectura de ficheros locales de checklist mediante `DirectoryReadTool` y `FileReadTool`.
- Redaccion automatica de una dataset card en Markdown en `output/dataset_card.md`.
- Comunicacion entre agentes: el redactor puede interrogar al analista sobre aspectos no resueltos en la revision.
- Registro de ejecucion completo en `run_output.txt`.
- No incluye capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido mas alla de lo que aporte el LLM subyacente.

## Casos de uso

- Intake de datos en equipos de ciencia de datos: el flujo revisa un dataset nuevo contra la checklist correspondiente antes de incorporarlo al proyecto, con recomendacion explicita y trazable en el log de ejecucion.
- Estandarizacion de esquemas: `ColumnNameAuditTool` detecta nombres de columna fuera de convencion (mayusculas, caracteres especiales, inicio con digito, longitud superior a 30) y devuelve las infracciones por linea, util como paso previo a migraciones.
- Generacion de documentacion de datos: el Dataset Card Writer produce `output/dataset_card.md` de forma automatica, reduciendo el trabajo manual de documentar procedencia, estructura y riesgos del dataset.
- Plantilla docente o de formacion interna: el repositorio sirve como ejemplo funcional de CrewAI con herramientas integradas y personalizadas, con instrucciones de ejecucion reproducibles (`python dataset_intake.py > run_output.txt 2>&1`).
- Evaluacion de idoneidad con busqueda web: para datasets publicos como la NOAA Storm Events Database, el analista puede contrastar metadatos y contexto mediante `SerperDevTool`, util cuando la documentacion local es incompleta.
- Auditoria previa a proyectos de prediccion: en el caso incluido, evaluar si la base de tormentas de NOAA es adecuada para un modelo de prediccion de danos materiales, con criterios de bloqueo definidos en la checklist.
- Base para pipelines de gobierno del dato: el patron de checklists con secciones "What to check", "What blocks adoption" y "How to write it up" es extensible a otros dominios anadiendo ficheros a `checklists/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local para el repositorio en si: la inferencia se delega en la API de Gemini, autenticada con `GEMINI_API_KEY` obtenida en https://aistudio.google.com/apikey.
- Entorno de ejecucion: Python con entorno virtual (`python -m venv venv`) y dependencias instaladas desde `requirements.txt`.
- Variables de entorno necesarias: `GEMINI_API_KEY` obligatoria; `SERPER_API_KEY` opcional (sin ella el crew funciona sin busqueda web).
- VRAM estimada: no aplica en local; el consumo depende del modelo Gemini remoto y de la cuota de la API.
- Latencia y throughput: no disponibles; dependen del proveedor del LLM y del numero de llamadas a herramientas por ejecucion.
- Opciones de despliegue: ejecucion directa como script (`python dataset_intake.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Sistema | Enfoque | Herramientas | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dataset-intake-crew (este repo) | CrewAI, 2 agentes secuenciales | SerperDevTool, DirectoryReadTool, FileReadTool, ColumnNameAuditTool | `output/dataset_card.md` + `run_output.txt` | no disponible | Hugging Face, 0 descargas |
| Alternativas de orquestacion multiagente (p. ej. LangGraph, AutoGen) | Frameworks genericos de agentes | Ecosistema amplio de herramientas | Depende del usuario | varian por framework | publicas |
| Herramientas de validacion de esquemas (p. ej. Great Expectations, Pandera) | Reglas deterministas sobre datos | Validadores de columnas y tipos | Informes de validacion | open source | publicas |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generacion de texto, codigo ni razonamiento de forma autonoma; depende de un LLM externo via API.
- Requiere una clave de API de Gemini; sin ella el flujo no se ejecuta. No se incluyen claves en el repositorio.
- La busqueda web es opcional y, sin `SERPER_API_KEY`, el analista trabaja unicamente con la informacion local, lo que puede degradar la calidad de la revision.
- La licencia no esta declarada, por lo que el uso comercial y la redistribucion no estan claramente autorizados; conviene contactar con el autor antes de reutilizarlo en produccion.
- El alcance es acotado: tres checklists predefinidas y un caso de revision concreto (NOAA Storm Events Database); no se documenta validacion en otros datasets.
- `ColumnNameAuditTool` aplica reglas heuristicas fijas (minusculas, solo letras/digitos/guion bajo, sin inicio con digito, maximo 30 caracteres) que pueden no encajar con convenciones de otros equipos o estandares como SQL con mayusculas.
- Riesgo de alucinacion heredado del LLM subyacente en la revision y en la redaccion de la dataset card; las recomendaciones deben revisarse manualmente.
- Proyecto academico (DSC 565, Assignment 1) sin senales de mantenimiento, con 0 descargas y 0 likes; no hay garantia de soporte ni de actualizaciones.
- No se declaran idiomas soportados; el comportamiento linguistico dependera del modelo Gemini configurado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deanmagara/dataset-intake-crew
- CrewAI: https://www.crewai.com
- Clave de API de Gemini: https://aistudio.google.com/apikey
- Serper (busqueda web): https://serper.dev
- NOAA Storm Events Database: https://www.ncei.noaa.gov/products/storm-events-database
