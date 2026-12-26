# berilanadut/beril_karma_50k_64k

## Resumen

`beril_karma_50k_64k` es un tokenizador Byte-Level BPE entrenado específicamente para turco por el usuario berilanadut. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizador y los metadatos de entrenamiento, sin pesos de red neuronal, tal y como indica explícitamente su model card. Su función es convertir texto turco en secuencias de tokens con una eficiencia de compresión medida y reproducible.

Se entrenó sobre 50.000 documentos (25.000 de FineWeb-2 en la configuración `tur_Latn` y 25.000 de Wikipedia en turco, split `train`) con un vocabulario objetivo de 64.000 tokens y una frecuencia mínima de merge BPE de 2. Durante el entrenamiento se descartaron coincidencias exactas con el texto de test normalizado en cuanto a espacios.

Es relevante para desarrolladores que entrenan o ajustan modelos en turco porque proporciona una línea base medida de fertilidad (1,5462 tokens por palabra) y forma parte de una serie comparativa de 18 tokenizadores publicada por el mismo autor, junto con un notebook final que incluye una variante Karma de 200K y 18 comparativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (sin pesos de modelo de lenguaje) |
| Parametros totales | No aplica (no contiene parametros de red neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizador de `transformers` (tokenizer.json, tokenizer_config.json, metadata.json) |

Especificaciones adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario objetivo | 64.000 |
| Frecuencia minima de merge BPE | 2 |
| Documentos de entrenamiento | 50.000 (25.000 FineWeb-2 `tur_Latn` + 25.000 Wikipedia `20231101.tr`) |
| Estrategia Byte-Level | Si (algoritmo BPE a nivel de byte) |
| Conjunto de evaluacion | 2.000 documentos reservados de FineWeb-2, 770.088 palabras separadas por espacios |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo BPE a nivel de byte aplicado sobre texto en turco. El vocabulario se construye fusionando los pares de bytes más frecuentes hasta alcanzar el objetivo de 64.000 tokens, con un umbral mínimo de merge de frecuencia 2 que evita incluir pares que aparecen una sola vez en el corpus. Al operar a nivel de byte (Byte-Level), el tokenizador no produce tokens fuera de vocabulario: cualquier secuencia UTF-8 puede codificarse, incluso texto con caracteres turcos como `ı`, `ğ`, `ş`, `ç`, `ö` y `ü`.

El corpus de entrenamiento combina dos fuentes: 25.000 documentos de `HuggingFaceFW/fineweb-2` en la configuración `tur_Latn` (columna `text`, split `train`) y 25.000 documentos de `wikimedia/wikipedia` en la configuración `20231101.tr` (columna `text`, split `train`). Durante el entrenamiento se eliminaron las coincidencias exactas con el texto de test normalizado en cuanto a espacios, lo que atenúa (aunque no elimina) una posible fuga de datos en la evaluación. No se mencionan datos sobre normalización adicional del texto, filtrado de calidad ni tokenización de caracteres especiales.

## Capacidades

- Tokenización Byte-Level BPE de texto en turco con cualquier secuencia UTF-8, sin tokens desconocidos.
- Serialización y carga mediante la librería `transformers` con `AutoTokenizer.from_pretrained`.
- Soporte de `encode` y `tokenize`, con opción de incluir o excluir tokens especiales (`add_special_tokens=False`).
- Evaluación reproducible de eficiencia: fertilidad 1,5462 tokens por palabra, 1.546 tokens por cada 1.000 palabras y 4,95 caracteres por token sobre el conjunto de test reservado.
- Integración declarada con "endpoints_compatible" según los tags del repositorio, aunque la model card no documenta un endpoint desplegado.
- Inclusión de metadatos de entrenamiento en `metadata.json`.
- NO incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni uso de agentes, porque no contiene un modelo de lenguaje.

## Casos de uso

- Construcción de un pipeline de preprocesado para modelos en turco: usar el tokenizador para convertir corpus turcos de dominio general (noticias, enciclopedias, web) en secuencias de IDs antes del entrenamiento o del ajuste fino de un modelo propio.
- Análisis de coste de acceso a contexto en un LLM: con 1,5462 tokens por palabra medidos, estimar el número de tokens que ocupará un texto turco dado y dimensionar ventanas de contexto o presupuestos de API.
- Comparación de vocabularios para investigación de tokenizadores: reproducir la métrica de fertilidad sobre el conjunto de 2.000 documentos reservados para comparar este tokenizador con otros candidatos (por ejemplo, la variante `beril_karma_200k_64k_128k` del mismo proyecto).
- Ajuste de tamaño de vocabulario en proyectos turcos: usar este repositorio como referencia de una configuración concreta de 64.000 tokens y frecuencia mínima de merge 2 frente a alternativas de mayor o menor vocabulario.
- Evaluación de alineamiento con el idioma turco en herramientas de desarrollo: comprobar cuántos tokens consume una frase turca concreta (por ejemplo, "Bugün arkadaşlarımla kütüphaneye gittim.") con `tokenize` y `encode` antes de fijar un modelo o un pipeline de generación.
- Uso como base para tokenizadores específicos de dominio (legales, médicos, técnicos en turco): utilizar los 50.000 documentos de partida y el umbral de merge como punto de partida inicial para entrenar un vocabulario especializado y comparar su fertilidad con esta base.
- Componente de pipelines de anonimización o segmentación de texto turco: al tokenizar a nivel de byte sin tokens desconocidos, permite manejar texto con erratas o caracteres Unicode poco frecuentes sin fallos de codificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) porque el repositorio no contiene un modelo de lenguaje. Los únicos datos de evaluación publicados en la model card son métricas de eficiencia del tokenizador sobre 2.000 documentos de test reservados de FineWeb-2 y 770.088 palabras separadas por espacios:

| Metrica | Valor |
|---|---:|
| Fertilidad (tokens/palabra) | 1,5462 |
| Tokens por 1.000 palabras | 1.546 |
| Caracteres por token | 4,95 |
| Documentos de test | 2.000 (FineWeb-2, reservados) |
| Palabras separadas por espacios en el test | 770.088 |

La propia model card advierte de que la fertilidad mide la eficiencia de tokens en ese test concreto de FineWeb-2 y no representa por sí sola el rendimiento en otros tipos de texto, y de que no se midieron las copias cercanas (near-duplicates) adicionales.

## Requisitos de hardware

- No requiere GPU ni VRAM para la inferencia: el tokenizador es una estructura de ficheros de vocabulario y merges, cuya carga cabe en unos pocos megabytes de RAM.
- No aplica ninguna GPU recomendada (A100, H100, RTX 4090) para este repositorio; el tokenizador puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer, incluso Raspberry Pi o portátiles sin GPU.
- Despliegue: la model card muestra el uso con `transformers` (`AutoTokenizer.from_pretrained`); no se documentan comandos para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un tokenizador sin pesos).
- Latencia y throughput: no disponibles en la model card. La latencia depende del hardware y del volumen de texto, no del tokenizador en sí.
- Requisito de almacenamiento: no disponible; depende del diccionario de 64.000 tokens y del dataset de evaluación no incluido en el repositorio.

## Comparativa con modelos similares

Comparativa con otras configuraciones de tokenizadores BPE en turco del mismo proyecto u otros proyectos públicos; solo se compara lo que consta en la información disponible:

| Tokenizador | Vocabulario objetivo | Documentos de entrenamiento | Fertility medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beril_karma_50k_64k | 64.000 | 50.000 (25.000 FineWeb-2 + 25.000 Wikipedia) | 1,5462 | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| beril_karma_200k_64k_128k (proyecto turkce-bpe-tokenizer-deneyleri) | 64K y 128K (según nombre del notebook) | No disponible | No disponible en la información proporcionada | no disponible | Hugging Face (notebook y comparativa de 18 tokenizadores enlazados en la model card) |
| Tokenizadores BPE turcos de terceros | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de fertilidad de terceros para construir una comparativa cuantitativa más amplia; los únicos datos publicados son los del propio autor, que enlaza una página con la comparativa de 18 tokenizadores pero cuyas cifras no aparecen en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no llama a herramientas y no tiene parámetros entrenados. Cualquier uso como modelo base requerirá añadir una red neuronal aparte.
- Licencia no disponible: no consta licencia en los metadatos de Hugging Face ni en la model card, lo que impide verificar legalmente los términos de uso comercial; se debe contactar con el autor antes de cualquier despliegue en producción.
- Datos de evaluación limitados: la fertilidad de 1,5462 se midió solo en 2.000 documentos de FineWeb-2; la model card reconoce explícitamente que no representa el rendimiento en otros tipos de texto y que no se comprobaron copias cercanas.
- Sesgo de dominio del corpus: el entrenamiento combina web y Wikipedia en turco; pueden existir dominios técnicos (legal, médico, jerga) mal representados, con mayor fertilidad y, por tanto, peor eficiencia de tokens.
- Eliminación de coincidencias parciales: aunque se excluyeron coincidencias exactas con el test normalizado en espacios, no se documenta ninguna metodología adicional de deduplicación, por lo que el riesgo de contaminación en la evaluación no está descartado.
- Soporte lingüístico restringido: el tokenizador está entrenado para turco (`tr`); su uso en otros idiomas no está evaluado y no hay datos de fertilidad multilingüe.
- Repositorio sin validación de terceros: 0 descargas y 0 likes; no se documenta una revisión independiente de la calidad del vocabulario ni de los ficheros del tokenizador.
- Metadatos incompletos: pipeline "no disponible" en la ficha de Hugging Face, ausencia de documentación sobre tokens especiales (BOS, EOS, PAD) y ausencia de información sobre normalización Unicode o NFD/NFC aplicada al texto.

## Enlaces

- Repositorio del tokenizador en Hugging Face: https://huggingface.co/berilanadut/beril_karma_50k_64k
- Proyecto de experimentos de tokenizadores turcos: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final del proyecto (Karma 200K y comparativa de 18 tokenizadores): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Conjunto de datos FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Conjunto de datos Wikimedia Wikipedia (configuración `20231101.tr`): https://huggingface.co/datasets/wikimedia/wikipedia
- Metadatos de entrenamiento del tokenizador: `metadata.json` dentro del propio repositorio de Hugging Face.
