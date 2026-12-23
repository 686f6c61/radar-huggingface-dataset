# berilanadut/fineweb_tr_bpe_32k

## Resumen

`berilanadut/fineweb_tr_bpe_32k` es un tokenizer Byte-Level BPE entrenado específicamente sobre textos en turco, publicado por el usuario berilanadut en Hugging Face. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento, sin pesos de red neuronal. Su función es convertir texto turco en secuencias de tokens con un vocabulario objetivo de 32.000 entradas, optimizado para la morfología aglutinante del turco.

El tokenizer se entrenó sobre 50.000 documentos del split `train`, config `tur_Latn`, de la columna `text` del dataset `HuggingFaceFW/fineweb-2`, con una frecuencia mínima de fusión BPE de 2. La evaluación se realizó sobre 2.000 documentos reservados y 770.088 palabras separadas por espacios, obteniendo una fertilidad de 1,6503 tokens por palabra y 4,64 caracteres por token.

Su relevancia es acotada pero práctica: sirve como pieza de preprocesado para proyectos de NLP en turco, permite comparar eficiencia de tokenización frente a otros vocabularios (el autor publica un estudio comparativo con 18 tokenizers) y puede integrarse directamente en pipelines de `transformers` mediante `AutoTokenizer`. Al no incluir pesos, no ofrece capacidades de generación, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (sin pesos de red neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (no se especifica el formato exacto; sin safetensors ni GGUF) |

Datos adicionales del tokenizer:

| Parametro | Valor |
|---|---|
| Vocabulario objetivo | 32.000 tokens |
| Frecuencia minima de fusion BPE | 2 |
| Documentos de entrenamiento | 50.000 |
| Documentos de evaluacion | 2.000 |
| Palabras en evaluacion | 770.088 |
| Fertilidad (token/palabra) | 1,6503 |
| Tokens por 1.000 palabras | 1.650 |
| Caracteres por token | 4,64 |
| Libreria | transformers |
| Endpoints compatibles | si (`endpoints_compatible`) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-23 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE, es decir, un esquema de segmentacion subword que opera sobre bytes y aplica fusiones iterativas por frecuencia. El vocabulario objetivo es de 32.000 entradas y la frecuencia mínima de fusión se fijó en 2, lo que evita incluir pares de bytes que aparecen una sola vez en el corpus.

El corpus de entrenamiento son los primeros 50.000 registros del dataset `HuggingFaceFW/fineweb-2`, config `tur_Latn`, split `train`, columna `text`. Los 2.000 registros siguientes se reservaron para evaluación. No se documenta el número total de tokens de entrenamiento, la composición temática del corpus ni si hubo filtrado o deduplicación adicional más allá de lo que aporta FineWeb-2. El autor advierte explícitamente de que la evaluación se hizo sobre texto de la misma fuente y que no se midieron copias cercanas, por lo que las métricas no representan necesariamente otros dominios.

La innovación técnica es limitada por la naturaleza del artefacto: el interés está en el estudio comparativo de 18 tokenizers turcos que acompaña al repositorio, con notebooks públicos, y en la métrica de fertilidad como criterio de eficiencia. No hay decodificación especulativa, atención lineal ni componentes de red.

## Capacidades

- Segmentación de texto turco en tokens subword mediante Byte-Level BPE.
- Codificación y decodificación de cadenas con `AutoTokenizer` de `transformers`.
- Manejo de caracteres fuera del vocabulario a nivel de byte, gracias al esquema byte-level.
- Vocabulario de 32.000 entradas orientado a la morfología aglutinante del turco.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: está entrenado y evaluado solo en turco (`tr`).
- No dispone de modo de pensamiento, audio ni capacidades multimodales.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizer convierte texto de FineWeb-2 u otras fuentes en secuencias de IDs con una fertilidad de 1,6503 tokens por palabra, lo que reduce la longitud de las secuencias frente a tokenizers multilingües con vocabularios más dispersos.
- Evaluación comparativa de vocabularios: el autor publica resultados de 18 tokenizers; un equipo puede reproducir el notebook y medir fertilidad y caracteres por token sobre su propio corpus turco antes de elegir vocabulario.
- Clasificación de texto en turco: al integrarse con `AutoTokenizer`, sirve como capa de entrada para modelos de clasificación de noticias, reseñas o tickets de soporte en turco.
- Sistemas de búsqueda y recuperación léxica: la tokenización consistente permite construir índices invertidos o representaciones dispersas sobre documentos turcos con un vocabulario controlado de 32.000 entradas.
- Análisis de morfología y estadísticas de corpus: contar tokens por documento o calcular ratios caracteres/token ayuda a dimensionar presupuestos de contexto y coste de inferencia en proyectos turcos.
- Prototipado de modelos pequeños desde cero: un vocabulario de 32.000 entradas es manejable para entrenar modelos de juguete o experimentos académicos en turco con recursos limitados.
- Pipeline de tokenización en producción para APIs de NLP en turco: el flag `endpoints_compatible` facilita desplegar el tokenizer como servicio junto a otros componentes de Hugging Face.

## Benchmarks y rendimiento

El autor publica métricas de eficiencia de tokenización sobre 2.000 documentos reservados y 770.088 palabras separadas por espacios:

| Metrica | Valor |
|---|---:|
| Fertilidad (token/palabra) | 1,6503 |
| Tokens por 1.000 palabras | 1.650 |
| Caracteres por token | 4,64 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el artefacto no es un modelo de lenguaje. Tampoco se proporcionan métricas comparativas directas frente a otros tokenizers en la información disponible, aunque el autor enlaza un repositorio con resultados de 18 tokenizers.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizer no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer y en CPU: el coste es de memoria RAM del orden de megabytes para el vocabulario de 32.000 entradas.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained`), endpoints de Hugging Face y cualquier pipeline que cargue tokenizers de la librería `transformers`.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica la tokenización de texto turco con un vocabulario de 32.000 entradas es del orden de millones de caracteres por segundo en CPU, pero no hay medición publicada.
- Almacenamiento: los ficheros del tokenizer ocupan del orden de cientos de kilobytes; no se especifica el tamaño exacto.

## Comparativa con modelos similares

No se dispone de datos de otros tokenizers turcos en la información proporcionada para construir una comparativa con cifras. El autor enlaza un repositorio con resultados comparativos de 18 tokenizers, pero sus valores no están incluidos en la ficha.

| Criterio | fineweb_tr_bpe_32k | Alternativas turcas | Tokenizers multilingues |
|---|---|---|---|
| Tipo | Byte-Level BPE | no disponible | no disponible |
| Vocabulario | 32.000 | no disponible | no disponible |
| Contexto | no aplica | no aplica | no aplica |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ofrece capacidades de razonamiento, código o visión. Cualquier uso que espere inferencia de un LLM es incorrecto.
- La licencia no está declarada en la información disponible; no se puede asumir uso comercial libre sin consultar al autor.
- La evaluación se realizó únicamente sobre texto de FineWeb-2 (`tur_Latn`), por lo que la fertilidad de 1,6503 puede degradarse en dominios distintos (jurídico, técnico, redes sociales, transcripciones).
- No se midieron copias cercanas en el conjunto de evaluación, lo que puede inflar ligeramente las métricas de eficiencia.
- El tokenizer está entrenado solo en turco; su uso con otros idiomas o con texto mixto turco-inglés no está evaluado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni validación externa.
- No se documenta el número de tokens de entrenamiento ni la composición temática del corpus, lo que limita la reproducibilidad del entrenamiento.
- Al ser un artefacto de autor individual, no hay garantía de mantenimiento ni soporte a largo plazo.
- La fecha de creación y actualización (diciembre de 2026) es posterior a la fecha habitual de referencia; conviene verificar la integridad de los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/fineweb_tr_bpe_32k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/01_fineweb_tr_bpe_32k_64k_128k.ipynb
- Comparativa de 18 tokenizers y notebooks: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experiencia: https://huggingface.co/berilanadut/fineweb_tr_bpe_32k/blob/main/metadata.json
