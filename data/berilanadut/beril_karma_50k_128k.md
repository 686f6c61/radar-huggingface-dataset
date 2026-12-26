# berilanadut/beril_karma_50k_128k

## Resumen

`beril_karma_50k_128k` es un tokenizador Byte-Level BPE entrenado específicamente sobre turco, publicado por el usuario `berilanadut`. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizador y los metadatos de entrenamiento, sin pesos de red neuronal. El objetivo es ofrecer una segmentación más eficiente para turco que la que proporcionan los tokenizadores multilingües genéricos.

Se entrenó con 50.000 documentos: 25.000 de FineWeb-2 (configuración `tur_Latn`, split `train`, columna `text`) y 25.000 de Wikipedia en turco (`20231101.tr`). El vocabulario objetivo es de 128.000 tokens con una frecuencia mínima de fusión BPE de 2. Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en espacios.

Sobre un conjunto de evaluación de 2.000 documentos y 770.088 palabras separadas por espacios, el tokenizador obtiene una fertilidad de 1,4453 tokens por palabra, es decir, 1.445 tokens por cada 1.000 palabras, con 5,30 caracteres por token. Es relevante para desarrolladores que entrenen modelos en turco y necesiten reducir la longitud de secuencia y el coste computacional asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizador para `transformers` (tokenizer.json y asociados) |

## Arquitectura y entrenamiento

Se trata de un tokenizador Byte-Level BPE con vocabulario objetivo de 128.000 tokens y frecuencia mínima de fusión de 2. Al operar a nivel de byte, no necesita token de reserva para caracteres desconocidos y cubre cualquier secuencia UTF-8, lo cual es habitual en tokenizadores tipo GPT-2.

El corpus de entrenamiento combina 25.000 documentos de FineWeb-2 (`tur_Latn`) y 25.000 de Wikipedia en turco, 50.000 en total. Se aplicó un filtrado para eliminar documentos que coincidiesen exactamente, tras normalizar espacios, con el texto reservado para evaluación. No se documenta ningún tipo de ajuste por refuerzo ni destilación, al no tratarse de un modelo generativo. La innovación destacable es el propio proceso comparativo: el autor publica un notebook final con 18 tokenizadores comparados (Karma 200K, 64K y 128K) sobre el mismo conjunto de evaluación.

## Capacidades

- Segmentación de texto turco en subunidades BPE a nivel de byte.
- Codificación y decodificación sin tokens desconocidos para cualquier entrada UTF-8.
- Uso como componente de un pipeline de `transformers` mediante `AutoTokenizer`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos: reduce la longitud de secuencia frente a tokenizadores multilingües, con 1.445 tokens por cada 1.000 palabras en el conjunto de evaluación, lo que abarata el coste de atención y memoria.
- Tokenización de datasets de Wikipedia y web en turco: el vocabulario se entrenó sobre esas dos fuentes, por lo que la cobertura de vocabulario en ese dominio es alta.
- Análisis de fertilidad y comparación de tokenizadores: el repositorio incluye notebook y metadatos para reproducir la comparativa de 18 tokenizadores sobre 770.088 palabras.
- Sistemas de búsqueda léxica o indexado en turco: la segmentación BPE a nivel de byte permite construir índices consistentes sin problemas de caracteres fuera de vocabulario.
- Investigación en tokenización morfológica del turco: el turco es una lengua aglutinante y medir la fertilidad con un tokenizador específico permite cuantificar la fragmentación de sufijos.
- Integración en pipelines de NLP en producción: al cargarse con `AutoTokenizer.from_pretrained`, puede sustituir al tokenizador por defecto en tareas de clasificación o embeddings en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible. El autor sí publica métricas de tokenización sobre un conjunto de evaluación de 2.000 documentos de FineWeb-2 y 770.088 palabras separadas por espacios:

| Metrica | Valor |
|---|---:|
| Fertilidad (token/palabra) | 1,4453 |
| Tokens por 1.000 palabras | 1.445 |
| Caracteres por token | 5,30 |

El propio autor advierte de que este conjunto proviene de FineWeb-2 y no representa por sí solo el rendimiento en otros tipos de texto, y que la medición de duplicados cercanos no se ha realizado.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU.
- VRAM estimada: 0 bytes para inferencia; el uso de memoria depende solo del tamaño del vocabulario (128.000 tokens) y de la longitud del texto procesado.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos portátiles sin GPU.
- Despliegue: librería `transformers` (`AutoTokenizer`); también puede exportarse a otros formatos de tokenizador según la herramienta, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beril_karma_50k_128k | Byte-Level BPE | 128.000 (objetivo) | Turco | no disponible | Hugging Face |
| Tokenizadores multilingües de referencia (p. ej. los de familias tipo Llama o Mistral) | BPE / SentencePiece | variable | Multilingüe | según modelo | Hugging Face |
| Tokenizadores específicos de turco publicados por la comunidad | BPE | variable | Turco | no disponible | Hugging Face |

No se dispone de datos comparativos publicados en esta información más allá de la mención a una comparativa interna de 18 tokenizadores en el repositorio del autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos; no debe evaluarse como tal.
- La licencia no está declarada, por lo que el uso comercial queda sin garantía legal hasta que el autor la especifique.
- El conjunto de evaluación procede de FineWeb-2; el rendimiento en otros dominios (prensa, diálogo, texto técnico) no está medido.
- No se ha medido la presencia de duplicados cercanos entre entrenamiento y evaluación, lo que podría inflar ligeramente las métricas de fertilidad.
- El vocabulario de 128.000 tokens es grande para un tokenizador monolingüe, lo que aumenta el tamaño de la matriz de embeddings si se usa en un modelo pequeño.
- Solo cubre turco; su uso en otros idiomas degrada la fertilidad.
- Sesgos: no documentados por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_50k_128k
- Repositorio de experimentos con 18 tokenizadores comparados: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final (Karma 200K, 64K y 128K): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadatos de entrenamiento: `metadata.json` dentro del repositorio
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
