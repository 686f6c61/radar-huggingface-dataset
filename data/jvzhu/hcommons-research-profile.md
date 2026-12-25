# jvzhu/hcommons-research-profile

## Resumen

`jvzhu/hcommons-research-profile` no es un modelo de inteligencia artificial, sino un conjunto de datos publicado en Hugging Face que recoge una instantánea del perfil público de un miembro de Humanities Commons (HCommons), la plataforma de investigación y networking académico de la Modern Language Association. El repositorio lo mantiene el usuario `jvzhu` y contiene ficheros estructurados (`profile.json`, `commons_groups.csv`, `commons_activity.csv`, `commons_sites.csv` y `sources.csv`) que normalizan la información visible en la página pública del perfil.

El propósito del dataset es documentar de forma trazable la afiliación declarada, los grupos a los que pertenece el perfil, la actividad visible en foros y los sitios de Commons asociados, incluyendo notas de procedencia y un registro de fuentes. La instantánea se tomó el 25 de diciembre de 2026 y el propio perfil indica que aún no está completado.

Su relevancia es limitada fuera del ámbito de la investigación en humanidades digitales o de la extracción de datos de plataformas académicas: se trata de un artefacto de datos pequeño, sin licencia declarada y sin metadatos de pipeline, idiomas o etiquetas temáticas más allá de `region:us`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un dataset de perfil) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros JSON y CSV en UTF-8) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos ni un modelo entrenado. Su "arquitectura" es un esquema de datos compuesto por cinco ficheros: `profile.json` (registro normalizado del perfil con notas de procedencia), `commons_groups.csv` (una fila por grupo listado en el perfil), `commons_activity.csv` (entradas de actividad visibles y tema de foro enlazado), `commons_sites.csv` (sitio de Commons listado) y `sources.csv` (registro de fuentes y campos soportados).

Los CSV son UTF-8, delimitados por comas y con fila de cabecera; el JSON usa UTF-8 y sintaxis JSON estándar. Los datos provienen de dos fuentes identificadas: el perfil público `https://profile.hcommons.org/members/vivienjz/` (S1) y un tema de foro del grupo Contemporary Art sobre el CFP de la convención MLA 2026 (S2). Las fechas se dejan nulas cuando la fuente no las muestra y la fecha del foro solo se incluye porque la página del tema la exhibe explícitamente. No se infieren intereses de investigación a partir de la pertenencia a grupos.

## Capacidades

- Almacenamiento estructurado de un perfil académico público en JSON y CSV.
- Registro de pertenencia a grupos como asociación mostrada en el perfil, no como evidencia de liderazgo ni nombramiento formal.
- Registro de actividad visible en el perfil con enlace al tema público del foro.
- Trazabilidad mediante un registro de fuentes (`sources.csv`) con identificadores S1 y S2.
- Notas explícitas de procedencia y advertencias sobre el alcance de la verificación.
- No incluye capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al no ser un modelo de IA.

## Casos de uso

- Auditoría de procedencia de datos académicos: el fichero `sources.csv` y las notas de `profile.json` permiten reconstruir de qué página pública se extrajo cada campo y qué campos estaban soportados, útil para reproducir o revisar una extracción.
- Estudio de redes académicas en humanidades digitales: `commons_groups.csv` permite analizar la pertenencia declarada a grupos de Humanities Commons en una muestra de perfiles, siempre tratando la asociación como dato mostrado y no como afiliación verificada.
- Análisis de convocatorias y CFP: `commons_activity.csv` enlaza entradas de actividad con el tema de foro del CFP de la convención MLA 2026, lo que sirve para rastrear la difusión de llamadas a contribuciones en la plataforma.
- Ejemplo docente de esquema de datos y normalización: el repositorio ilustra un diseño limpio de separación entre registro principal (JSON), tablas relacionales (CSV) y registro de fuentes, adecuado para enseñar buenas prácticas de documentación de datasets.
- Integración en pipelines de extracción web: los CSV con cabecera y UTF-8 se cargan directamente en pandas o DuckDB para validar el esquema de futuras extracciones de perfiles HCommons.
- Control de calidad de datos incompletos: el propio dataset documenta que el perfil no está completado y que faltan intereses de investigación, lo que lo convierte en un caso práctico para diseñar reglas de validación que distingan ausencia de dato de dato negativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un conjunto de ficheros JSON y CSV de tamaño reducido.
- Cualquier máquina con un editor de texto o Python puede procesarlo; no hay inferencia asociada.
- Opciones de despliegue: carga directa con pandas, DuckDB, jq o cualquier lector de CSV/JSON; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, al no existir ejecución de modelo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros datasets de perfiles de Humanities Commons con los que comparar parámetros, licencia o cobertura.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal.
- La licencia no está declarada, por lo que el uso comercial o la redistribución quedan sin marco explícito y conviene contactar con el autor antes de reutilizar los datos.
- El perfil de origen indica que no está completado y su sección "About" no contiene una declaración explícita de intereses de investigación.
- El rol e institución mostrados se copian literalmente y no constituyen verificación independiente de matrícula, titulación, empleo o nombramiento.
- La pertenencia a grupos refleja una asociación mostrada en el perfil, no liderazgo, nombramiento formal ni grado de participación.
- Las fechas son nulas cuando la fuente no las muestra; la fecha del foro solo se incluye porque la página del tema la exhibe.
- Los datos son una instantánea del 25 de diciembre de 2026 y pueden quedar obsoletos si el perfil cambia.
- El repositorio registra 0 descargas y 0 likes, sin pipeline ni idiomas declarados, lo que sugiere un uso muy limitado y metadatos incompletos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jvzhu/hcommons-research-profile
- Perfil de origen (S1): https://profile.hcommons.org/members/vivienjz/
- Tema de foro del grupo Contemporary Art (S2): https://hcommons.org/groups/contemporary-art/forum/topic/cfp-2026-mla-convention-17/
