# fylume/yaob-origin-n119m

## Resumen

`fylume/yaob-origin-n119m` no es un modelo de lenguaje, sino una red de conocimiento de solo lectura empaquetada en formato FG-MPN (Modular Persistent Network) y pensada para acoplarse a un núcleo cognitivo compatible. La publica el proyecto Fylume y contiene 119.733.309 registros (119.176.842 validados y 556.467 marcados como `quarantined`) extraídos de OpenAlex, Wikidata (entidades y lexemas), una red previa N10K y 110 extractos de Wikipedia en inglés. Ocupa 39,86 GB repartidos en 324 ficheros y declara 280.844.705 filas de aristas almacenadas.

Su relevancia no está en la generación de texto, que no realiza, sino en servir como capa de recuperación estructurada y trazable: un runtime como MPN Studio localiza entidades mediante los índices propios del store, sigue relaciones uno o dos saltos y entrega los registros al núcleo LLM como nodos numerados para que las respuestas lleven citas. El autor reporta que un núcleo de 4.000 millones de parámetros pasa de 20/100 aciertos en preguntas de un salto a 85/100 al leer esta red a través de FG-MPN.

El repositorio aloja únicamente la red. El paquete completo con núcleo cognitivo y runtime se distribuye aparte como `fylume/yaob-n119m-c4b`. El origen es el store de construcción MPN-14B, detenido el 13 de noviembre de 2026 en torno a 119 millones de nodos, muy por debajo del objetivo de 14.000 millones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FG-MPN 0.2.2 (`fgmpn-manifest/2`, generación 3): store de registros y aristas, no es una red neuronal |
| Parametros totales | 0 (la red no tiene parámetros; el núcleo cognitivo se distribuye aparte) |
| Parametros activos | no disponible (no aplica, no es MoE) |
| Longitud de contexto | no disponible (no aplica; el acceso es por índice exacto de título, búsqueda y recorrido de aristas) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible en metadatos; el contenido proviene de Wikidata, Wikidata lexemes, OpenAlex y 110 extractos de Wikipedia en inglés |
| Licencia | CC BY-SA 4.0 (base de datos completa); los registros de Wikidata, lexemas y OpenAlex son CC0 1.0 por sí mismos |
| Formato de pesos | FG-MPN: 64 segmentos `store/segments/seg-*.fgs`, 64 ficheros de aristas `sed-*.fse` y sidecars en `store/index/` (índice exacto de título, orden de búsqueda, longitudes de documento y medias) |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual: el artefacto es un almacén persistente de registros y relaciones. El formato FG-MPN 0.2.2, generación 3, particiona los registros en 64 segmentos enrutados por el primer byte del identificador de nodo, con un fichero de aristas por partición y sidecars para búsqueda y recuperación. El store es de solo lectura y se abre mapeado en memoria, por lo que el consumo de RAM es bajo frente a los 39,86 GB en disco.

La composición por fuente es: OpenAlex con 70.249.568 registros validados, entidades de Wikidata con 43.369.020, lexemas de Wikidata con 5.548.144, la red Yaob N10K con 10.000 y 110 extractos de Wikipedia en inglés. Las relaciones suman 280.844.705 filas de aristas, de las cuales 18.742.569 cuelgan de nodos almacenados y 262.102.136 son aristas entrantes cuyo origen no es un nodo almacenado (mayoritariamente enlaces autor-obra de OpenAlex). El autor corrige explícitamente una cifra anterior de 1.693.590.449 relaciones presente en manifiestos de packs de Fylume.

Respecto a una conversión interna previa de 119.733.345 registros, se eliminaron 36 derivados de FineWeb-Edu por restricciones de licencia: se reconstruyeron los 26 segmentos afectados y sus sidecars, mientras los otros 38 segmentos y los 64 ficheros de aristas quedaron idénticos byte a byte. Ninguna arista toca esos registros.

## Capacidades

- Almacenamiento y recuperación de registros estructurados de entidades con procedencia (títulos, alias, afirmaciones y origen).
- Búsqueda por título exacto y búsqueda ordenada mediante los sidecars del store.
- Recorrido de relaciones por identificador de nodo, con profundidad configurable (`fgmpn traverse --depth 2`).
- Verificación de integridad del store (`fgmpn verify store`) y comprobación de sumas SHA-256 con `SHA256SUMS` y `fylume-release.json`.
- Servicio de evidencia para un núcleo LLM compatible con OpenAI: MPN Studio 0.6.0 o superior localiza entidades, sigue uno o dos saltos y entrega los registros como nodos numerados para respuestas con citas.
- Filtrado de calidad: los registros en estado `quarantined` no se devuelven en búsquedas por título, no se usan como evidencia y no se citan; solo se recuperan pidiéndolos por identificador.
- No incluye búsqueda semántica ni embeddings, ni generación de texto propia.

## Casos de uso

- Respuestas con citas verificables sobre entidades: acoplar el store a un núcleo OpenAI-compatible permite que cada afirmación se respalde con un nodo numerado del que se conoce la fuente, lo que resulta adecuado en dominios donde la trazabilidad es un requisito.
- Enriquecimiento de pipelines de datos científicos: los 70,2 millones de registros de OpenAlex y sus enlaces autor-obra permiten resolver autores, obras y afiliaciones en procesos de análisis bibliométrico sin depender de la API en línea.
- Desambiguación de entidades en textos: el índice exacto de título y los alias de más de 43 millones de entidades de Wikidata sirven para normalizar menciones a identificadores estables antes de almacenar o indexar documentos.
- Sistemas de preguntas y respuestas de un salto y dos saltos: el recorrido de aristas con profundidad 2 cubre consultas del tipo "qué relación hay entre X e Y" con evidencia estructurada, escenario en el que el autor mide 85/100 y 22/30 frente a 20/100 y 1/30 sin la red.
- Construcción de grafos de conocimiento internos: el store puede actuar como referencia de solo lectura para validar o completar grafos propios, comparando identificadores y afirmaciones sin modificarlo.
- Auditoría de licencias y procedencia: al conservar la fuente de cada registro y documentar en `ATTRIBUTION.md` versiones y créditos exigidos, el store facilita revisiones de cumplimiento en productos que mezclan datos CC0 y CC BY-SA.
- Evaluación de núcleos cognitivos: sirve como banco fijo de evidencia para comparar distintos LLM acoplados al mismo store, ya que cambiar el núcleo no altera la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta una medición interna que no califica como benchmark: sobre una suite de 130 preguntas de cola larga (100 de un salto y 30 de dos saltos, con verdad de referencia tomada de afirmaciones de Wikidata), un mismo núcleo de 4.000 millones de parámetros obtuvo 20/100 y 1/30 en solitario, y 85/100 y 22/30 leyendo esta red a través de FG-MPN (86 y 22 con el lector v1 anterior). La suite la escribió el mismo equipo, es pequeña y el arnés de evaluación no está publicado.

## Requisitos de hardware

- Disco: aproximadamente 37 GiB necesarios para descargar y verificar el store de 39,86 GB.
- Memoria: consumo bajo, ya que el store se abre mapeado en memoria en lugar de cargarse completo.
- GPU: no se requiere GPU para servir la red; el núcleo cognitivo acoplado determina los requisitos de VRAM (en las mediciones del autor, un núcleo de 4.000 millones de parámetros).
- Despliegue: Python 3.12 con el runtime `fgmpn` v0.2.2 (repositorio `sarja-technologies/fgmpn`) o MPN Studio, que lo incluye; 0.5.0 o superior abre y explora el store en solo lectura y 0.6.0 o superior responde preguntas a partir de él.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Yaob N119M (esta red) | Núcleo LLM de 4.000 M (medido por el autor) | Búsqueda web o API de Wikidata en línea |
|---|---|---|---|
| Naturaleza | Store FG-MPN de solo lectura | Modelo generativo | Servicio externo |
| Parámetros | 0 | 4.000 millones (según la medición) | no aplica |
| Registros | 119.733.309 | no aplica | variable |
| Contexto | no aplica (índice y recorrido) | no disponible | no aplica |
| Aciertos un salto | no aplica | 20/100 en solitario; 85/100 con la red | no disponible |
| Aciertos dos saltos | no aplica | 1/30 en solitario; 22/30 con la red | no disponible |
| Licencia | CC BY-SA 4.0 | no disponible | según el servicio |
| Disponibilidad | Hugging Face, 39,86 GB | paquete `yaob-n119m-c4b` | en línea |

## Limitaciones y advertencias

- No es un modelo ni un corpus de texto: contiene datos estructurados de entidades (títulos, alias, afirmaciones y procedencia) más 110 extractos de Wikipedia; no es una enciclopedia.
- No incluye embeddings ni búsqueda semántica; la recuperación depende de índices de título y de recorrido de aristas.
- Las afirmaciones conservan la representación de Wikidata sin calificadores, por lo que un nodo con varios valores puede mezclar datos históricos y actuales. La regla derivada `closure.P131@2` de Fylume no forma parte de esta release.
- Los 556.467 registros en cuarentena (aproximadamente el 0,5 % de los segmentos muestreados, todos de Wikidata en la muestra) quedan fuera de la búsqueda y no deben usarse como evidencia; solo se recuperan por identificador.
- Fuera de su cobertura temática, usar la red no aporta beneficio, según el propio autor.
- La licencia de la base de datos es CC BY-SA 4.0, la más restrictiva de sus contenidos; el uso comercial exige cumplir las obligaciones de atribución y compartir igual, con los créditos detallados en `ATTRIBUTION.md`.
- El store es de solo lectura: no admite escritura ni actualización de registros.
- La cifra de relaciones de manifiestos anteriores (1.693.590.449) era incorrecta; la cifra válida es 280.844.705.
- El origen se detuvo en torno a 119 millones de nodos frente a un objetivo de 14.000 millones, por lo que la cobertura es parcial respecto al plan inicial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fylume/yaob-origin-n119m
- Paquete completo con núcleo y runtime: https://huggingface.co/fylume/yaob-n119m-c4b
- Runtime FG-MPN: https://github.com/sarja-technologies/fgmpn
- MPN Studio v0.6.0 (detalles y mediciones): https://github.com/sarja-technologies/mpn-studio/releases/tag/v0.6.0
