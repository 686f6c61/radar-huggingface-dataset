# JEMUAI/lemur-language-packs

## Resumen

LEMUR language packs es un repositorio de diccionarios y frecuencias de palabras en varios idiomas publicado por JEMUAI para su aplicacion LEMUR (disponible en uselemur.com). No se trata de un modelo de lenguaje neuronal, sino de un conjunto de datos de recursos lexicos empaquetados por idioma y version, con archivos comprimidos que la aplicacion verifica mediante su hash SHA-256 antes de usarlos.

El repositorio cubre pares de idiomas (por ejemplo, `es-en` para hispanohablantes que aprenden ingles y `en-es` para angloparlantes que aprenden espanol) y adapta contenido de Wiktionary, CC-CEDICT para chino y Open English WordNet junto con el Multilingual Central Repository para ingles. Incluye todas las formas flexionadas de cada palabra y frecuencias derivadas de datos propios de LEMUR, de frases de Tatoeba y de Wiktionary.

Es relevante ahora para desarrolladores que trabajan en aplicaciones de aprendizaje de idiomas o procesamiento lexico multilingue y necesitan diccionarios con formas flexivas y frecuencias de uso bajo licencias abiertas (CC BY-SA 4.0). El tamano del repositorio es de 0,2 GB y el pipeline, los parametros y los benchmarks no estan disponibles porque no es un modelo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de datos de diccionarios y frecuencias, no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en, fr, de, it, pt, ko, zh (pares de idiomas) |
| Licencia | CC BY-SA 4.0 (la licencia del diccionario aplica a los language packs; los archivos bajo `voices/` tienen su propio LICENSE y NOTICE.md) |
| Formato de pesos | safetensors (tag del repositorio); los language packs se distribuyen como archivos `.xz` en `<pack>/<version>/<file>.xz` |

## Arquitectura y entrenamiento

No aplica arquitectura de red neuronal: se trata de recursos lexicos derivados de fuentes abiertas. Los diccionarios se adaptan de Wiktionary (CC BY-SA 4.0 y GFDL, extraidos por kaikki.org), de CC-CEDICT (CC BY-SA 4.0, de MDBG) para chino y de Open English WordNet (CC BY 4.0) junto con el Multilingual Central Repository (CC BY 3.0) para ingles. Los datos se seleccionan, acortan, combinan y se expanden para incluir todas las formas de cada palabra.

Las frecuencias son recuentos propios de LEMUR, de frases de Tatoeba (CC BY 2.0 FR) y de Wiktionary. No se menciona entrenamiento, ajuste fino ni refuerzo (RLHF/DPO). La adaptacion resultante se publica bajo CC BY-SA 4.0. La estructura del repositorio organiza cada pack por idioma y version, con archivos comprimidos `.xz` que la aplicacion valida con el SHA-256 de publicacion.

## Capacidades

- Diccionarios multilingues con todas las formas flexionadas de cada palabra.
- Frecuencias de uso derivadas de corpus propios de LEMUR, Tatoeba y Wiktionary.
- Organizacion por pares de idiomas (por ejemplo, `es-en` y `en-es`) y por versiones.
- Verificacion de integridad mediante SHA-256 de cada archivo liberado.
- Cobertura de ocho idiomas: espanol, ingles, frances, aleman, italiano, portugues, coreano y chino.
- Archivos de voz en `voices/` con licencia y avisos propios.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni vision: no es un modelo de lenguaje.

## Casos de uso

- Aplicaciones de aprendizaje de idiomas: LEMUR usa estos packs para mostrar definiciones, formas flexionadas y frecuencias de palabras en los pares de idiomas disponibles (`es-en`, `en-es`, etc.).
- Diccionarios offline en cliente: los archivos `.xz` pueden descargarse y validarse localmente con SHA-256, lo que permite consulta sin conexion.
- Busqueda y ordenacion por frecuencia: los recuentos de uso permiten priorizar vocabulario comun en ejercicios y listas de estudio.
- Procesamiento lexico multilingue: desarrolladores que necesiten formas flexionadas de palabras en ocho idiomas pueden reutilizar los packs bajo CC BY-SA 4.0.
- Investigacion en linguistica de corpus: las frecuencias combinadas de LEMUR, Tatoeba y Wiktionary sirven para analisis cuantitativos de vocabulario.
- Integracion en herramientas de aprendizaje de chino: el uso de CC-CEDICT (MDBG) proporciona entradas lexicas para chino con adaptacion de formas.
- Verificacion de integridad en pipelines de distribucion: la comprobacion por SHA-256 de cada version permite detectar archivos corruptos o manipulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un conjunto de datos de diccionarios, no un modelo neuronal.
- VRAM estimada: no aplica (0 GB).
- GPU recomendadas: no aplica; el procesamiento es de CPU y E/S de disco.
- Espacio en disco: el repositorio ocupa 0,2 GB; el consumo real depende de los packs y versiones descargados (archivos `.xz`).
- Despliegue: descarga directa de los archivos `.xz` por pack y version; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: dependen de la descompresion y del acceso a disco; no se han publicado datos.

## Comparativa con modelos similares

| Proyecto | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| LEMUR language packs | Diccionarios y frecuencias | 8 (pares) | CC BY-SA 4.0 | Hugging Face y uselemur.com |
| Wiktionary / kaikki.org | Diccionarios derivados de Wiktionary | Amplio | CC BY-SA 4.0 y GFDL | Web y descargas |
| CC-CEDICT (MDBG) | Diccionario chino-ingles | Chino e ingles | CC BY-SA 4.0 | Web y descargas |
| Open English WordNet | Base lexica del ingles | Ingles | CC BY 4.0 | Web y descargas |

LEMUR se distingue por combinar estas fuentes en packs por idioma y version, con formas flexionadas expandidas, frecuencias propias y verificacion SHA-256 para la aplicacion cliente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; es un recurso de diccionarios y frecuencias.
- Los packs derivan de Wiktionary, CC-CEDICT, Open English WordNet y el Multilingual Central Repository; no se implica aval de ninguna de esas fuentes.
- La licencia CC BY-SA 4.0 de los language packs exige atribucion y compartir bajo la misma licencia las adaptaciones; los archivos de `voices/` tienen su propia licencia y NOTICE.md.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de adopcion ni de calidad validada por la comunidad.
- El campo de pipeline, los parametros y los benchmarks no estan disponibles en la informacion proporcionada.
- La cobertura por idioma depende de la existencia y version del pack correspondiente; no se detalla la lista completa de pares en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/JEMUAI/lemur-language-packs
- Aplicacion LEMUR: https://uselemur.com
- kaikki.org (extraccion de Wiktionary): no se proporciona enlace explicito en la informacion disponible
- CC-CEDICT (MDBG): no se proporciona enlace explicito en la informacion disponible
- Open English WordNet: no se proporciona enlace explicito en la informacion disponible
- Tatoeba: no se proporciona enlace explicito en la informacion disponible
