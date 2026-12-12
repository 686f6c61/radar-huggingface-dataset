# esehe/setsuna-ime-dict

## Resumen

`esehe/setsuna-ime-dict` es un repositorio de diccionarios para el motor de conversión de entrada de japonés (IME) `setsuna-ime`, desarrollado por el usuario esehe. No se trata de un modelo de lenguaje neuronal, sino de un conjunto de datos léxicos destinado a la conversión kana-kanji: el proceso por el cual un IME transforma una secuencia de lectura en hiragana o romaji en la cadena de caracteres japoneses correcta (kanji, katakana o hiragana).

El repositorio compila vocabulario y lecturas a partir de cuatro fuentes de referencia consolidadas en el procesamiento del japonés: SudachiDict (edición full), el diccionario de Mozc junto con sus costes de conexión e identificadores de contexto, UniDic (variante cwj) y JMdict/JMnedict. El resultado es un recurso de aproximadamente 0,6 GB que combina entradas léxicas con información de costes, necesaria para que el motor de conversión pueda desambiguar entre múltiples candidatos para una misma lectura.

Es relevante para desarrolladores que construyen o investigan IME en japonés y necesitan un diccionario de conversión con licencia libre, así como para quienes estudian la composición de recursos léxicos japoneses de código abierto. Al no ser un modelo neuronal, no dispone de parámetros, contexto ni capacidades generativas: su función es puramente léxica y de apoyo a un motor de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; diccionario léxico para IME) |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (el repositorio contiene diccionarios, no pesos de modelo) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay una red neuronal ni un proceso de entrenamiento por descenso de gradiente. El recurso se construye por agregación y derivación de vocabulario y lecturas a partir de cuatro fuentes: SudachiDict en su edición full (licencia Apache-2.0), el diccionario de Mozc con sus costes de conexión e identificadores de contexto (BSD-3-Clause, con la parte derivada de IPAdic bajo licencia de NAIST), UniDic en la variante cwj (BSD-3-Clause) y JMdict/JMnedict de EDRDG (CC BY-SA 4.0).

La innovación técnica, en la medida en que existe, reside en la integración de información de costes de conexión y contexto procedente de Mozc, lo que permite al motor `setsuna-ime` puntuar y ordenar candidatos de conversión. El repositorio ocupa 0,6 GB, coherente con un diccionario léxico extenso que incluye entradas de vocabulario general y nombres propios (JMnedict). No se documentan detalles sobre el formato interno de los ficheros ni sobre el proceso exacto de fusión de las fuentes.

## Capacidades

- Conversión kana-kanji: proporciona el léxico y las lecturas necesarios para transformar entradas en kana o romaji en texto japonés con kanji.
- Puntuación de candidatos: incorpora costes de conexión e identificadores de contexto (procedentes de Mozc) que permiten al motor ordenar y desambiguar candidatos.
- Cobertura de vocabulario general: heredada de SudachiDict (full) y UniDic.
- Cobertura de nombres propios: gracias a JMnedict.
- Soporte de un único idioma: japonés.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- Motor de entrada de japonés en escritorio: integrado en `setsuna-ime`, el diccionario permite al usuario escribir en japonés con conversión kana-kanji y ordenación de candidatos por coste.
- Desarrollo de IME alternativos: sirve como fuente de vocabulario y costes para proyectos que necesiten un diccionario de conversión con licencia libre compatible con la atribución y el share-alike.
- Investigación en procesamiento morfológico japonés: las entradas derivadas de UniDic y SudachiDict permiten estudiar la segmentación y las lecturas de términos japoneses.
- Normalización y corrección de texto japonés: útil en pipelines que necesiten mapear lecturas a formas escritas o validar conversiones.
- Manejo de nombres propios en aplicaciones japonesas: JMnedict aporta cobertura de entidades nombradas para formularios, agendas o sistemas de registro.
- Evaluación comparativa de recursos léxicos: permite contrastar la cobertura y los costes de las distintas fuentes agregadas frente a diccionarios monolíticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU: es un recurso léxico, no un modelo de inferencia neuronal.
- Almacenamiento: aproximadamente 0,6 GB para el repositorio completo.
- Memoria: depende del motor `setsuna-ime` que cargue los diccionarios; no se documentan cifras.
- Despliegue: mediante el motor `setsuna-ime` (https://github.com/esehehelp/setsuna-ime); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| esehe/setsuna-ime-dict | Diccionario para IME | ja | CC BY-SA 4.0 | Hugging Face |
| Mozc (diccionario) | Diccionario para IME | ja | BSD-3-Clause (parte IPAdic bajo licencia NAIST) | GitHub (Google) |
| SudachiDict | Diccionario morfológico | ja | Apache-2.0 | GitHub (WorksApplications) |
| UniDic (cwj) | Diccionario morfológico | ja | BSD-3-Clause | CLRD (NINJAL) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; cualquier expectativa de inferencia neuronal es incorrecta.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integración en productos propietarios.
- El recurso hereda las condiciones de sus fuentes; en particular, la parte de Mozc derivada de IPAdic está sujeta a la licencia de NAIST, que conviene revisar antes de un uso comercial.
- Solo cubre japonés; no hay soporte multilingüe.
- No se documentan métricas de cobertura, precisión de conversión ni tamaño exacto del vocabulario.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria pública.
- No se especifica el formato interno de los ficheros ni la versión concreta de cada fuente utilizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/esehe/setsuna-ime-dict
- Motor setsuna-ime: https://github.com/esehehelp/setsuna-ime
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- Mozc: https://github.com/google/mozc
- UniDic: https://clrd.ninjal.ac.jp/unidic/
- JMdict / JMnedict (EDRDG): https://www.edrdg.org/
