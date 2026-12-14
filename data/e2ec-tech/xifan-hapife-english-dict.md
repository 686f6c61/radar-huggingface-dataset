# e2ec-tech/XiFan-Hapife-english-dict

## Resumen

XiFan-Hapife English dictionary es un conjunto de datos léxicos y no un modelo de lenguaje: un diccionario compilado que combina pronunciaciones, definiciones en inglés, entradas en chino y japonés y frecuencias de uso de palabras. Lo publica el proyecto e2ec-tech en Hugging Face bajo licencia CC BY-SA 4.0 y con fecha de versión 2026-12-14.

El paquete agrega cinco fuentes de referencia bien conocidas: el CMU Pronouncing Dictionary (pronunciación, licencia BSD), Open English WordNet 2025 (definiciones en inglés, CC BY 4.0, derivado de Princeton WordNet), CC-CEDICT (chino, CC BY-SA 4.0), JMdict (japonés, CC BY-SA 4.0) y FrequencyWords de Hermit Dave, extraído de OpenSubtitles 2018 (frecuencia léxica, CC BY-SA 4.0). El proyecto aplica conversión de formato, selección y fusión de entradas y eliminación de palabras malsonantes de la lista de términos.

Su relevancia es práctica para desarrolladores que necesitan un recurso léxico multilingüe empaquetado y con trazabilidad de licencias: los ficheros derivados `english-dict.hedict` y `english-words.txt` se publican bajo CC BY-SA 4.0, con los textos completos de cada licencia upstream incluidos en la carpeta `licenses/`. No hay información sobre arquitectura de red neuronal, parámetros ni contexto, porque el artefacto no es un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de datos léxicos, no es un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (definiciones y pronunciación), chino (CC-CEDICT), japonés (JMdict) |
| Licencia | CC BY-SA 4.0 para los ficheros derivados; licencias upstream BSD, CC BY 4.0, WordNet License, EDRDG y CC BY-SA 4.0 |
| Formato de pesos | no disponible; ficheros de datos `english-dict.hedict` y `english-words.txt` |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no existe una red neuronal, ni entrenamiento, ni ajuste por RLHF o DPO. El artefacto es el resultado de un proceso de compilación de datos que parte de cinco fuentes upstream con versiones y commits registrados (cmu `74790861f652`, wordnet `2025-edition` commit `dc343f2683279ecbb13fab4e2fd778d7b162d287`, jmdict y cedict con fecha 2026-12-14, freq `525f9b560de4`), todas recuperadas el 2026-12-14.

Las transformaciones documentadas son conversión de formato, selección y fusión de entradas y eliminación de palabras malsonantes de la lista de términos. El resultado son dos ficheros derivados, `english-dict.hedict` y `english-words.txt`, con la atribución de cada fuente upstream y los textos íntegros de las licencias en la carpeta `licenses/` (`cmudict-LICENSE.txt`, `wordnet-LICENSE.txt`, `CC-BY-4.0.txt`, `CC-BY-SA-4.0.txt`, `EDRDG-licence.txt`).

## Capacidades

- Consulta de pronunciación en inglés a partir del CMU Pronouncing Dictionary.
- Definiciones y relaciones léxicas en inglés procedentes de Open English WordNet 2025.
- Entradas léxicas en chino simplificado y tradicional vía CC-CEDICT.
- Entradas léxicas en japonés vía JMdict, con la licencia EDRDG asociada.
- Frecuencia de uso de palabras en inglés derivada de OpenSubtitles 2018 (FrequencyWords).
- Lista de palabras en inglés filtrada, con palabras malsonantes eliminadas.
- Trazabilidad de versiones upstream mediante identificadores y commits documentados.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente, al no ser un modelo de lenguaje.

## Casos de uso

- Corrección ortográfica y autocompletado: la lista `english-words.txt` sirve como vocabulario de referencia para validar tokens en editores, correctores y teclados predictivos, con la garantía de que el filtro de palabras malsonantes ya está aplicado.
- Síntesis de voz y reconocimiento de habla: las transcripciones fonéticas del CMU Pronouncing Dictionary permiten construir léxicos de pronunciación para motores TTS y ASR en inglés sin depender de servicios externos.
- Búsqueda y normalización léxica: las definiciones de Open English WordNet y las frecuencias de FrequencyWords permiten ordenar candidatos por relevancia y frecuencia en motores de búsqueda o sistemas de sugerencias.
- Traducción y glosarios multilingües: la combinación de entradas en inglés, chino (CC-CEDICT) y japonés (JMdict) permite construir glosarios y tablas de equivalencias para herramientas de traducción asistida.
- Procesamiento de lenguaje natural en investigación: el paquete sirve como recurso de evaluación para tareas de similitud léxica, desambiguación de sentidos y análisis de frecuencia, con versiones upstream fijadas para reproducibilidad.
- Aplicaciones educativas de idiomas: un diccionario con pronunciación, definición y frecuencia en un único artefacto facilita flashcards, ejercicios de vocabulario y selección de palabras por nivel de uso.
- Cumplimiento y auditoría de licencias: al incluir los textos íntegros de cada licencia upstream y los commits de origen, el paquete facilita la revisión legal en productos que redistribuyan datos léxicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un conjunto de datos, no un modelo de inferencia.
- El tamaño del repositorio en Hugging Face figura como 0.0 GB, por lo que el almacenamiento necesario es mínimo.
- Consumo de memoria en tiempo de ejecución dependiente de la aplicación que cargue los ficheros `english-dict.hedict` o `english-words.txt`; no hay cifras publicadas.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos de red neuronal.
- Latencia y throughput no disponibles; dependen íntegramente de la implementación que consulte el diccionario.

## Comparativa con modelos similares

| Recurso | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| XiFan-Hapife English dictionary | Diccionario compilado (léxico, pronunciación, frecuencia) | Inglés, chino, japonés | CC BY-SA 4.0 (derivados) | Hugging Face, e2ec-tech |
| CMU Pronouncing Dictionary | Léxico de pronunciación | Inglés | BSD | GitHub, cmusphinx |
| Open English WordNet 2025 | Base de datos léxica | Inglés | CC BY 4.0 | en-word.net |
| JMdict | Diccionario japonés | Japonés | CC BY-SA 4.0 | edrdg.org |
| CC-CEDICT | Diccionario chino-inglés | Chino, inglés | CC BY-SA 4.0 | mdbg.net |
| FrequencyWords | Listas de frecuencia | Múltiples idiomas | CC BY-SA 4.0 | GitHub, hermitdave |

La ventaja diferencial de XiFan-Hapife es la integración de las cinco fuentes en un único paquete con versiones fijadas y licencias incluidas; la contrapartida es que hereda la licencia CC BY-SA 4.0, más restrictiva que las licencias BSD o CC BY 4.0 de algunas fuentes individuales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts ni tool calling.
- La licencia CC BY-SA 4.0 de los ficheros derivados obliga a compartir igual cualquier obra derivada y a mantener la atribución; puede ser incompatible con productos de código cerrado que no quieran liberar sus modificaciones.
- Las fuentes upstream tienen licencias distintas (BSD, CC BY 4.0, WordNet License, EDRDG, CC BY-SA 4.0); quien redistribuya debe respetar cada una de ellas y conservar los textos de la carpeta `licenses/`.
- La lista de palabras ha sido filtrada eliminando palabras malsonantes, lo que puede provocar ausencias en aplicaciones que necesiten ese vocabulario.
- La cobertura de idiomas se limita a inglés, chino y japonés; no hay datos de otros idiomas.
- La frecuencia léxica procede de OpenSubtitles 2018, por lo que refleja el registro de subtítulos y puede no representar el uso técnico o formal.
- El repositorio no registra descargas ni valoraciones y no hay pipeline declarado, lo que dificulta evaluar su adopción.
- No se documenta el formato interno de `english-dict.hedict`; su uso requiere consultar el propio proyecto o inspeccionar el fichero.

## Enlaces

- Hugging Face: https://huggingface.co/e2ec-tech/XiFan-Hapife-english-dict
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
- Open English WordNet: https://en-word.net/
- Princeton WordNet: https://wordnet.princeton.edu/
- JMdict / EDRDG: https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project
- Licencia EDRDG: https://www.edrdg.org/edrdg/licence.html
- CC-CEDICT (MDBG): https://www.mdbg.net/chinese/dictionary?page=cc-cedict
- FrequencyWords: https://github.com/hermitdave/FrequencyWords
