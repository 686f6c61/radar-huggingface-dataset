# JEMUAI/lemur-language-packs

## Resumen

LEMUR language packs es un repositorio de datos lingüísticos publicado por JEMUAI para la aplicación LEMUR (orientada al aprendizaje de idiomas). No es un modelo de lenguaje en el sentido habitual: contiene diccionarios y frecuencias de palabras empaquetados por idioma y versión, junto con una base de datos SQLite de ejemplos gramaticales y ficheros de voz con licencias propias. El repositorio ocupa 0,2 GB y cubre ocho idiomas: español, inglés, francés, alemán, italiano, portugués, coreano y chino.

La relevancia de este paquete reside en su función como capa de datos offline verificable: la aplicación LEMUR comprueba cada fichero descargado contra el SHA-256 con el que se publicó, lo que permite distribuir diccionarios y frecuencias léxicas con integridad comprobable. Los diccionarios se adaptan de Wiktionary (extraído por kaikki.org), CC-CEDICT para chino y Open English WordNet junto con el Multilingual Central Repository para inglés, con expansión de todas las formas flexionadas de cada palabra.

No se trata de un modelo entrenado ni de pesos neuronales: no hay arquitectura de red, parámetros, ventana de contexto ni benchmarks. Los ficheros se distribuyen en formato safetensors según las etiquetas del repositorio, aunque la model card describe ficheros `.xz` de diccionarios y una base SQLite; la correspondencia exacta entre ambos formatos no está detallada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de datos linguisticos (diccionarios, frecuencias y ejemplos gramaticales), no un modelo neuronal |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | es, en, fr, de, it, pt, ko, zh (ocho idiomas) |
| Licencia | CC BY-SA 4.0 para diccionarios y frecuencias; licencias propias por fichero en `voices/` y por oracion en `grammar_examples.sqlite` |
| Formato de pesos | safetensors segun las etiquetas del repositorio; la model card describe ficheros `.xz` por idioma y version (`<pack>/<version>/<file>.xz`) y una base SQLite `grammar_examples.sqlite` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El paquete se construye por adaptación y fusión de fuentes léxicas abiertas: Wiktionary (CC BY-SA 4.0 y GFDL, extraído por kaikki.org), CC-CEDICT de MDBG (CC BY-SA 4.0) para chino y Open English WordNet (CC BY 4.0) junto con el Multilingual Central Repository (CC BY 3.0) para inglés. Sobre esas fuentes se realiza selección, recorte, unión y generación de todas las formas de cada palabra; la adaptación resultante se publica bajo CC BY-SA 4.0.

Las frecuencias de uso son recuentos propios de LEMUR combinados con recuentos de frases de Tatoeba (CC BY 2.0 FR) y de Wiktionary. La organización es por carpeta de idioma y versión, con pares direccionales como `es-en` (español para angloparlantes) y `en-es` (inglés para hispanohablantes). La base `grammar_examples.sqlite` almacena sin editar las frases de las lecciones de gramática, cada una con su autor, obra, enlace y licencia, y la tabla `meta` identifica las fuentes.

## Capacidades

- Suministro de diccionarios bilingües y monolingües por par de idiomas y versión, con formas flexionadas generadas.
- Frecuencias léxicas para ordenar vocabulario por uso real.
- Verificación de integridad mediante SHA-256 por fichero en el cliente LEMUR.
- Corpus de ejemplos gramaticales en SQLite con trazabilidad de autor, obra, enlace y licencia por oración.
- Ficheros de voz bajo `voices/` con LICENSE y NOTICE.md propios.
- Cobertura de ocho idiomas, incluidos coreano y chino (este último con segmentación léxica procedente de CC-CEDICT).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: no es un modelo generativo.

## Casos de uso

- Aplicación de aprendizaje de idiomas offline: LEMUR descarga el paquete del idioma objetivo y valida cada `.xz` contra su SHA-256 antes de cargarlo, lo que permite funcionar sin conexión con integridad comprobable.
- Construcción de listas de vocabulario graduadas: las frecuencias combinadas de LEMUR, Tatoeba y Wiktionary permiten ordenar el léxico por frecuencia de uso y generar mazos o lecciones por nivel.
- Motor de búsqueda y lematización en aplicaciones de lectura: los diccionarios con todas las formas flexionadas permiten resolver una palabra conjugada o declinada a su lema sin un analizador morfológico adicional.
- Ejercicios de gramática con atribución: `grammar_examples.sqlite` aporta frases reales con autor, obra, enlace y licencia, aptas para mostrar créditos correctos en cada ejercicio.
- Investigación lingüística comparada: los recuentos por idioma y las formas generadas permiten estudios de frecuencia léxica y cobertura entre los ocho idiomas soportados.
- Integración en pipelines de datos multilingües: el empaquetado por `<pack>/<version>/<file>.xz` facilita versionar y desplegar actualizaciones léxicas de forma reproducible.
- Síntesis de voz en la app: los ficheros de `voices/` con sus licencias y avisos propios permiten distribuir audio por idioma respetando la atribución correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no es un modelo evaluable con MMLU, HumanEval, GSM8K ni métricas equivalentes; los únicos datos cuantitativos disponibles son el tamaño del repositorio (0,2 GB), el número de descargas (0) y el número de likes (1) en Hugging Face.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia neuronal. El consumo es de almacenamiento y memoria del cliente que carga los diccionarios.
- Almacenamiento: el repositorio completo ocupa 0,2 GB; el uso real depende de los paquetes de idioma descargados.
- GPU: no se requiere ninguna GPU (ni A100, ni H100, ni RTX 4090). Funciona en CPU y en dispositivos móviles.
- Despliegue: la carga se realiza desde la aplicación LEMUR o mediante cualquier cliente capaz de descomprimir `.xz` y leer SQLite; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del cliente y del tamaño del diccionario cargado.

## Comparativa con modelos similares

| Paquete | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LEMUR language packs (JEMUAI) | Diccionarios, frecuencias y ejemplos gramaticales | 8 (es, en, fr, de, it, pt, ko, zh) | 0,2 GB | CC BY-SA 4.0 (con licencias propias por fichero) | Hugging Face |
| Wiktionary / kaikki.org | Volcado lexicografico | Cientos | No disponible | CC BY-SA 4.0 y GFDL | Web |
| CC-CEDICT (MDBG) | Diccionario chino-ingles | 1 par | No disponible | CC BY-SA 4.0 | Web |
| Open English WordNet | Red lexica del ingles | 1 | No disponible | CC BY 4.0 | Web |

La comparativa se limita a las fuentes de las que deriva el paquete; no se dispone de datos sobre otros paquetes de datos lingüísticos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento; quien busque un LLM debe descartarlo.
- Ambigüedad de formato: las etiquetas de Hugging Face indican `safetensors`, pero la model card describe ficheros `.xz` y SQLite; conviene inspeccionar el repositorio antes de integrarlo.
- Licencia copyleft: CC BY-SA 4.0 obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede afectar a productos propietarios que adapten los diccionarios.
- Licencias heterogéneas: cada oración de `grammar_examples.sqlite` conserva su propia licencia (CC BY 2.0 FR, 2.5, 3.0, 4.0, CC BY-SA 2.0 KR, 3.0, 4.0, MIT, CC0 o dominio público) y los ficheros de `voices/` tienen LICENSE y NOTICE.md propios; es obligatorio revisarlos por separado.
- Sin aval de las fuentes: la model card indica explícitamente que no se implica respaldo alguno por parte de Wiktionary, Tatoeba, MDBG ni los demás originadores.
- Cobertura desigual: la calidad y amplitud dependen de la fuente por idioma; el chino se apoya en CC-CEDICT y el inglés en WordNet, mientras que los demás idiomas dependen de Wiktionary.
- Sin datos de calidad: no hay métricas de cobertura, precisión de frecuencias ni evaluación de los ejemplos gramaticales en la información disponible.
- Adopción mínima: 0 descargas y 1 like en el momento de la consulta, sin documentación de soporte ni issues públicos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JEMUAI/lemur-language-packs
- Sitio de la aplicación LEMUR: https://uselemur.com
- kaikki.org (extracción de Wiktionary): https://kaikki.org
- CC-CEDICT (MDBG): https://www.mdbg.net/chinese/dictionary?page=cc-cedict
- Open English WordNet: https://en-word.net
