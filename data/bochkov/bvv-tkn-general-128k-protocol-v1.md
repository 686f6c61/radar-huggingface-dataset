# Bochkov/BVV-TKN-General-128K-Protocol-v1

## Resumen

BVV-TKN-General-128K-Protocol-v1 es un tokenizador multilingüe de tipo ByteLevel BPE acompañado de un protocolo experimental de 256 tokens de control de posición fija, publicado por el autor Bochkov. No es un modelo de lenguaje: el repositorio no contiene pesos neuronales preentrenados, sino el vocabulario, las fusiones BPE, la definición del protocolo y los artefactos de verificación. Su vocabulario total es de 131.072 entradas, de las cuales 130.816 son identificadores ordinarios y 256 son posiciones de protocolo.

El componente diferencial es el protocolo v1: una interfaz fija de tokens de control que cubre control de secuencia, roles de conversación, canales de razonamiento, herramientas y salida estructurada, código y fill-in-the-middle, marcadores de visión, audio y vídeo, anotaciones de documentos y una reserva de 64 posiciones para usos futuros. El autor lo presenta como material de investigación y educativo, con evaluación intrínseca sobre corpus de Wikipedia y sin formación adicional por frecuencia.

Es relevante ahora porque propone una convención estandarizada y versionada de tokens especiales para arquitecturas multimodales y de agentes, separando el contenido ordinario del usuario del contenido de control. El aviso central de la model card es explícito: registrar un identificador especial no dota al modelo de la capacidad aprendida correspondiente, y cualquier modelo inicializado con este tokenizador necesita al menos 131.072 filas de embedding.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: tokenizador ByteLevel BPE (sin pesos neuronales) |
| Parámetros totales | No disponible (no incluye pesos preentrenados) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (no aplica a un tokenizador) |
| Idiomas soportados | Multilingüe; evaluación específica en ruso, inglés y chino (TRI) y 40 idiomas (XL40) |
| Licencia | No disponible |
| Formato de pesos | No aplica; artefactos `tokenizer.json`, `protocol.json` y `protocol.csv` |

Especificaciones del vocabulario y del protocolo:

| Parámetro | Valor |
|---|---|
| Algoritmo | ByteLevel BPE |
| Vocabulario ordinario | 130.816 (IDs 0–130.815) |
| Posiciones de protocolo | 256 (IDs 130.816–131.071) |
| Posiciones funcionales con nombre | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 131.072 |
| Fusiones BPE binarias | 130.560 |
| Alfabeto inicial de bytes | 256 |
| Normalización | Identidad |
| Modo de protocolo | Tokens especiales registrados en Hugging Face |
| Entrenamiento adicional por frecuencia | Ninguno |
| Librería | `tokenizers` |

Tokens de control destacados:

| Token de control | ID |
|---|---:|
| BOS | 130.816 |
| EOS | 130.817 |
| PAD | 130.818 |
| Fin de mensaje | 130.833 |
| Fin de turno | 130.840 |

## Arquitectura y entrenamiento

El tokenizador emplea ByteLevel BPE con normalización identidad, un alfabeto inicial de 256 bytes, 130.560 fusiones binarias y un vocabulario ordinario de 130.816 entradas. Sobre ese vocabulario se añaden 256 posiciones de protocolo registradas como tokens especiales, con 88 posiciones funcionales con nombre y 168 reservadas. La generación de vocabulario se describe como síntesis sin corpus (*corpus-free-synthesis*), es decir, el autor indica que no hubo un entrenamiento adicional por frecuencia sobre corpus. Los artefactos publicados son `tokenizer.json`, `protocol.json`, `protocol.csv` y `PROTOCOL.md`.

El protocolo se organiza por rangos de desplazamiento: 0–15 control de secuencia, 16–31 conversación y roles, 32–47 razonamiento y canales, 48–79 herramientas y salida estructurada, 80–95 código y fill-in-the-middle, 96–127 marcadores de visión, 128–143 marcadores de audio, 144–159 marcadores de vídeo, 160–191 documentos y anotaciones, y 192–255 reserva futura. El contenido ordinario del usuario se codifica por separado de los identificadores de control asignados explícitamente, y el protocolo no añade automáticamente una plantilla de conversación entrenada. La model card incluye una referencia bibliográfica con el identificador arXiv 2612.48750.

## Capacidades

- Codificación y decodificación de texto multilingüe a nivel de bytes, con reconstrucción exacta verificada sobre los corpus evaluados.
- Vocabulario de 131.072 entradas que combina 130.816 identificadores ordinarios y 256 posiciones de protocolo.
- Interfaz fija de tokens de control para secuencia, roles de conversación, canales de razonamiento, herramientas y salida estructurada, código y fill-in-the-middle, y marcadores de visión, audio y vídeo.
- Registro de tokens especiales compatible con la librería `tokenizers` de Hugging Face, con modo de texto ordinario separado del modo de tokens especiales.
- Artefactos legibles por máquina (`protocol.json`, `protocol.csv`) para construir mensajes estructurados y asignar identificadores de control de forma programática.
- Equivalencia verificada con el tokenizador BPE ordinario de origen: los 9.919 documentos evaluados produjeron secuencias de IDs idénticas en modo de texto ordinario.
- No incluye pesos neuronales, por lo que no genera texto ni realiza razonamiento por sí mismo.

## Casos de uso

- Inicialización de un modelo propio con soporte de protocolo: el tokenizador sirve para configurar una matriz de embeddings de al menos 131.072 filas y evitar el error de dimensionar con la longitud del vocabulario ordinario (130.816), que dejaría fuera los 256 tokens de control.
- Construcción de mensajes estructurados en pipelines de agentes: el protocolo proporciona identificadores estables para roles, fins de mensaje y fins de turno, lo que permite serializar conversaciones multi-turno con una convención versionada en lugar de plantillas ad hoc.
- Serialización de llamadas a herramientas y salida estructurada: el rango 48–79 está reservado a herramientas, de modo que un sistema puede delimitar llamadas y respuestas de forma explícita y auditable.
- Entrenamiento de modelos multimodales: los rangos 96–127, 128–143 y 144–159 reservan marcadores de visión, audio y vídeo, útiles para definir un formato común de inserción de placeholders entre distintos equipos.
- Evaluación comparativa de eficiencia de tokenización: las métricas de bytes por token (4,691434 en ruso, 4,416848 en inglés y 3,888267 en chino) permiten comparar este vocabulario con tokenizadores alternativos sobre un corpus fijo de Wikipedia.
- Aplicaciones educativas y de investigación: el repositorio está marcado como `research` y `educational` y documenta el proceso de verificación con 27 grupos de comprobación superados sobre las 256 posiciones de protocolo.
- Pipelines de fill-in-the-middle para edición de código: el rango 80–95 define posiciones dedicadas que pueden usarse para marcar prefijo, sufijo y parte intermedia en tareas de completado de código.

## Benchmarks y rendimiento

Evaluación intrínseca de tokenización sobre los corpus de prueba congelados de Wikipedia de noviembre de 2023, sin marcadores de protocolo inyectados en documentos ordinarios:

| Métrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.463.100 | 11.287.543 |
| BPT macro | 4,305740 | 3,805615 |
| BPT micro | 4,305289 | 3,827370 |
| Fallos de reconstrucción | 0 | 0 |

Bytes por token en los idiomas principales:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 4,691434 |
| Inglés | 4,416848 |
| Chino | 3,888267 |

El BPT macro es el recíproco del coste medio de tokens por byte UTF-8 en cada idioma; un BPT más alto indica representaciones más cortas para una cantidad fija de bytes. La equivalencia con el tokenizador BPE ordinario padre se comprobó sobre 9.919 documentos, con secuencias completas de IDs idénticas. Verificación de ingeniería: estado de cualificación PASS, perfil `full`, 27 grupos de comprobación superados y 256 posiciones de protocolo verificadas.

No se han publicado resultados de benchmarks de calidad de lenguaje descendente (MMLU, HumanEval, GSM8K u otros), ya que el repositorio no contiene un modelo neuronal.

## Requisitos de hardware

- No aplica inferencia de un modelo: el repositorio publica un tokenizador, no pesos neuronales, por lo que no requiere VRAM.
- Un modelo que se inicialice con este tokenizador debe dimensionar su matriz de embeddings con al menos 131.072 filas; una matriz alineada a 1.024 usaría exactamente 131.072 filas.
- Las filas de relleno no asignadas semánticamente deberían excluirse de la generación, según la model card.
- No se asume compatibilidad con matrices de embeddings preentrenadas existentes.
- Despliegue: la carga se hace con la librería `tokenizers` y `huggingface_hub`, descargando `tokenizer.json` y `protocol.json` mediante `snapshot_download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Tokens de control | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| BVV-TKN-General-128K-Protocol-v1 | Tokenizador ByteLevel BPE | 131.072 (130.816 ordinarios + 256 de protocolo) | 256 posiciones fijas, 88 con nombre | No disponible | Hugging Face, 0 descargas, 0 likes |
| Tokenizadores BPE multilingües de uso común (p. ej. familias de 128K de vocabulario) | Tokenizador BPE | Típicamente ~128K | Conjunto reducido de tokens especiales | Varía según el proyecto | Amplia |
| Tokenizador padre ordinario del autor | Tokenizador BPE | 130.816 | Sin protocolo | No disponible | No disponible como repositorio independiente en la información proporcionada |

La comparación cuantitativa con alternativas concretas no está disponible: la información proporcionada no incluye cifras de BPT de otros tokenizadores ni datos de licencia de los mismos.

## Limitaciones y advertencias

- No incluye pesos neuronales preentrenados: no puede generar texto, razonar ni ejecutar ninguna tarea de lenguaje por sí mismo.
- Registrar un token especial no confiere la capacidad asociada: los marcadores de visión, audio, vídeo o herramientas son posiciones reservadas sin comportamiento aprendido.
- La licencia no está especificada en la información disponible, por lo que el uso comercial queda sin determinar y requiere contacto con el autor.
- La model card indica que no se asume compatibilidad con matrices de embeddings preentrenadas; usar el vocabulario ordinario (130.816) en lugar del total (131.072) al inicializar provoca un desajuste de índices.
- El protocolo no añade automáticamente una plantilla de conversación entrenada; cualquier comportamiento conversacional debe definirse en la fase de entrenamiento.
- Las métricas publicadas son de eficiencia intrínseca de tokenización (BPT) y no dicen nada sobre la calidad de un modelo de lenguaje descendente.
- El repositorio tiene 0 descargas y 0 likes y se publicó el 2026-12-31, por lo que no existe evidencia comunitaria de uso en producción.
- El código de ejemplo depende de la disponibilidad de `Tokenizer.compile()` o `encode_special_tokens` en la versión instalada de `tokenizers`; en caso contrario lanza un error explícito.
- No se declaran sesgos conocidos; al ser un vocabulario multilingüe entrenado sin corpus de frecuencia, el reparto de tokens entre idiomas está fijado por el diseño del vocabulario y no por datos de uso real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-General-128K-Protocol-v1
- Documentación del protocolo: `PROTOCOL.md` (incluido en el repositorio)
- Ficheros legibles por máquina: `protocol.json`, `protocol.csv` (incluidos en el repositorio)
- Referencia arXiv citada en las etiquetas: arxiv:2612.48750
- Corpus de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia
