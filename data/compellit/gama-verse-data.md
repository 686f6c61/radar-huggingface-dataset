# compellit/gama-verse-data

## Resumen

`compellit/gama-verse-data` no es un modelo de lenguaje generativo, sino un repositorio de datos auxiliares que da soporte a GAMA (Galician Metrical Analyzer), una herramienta de analisis metrico automatico de poesia gallega desarrollada por el autor `compellit`. El repositorio empaqueta tres artefactos binarios: un modelo de lenguaje estadistico KenLM entrenado sobre el corpus Nos, un vocabulario gallego derivado de Linguakit y Apertium, y un vocabulario castellano expandido a partir del diccionario aspell. Su funcion es realizar una normalizacion ortografica ligera de poesia gallega del siglo XIX, preservando las caracteristicas metricamente relevantes de las palabras (por ejemplo, el numero de silabas) en lugar de aplicar una normalizacion completa a la norma actual.

La relevancia de este recurso es acotada pero especifica: la poesia gallega decimononica emplea una ortografia prenormativa que complica el escansion metrico automatico, y las herramientas de PLN convencionales no la manejan bien. GAMA aproxima la acentuacion ortografica a la norma ILG/RAG y desambigua algunos casos de acento para facilitar el conteo silabico. El repositorio ocupa 0,9 GB y se distribuye con licencia mixta, ya que cada fichero tiene su propia licencia (CC BY 4.0, GPLv3 y GPL-2.0-or-later). No se trata de un transformer ni de un modelo neuronal entrenado con RLHF; es infraestructura de datos para una herramienta de analisis metrico.

Es importante subrayar que esta ficha describe un artefacto de datos, no un modelo generativo. Por tanto, las secciones habituales sobre parametros, contexto, cuantizacion o tool calling no aplican y se indican como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadistico KenLM (n-gramas) mas conjuntos de formas lexicas en formato pickle |
| Parametros totales | no disponible (no es un modelo neuronal; KenLM no expone parametros en el sentido habitual) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (ficheros binarios KenLM y pickles de Python) |
| Idiomas soportados | gallego (gl), castellano (es) |
| Licencia | mixta: `nos-127.klm.bin` CC BY 4.0; `gl-vocab.pkl` GPLv3; `aspell-es-expanded.txt.pkl` GPL-2.0-or-later |
| Formato de pesos | `.klm.bin` (KenLM binario), `.pkl` (pickles de Python con conjuntos de formas) |
| Tamano del repositorio | 0,9 GB |

Desglose de ficheros:

| Fichero | Tamano | Contenido | Licencia |
|---|---|---|---|
| `nos-127.klm.bin` | 736 MB | Modelo de lenguaje KenLM para gallego, entrenado sobre el corpus Nos | CC BY 4.0 |
| `gl-vocab.pkl` | 121 MB | Vocabulario gallego basado en Linguakit y Apertium | GPLv3 |
| `aspell-es-expanded.txt.pkl` | 13 MB | Vocabulario castellano expandido del diccionario aspell (COES) | GPL-2.0-or-later |

## Arquitectura y entrenamiento

El componente central es un modelo de lenguaje KenLM, una implementacion eficiente de modelos de n-gramas con interpolacion y poda, entrenado sobre el corpus Nos (CorpusNÓS), un corpus masivo de gallego disenado para entrenar modelos de lenguaje. KenLM no es una red neuronal: estima probabilidades de secuencias de tokens mediante conteos de n-gramas, lo que lo hace muy rapido y ligero en inferencia, pero sin capacidades de generalizacion semantica. El modelo se usa aqui para puntuar y desambiguar formas ortograficas durante la normalizacion ligera.

Los otros dos ficheros son conjuntos de formas lexicas serializados con `pickle`: el vocabulario gallego procede de Linguakit y Apertium, y el castellano del diccionario aspell de COES expandido. No hay informacion sobre el numero de tokens de entrenamiento del KenLM, la composicion exacta del dataset ni sobre procesos de RLHF o DPO, que no aplican a este tipo de artefacto. La innovacion tecnica reside en el enfoque de normalizacion: en lugar de convertir la ortografia prenormativa a la norma actual (lo que alteraria el conteo silabico), se aplican ediciones ligeras que preservan las features metricamente relevantes y se aproxima el acento ortografico a la norma ILG/RAG.

## Capacidades

- Normalizacion ortografica ligera de poesia gallega del siglo XIX, preservando el numero de silabas y otras features metricas.
- Aproximacion de la acentuacion ortografica a la norma ILG/RAG para que las herramientas de PLN posteriores la manejen mejor.
- Desambiguacion de algunos casos de acento para asistir al escansion metrico.
- Puntuacion de secuencias en gallego mediante el modelo KenLM.
- Consulta de vocabulario gallego y castellano como conjuntos de formas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- Capacidades multilingues limitadas a gallego y castellano, y solo en el ambito lexico y de normalizacion descrito.

## Casos de uso

- Analisis metrico de poesia gallega decimononica: GAMA emplea estos ficheros para normalizar la ortografia prenormativa antes de contar silabas, lo que permite escanear poemas que de otro modo fallarian con herramientas de PLN estandar.
- Investigacion en humanidades digitales: estudiosos de literatura gallega pueden procesar corpus poeticos historicos de forma automatizada y obtener conteos silabicos y esquemas de rima consistentes.
- Construccion de corpus anotados metricamente: el vocabulario gallego y el KenLM permiten etiquetar y filtrar formas lexicas validas durante la creacion de corpus para entrenamiento o evaluacion.
- Normalizacion previa en pipelines de PLN para gallego historico: el repositorio sirve como paso de preprocesado que adapta textos prenormativos antes de pasarlos a herramientas de analisis morfosintactico.
- Desambiguacion de acentos en edicion digital: al aproximar la acentuacion a la norma ILG/RAG, facilita la correccion y publicacion de ediciones digitales de poesia gallega antigua.
- Soporte a la ensenanza de metrica gallega: permite generar analisis silabicos automaticos de poemas clasicos como material didactico.
- Verificacion cruzada con vocabulario castellano: el fichero aspell expandido puede usarse para distinguir formas castellanas en textos gallegos con interferencias o ediciones bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 0,9 GB para el repositorio completo; el fichero KenLM de 736 MB es el de mayor peso.
- Memoria RAM: un modelo KenLM de 736 MB puede cargarse en RAM de forma holgada en equipos de consumo; se recomienda al menos 2-4 GB libres para cargar el modelo y los vocabularios pickle.
- GPU: no necesaria; KenLM y las consultas a conjuntos de formas funcionan en CPU.
- Cabe en cualquier portatil moderno con CPU y RAM suficiente; no requiere GPU dedicada.
- Opciones de despliegue: la herramienta GAMA (repositorio `compellit/gama`), con el comando `gama-verse-download` para descargar los ficheros; el KenLM se usa a traves de sus bindings habituales (por ejemplo, `kenlm` en Python).
- Latencia y throughput: no disponibles; al ser un modelo de n-gramas y consultas a conjuntos, la latencia esperada es baja, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o repositorios comparables de normalizacion ortografica para poesia gallega con caracteristicas equivalentes.

## Limitaciones y advertencias

- No es un modelo generativo: no debe esperarse generacion de texto, razonamiento ni ninguna capacidad de LLM.
- La normalizacion es ligera y deliberadamente incompleta; no convierte la ortografia prenormativa a la norma gallega actual.
- El KenLM se entrena sobre el corpus Nos, por lo que hereda los sesgos y la cobertura de dicho corpus; puede tener un rendimiento deficiente en variantes dialectales o registros poco representados.
- Licencia mixta: cada fichero tiene su propia licencia (CC BY 4.0, GPLv3, GPL-2.0-or-later). El uso comercial debe revisarse fichero a fichero; la GPLv3 del vocabulario gallego puede imponer obligaciones de copyleft si se redistribuye o se integra en software derivado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- Dependencia de la herramienta GAMA y de sus comandos de descarga; no es un recurso autonomo listo para usar sin el codigo asociado.
- Ambito linguistico restringido a gallego y castellano; no cubre otras lenguas.
- No hay informacion publica sobre benchmarks, tasas de error de la normalizacion ni evaluacion cuantitativa de la calidad del KenLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/compellit/gama-verse-data
- Repositorio de la herramienta GAMA: https://github.com/compellit/gama
- Corpus Nos: https://github.com/proxectonos/corpora
- Linguakit: https://github.com/citiususc/Linguakit
- Apertium gallego: https://github.com/apertium/apertium-glg
- Diccionario aspell castellano (COES): https://www.datsi.fi.upm.es/~coes/
- Paper de referencia (Ruiz Fabo, Moreau, Alonso Perez, 2026): Automatic Metrical Scansion of Galician Poetry: First Results, Proceedings of PROPOR 2026.
- Paper del corpus (de-Dios-Flores et al., 2024): CorpusNÓS: A massive Galician corpus for training large language models, Proceedings of PROPOR 2024.
