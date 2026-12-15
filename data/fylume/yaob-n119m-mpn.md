# fylume/yaob-n119m-mpn

## Resumen

Yaob N119M network 1.0.0 (FG-MPN network) es una red de conocimiento de solo lectura desarrollada por Fylume que contiene 119.733.309 registros estructurados con procedencia (119.176.842 validados y 556.467 marcados como `quarantined`). No es un modelo de lenguaje ni tiene parámetros: es un almacén de entidades y relaciones que se empareja con un núcleo cognitivo compatible (cualquier core con API compatible con OpenAI) a través del runtime FG-MPN o de MPN Studio para responder preguntas con citas verificables.

La red se construyó a partir de OpenAlex (70,2 millones de registros validados), entidades de Wikidata (43,4 millones), lexemas de Wikidata (5,5 millones), la red Yaob N10K (10.000) y 110 extractos de Wikipedia en inglés. Almacena 280.844.705 filas de aristas y ocupa 39,86 GB distribuidos en 324 ficheros. Su relevancia actual radica en que ofrece una alternativa a la generación aumentada por recuperación basada en embeddings: la recuperación se hace mediante índices exactos de título y recorrido de relaciones, sin vectores, y las respuestas del núcleo cognitivo llevan citas de los nodos consultados.

El proyecto original (MPN-14B) se detuvo el 13 de noviembre de 2026 en torno a los 119 millones de nodos, muy por debajo del objetivo de 14.000 millones; el nombre "N119M" refleja lo que realmente contiene el almacén.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: almacén de conocimiento FG-MPN 0.2.2 (`fgmpn-manifest/2`, generación 3) con 64 segmentos de registros y 64 ficheros de aristas |
| Parametros totales | No aplica (0 parámetros; 119.733.309 registros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de contexto; la recuperación se hace por índices y recorrido de 1-2 saltos) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (contenido mayoritariamente en inglés: Wikidata, OpenAlex y 110 extractos de Wikipedia en inglés) |
| Licencia | CC BY-SA 4.0 (base de datos completa); Wikidata, lexemas de Wikidata y OpenAlex son CC0 1.0 por separado |
| Formato de pesos | FG-MPN: `store/segments/seg-*.fgs`, `sed-*.fse`, sidecars en `store/index/`, manifiesto `fylume-release.json` con SHA-256 |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual: la red es un almacén estructurado de registros con procedencia construido a partir de fuentes externas. Cada registro contiene título, alias, afirmaciones y procedencia; las relaciones se almacenan como filas de aristas (280.844.705 en total, de las cuales 18.742.569 cuelgan de nodos almacenados y 262.102.136 son aristas entrantes cuyo origen no es un nodo almacenado, principalmente enlaces autor-a-obra de OpenAlex).

El formato FG-MPN 0.2.2 organiza los datos en 64 segmentos de registros enrutados por el primer byte del identificador de nodo, 64 ficheros de aristas y sidecars de índice (índice exacto de título, orden de búsqueda, longitudes de documento y medias). El almacén es de solo lectura y se accede mediante memoria mapeada, por lo que el consumo de RAM es bajo. La búsqueda sigue la regla v1: solo devuelve registros validados, de modo que los 556.467 registros en cuarentena no aparecen por título, no se usan como evidencia y no se citan. Respecto a una conversión interna anterior de 119.733.345 registros, se eliminaron 36 derivados de FineWeb-Edu por restricciones de licencia y se reconstruyeron los 26 segmentos afectados y todos sus sidecars.

## Capacidades

- Almacenamiento y recuperación de entidades estructuradas con procedencia (títulos, alias, afirmaciones, fuentes).
- Búsqueda exacta por título mediante índices propios, sin embeddings ni búsqueda vectorial.
- Recorrido de relaciones por saltos (`fgmpn traverse store wd:Q42 --depth 2`), con soporte para consultas de uno y dos saltos.
- Emparejamiento con cualquier núcleo cognitivo con API compatible con OpenAI a través de MPN Studio 0.6.0 o superior, que entrega los registros recuperados como nodos numerados para que las respuestas incluyan citas.
- Exploración de solo lectura mediante MPN Studio 0.5.0 o superior y mediante la CLI `fgmpn` (comandos `verify`, `search`, `get`, `traverse`).
- Verificación de integridad del almacén mediante `SHA256SUMS` y `fgmpn verify store`.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente por sí misma: esas funciones dependen del núcleo cognitivo con el que se empareje.

## Casos de uso

- Respuesta a preguntas de entidades con citas: emparejando la red con un core compatible con OpenAI vía MPN Studio 0.6.0, el sistema localiza las entidades nombradas en la pregunta mediante los índices del almacén, sigue relaciones uno o dos saltos y entrega los registros como nodos numerados; el core responde citando esos nodos, lo que permite auditar cada afirmación.
- Asistentes de investigación bibliográfica: los 70,2 millones de registros de OpenAlex permiten resolver autores, obras y enlaces autor-a-obra para construir listados de publicaciones o trayectorias de citación sin depender de un motor de búsqueda externo.
- Enriquecimiento de catálogos y bases de datos internas: la combinación de entidades y lexemas de Wikidata (43,4 millones y 5,5 millones respectivamente) sirve para normalizar nombres, alias y afirmaciones de entidades en pipelines de datos.
- Sistemas de preguntas y respuestas de dominio acotado: para preguntas dentro de la cobertura de la red, un core de 4.000 millones de parámetros pasó de 20/100 a 85/100 en preguntas de un salto y de 1/30 a 22/30 en preguntas de dos saltos en la suite interna de Fylume; fuera de cobertura no hay beneficio.
- Despliegues con requisitos de trazabilidad: al no usar embeddings ni copias del almacén y al leerlo mapeado en memoria, la red se puede consultar in situ en entornos donde no se permite enviar datos a servicios vectoriales externos.
- Exploración interactiva de grafos de conocimiento: con MPN Studio 0.5.0 o la CLI `fgmpn`, un analista puede buscar por título, recuperar un nodo por identificador (`wd:Q42`) y recorrer vecinos a profundidad 2 para inspeccionar relaciones.
- Sustitución de núcleo cognitivo sin tocar los datos: al estar la red separada del core, se puede cambiar el modelo que genera las respuestas sin reconstruir ni reindexar el almacén.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una medición interna de Fylume (no es un benchmark) sobre una suite de 130 preguntas de cola larga (100 de un salto y 30 de dos saltos, con verdad de referencia tomada de afirmaciones de Wikidata), escrita por el mismo equipo y con arnés no publicado:

| Configuración | Un salto (de 100) | Dos saltos (de 30) |
|---|---:|---:|
| Core de 4.000 millones de parámetros solo | 20 | 1 |
| Core + red leída con FG-MPN | 85 | 22 |
| Core + red leída con el lector v1 anterior | 86 | 22 |

## Requisitos de hardware

- Disco: aproximadamente 37 GiB necesarios para descargar y verificar el almacén (39,86 GB en 324 ficheros).
- RAM: consumo bajo, ya que el almacén se accede mediante memoria mapeada; no requiere cargar los 39,86 GB en memoria.
- VRAM: no aplica a la red en sí; la VRAM necesaria depende exclusivamente del núcleo cognitivo con el que se empareje.
- GPU recomendadas: no disponibles para la red; las del core emparejado.
- Cabe en GPU de consumo: sí en la medida en que lo haga el core emparejado; la red no consume VRAM.
- Opciones de despliegue: runtime `fgmpn` v0.2.2 sobre Python 3.12 (https://github.com/sarja-technologies/fgmpn) o MPN Studio 0.5.0+ para exploración y 0.6.0+ para respuesta a preguntas; descarga con `hf download fylume/yaob-origin-n119m --local-dir yaob-origin-n119m`.
- Latencia y throughput: no disponibles. La model card solo indica que la recuperación se hace mediante índices propios y recorrido de uno o dos saltos, sin embeddings.

## Comparativa con modelos similares

No hay modelos comparables directos en la información disponible: la red no es un modelo de parámetros, sino un almacén de conocimiento emparejable con cualquier core compatible con OpenAI. Como referencia de la misma categoría funcional (recuperación de conocimiento estructurado), las alternativas serían bases de datos de grafos o índices de entidades construidos sobre Wikidata y OpenAlex, pero no se han proporcionado datos de esas alternativas en la información disponible.

| Aspecto | Yaob N119M network 1.0.0 | Alternativas de la misma categoría |
|---|---|---|
| Parámetros | 0 (119.733.309 registros) | No disponible |
| Contexto | No aplica (recuperación por índices, 1-2 saltos) | No disponible |
| Rendimiento | 85/100 un salto y 22/30 dos saltos con core de 4.000 millones (medición interna) | No disponible |
| Licencia | CC BY-SA 4.0 | No disponible |
| Disponibilidad | Hugging Face, 39,86 GB, solo lectura | No disponible |

## Limitaciones y advertencias

- Los registros son datos estructurados de entidades (títulos, alias, afirmaciones, procedencia) de Wikidata, OpenAlex y lexemas, más 110 extractos de Wikipedia: no es un corpus de texto ni una enciclopedia.
- No tiene embeddings: la recuperación depende de coincidencia exacta de título y de recorrido de relaciones, por lo que preguntas fuera de la cobertura de la red no obtienen beneficio.
- Las afirmaciones conservan la representación de Wikidata sin calificadores, de modo que un nodo con varios valores puede mezclar valores históricos y actuales; la regla derivada `closure.P131@2` de Fylume existe por ese motivo y no forma parte de esta versión.
- El almacén es de solo lectura: no admite escritura ni actualización de la red.
- 556.467 registros (aproximadamente el 0,5 % de los segmentos muestreados, todos de Wikidata en esa muestra) están en estado `quarantined`; no aparecen por título, no se usan como evidencia y no se citan, pero se devuelven si se piden por identificador con su estado.
- El proyecto original no alcanzó su objetivo: el almacén MPN-14B se detuvo en torno a 119 millones de nodos frente a los 14.000 millones previstos.
- La licencia CC BY-SA 4.0 de la base de datos completa es la más restrictiva de sus contenidos e impone obligaciones de atribución y compartición; los registros de Wikidata, lexemas de Wikidata y OpenAlex son CC0 1.0 por separado. Hay que consultar `ATTRIBUTION.md` para fuentes, versiones y créditos exigidos.
- Se eliminaron 36 registros derivados de FineWeb-Edu por restricciones de licencia; los 26 segmentos afectados y todos sus sidecars se reconstruyeron.
- Las cifras de relaciones de manifiestos anteriores de Fylume (1.693.590.449) no coinciden con las contadas desde los datos (280.844.705); esta versión solo declara la segunda.
- La medición de rendimiento es interna, sobre una suite de 130 preguntas escrita por el mismo equipo y con arnés no publicado: no debe tratarse como un benchmark independiente.
- Este repositorio contiene solo la red; el modelo completo (núcleo cognitivo, red y runtime en una descarga) es Yaob N119M-C4B. El comando de descarga de la model card apunta a `fylume/yaob-origin-n119m`, distinto del identificador del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fylume/yaob-n119m-mpn
- Modelo completo Yaob N119M-C4B: https://huggingface.co/fylume/yaob-n119m-c4b
- Runtime FG-MPN v0.2.2: https://github.com/sarja-technologies/fgmpn
- Notas de la versión MPN Studio v0.6.0: https://github.com/sarja-technologies/mpn-studio/releases/tag/v0.6.0
