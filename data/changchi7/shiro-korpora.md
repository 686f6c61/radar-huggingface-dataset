# ChangChi7/shiro-korpora

## Resumen

`ChangChi7/shiro-korpora` no es un modelo de lenguaje, sino un repositorio de tipo model que el propio autor describe como legado. Segun su model card, el contenido activo se ha trasladado a un repositorio de tipo dataset con el mismo identificador (`ChangChi7/shiro-korpora`), y este repositorio de modelo conserva unicamente archivos comprimidos que no estan presentes en el dataset. El peso del repositorio es de 4,7 GB.

El contenido consiste en corpus comprimidos en formato `tar.gz`. El archivo principal, `korpus500/all.tar.gz`, ocupa aproximadamente 4,5 GB y descomprime a unos 12 GB de texto original. Segun la documentacion, contiene 19 categorias de tareas, con nombres en aleman que apuntan a un corpus orientado a matematicas y razonamiento (algebra, bruch, geometrie, gleichung, prozent, potenzen, logic, seq, quant, entre otras). Tambien se incluyen dos corpus mixtos, `mix46/all.tar.gz` y `mix77/all.tar.gz`.

La relevancia de esta ficha es fundamentalmente practica: quien llegue al repositorio esperando un modelo encontrara un contenedor de datos. No hay pesos, no hay arquitectura, no hay tokenizador ni pipeline declarado. Cualquier evaluacion de capacidades, rendimiento o despliegue carece de sentido con la informacion disponible, y asi se refleja en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los nombres de las categorias estan en aleman) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el contenido son archivos `tar.gz` con corpus de texto |
| Tamano del repositorio | 4,7 GB |
| Contenido declarado | `korpus500/all.tar.gz` (~4,5 GB comprimidos, ~12 GB descomprimidos), `mix46/all.tar.gz`, `mix77/all.tar.gz` |
| Categorias del corpus principal | 19 (algebra, bruch, detektiv, einheit, folge, formel, geometrie, gleichung, kontext, logic, potenzen, prozent, quant, regel, seq, vielfalt, zahl, entre otras) |
| Modelos auxiliares | `bruch-ohne-kuerzen` y `paraphrasen`, trasladados al repositorio de dataset y ya no presentes aqui |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-11-22 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No disponible. El repositorio no incluye pesos, configuracion de modelo, tokenizador ni artefactos de entrenamiento. La model card no describe ninguna arquitectura de red neuronal ni proceso de entrenamiento, y el autor lo declara explicitamente como un resto legado cuyo contenido sustantivo vive ahora en un repositorio de tipo dataset.

Lo unico documentado es la naturaleza de los datos: un corpus principal de unos 12 GB descomprimidos organizado en 19 categorias de tareas, con terminologia alemana que sugiere ejercicios de matematicas (fracciones, ecuaciones, potencias, porcentajes, geometria), logica y secuencias. Los corpus `mix46` y `mix77` se describen solo como "gemischt" (mixtos), sin detalle de composicion, numero de tokens, procedencia ni proceso de filtrado. No hay informacion sobre licencias de los datos de origen, lo que es un punto critico para cualquier uso posterior.

## Capacidades

- El repositorio no contiene un modelo ejecutable, por lo que no tiene capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.
- No dispone de modo thinking, vision ni audio.
- La unica funcionalidad real es el almacenamiento de corpus comprimidos descargables y descomprimibles con `tar xzf all.tar.gz`.

## Casos de uso

- Construccion de datasets de entrenamiento matematico: el corpus `korpus500` agrupa ejercicios en 19 categorias (algebra, gleichung, geometrie, prozent), lo que permite generar conjuntos supervisados para ajuste fino de modelos orientados a resolucion de problemas paso a paso. Requiere auditar la calidad y la procedencia de cada categoria antes de usarlo.
- Generacion de datos sinteticos de refuerzo: las categorias `seq`, `folge` y `logic` pueden servir como semillas para plantillas de problemas y sus variaciones, siempre que se valide la correccion de las soluciones asociadas.
- Evaluacion interna de razonamiento cuantitativo: los subconjuntos `quant`, `zahl` y `einheit` permiten construir un banco de pruebas propio para medir modelos en tareas numericas, aunque sin garantia de que las etiquetas esten verificadas.
- Investigacion sobre composicion de corpus: los archivos `mix46` y `mix77` permiten estudiar mezclas de datos y su efecto en el ajuste fino, comparando contra el corpus principal.
- Reproducibilidad de experimentos: al estar comprimido y versionado en un repositorio con fechas de creacion y actualizacion, sirve como referencia fija para replicar entrenamientos previos del autor.
- Archivado y migracion de datos: util para quien necesite recuperar los archivos que el autor ya no mantiene en el repositorio de dataset, dado que este model repo es el unico lugar donde permanecen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- No aplica inferencia: no hay pesos que cargar en GPU ni en CPU.
- Almacenamiento: se necesitan al menos 4,7 GB para la descarga completa y unos 12 GB adicionales de espacio libre para descomprimir `korpus500/all.tar.gz`, mas el espacio correspondiente a `mix46` y `mix77`.
- Memoria: el procesamiento del corpus depende de la herramienta que se use; para el preprocesado de texto de 12 GB conviene disponer de al menos 16 GB de RAM si se carga en memoria de forma ingenua, y de bastante mas si se tokeniza en paralelo.
- GPU: no se requiere GPU para el uso previsto del repositorio. Cualquier entrenamiento derivado necesitara hardware segun el modelo que se ajuste, no segun este repositorio.
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI. Las herramientas relevantes son `tar`, utilidades de procesamiento de texto y frameworks de entrenamiento que consuman el corpus.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no contiene un modelo. Como referencia de categoria, los repositorios de datasets de matematicas (por ejemplo, conjuntos de problemas con solucion) se comparan por numero de ejemplos, cobertura de temas y licencia de los datos; en este caso no se dispone de ninguno de esos datos de forma verificable.

## Limitaciones y advertencias

- El repositorio esta marcado por el propio autor como legado; el contenido vivo se encuentra en un repositorio de tipo dataset con el mismo nombre, lo que puede provocar confusión al enlazar o descargar.
- No hay licencia declarada, lo que impide determinar si el uso comercial del corpus es legal. Tratarlo como no apto para produccion hasta que el autor lo aclare.
- No se documenta la procedencia de los datos ni su metodo de filtrado; existe riesgo de contenido duplicado, erroneo o con derechos de terceros.
- Los nombres de las categorias estan en aleman, pero no se declara el idioma real del texto ni su calidad linguistica.
- No hay verificacion de que las soluciones o etiquetas del corpus sean correctas; usarlo para entrenamiento supervisado sin auditoria puede propagar errores.
- El modelo card mezcla idiomas (aleman e ingles) y no ofrece checksums ni versionado de los archivos comprimidos, lo que dificulta la reproducibilidad.
- Cero descargas y cero likes en el momento de la consulta: no hay senal de uso ni de validacion por parte de la comunidad.
- No debe citarse como modelo en articulos o comparativas; es un contenedor de datos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/ChangChi7/shiro-korpora
- Repositorio de dataset con el contenido activo (mismo identificador, tipo dataset): https://huggingface.co/datasets/ChangChi7/shiro-korpora
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos asociados.
