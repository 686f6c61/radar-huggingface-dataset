# alwamry-qiraat/qiraat-tafsir

## Resumen

`alwamry-qiraat/qiraat-tafsir` es un repositorio de datos publicado en Hugging Face por el usuario `alwamry-qiraat`, no un modelo de lenguaje. Contiene un corpus estructurado de libros de tafsir (exégesis coránica) empaquetados como ficheros JSON comprimidos con gzip, organizados por libro y por sura (1 a 114), junto con un índice general en `tafsir/index.json`. El tamaño del repositorio es de 0,1 GB.

El propósito declarado en la model card es servir de fuente de datos para la aplicación «قراءات» (Qiraat), que descarga el contenido sura a sura bajo demanda; el repositorio sustituye a un antiguo despliegue en GitHub Pages. La model card está redactada en árabe y describe el esquema de ficheros (`tafsir/<id>/<surah>.json.gz`) y la verificación de integridad mediante JSON válido al descargar.

La relevancia de esta ficha es limitada en el contexto de evaluación de modelos de IA: no hay pesos, arquitectura, tokenizador ni pipeline asociados. Se documenta como recurso de datos para aplicaciones de estudio coránico, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de datos JSON/gzip) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el contenido de la model card está en árabe) |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros JSON y JSON.gz: `tafsir/index.json` y `tafsir/<id>/<surah>.json.gz`) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Su estructura es un índice (`tafsir/index.json`) con un campo `books` que lista objetos con `id`, `name`, `author`, `default`, `surahs`, `bytes` y `ayahs`, y un conjunto de ficheros comprimidos por libro y sura. Cada fichero descomprimido tiene el esquema `{"s":..,"last":..,"u":[[من,إلى,"نص"],..]}`, es decir, un identificador de sura, un campo `last` y una lista de entradas con rango de aleyas (desde, hasta) y texto.

No se dispone de información sobre proceso de construcción del corpus, fuentes originales de los textos, número total de libros, número de aleyas cubiertas ni metodología de validación más allá de la comprobación de que el JSON descargado sea válido.

## Capacidades

- Almacenamiento y distribución de textos de tafsir en formato JSON estructurado por sura y rango de aleyas.
- Descarga selectiva por sura, pensada para carga bajo demanda en aplicaciones cliente.
- Índice de libros con metadatos (nombre, autor, número de suras, bytes, aleyas).
- Verificación de integridad básica mediante validación de JSON al descargar.
- No ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo.

## Casos de uso

- Aplicación móvil o web de estudio coránico: descargar bajo demanda el tafsir de una sura concreta usando `tafsir/<id>/<surah>.json.gz`, evitando cargar el corpus completo en el cliente.
- Visor de exégesis por rango de aleyas: renderizar las entradas `[desde, hasta, texto]` de cada fichero para mostrar el comentario correspondiente a un versículo seleccionado.
- Catálogo bibliográfico: construir una pantalla de selección de libros a partir de `tafsir/index.json`, mostrando autor, número de suras y tamaño.
- Sincronización offline: precargar el índice y las suras de interés en almacenamiento local para consulta sin conexión.
- Integración en pipelines de datos para investigación textual: ingerir los JSON en una base de datos o motor de búsqueda para análisis de exégesis comparada entre autores.
- Migración desde GitHub Pages: sustituir el antiguo origen de ficheros por el repositorio de Hugging Face manteniendo el mismo esquema de rutas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un repositorio de datos de 0,1 GB.
- Almacenamiento: aproximadamente 0,1 GB para el conjunto completo; el consumo en cliente depende de las suras descargadas.
- Despliegue: descarga directa desde Hugging Face o servido como ficheros estáticos; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del cliente y de la red.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de tafsir estructurado en Hugging Face ni modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para inferencia, generación ni tareas de IA.
- Licencia no especificada: la reutilización comercial o la redistribución de los textos no están autorizadas explícitamente por el repositorio; conviene verificar los derechos de cada libro de tafsir incluido.
- Idiomas no declarados en metadatos; la model card está en árabe y el contenido es presumiblemente árabe, pero no se confirma en la ficha.
- No se documentan las fuentes originales de los textos ni su edición, lo que dificulta la trazabilidad académica.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-15), sin historial de mantenimiento.
- La integridad se limita a comprobar que el JSON es válido; no se indica verificación criptográfica (hashes) de los ficheros.
- No hay pipeline declarado ni ejemplos de código de consumo en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-tafsir
- Índice de libros: https://huggingface.co/alwamry-qiraat/qiraat-tafsir/blob/main/tafsir/index.json (ruta indicada en la model card; no verificada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
