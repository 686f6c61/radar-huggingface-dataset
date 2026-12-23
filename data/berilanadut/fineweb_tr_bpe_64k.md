# berilanadut/fineweb_tr_bpe_64k

## Resumen

`fineweb_tr_bpe_64k` es un tokenizador Byte-Level BPE entrenado específicamente para turco por el usuario berilanadut. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizador y los metadatos de entrenamiento, sin pesos de red neuronal. Su propósito es servir como pieza base para entrenar o adaptar modelos de lenguaje en turco con una tokenización más eficiente que la de tokenizadores multilingües genéricos.

El tokenizador se entrenó sobre 50.000 documentos del subconjunto `tur_Latn` del dataset FineWeb-2, con un vocabulario objetivo de 64.000 tokens y una frecuencia mínima de fusión BPE de 2. La evaluación sobre 2.000 documentos reservados reporta una fertilidad de 1,5174 tokens por palabra y 5,04 caracteres por token, métricas que indican una compresión razonable para texto turco.

Es relevante ahora porque el turco, al ser una lengua aglutinante, sufre una tokenización ineficiente en vocabularios multilingües grandes; un BPE de 64k entrenado exclusivamente en turco reduce el número de tokens por palabra y, por tanto, el coste computacional y la longitud efectiva de contexto en modelos posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo neuronal) |
| Parametros totales | No aplica (sin pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizador de `transformers` (vocabulario y merges BPE); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El componente es un tokenizador Byte-Level BPE estándar implementado con la librería `transformers`. El vocabulario objetivo es de 64.000 tokens y la frecuencia mínima de fusión BPE se fijó en 2. El entrenamiento utilizó 50.000 documentos del split `train` de `HuggingFaceFW/fineweb-2`, configuración `tur_Latn`, columna `text`; los 2.000 registros siguientes se reservaron para evaluación.

La evaluación se realizó sobre 2.000 documentos y 770.088 palabras separadas por espacios, obteniendo una fertilidad de 1,5174 tokens por palabra, 1.517 tokens por cada 1.000 palabras y 5,04 caracteres por token. El autor advierte que estas métricas provienen únicamente de FineWeb-2 y no representan necesariamente el rendimiento en otros tipos de texto, y que no se midieron copias cercanas (near-duplicates) en el conjunto de evaluación.

## Capacidades

- Tokenización y detokenización de texto en turco con Byte-Level BPE.
- Segmentación en subpalabras con vocabulario de 64.000 tokens.
- Compatibilidad con la API `AutoTokenizer` de `transformers`.
- Etiqueta `endpoints_compatible` en el repositorio, lo que indica que puede cargarse en Inference Endpoints de Hugging Face.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: al no contener pesos de modelo, no ejecuta ninguna tarea de inferencia lingüística más allá de la tokenización.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos: usar el tokenizador para convertir grandes volúmenes de texto en secuencias de IDs antes de entrenar un transformer desde cero, aprovechando su fertilidad de 1,5174 tokens por palabra para reducir la longitud de las secuencias.
- Tokenización en pipelines de fine-tuning: integrarlo con `AutoTokenizer.from_pretrained("berilanadut/fineweb_tr_bpe_64k")` en scripts de entrenamiento de modelos turcos para mantener coherencia entre el vocabulario y los datos de dominio.
- Análisis de eficiencia de vocabularios: emplearlo como referencia en estudios comparativos de tokenizadores turcos (el autor publica una comparativa de 18 tokenizadores) para medir fertilidad y caracteres por token frente a alternativas multilingües.
- Estimación de costes de contexto: calcular cuántos tokens consume un documento turco antes de enviarlo a un modelo, lo que permite presupuestar ventanas de contexto y costes de API con mayor precisión que usando tokenizadores multilingües.
- Construcción de datasets tokenizados: generar versiones pre-tokenizadas de corpus turcos para acelerar experimentos de entrenamiento y evaluación, evitando recalcular la tokenización en cada ejecución.
- Investigación en lingüística computacional del turco: analizar cómo se segmentan sufijos y morfemas aglutinantes en el vocabulario BPE, útil para estudiar la relación entre morfología y tokenización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertilidad (token/palabra) | 1,5174 |
| Tokens por 1.000 palabras | 1.517 |
| Caracteres por token | 5,04 |
| Documentos de evaluacion | 2.000 |
| Palabras de evaluacion | 770.088 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el repositorio no contiene un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es una pieza de software basada en CPU y no requiere GPU.
- GPU recomendadas: ninguna; puede ejecutarse en cualquier CPU.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin acelerador.
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer`), uso en Inference Endpoints de Hugging Face (etiqueta `endpoints_compatible`) y cualquier pipeline que acepte tokenizadores de `transformers`.
- Latencia y throughput: no disponibles; dependen del volumen de texto y de la implementación (tokenizador en Python frente a versiones compiladas como `tokenizers` en Rust).

## Comparativa con modelos similares

| Tokenizador | Idioma | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| berilanadut/fineweb_tr_bpe_64k | Turco | 64.000 | no disponible | Hugging Face |
| Otros tokenizadores turcos del mismo autor (experimentos de 32k, 64k y 128k) | Turco | 32.000 / 64.000 / 128.000 | no disponible | Hugging Face (repositorio `turkce-bpe-tokenizer-deneyleri`) |
| Tokenizadores multilingües genéricos (p. ej. los de modelos multilingües habituales) | Multilingüe | Variable | Variable | Hugging Face |

No se dispone de datos comparativos detallados frente a tokenizadores multilingües concretos en la información proporcionada; el autor publica una comparativa de 18 tokenizadores en su repositorio de experimentos, pero los resultados no están incluidos en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de inferencia; solo tokeniza.
- La evaluación se limita a 2.000 documentos de FineWeb-2 (`tur_Latn`); el rendimiento en otros dominios (código, redes sociales, texto técnico) no está medido.
- No se midieron copias cercanas en el conjunto de evaluación, lo que puede inflar ligeramente las métricas de fertilidad.
- La licencia no está especificada en el repositorio, por lo que el uso comercial queda en un estado de incertidumbre que conviene aclarar con el autor antes de integrarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- El entrenamiento se hizo con 50.000 documentos, un volumen moderado que puede dejar el vocabulario sesgado hacia los géneros presentes en esa muestra de FineWeb-2.
- Al ser un tokenizador específico de turco, no debe usarse para otros idiomas sin evaluar previamente su fertilidad en ellos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/fineweb_tr_bpe_64k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/01_fineweb_tr_bpe_32k_64k_128k.ipynb
- Repositorio de experimentos con 18 tokenizadores: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Metadatos de la experimentación: `metadata.json` (referenciado en la model card del repositorio)
