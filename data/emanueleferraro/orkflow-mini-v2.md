# emanueleferraro/orkflow-mini-v2

## Resumen

OrkFlow-mini-v2 es un modelo de planificación de flujos de trabajo multiagente desarrollado por el usuario emanueleferraro y publicado en Hugging Face bajo licencia MIT. Su función no es generar texto libre, sino producir grafos de ejecución en JSON que describen qué agente realiza cada tarea, qué artefactos necesita, qué nodos pueden ejecutarse en paralelo y quién verifica cada resultado. El modelo se complementa con un runtime en Python que interpreta la petición, ensambla el grafo, rastrea la procedencia de artefactos y gestiona revisiones.

Técnicamente es un scorer gated pointer de anchura 12 implementado en PyTorch, con 996 parámetros numéricos y un checkpoint de apenas 4.393 bytes. Los pesos se generan mediante un compilador incluido en el repositorio, sin entrenamiento ni pesos preentrenados. El modelo está pensado para ejecutarse en CPU y soporta italiano e inglés en la planificación en texto libre, además de objetivos estructurados con identificadores de habilidad definidos por el llamante.

Su relevancia radica en que aborda un problema concreto —la orquestación determinista de equipos de agentes con restricciones de recursos y dependencias entre artefactos— con un modelo extremadamente ligero y verificable, en lugar de recurrir a un LLM grande para una tarea de enrutamiento estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated pointer scorer de anchura 12 en PyTorch, con máscara gramatical para restringir decisiones elegibles |
| Parametros totales | 996 parámetros numéricos (el Hub reporta 1045 en metadatos de pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica; el checkpoint ocupa 4.393 bytes en safetensors |
| Idiomas soportados | Italiano e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un scorer gated pointer de anchura 12 con 996 parámetros numéricos. Su gramática de máscara restringe las decisiones elegibles durante el enrutamiento, lo que garantiza que el grafo generado respete las reglas estructurales del plan. Los pesos no se obtienen mediante entrenamiento ni pesos preentrenados: un compilador incluido en el repositorio (`compile_weights.py`) escribe los parámetros directamente. El checkpoint resultante ocupa 4.393 bytes.

El comportamiento de enrutamiento depende tanto del checkpoint como del runtime en Python, que se encarga de analizar el lenguaje, ensamblar el grafo, rastrear la procedencia de artefactos, comprobar restricciones y gestionar revisiones. El entorno de evaluación utilizado fue Python 3.12 con inferencia en CPU. La API pública expone funciones como `orchestrate`, `plan` y `replan`, y la red compilada puede cargarse mediante `OrkFlowMiniV2.from_pretrained(".")` desde el módulo `of_network`.

## Capacidades

- Planificación de flujos multiagente: genera un grafo JSON con nodos, dependencias (`depends_on`), entradas de productores (`inputs_from`) y fuentes externas (`sources`).
- Enrutamiento por habilidad: asigna tareas a agentes según evidencia de capacidades, precio, latencia y herramientas disponibles.
- Detección de paralelismo: identifica qué nodos pueden ejecutarse en paralelo y qué verificaciones deben esperar.
- Replanificación: acepta eventos con identificadores estables (`event_id`, `node_id`, `status`, `skill`, `strength`, `output`) y produce una revisión incrementada del plan.
- Estados de plan: distingue entre `ready`, `partial` y `unresolved`, con campos `promised` y `missing` para diagnóstico.
- Comprensión de texto libre en italiano e inglés: pronombres, fuentes nombradas, cláusulas relativas y referencias entre tareas intermedias.
- Objetivos estructurados con descripciones Unicode e identificadores de habilidad definidos por el llamante.
- Catálogos de modelos arbitrarios: cualquier identificador puede aparecer, incluidos despliegues privados o modelos locales.
- Registro de habilidades por petición con identificadores y alias propios.
- Restricciones de recursos: el planificador exige evidencia compatible cuando aplica un límite duro (por ejemplo, un precio aplicable en la moneda solicitada).
- Ejecución en CPU sin necesidad de GPU.

## Casos de uso

- Orquestación de equipos de agentes en producción: el modelo recibe una tarea, un catálogo de modelos y límites opcionales de recursos, y devuelve el grafo de ejecución que un executor independiente utiliza para despachar trabajadores y reportar resultados al planificador.
- Gestión de incidentes con replanificación: ante eventos nuevos (por ejemplo, una comprobación de base de datos que aporta evidencia), `replan` genera una revisión del plan conservando el identificador de revisión incrementado, lo que permite sustituir un modelo fallido según los recursos restantes y la evidencia de habilidad comparable.
- Enrutamiento con restricciones de coste: si la petición impone un límite duro de precio en una moneda concreta, el planificador exige evidencia compatible antes de aceptar una entrega, lo que resulta útil en pipelines con presupuesto cerrado.
- Flujos con procedencia de artefactos: en tareas donde un trabajador depende de la salida de otro y debe esperar su verificación, el grafo expone las relaciones mediante `inputs_from` y `depends_on`, y el runtime rastrea qué artefacto produce cada nodo.
- Planificación multilingüe en italiano e inglés: equipos que operan en ambos idiomas pueden enviar peticiones en texto libre en cualquiera de los dos y obtener grafos equivalentes, con cobertura variable según la redacción.
- Integración con catálogos privados: al aceptar cualquier identificador de modelo, el planificador puede enrutar hacia despliegues internos o modelos locales sin cambiar el formato de la petición.
- Validación de grafos en CI: el esquema de petición (`request.schema.json`), el de plan (`plan.schema.json`) y el de revisión (`replan.schema.json`) permiten comprobar en integración continua que los grafos generados cumplen el contrato.
- Evaluación de rutas de datos: el modelo y su runtime sirven para probar la estructura del grafo y los traspasos de datos entre nodos antes de conectar ejecutores reales que produzcan PDF, código o cálculos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a suites de fixtures locales que evalúan enrutamiento, estructura del grafo y traspasos de datos. Un escenario se considera superado cuando todas las comprobaciones de planificación requeridas tienen éxito.

| Suite | Superados | Qué comprueba |
|---|---:|---|
| Flujos de dominio | 44/44 | Manejo de PDF y ficheros (7), finanzas (7), fiabilidad web (7), software y datos (7), matemáticas (9), gráficos y especificaciones (7) |
| Tareas históricas | 10/10 | Compatibilidad con casos previos de enrutamiento y ordenación multidominio |
| Paráfrasis en italiano | 6/6 | Entrega de un resultado utilizado por una tarea posterior |
| Flujos de artefactos | 22/22 desarrollo, 13/13 reservado | Selección de habilidad, procedencia, verificación y ramas independientes |
| Contrastes de referencia | 16/16 desarrollo, 8/8 reservado | Casos de contraste de fuentes |

La model card indica que el planificador revisado supera los 24 casos de referencia de artefactos, frente a 5 en la versión anterior. Los PDF, código, cálculos y diagnósticos producidos por trabajadores requerirían ejecución y calificación separadas, por lo que estas suites no miden la calidad de las salidas de los agentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el checkpoint ocupa 4.393 bytes y la inferencia se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. El entorno de evaluación documentado usó Python 3.12 con CPU.
- Cabe en cualquier equipo con Python y PyTorch instalados.
- Opciones de despliegue: ejecución local con Python, PyTorch y Safetensors; el runtime se invoca con `python orkflow.py "<petición>"` o mediante la API `orchestrate`, `plan` y `replan`; la red compilada se carga con `OrkFlowMiniV2.from_pretrained(".")`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. OrkFlow-mini-v2 no es un LLM generativo, sino un planificador estructural de grafos multiagente con 996 parámetros y pesos generados por compilador, por lo que la comparación con modelos de lenguaje de la misma categoría no resulta aplicable con los datos disponibles.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OrkFlow-mini-v2 | 996 | No disponible | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La planificación en texto libre reconoce un rango definido de construcciones en italiano e inglés; la cobertura varía según la redacción.
- Las referencias anidadas y el contexto de conversaciones anteriores pueden requerir entradas explícitas.
- Los cuatro perfiles de demostración por defecto usan valoraciones heurísticas; no miden calidad del proveedor, tiempo de ejecución ni precio.
- Los estados `partial` y `unresolved` indican que parte del trabajo no puede comprometerse; es necesario revisar `promised`, `missing`, la evidencia de modelos y los límites antes de reintentar.
- El executor es responsable del acceso real a ficheros, las llamadas a proveedores, la aplicación del gasto y el almacenamiento de artefactos; el planificador no ejecuta esas tareas.
- El plan conserva la petición original, que puede incluir contexto privado; conviene tratarlo con las precauciones adecuadas.
- Las suites de evaluación son fixtures locales centradas en enrutamiento, estructura de grafo y traspasos de datos; no validan la calidad de las salidas producidas por los trabajadores.
- El modelo requiere el runtime en Python para reproducir el comportamiento de enrutamiento; el checkpoint por sí solo no es suficiente.
- Licencia MIT: permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/emanueleferraro/orkflow-mini-v2
- Dashboard interactivo en inglés: `benchmark-en.html`
- Dashboard interactivo en italiano: `benchmark.html`
- Compilador de pesos: `compile_weights.py`
- Esquema de petición: `request.schema.json`
- Esquema de plan: `plan.schema.json`
- Esquema de revisión: `replan.schema.json`
- Guía de migración: `MIGRATION.md`
- Petición de incidente de ejemplo: `example-request.json`
- Grafo resultante de ejemplo: `example-plan.json`
