# E6E831728/BVV-TKN-Oracle-585K-Protocol-v1

## Resumen

BVV-TKN-Oracle-585K-Protocol-v1 es un tokenizador multilingüe de nivel de byte con un vocabulario ordinario de 585.741 entradas, desarrollado por el usuario E6E831728, que incorpora además una interfaz experimental de 256 posiciones de control reservadas para conversación, razonamiento, herramientas, código, visión, audio, vídeo y documentos. Lo relevante es que no usa BPE: segmenta la entrada mediante búsqueda exacta de camino más corto sobre un diccionario (con Aho-Corasick), lo que permite una segmentación óptima en número de tokens.

El repositorio no contiene pesos neuronales ni un modelo de lenguaje entrenado: es una pieza de infraestructura de tokenización destinada a experimentos de escalado de vocabulario, investigación de tokenización multilingüe y entrenamiento de modelos inicializados desde cero. Su interés actual radica en que el protocolo explícito de tokens de control y la evaluación intrínseca sobre Wikipedia convierten el proyecto en una referencia para estudiar el coste de embeddings y la eficiencia de segmentación.

El proyecto se publica con fecha de creación 2026-12-31, cero descargas y cero likes, y no especifica licencia ni idiomas soportados en la ficha de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador de nivel de byte con segmentación exacta por diccionario (Aho-Corasick y camino más corto) |
| Parámetros totales | No aplica (no incluye pesos neuronales) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No especificados oficialmente; evaluado en ruso, inglés y chino (TRI) y en 40 idiomas (XL40) |
| Licencia | no disponible |
| Formato de pesos | No aplica; artefactos `vocabulary.bvv`, `oracle_config.json`, `protocol.json` y `bvv_oracle.py` |

Datos adicionales del tokenizador:

| Propiedad | Valor |
|---|---|
| Vocabulario ordinario | 585.741 |
| Posiciones de protocolo | 256 |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 585.997 |
| Alfabeto de bytes inicial | 256 |
| Fusión BPE binaria | No aplica |
| Normalización | Identidad |
| Modo de protocolo | Registro explícito mediante `BVVOracle` |
| Entrenamiento adicional por frecuencia | Ninguno |
| Pesos neuronales preentrenados | No incluidos |
| Tamaño del repo | 0,0 GB |

Disposición de identificadores:

- Identificadores ordinarios: 0 a 585.740.
- Identificadores especiales: 585.741 a 585.996.
- BOS: 585.741; EOS: 585.742; PAD: 585.743; fin de mensaje: 585.758; fin de turno: 585.765.

Categorías del protocolo por rango de desplazamiento:

| Rango | Propósito |
|---|---|
| 0–15 | Control de secuencia |
| 16–31 | Conversación y roles |
| 32–47 | Razonamiento y canales |
| 48–79 | Herramientas y salida estructurada |
| 80–95 | Código y fill-in-the-middle |
| 96–127 | Marcadores de visión |
| 128–143 | Marcadores de audio |
| 144–159 | Marcadores de vídeo |
| 160–191 | Documentos y anotaciones |
| 192–255 | Reserva futura |

## Arquitectura y entrenamiento

El componente central es un diccionario de 585.741 entradas sobre un alfabeto inicial de 256 bytes, sin fusiones BPE y con normalización de identidad (es decir, la codificación preserva los bytes originales). En lugar de aplicar reglas de fusión iterativas, el runtime construye un autómata de Aho-Corasick para localizar todas las coincidencias del diccionario y resuelve después una segmentación exacta de camino más corto, que minimiza el número de tokens para una cadena dada. Esa optimalidad es una propiedad definicional del algoritmo, no un resultado de entrenamiento estadístico.

Sobre ese vocabulario ordinario se añade un bloque disjunto de 256 tokens de control, con 88 posiciones funcionales nombradas y 168 reservadas. El protocolo debe registrarse de forma explícita con `register_protocol` sobre un objeto `BVVOracle`; el método `encode()` ordinario no interpreta los literales de tokens de control como identificadores de control. No se menciona en la información disponible ningún proceso de RLHF, DPO ni entrenamiento por frecuencia adicional. El proyecto declara explícitamente que registrar un identificador especial no proporciona la capacidad aprendida correspondiente.

La construcción proviene del pipeline de investigación BVV-TKN. Para integrar el vocabulario en un modelo nuevo se necesitan al menos 585.997 filas de embeddings; una matriz alineada a 1.024 tendría 586.752 filas. El autor advierte de que las filas de relleno no utilizadas deben excluirse de la generación y de que no debe asumirse compatibilidad con matrices de embeddings preentrenadas existentes.

## Capacidades

- Codificación y decodificación de texto multilingüe a nivel de byte, con reconstrucción exacta verificada (0 fallos de reconstrucción en 9.919 documentos de evaluación).
- Segmentación exacta de coste mínimo frente a un diccionario de 585.741 entradas, mediante Aho-Corasick y camino más corto.
- Interfaz de 256 posiciones de control que cubre secuencias, conversación y roles, razonamiento y canales, herramientas y salida estructurada, código y fill-in-the-middle, visión, audio, vídeo, documentos y reserva futura.
- Codificación de conversaciones por turnos mediante `encode_messages`, con opción `add_generation_prompt`.
- Identificadores especiales verificados para BOS, EOS, PAD, fin de mensaje y fin de turno, y disposición completa de los 256 identificadores de protocolo.
- Registro explícito del protocolo, separado del espacio de identificadores ordinario.
- No incluye capacidad de generación de texto, razonamiento, ejecución de herramientas, codificación multimodal ni comportamiento conversacional aprendido.

## Casos de uso

- Entrenamiento de modelos desde cero: inicializar una arquitectura nueva con 585.997 filas de embeddings (o 586.752 alineadas a 1.024) y usar `encode_messages` para construir las secuencias de entrenamiento con roles y fin de turno ya delimitados.
- Investigación de escalado de vocabulario: comparar curvas de coste entre vocabularios de distinto tamaño manteniendo el algoritmo de segmentación, y analizar el impacto en el coste de la matriz de embeddings y en el presupuesto de secuencia.
- Estudios comparativos de tokenizadores multilingües: usar los valores publicados de BPT macro y micro sobre Wikipedia en 3 y 40 idiomas como línea base frente a tokenizadores BPE de vocabulario comparable.
- Protocolos de salida estructurada y herramientas en modelos experimentales: aprovechar los rangos 48–79 (herramientas y salida estructurada) y 80–95 (código y fill-in-the-middle) como espacio de identificadores reservado al entrenar, evitando colisiones con el vocabulario ordinario.
- Implementaciones educativas: el repositorio permite estudiar de forma práctica la segmentación de nivel de byte con autómata de Aho-Corasick y programación dinámica de camino más corto, sin depender de librerías de BPE.
- Evaluación de pipelines de preprocesado con recuperación exacta: dado que la decodificación reconstruye el texto original byte a byte, el tokenizador sirve como oráculo de referencia para depurar pérdidas de información en cadenas de preprocesado.
- Diseño de espacios de tokens de control en conversación multi-turno: los rangos 16–31 y 32–47 definen roles y canales de razonamiento antes de fijar el esquema de entrenamiento del modelo.
- Análisis de coste de secuencia en corpus concretos: medir bytes por token por idioma (por ejemplo, 6,823 en ruso, 4,843 en inglés y 4,748 en chino) para presupuestar ventanas de contexto y coste de inferencia.

## Benchmarks y rendimiento

Evaluación intrínseca sobre el corpus de prueba congelado de Wikipedia de noviembre de 2023 (sin marcadores de protocolo inyectados en documentos ordinarios):

| Métrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.183.649 | 8.118.770 |
| BPT macro | 5,322462 | 5,281052 |
| BPT micro | 5,321736 | 5,321201 |
| Fallos de reconstrucción | 0 | 0 |

Bytes por token en los idiomas principales:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 6,823268 |
| Inglés | 4,842842 |
| Chino | 4,748309 |

Verificación de ingeniería:

| Propiedad | Resultado |
|---|---|
| Estado de cualificación | PASS |
| Perfil de cualificación | full |
| Grupos de comprobaciones superados | 11 |
| Posiciones de protocolo comprobadas | 256 |
| Alfabeto ordinario de bytes | 256 |
| Disposición de identificadores especiales | Verificada |
| Preservación de contenido ordinario | Verificada en las entradas probadas |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que estas medidas se refieren a eficiencia intrínseca de tokenización y no a la calidad del modelo aguas abajo. El conjunto de datos empleado es Wikimedia Wikipedia.

## Requisitos de hardware

- Al no contener pesos neuronales, la inferencia no requiere GPU: el coste dominante es de CPU y memoria principal para cargar el diccionario de 585.741 entradas y el autómata de Aho-Corasick construido a partir de él.
- Dependencias de ejecución: Python con `pyahocorasick` y `huggingface_hub` para descargar el repositorio.
- El repositorio ocupa 0,0 GB; la memoria necesaria vendrá determinada por la estructura del diccionario y del autómata, no por pesos en coma flotante.
- Si se integra en un modelo propio, la matriz de embeddings mínima es de 585.997 × dimensión del modelo, lo que condiciona la VRAM del modelo que lo use (por ejemplo, 585.997 × 4.096 a 16 bits supone unos 4,8 GB solo en embeddings).
- Opciones de despliegue: el runtime propio `bvv_oracle.py` con `BVVOracle.from_directory`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de otros tokenizadores en la información proporcionada, por lo que la comparación se limita a propiedades estructurales.

| Tokenizador | Tipo | Vocabulario | Tokens de control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Oracle-585K-Protocol-v1 | Diccionario + camino más corto (nivel de byte) | 585.997 (585.741 ordinarios + 256) | 256 posiciones en protocolo separado | no disponible | Hugging Face, 0 descargas |
| Alternativa BPE multilingüe de vocabulario comparable | BPE con fusiones | No disponible en la información | No disponible | No disponible | No disponible |
| Alternativa SentencePiece / Unigram | Unigram con nivel de subpalabra | No disponible en la información | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No incluye un modelo de lenguaje preentrenado; no es un modelo generativo y no produce texto por sí mismo.
- No aporta comportamiento conversacional aprendido, capacidad de razonamiento aprendida, motor de ejecución de herramientas ni codificador multimodal.
- Las posiciones reservadas registradas no tienen semántica aprendida asignada; el registro de un identificador especial no concede la capacidad correspondiente.
- El tokenizador define su propio espacio de identificadores: no es un tokenizador BPE estándar de Hugging Face y no debe asumirse compatibilidad con matrices de embeddings preentrenadas.
- La licencia no está especificada en la información disponible, por lo que no puede confirmarse el uso comercial sin consultar el repositorio.
- Los idiomas soportados no están declarados oficialmente; la evidencia de cobertura se limita a los 3 idiomas de TRI y los 40 de XL40 evaluados en Wikipedia.
- La eliminación de etiquetas de razonamiento entre los tokens de control corresponde al diseño del protocolo, no a una capacidad del modelo.
- El autor recomienda evaluación específica del dominio antes del despliegue y advierte de que superar la cualificación no garantiza adecuación para toda carga de producción.
- Repositorio sin descargas ni likes y con fecha de creación 2026-12-31: proyecto muy reciente, sin validación externa conocida.
- No se han publicado cifras de rendimiento aguas abajo ni comparativas frente a tokenizadores establecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/E6E831728/BVV-TKN-Oracle-585K-Protocol-v1
- Documentación del protocolo: `PROTOCOL.md` en el repositorio
- Versiones legibles por máquina: `protocol.json` y `protocol.csv` en el repositorio
- Resultados de cualificación: `qualification.json` en el repositorio
- Runtime: `bvv_oracle.py` en el repositorio
- Conjunto de datos de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia
