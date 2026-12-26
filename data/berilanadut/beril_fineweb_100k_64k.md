# berilanadut/beril_fineweb_100k_64k

## Resumen

`beril_fineweb_100k_64k` es un tokenizer Byte-Level BPE entrenado específicamente sobre textos en turco procedentes del config `tur_Latn` del dataset FineWeb-2. Lo publica el usuario berilanadut y no contiene pesos de modelo de lenguaje, sino los ficheros del tokenizer y los metadatos de su entrenamiento. Su propósito es ofrecer una segmentación más eficiente para turco que la de tokenizers multilingües generalistas.

El tokenizer se entrenó con 100.000 documentos y un vocabulario objetivo de 64.000 tokens, con una frecuencia mínima de fusión BPE de 2. Sobre un conjunto de evaluación de 2.000 documentos y 770.088 palabras separadas por espacios, obtiene una fertilidad de 1,5132 tokens por palabra, es decir, 1.513 tokens por cada 1.000 palabras y una media de 5,06 caracteres por token.

Su relevancia es acotada: sirve como componente para construir modelos de lenguaje en turco con un vocabulario ajustado a ese idioma, no como un modelo desplegable por sí mismo. La licencia no está especificada en la información disponible, lo que condiciona cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje; no contiene pesos) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que lo utilice) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (no hay safetensors ni GGUF) |

Especificaciones adicionales del tokenizer:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 64.000 (objetivo declarado) |
| Frecuencia minima de fusion BPE | 2 |
| Documentos de entrenamiento | 100.000 |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-2, config `tur_Latn`, split `train`, columna `text` |
| Fertilidad | 1,5132 tokens/palabra |
| Tokens por 1.000 palabras | 1.513 |
| Caracteres por token | 5,06 |

## Arquitectura y entrenamiento

Se trata de un tokenizer Byte-Level BPE, una variante de BPE que opera a nivel de bytes y evita el problema de los tokens desconocidos. El vocabulario se construye aplicando fusiones BPE sobre 100.000 documentos de la configuración `tur_Latn` de FineWeb-2 hasta alcanzar un tamano objetivo de 64.000 tokens, con una frecuencia mínima de fusion de 2. Durante el entrenamiento se descartaron las coincidencias exactas con el texto de test normalizado en cuanto a espacios, para evitar filtración del conjunto de evaluación.

La evaluación se realizó sobre 2.000 documentos reservados en el primer experimento de FineWeb-2, con 770.088 palabras separadas por espacios. Los resultados son los ya indicados: fertilidad de 1,5132, 1.513 tokens por cada 1.000 palabras y 5,06 caracteres por token. No hay en la información disponible datos sobre el número total de tokens de entrenamiento, la composición detallada del corpus ni procesos de ajuste adicional, porque el trabajo se circunscribe a la construcción del tokenizer.

## Capacidades

- Segmentación de texto en turco en tokens con un vocabulario de 64.000 unidades.
- Codificación y decodificación de cadenas mediante `AutoTokenizer` de la librería `transformers`.
- Operación a nivel de byte (byte-level), lo que cubre cualquier carácter UTF-8 de entrada.
- Compatibilidad con los endpoints de Hugging Face (`endpoints_compatible` como tag).
- No genera texto, no razona, no ejecuta código, no procesa visión ni audio y no soporta tool calling: es exclusivamente un tokenizer.
- Comparación con otros 18 tokenizers del mismo proyecto, documentada en el repositorio de experimentos del autor.

## Casos de uso

- Construcción de un modelo de lenguaje en turco desde cero: el tokenizer se carga con `AutoTokenizer.from_pretrained` y se integra en el pipeline de preprocesado antes del entrenamiento, aprovechando el vocabulario de 64.000 tokens ajustado al idioma.
- Ajuste fino de un modelo preentrenado para turco con un tokenizer propio: permite sustituir un vocabulario multilingüe sobredimensionado por uno de 64.000 tokens centrado en turco, lo que reduce la longitud de las secuencias.
- Estimación de costes de entrenamiento e inferencia: la fertilidad de 1,5132 tokens/palabra permite calcular de antemano cuántos tokens generará un corpus turco dado y, con ello, el presupuesto de cómputo.
- Análisis y comparación de tokenizers en investigación: el repositorio de experimentos del autor incluye resultados comparativos frente a otros 18 tokenizers, útil para estudios de eficiencia de segmentación en idiomas morfológicamente ricos como el turco.
- Preprocesado de corpus turcos para tareas de recuperación o búsqueda léxica: la segmentación determinista Byte-Level BPE sirve para indexar y contar unidades en un vocabulario cerrado.
- Detección de ineficiencias de segmentación en pipelines existentes: permite medir tokens por palabra sobre textos propios y contrastar el resultado con la referencia de 1.513 tokens por 1.000 palabras.
- Uso en entornos con memoria limitada de vocabulario: un vocabulario de 64.000 tokens ocupa menos espacio en la matriz de embeddings que vocabularios multilingües de mayor tamano, algo relevante para modelos turcos de parametros reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación del repositorio son las métricas del tokenizer sobre el conjunto reservado de FineWeb-2:

| Metrica | Valor |
|---|---:|
| Fertilidad (tokens/palabra) | 1,5132 |
| Tokens por 1.000 palabras | 1.513 |
| Caracteres por token | 5,06 |
| Documentos de evaluacion | 2.000 |
| Palabras de evaluacion | 770.088 |

El autor advierte que estas métricas provienen de textos de FineWeb-2 y no representan por sí solas el comportamiento en otros tipos de texto, y que no se midió la proximidad de duplicados.

## Requisitos de hardware

- VRAM: no aplica; un tokenizer no requiere GPU ni ejecución en memoria acelerada.
- CPU: la codificación y decodificación se ejecutan en CPU con consumo de memoria del orden de megabytes, determinada por el vocabulario de 64.000 tokens.
- GPU: no se requiere ninguna GPU para usar el tokenizer; la GPU solo será necesaria para el modelo de lenguaje que lo consuma, cuyos requisitos dependerán de ese modelo.
- Despliegue: se carga con `transformers` (`AutoTokenizer`), por lo que funciona en cualquier entorno con Python y esa librería; no hay ficheros GGUF ni de vLLM, Ollama o TGI asociados al repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Datos de entrenamiento | Metrica publicada | Licencia |
|---|---|---|---|---|
| beril_fineweb_100k_64k | 64.000 | 100.000 documentos de FineWeb-2 `tur_Latn` | Fertilidad 1,5132; 5,06 caracteres/token | no disponible |
| Otros 18 tokenizers del proyecto `turkce-bpe-tokenizer-deneyleri` | no disponible | no disponible | Resultados comparativos en el repositorio del autor | no disponible |
| Tokenizers multilingües generalistas | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras concretas de los tokenizers de comparación en la información proporcionada, más allá de la existencia del repositorio con los resultados comparativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse como tal; solo proporciona segmentación.
- La licencia no está especificada, por lo que no puede asumirse permiso para uso comercial sin consultar al autor.
- Las métricas de fertilidad se calcularon únicamente sobre textos de FineWeb-2 en turco; el rendimiento en otros dominios (técnico, jurídico, conversacional) no está medido.
- No se evaluó la presencia de duplicados cercanos en el conjunto de evaluación, lo que podría sesgar ligeramente las cifras.
- Cobertura limitada al turco (`tr`); no hay datos sobre su comportamiento en otros idiomas ni sobre textos con mezcla de idiomas.
- El conjunto de entrenamiento son 100.000 documentos, un volumen modesto para un vocabulario de 64.000 tokens; algunos tokens pueden quedar poco representados.
- El número de descargas y de likes es 0 y el repositorio es reciente (creado el 23 de diciembre de 2026), por lo que no hay evidencia de uso en producción ni validación externa.
- Un modelo de lenguaje entrenado con este tokenizer hereda un vocabulario cerrado a 64.000 unidades, lo que puede penalizar la tokenización de nombres propios, código o terminología extranjera.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_100k_64k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Repositorio de experimentos del autor: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final de experimentos (Karma 200K y comparación de 18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadatos de entrenamiento: https://huggingface.co/berilanadut/beril_fineweb_100k_64k/blob/main/metadata.json
