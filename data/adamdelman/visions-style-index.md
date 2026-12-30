# adamdelman/visions-style-index

## Resumen

`visions-style-index` (fichero `discogs-styles-2026-12.idx`) es un indice de estilos musicales publicado por el usuario adamdelman en Hugging Face. No es un modelo neuronal: se trata de un indice binario de 219.516.662 bytes (unos 0,2 GB) derivado del volcado mensual de Discogs del 1 de diciembre de 2026 (fichero de releases de https://data.discogs.com), que Discogs distribuye bajo licencia CC0 1.0.

El indice contiene 22,9 millones de filas. Cada fila es un hash de 40 bits de un codigo de barras, de un par artista y titulo, o de un nombre de artista, asociado a las proporciones de generos y estilos de las ediciones registradas bajo esa clave. El fichero no almacena nombres de artistas, sellos ni lanzamientos: solo conserva los 769 nombres de generos y estilos que actuan como categorias de salida.

Su relevancia practica radica en que permite resolver de forma completamente offline el genero y los estilos de una edicion musical a partir de tres tipos de consulta (codigo de barras, artista y titulo, o artista). Al no contener datos personales ni identificadores en claro, y al heredar la licencia CC0 del origen, es reutilizable sin restricciones para clasificacion musical, catalogacion de bibliotecas o enriquecimiento de metadatos en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (indice hash; no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (consulta por clave de 40 bits) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc0-1.0 |
| Formato de pesos | indice binario `.idx` (219.516.662 bytes, SHA-256 `26a9bc4359b914403b865fd169844e71a57b958f97ac6c3ee29811aa7890b009`) |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal. El artefacto es una tabla de busqueda asociativa: cada clave es un hash de 40 bits calculado sobre el codigo de barras, sobre la concatenacion de artista y titulo, o sobre el nombre de artista, y cada valor almacena las proporciones agregadas de los generos y estilos de las ediciones de Discogs que comparten esa clave.

Los datos provienen del volcado mensual de Discogs de 2026-12-01, publicado por Discogs bajo CC0 1.0. El indice cubre 22,9 millones de filas y 769 etiquetas de genero y estilo. Los nombres de artista compartidos por varios artistas distintos se excluyen deliberadamente para evitar colisiones ambiguas. No se incluyen nombres de lanzamientos, artistas ni sellos, solo los nombres de las categorias musicales.

## Capacidades

- Resolucion offline de generos y estilos de una edicion musical a partir de tres claves: codigo de barras, artista y titulo, o nombre de artista.
- Devolucion de proporciones de genero y estilo cuando una clave agrega varias ediciones, no solo una etiqueta unica.
- Cobertura de 769 categorias de genero y estilo y 22,9 millones de filas indexadas.
- Consulta sin red, sin dependencias de modelos ni de GPU.
- Descartada la ambiguedad por nombres de artista compartidos entre varios artistas.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: no es un modelo de lenguaje.
- No dispone de soporte multilingue porque no procesa texto natural en la consulta, solo hashes.

## Casos de uso

- Catalogacion de bibliotecas musicales locales: dado un fichero con codigos de barras, el indice devuelve el genero y los estilos de cada edicion sin consultar servicios externos, lo que permite clasificar colecciones enteras sin conexion.
- Enriquecimiento de metadatos en reproductores y gestores tipo beets o MusicBrainz Picard: se consulta el indice por artista y titulo para rellenar los campos de genero y estilo cuando las etiquetas existentes estan vacias o son inconsistentes.
- Sistemas de recomendacion basados en similitud de estilo: agregando las proporciones devueltas para los artistas de un historial de escucha se construye un vector de estilos y se calcula la cercania con otros artistas del mismo indice.
- Analisis de mercado y estadisticas de genero en tiendas de discos: procesando lotes de codigos de barras se obtiene la distribucion de generos y estilos vendidos por periodo o por proveedor.
- Deteccion de errores de etiquetado en bases de datos musicales: comparar el genero asignado internamente con las proporciones devueltas por el indice permite marcar fichas sospechosas para revision manual.
- Herramientas de linea de comandos y scripts de curaduria: al ser un unico fichero con licencia CC0, se puede redistribuir junto con utilidades locales de consulta por hash sin dependencias de red ni de terceros.
- Clasificacion de generos en pipelines de ingesta de sellos discograficos: el indice actua como fuente de referencia estatica para normalizar los 769 estilos a una taxonomia comun antes de cargar los datos en un catalogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No es un modelo con tareas estandar de evaluacion (MMLU, HumanEval, GSM8K u otras); el autor solo documenta el tamano del indice (219.516.662 bytes), el numero de filas (22,9 millones), el numero de categorias (769) y el SHA-256 del fichero.

## Requisitos de hardware

- VRAM: no requiere GPU; el indice ocupa 219.516.662 bytes en disco y puede consultarse en memoria o mapeado en un equipo sin acelerador.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU y en cualquier equipo con unos 0,2 GB de almacenamiento libre; no necesita GPU de consumo.
- Opciones de despliegue: ninguna de las herramientas habituales de inferencia (vLLM, llama.cpp, Ollama, TGI) es aplicable; se requiere un script propio o una libreria que lea el fichero `.idx` y calcule los hashes de 40 bits.
- Latencia y throughput: no disponibles; al ser busquedas por hash sobre 22,9 millones de filas, la latencia dependera de la implementacion (tabla en memoria frente a lectura en disco).

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adamdelman/visions-style-index | Indice hash offline | 219.516.662 bytes | 22,9 millones de filas, 769 generos y estilos | CC0 1.0 | Hugging Face |
| Volcado de releases de Discogs (origen) | Dump completo con nombres | no disponible en la informacion | Todas las ediciones de Discogs | CC0 1.0 | data.discogs.com |
| API de Discogs | Servicio en linea | no aplica | Catalogo de Discogs | Terminos propios de Discogs | discogs.com |

No se dispone de otros artefactos comparables en la informacion proporcionada; los dos anteriores solo se citan como referencia del origen y del equivalente en linea, no como alternativas equivalentes en tamano y forma de uso.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompt en lenguaje natural; solo consultas por clave hash.
- Solo contiene 769 nombres de genero y estilo; cualquier otra taxonomia requiere mapeo por parte del usuario.
- No almacena nombres de lanzamientos, artistas ni sellos: la salida son proporciones sobre categorias, no identificadores.
- Los nombres de artista compartidos por varios artistas se excluyen, por lo que hay artistas ausentes del indice.
- Los datos provienen de un unico volcado mensual (2026-12-01); no hay actualizacion automatica.
- El indice esta desvinculado de Discogs: el autor declara no estar afiliado ni respaldado por Discogs.
- La licencia CC0 1.0 no impone restricciones de uso comercial, pero procede verificar los terminos del origen si se combina con imagenes, biografias u otros campos de Discogs.
- Creado y actualizado el 2026-12-30, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/adamdelman/visions-style-index
- Origen de los datos (volcado mensual de Discogs, CC0 1.0): https://data.discogs.com
