# Bochkov/BVV-TKN-Oracle-585K-Protocol-v1

## Resumen

BVV-TKN-Oracle-585K-Protocol-v1 es un tokenizador multilingüe de nivel de byte publicado por el autor Bochkov en Hugging Face, acompanado de una especificacion experimental de 256 posiciones de tokens de control denominada BVV Protocol v1. No es un modelo de lenguaje: el repositorio no contiene pesos neuronales preentrenados, sino un diccionario de segmentacion de 585.741 identificadores ordinarios mas 256 posiciones de protocolo (total 585.997) y un runtime propio de segmentacion.

El componente tecnico diferencial es el algoritmo de segmentacion: en lugar de BPE, el tokenizador busca la segmentacion exacta de longitud minima mediante un automata de Aho-Corasick combinado con programacion dinamica (camino mas corto exacto sobre el diccionario). La normalizacion es identidad y el alfabeto inicial de bytes cubre los 256 valores, lo que garantiza reconstruccion exacta de la entrada (0 fallos de reconstruccion en la evaluacion publicada).

Su relevancia es limitada pero especifica: sirve como referencia para investigacion en tokenizacion byte-level, para experimentos de escalado de vocabulario y coste de matrices de embeddings, y como interfaz experimental de tokens de control para conversacion, razonamiento, herramientas y marcadores multimodales. Cualquier uso en produccion exige entrenar un modelo desde cero compatible con ese espacio de identificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador por segmentacion exacta de diccionario (Aho-Corasick + camino mas corto por programacion dinamica); sin BPE ni merges binarios |
| Parametros totales | No aplica (no incluye pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (es un tokenizador; no define ventana de contexto) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Multilingue declarado en tags; evaluado en 3 idiomas primarios (ruso, ingles, chino) y en el conjunto XL40 de 40 idiomas |
| Licencia | No disponible (no se indica en la informacion proporcionada) |
| Formato de pesos | No aplica; artefactos en formato propio `vocabulary.bvv`, mas `oracle_config.json`, `protocol.json`, `protocol.csv`, `qualification.json` y `bvv_oracle.py` |
| Tamano del vocabulario ordinario | 585.741 identificadores (0-585740) |
| Posiciones de protocolo | 256 identificadores especiales (585741-585996) |
| Vocabulario total | 585.997 |
| Posiciones funcionales con nombre | 88 (BOS 585741, EOS 585742, PAD 585743, Message end 585758, Turn end 585765) |
| Posiciones reservadas | 168 |
| Alfabeto de bytes inicial | 256 |
| Normalizacion | Identidad |
| Entrenamiento adicional por frecuencia | Ninguno |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El tokenizador no emplea un esquema de merges aprendidos al estilo BPE: opera sobre un diccionario fijo de 585.741 entradas y, dada una cadena de bytes UTF-8, calcula la segmentacion de coste minimo (menor numero de tokens) mediante un automata de Aho-Corasick para localizar coincidencias de diccionario y programacion dinamica para resolver el camino mas corto exacto. El alfabeto base de 256 bytes y la normalizacion identidad garantizan que cualquier entrada pueda representarse y reconstruirse bit a bit, lo que explica los 0 fallos de reconstruccion declarados.

El vocabulario procede del pipeline de investigacion BVV-TKN, y el protocolo anade de forma separada un bloque de 256 posiciones de control clasificadas por rangos: 0-15 control de secuencia, 16-31 conversacion y roles, 32-47 razonamiento y canales, 48-79 herramientas y salida estructurada, 80-95 codigo y fill-in-the-middle, 96-127 placeholders de vision, 128-143 de audio, 144-159 de video, 160-191 documentos y anotaciones, y 192-255 reserva futura. El registro del protocolo es explicito mediante `BVVOracle.register_protocol()` y el metodo ordinario `encode()` no interpreta literales de tokens de control como identificadores de control.

No se indica en la informacion disponible ningun proceso de entrenamiento neuronal, RLHF, DPO ni datos de preentrenamiento asociados al tokenizador. Lo unico documentado es la evaluacion intrinseca sobre el corpus de test congelado de Wikipedia de noviembre de 2023 (dataset `wikimedia/wikipedia`), sin inyectar marcadores de protocolo en los documentos ordinarios.

## Capacidades

- Codificacion y decodificacion exacta a nivel de byte con normalizacion identidad y reconstruccion verificada.
- Segmentacion optima por longitud minima de tokens sobre el diccionario de 585.741 entradas.
- Soporte multilingue a nivel de tokenizacion, con evaluacion en 3 idiomas primarios y en un conjunto de 40 idiomas (XL40).
- Definicion de un espacio de identificadores de control de 256 posiciones con categorias declaradas para secuencias, roles, razonamiento, herramientas, codigo, vision, audio, video y documentos.
- Codificacion de conversaciones mediante `encode_messages()` con soporte de `add_generation_prompt`.
- Serializacion del protocolo en formatos legibles por maquina (`protocol.json`, `protocol.csv`).
- Verificacion de ingenieria publicada (`qualification.json`): estado PASS, perfil full, 11 grupos de comprobaciones superados y 256 posiciones de protocolo comprobadas.
- No incluye: generacion de texto, razonamiento aprendido, ejecucion de herramientas, encoder multimodal ni pesos neuronales de ningun tipo.

## Casos de uso

- Entrenamiento de nuevos modelos de lenguaje desde cero: el tokenizador reserva un espacio de 585.997 identificadores, por lo que una matriz de embeddings nueva debe inicializarse con al menos 585.997 filas (o 586.752 si se alinea a 1.024), lo que lo hace adecuado para proyectos de investigacion que disenan su propio vocabulario.
- Experimentos de escalado de vocabulario y coste de embeddings: la diferencia entre vocabulario ordinario y total, y la alternativa de alineacion a 1.024, permiten medir de forma controlada el impacto del tamano de la matriz de embeddings frente al numero de tokens por byte.
- Investigacion comparativa de tokenizacion byte-level: la segmentacion exacta por programacion dinamica sirve como referencia de minimo numero de tokens frente a BPE o Unigram, permitiendo cuantificar la perdida de optimalidad de otros esquemas.
- Estudio de eficiencia multilingue por idioma: los valores publicados de bytes por token para ruso (6,823268), ingles (4,842842) y chino (4,748309) permiten analizar el coste diferencial de representar distintos sistemas de escritura.
- Implementaciones educativas de segmentacion byte-level: el runtime `bvv_oracle.py` y la dependencia `pyahocorasick` documentan de forma explicita el uso de automatas y programacion dinamica para segmentacion de diccionario.
- Prototipado de protocolos de conversacion y salida estructurada: los rangos 16-31 (roles), 48-79 (herramientas y salida estructurada) y 80-95 (codigo y fill-in-the-middle) permiten disenar formatos de mensaje experimentales con identificadores fijos, siempre que un modelo entrenado posteriormente aprenda su semantica.
- Experimentos con marcadores multimodales: los placeholders de vision, audio y video (rangos 96-159) sirven para disenar esquemas de representacion de modalidades en un modelo nuevo, aunque el repositorio no incluye ningun encoder multimodal.

## Benchmarks y rendimiento

Evaluacion intrinseca de tokenizacion sobre el corpus de test congelado de Wikipedia de noviembre de 2023, sin marcadores de protocolo inyectados:

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.183.649 | 8.118.770 |
| Macro BPT | 5,322462 | 5,281052 |
| Micro BPT | 5,321736 | 5,321201 |
| Fallos de reconstruccion | 0 | 0 |

Eficiencia por idioma primario:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 6,823268 |
| Ingles | 4,842842 |
| Chino | 4,748309 |

Notas de interpretacion: el BPT macro es el reciproco del coste medio por idioma en tokens por byte UTF-8; un BPT mayor indica representaciones mas cortas para una misma cantidad de bytes. Estas cifras miden eficiencia intrinseca de tokenizacion, no calidad de un modelo de lenguaje aguas abajo. No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, porque el repositorio no contiene ningun modelo entrenado.

Verificacion de ingenieria:

| Propiedad | Resultado |
|---|---|
| Estado de cualificacion | PASS |
| Perfil de cualificacion | full |
| Grupos de comprobaciones superados | 11 |
| Posiciones de protocolo comprobadas | 256 |
| Alfabeto ordinario de bytes | 256 |
| Disposicion de identificadores especiales | Verificada |
| Preservacion de contenido ordinario | Verificada en las entradas probadas |

## Requisitos de hardware

- VRAM para inferencia: no disponible como modelo; el tokenizador en si no requiere GPU y se ejecuta en CPU con `pyahocorasick`.
- GPU recomendadas: no aplica al tokenizador. El requisito real lo impone el modelo que se entrene sobre este vocabulario: una matriz de embeddings de al menos 585.997 filas multiplicada por la dimension del modelo (por ejemplo, 586.752 x 4.096 en float16 supone unos 4,8 GB solo en embeddings, calculo orientativo no publicado en la informacion disponible).
- Cabe en GPU de consumo: el tokenizador, si, en cualquier CPU; el modelo asociado dependera de su numero de parametros, no disponible.
- Opciones de despliegue: no es compatible con los tokenizadores BPE estandar de Hugging Face; se usa mediante el runtime propio `bvv_oracle.py` mas `pyahocorasick` y `huggingface_hub`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, y la model card advierte explicitamente de que no es un tokenizador BPE estandar de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Oracle-585K-Protocol-v1 | Tokenizador, segmentacion exacta de diccionario | 585.997 (585.741 ordinarios + 256 protocolo) | No disponible | No disponible | Repositorio HF, 0 descargas, 0 likes, 0,0 GB |
| Tokenizadores BPE de Hugging Face (familia generica) | Tokenizador BPE con merges aprendidos | Variable | No disponible | Variable | Estandar en el ecosistema HF |
| Tokenizadores SentencePiece / Unigram | Tokenizador por modelo de lenguaje unario | Variable | No disponible | Variable | Estandar en el ecosistema HF y llama.cpp |

No se dispone de datos comparativos cuantitativos frente a alternativas concretas en la informacion proporcionada; la unica comparacion posible es estructural (diferencia de algoritmo y de compatibilidad con runtimes estandar).

## Limitaciones y advertencias

- No incluye ningun modelo de lenguaje preentrenado, ni comportamiento conversacional aprendido, ni capacidad de razonamiento aprendida, ni motor de ejecucion de herramientas, ni encoder multimodal.
- No se reclama ninguna calidad de modelo de lenguaje aguas abajo; las metricas publicadas son solo de eficiencia intrinseca de tokenizacion.
- El registro de un identificador especial no aporta la capacidad aprendida correspondiente; las 168 posiciones reservadas no tienen semantica asignada.
- El tokenizador define su propio espacio de identificadores: no es compatible con matrices de embeddings preentrenadas existentes y un modelo nuevo necesita al menos 585.997 filas de embeddings (586.752 si se alinea a 1.024).
- Las filas de relleno adicionales deben excluirse de la generacion salvo que se les asigne un significado explicito.
- El registro del protocolo es explicito: `encode()` no interpreta literales de tokens de control como identificadores de control, lo que puede provocar discrepancias si el codigo llamante asume un comportamiento BPE estandar.
- `encode_messages()` solo aplica si se ha registrado previamente el protocolo mediante `BVVOracle.register_protocol()`.
- Licencia no disponible: no puede confirmarse si se permite uso comercial; debe verificarse antes de cualquier despliegue.
- No hay sesgos documentados porque no hay modelo; el riesgo de alucinacion no aplica al tokenizador en si, pero si al modelo que se entrene sobre el.
- El estado PASS de cualificacion no garantiza idoneidad para toda carga de trabajo en produccion; se recomienda evaluacion especifica de dominio antes de desplegar.
- El autor recomienda descargar y revisar `bvv_oracle.py` antes de ejecutarlo en local, ya que el runtime de segmentacion no es parte de las librerias estandar de Hugging Face.
- Cero descargas y cero likes en el momento de la consulta, y repositorio de 0,0 GB: senal de proyecto experimental e inmaduro, con documentacion limitada a la model card y los ficheros auxiliares.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Oracle-585K-Protocol-v1
- Documentacion del protocolo (referenciada en la model card): PROTOCOL.md dentro del repositorio
- Ficheros de protocolo legibles por maquina: `protocol.json`, `protocol.csv` dentro del repositorio
- Resultados de cualificacion: `qualification.json` dentro del repositorio
- Runtime de segmentacion: `bvv_oracle.py` dentro del repositorio
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia de investigacion citada en tags: arXiv:2612.48750 (no verificada en la informacion proporcionada)
