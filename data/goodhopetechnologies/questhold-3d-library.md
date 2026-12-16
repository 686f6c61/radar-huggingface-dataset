# GoodhopeTechnologies/questhold-3d-library

## Resumen

QuestHold 3D Library es un repositorio de activos 3D empaquetado por Goodhope Technologies LLC para su aplicación QuestHold AI, no un modelo de lenguaje ni de visión por computador. Contiene 4.470 modelos 3D (criaturas, objetos, props, edificios y personas), cada uno en dos niveles de detalle (LOD), junto con sus etiquetas léxicas en inglés y español y sus zonas de color definidas en `library_full.json`, todo empaquetado en el formato de malla propio de la aplicación, QHM1 (`library_full.qhm`).

El repositorio ocupa 1,2 GB y agrega activos procedentes de múltiples fuentes con licencias CC0 1.0, CC BY 4.0 y CC BY 3.0 (Grab3D, Quaternius, Gobkit, KayKit, Polygonal Mind 100Avatars, Poly Pizza, Sketchfab vía Objaverse y un escaneo de Smithsonian Open Access), más modelos generados internamente con identificadores `gen_*`. Todos los activos fueron limpiados, reducidos, recoloreados y re-zonificados para QuestHold AI.

Es relevante para desarrolladores de videojuegos y herramientas 3D que necesiten un catálogo grande, etiquetado bilingüe y con metadatos de licencia por activo, listo para integrar en pipelines de generación procedural o selección asistida de assets. No debe confundirse con un modelo de IA: el repositorio no incluye pesos, tokenizador ni arquitectura de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de activos 3D, no modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Etiquetas léxicas en inglés y español por activo |
| Licencia | cc0-1.0-and-cc-by-4.0-and-own (mixta, por activo) |
| Formato de pesos | QHM1 (`library_full.qhm`), formato de malla propio; metadatos en JSON (`library_full.json`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay arquitectura de red neuronal, dataset de entrenamiento ni proceso de ajuste (RLHF/DPO). El repositorio es un paquete de datos estructurado que combina mallas 3D en formato QHM1 con un índice JSON que describe cada activo (identificador, título, autor, página de origen, sitio y licencia), además de palabras clave en inglés y español y zonas de color.

El pipeline de construcción se documenta en la model card como `tool/models/library` con los scripts `select.py`, `batch.py`, `qh_library.py` y `pack.py` dentro del código fuente de QuestHold AI. Los activos originales fueron limpiados, reducidos (dos LOD por modelo), recoloreados y re-zonificados antes de empaquetarse. La atribución de los activos CC BY se recoge en `CREDITS.md`.

## Capacidades

- Catálogo de 4.470 modelos 3D organizados en cinco categorías: criaturas, objetos, props, edificios y personas.
- Dos niveles de detalle (LOD) por modelo, útil para renderizado adaptativo según distancia o presupuesto de polígonos.
- Etiquetado léxico bilingüe (inglés y español) por activo, apto para búsqueda y filtrado.
- Zonas de color definidas por modelo, pensadas para recoloreado programático.
- Metadatos completos de origen y licencia por activo en `library_full.json` (sitio, título, página, autor, licencia).
- Formato de malla propio QHM1, consumible por la aplicación QuestHold AI.
- No incluye inferencia, generación de texto, visión, tool calling ni capacidades de agente.

## Casos de uso

- Poblado procedural de escenarios: el índice JSON permite filtrar por categoría (props, edificios, criaturas) y por etiqueta léxica para instanciar activos coherentes con el bioma o la temática, usando los dos LOD para gestionar el presupuesto de polígonos.
- Búsqueda multilingüe de activos: las palabras en inglés y español por modelo permiten construir un buscador interno o un selector en editor que responda a consultas en ambos idiomas.
- Recoloreado automático de assets: las zonas de color por modelo facilitan variaciones cromáticas por facción, bioma o estilo sin reautoría manual.
- Prototipado rápido de juegos: 4.470 activos con licencias permisivas (CC0 y CC BY) permiten montar vertical slices y demos jugables sin negociar licencias individuales.
- Auditoría de cumplimiento de licencias: el campo `source` de cada registro y `CREDITS.md` permiten generar informes de atribución automáticos para builds comerciales.
- Integración en pipelines de importación: los scripts `select.py`, `batch.py`, `qh_library.py` y `pack.py` documentan el flujo de conversión al formato QHM1 y sirven de referencia para reempaquetar subconjuntos.
- Dataset de investigación en 3D: el catálogo etiquetado y con LOD doble puede usarse como base para experimentos de clasificación, recuperación o generación de activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM de inferencia: no es un modelo neuronal. El requisito principal es almacenamiento (1,2 GB para el repositorio completo) y memoria para cargar el índice JSON y las mallas en el motor o herramienta 3D.
- GPU recomendada: cualquiera capaz de renderizar el motor de destino; no hay requisito específico derivado del repositorio.
- Cabe en cualquier equipo consumer en términos de almacenamiento; el coste de renderizado depende del número de activos instanciados y del LOD seleccionado.
- Opciones de despliegue: carga directa en la aplicación QuestHold AI (formato QHM1) o conversión previa mediante los scripts `select.py`, `batch.py`, `qh_library.py` y `pack.py` a otros formatos de malla.
- Latencia y throughput: no disponibles; dependen del motor de renderizado y del número de activos cargados.

## Comparativa con modelos similares

| Repositorio | Tipo | Tamano | Contenido | Licencia | Etiquetado |
|---|---|---|---|---|---|
| QuestHold 3D Library | Catálogo de activos 3D | 1,2 GB | 4.470 modelos, 2 LOD, QHM1 | Mixta CC0 / CC BY 4.0 / CC BY 3.0 / propia | Inglés y español, zonas de color |
| Objaverse | Catálogo de activos 3D | No disponible | Millones de modelos de Sketchfab | Mixta por activo | Metadatos de origen |
| Poly Pizza | Catálogo de activos 3D | No disponible | Modelos CC0 y CC BY de múltiples autores | CC0 / CC BY | Etiquetas básicas |
| Quaternius packs | Packs de activos 3D | No disponible | Packs temáticos | CC0 | Por pack |

La ventaja diferencial de QuestHold 3D Library es el etiquetado bilingüe, las zonas de color por activo y un formato empaquetado único (QHM1) con índice JSON unificado; su desventaja es que el formato es propietario y requiere conversión para motores estándar.

## Limitaciones y advertencias

- No es un modelo de IA: no ofrece generación, razonamiento ni inferencia. Cualquier expectativa de ese tipo es incorrecta.
- Licencia mixta: los activos CC BY 4.0 y CC BY 3.0 exigen atribución por título, autor y página; el uso comercial requiere revisar `CREDITS.md` y el campo `source` de cada registro.
- Los modelos con identificador `gen_*` son propiedad de Goodhope Technologies LLC y su uso está restringido a QuestHold AI según la model card; no son libres para redistribución arbitraria.
- El formato QHM1 es propietario: para usar los activos fuera de QuestHold AI hay que convertirlos con el pipeline documentado, y no se garantiza compatibilidad directa con motores como Unity, Unreal o Godot.
- Todos los activos fueron modificados (limpieza, reducción, recoloreado y re-zonificado); no son réplicas fieles de los originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria ni incidencias reportadas.
- No se especifican requisitos de motor, versiones mínimas ni formato de coordenadas; conviene validar la importación antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/GoodhopeTechnologies/questhold-3d-library
- Grab3D: https://grab3d.com
- Quaternius: https://quaternius.com
- Gobkit: https://gobkit.com
- KayKit (Kay Lousberg): https://kaylousberg.itch.io
- Polygonal Mind 100Avatars: https://github.com/PolygonalMind/100Avatars
- Poly Pizza: https://poly.pizza
- CC0 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Sketchfab: https://sketchfab.com
