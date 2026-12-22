# DylanCouzon/zero-query-encoder-v1

## Resumen

constella-zero es un codificador de consultas (query encoder) en inglés para búsqueda semántica, publicado por DylanCouzon bajo el paraguas de la familia Constella de Qdrant. Su particularidad es que sustituye por completo el transformador por una tabla de búsqueda de tokens en int8 de 30.522 x 1.024 entradas, derivada del modelo base NovaSearch/stella_en_400M_v5. El resultado es un modelo de unos 31,3 millones de parámetros de pesos (frente a los ~400 millones del modelo del que parte) que genera vectores normalizados de 1024 dimensiones.

El problema que resuelve es la latencia en la fase de consulta: en un pipeline de recuperación asimétrica, los documentos se codifican una sola vez con el codificador de documentos, mientras que las consultas se codifican en cada petición. Al eliminar el transformador de la ruta de consulta, constella-zero reduce drásticamente el coste por consulta a cambio de renunciar a calidad de recuperación. Está pensado para despliegues en el borde (edge) y escenarios donde la latencia importa más que el nDCG máximo.

Se distribuye como research preview con soporte nativo en FastEmbed (rama de previsualización de Constella) y como implementación de referencia en NumPy sin dependencias de ONNX Runtime. El índice de documentos es compartido con constella-nano y con el codificador de documentos `Qdrant/stella-en-400M-v5-doc-onnx`, lo que permite intercambiar codificadores de consulta sin reindexar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de búsqueda de tokens (token lookup table) de 30.522 x 1.024 en int8, sin transformador |
| Parametros totales | 31.285.050 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada máxima |
| Tipos de cuantizacion | int8 (tabla de tokens); salida en fp32 normalizado |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX; librería fastembed; implementación de referencia en NumPy (`zero_encoder.py`) |

Propiedades adicionales relevantes: rol de codificador de consultas, salida de vector normalizado L2 de 1024 dimensiones, sin prefijo de consulta, tokenizador WordPiece, codificador de documentos asociado `Qdrant/stella-en-400M-v5-doc-onnx`, recuperación recomendada híbrida con BM25 y DBSF con prefetch 100.

## Arquitectura y entrenamiento

constella-zero es un modelo de bolsa de tokens (bag-of-tokens). Cada consulta se tokeniza con WordPiece, se busca un vector aprendido para cada token en la tabla int8 y los vectores se combinan en un único embedding de consulta. Los tokens repetidos reciben peso decreciente: un token que aparece `c` veces contribuye con un peso total de `sqrt(c)`. El resultado se normaliza con L2. Los pesos de los tokens ya están incorporados en la tabla.

Al ser un modelo de bolsa de tokens, no representa directamente el orden de las palabras, la sintaxis ni la negación. El modelo deriva de NovaSearch/stella_en_400M_v5 (codificador asimétrico de doble torre basado en transformador), pero no se documenta en la información disponible el procedimiento exacto de destilación o ajuste que produce la tabla a partir del modelo base, ni el volumen de datos de entrenamiento empleado. Tampoco se indica si hubo etapas de RLHF o DPO. La innovación técnica principal es la eliminación de la ruta de transformador en la codificación de consultas, manteniendo compatibilidad de espacio vectorial con el codificador de documentos de Stella.

## Capacidades

- Generación de embeddings de consulta de 1024 dimensiones normalizados L2, compatibles con el índice de documentos de `stella-en-400M-v5-doc-onnx`.
- Recuperación semántica asimétrica: consulta corta contra documentos codificados previamente.
- Intercambiable en tiempo de consulta con constella-nano sobre el mismo índice, sin reindexar.
- Tokenizador WordPiece con ponderación por frecuencia de token (`sqrt(c)`).
- Diseñado para despliegue en el borde y entornos con restricciones de latencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extracción de características, no generativo.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica de baja latencia en el borde: el modelo codifica consultas en una sola pasada de búsqueda en tabla, sin inferencia de transformador, lo que lo hace adecuado para dispositivos con CPU limitada o servicios con presupuesto de milisegundos por consulta.
- Recuperación híbrida con BM25: combinando las puntuaciones de constella-zero con BM25 mediante DBSF (prefetch 100 en cada lado) se obtiene un nDCG@10 medio de 0,4887 en los seis conjuntos evaluados, por encima del uso aislado del codificador.
- Sistemas de preguntas y respuestas sobre documentación técnica: el índice de documentos se codifica una vez con `stella-en-400M-v5-doc-onnx` y las consultas de usuario se resuelven con constella-zero, reduciendo el coste de la fase en línea.
- Prototipado e investigación de recuperación: al incluir una implementación de referencia en NumPy (`zero_encoder.py`) sin FastEmbed ni ONNX Runtime, permite experimentar con la arquitectura de tabla de tokens en entornos mínimos.
- Filtrado previo (prefetch) en pipelines de recuperación de dos etapas: usar constella-zero para recuperar candidatos rápidamente y un reranker más costoso para reordenar el top-k.
- Migración progresiva de codificadores de consulta: al compartir índice con constella-nano, se puede empezar con Zero por latencia y cambiar a Nano en caliente cuando se priorice calidad, sin reindexar la colección.
- Búsqueda en catálogos o bases de conocimiento con vocabulario acotado: la tabla de tokens cubre el vocabulario WordPiece del modelo base, adecuado para dominios con terminología estable.

## Benchmarks y rendimiento

Resultados de nDCG@10 con búsqueda exacta publicados en la model card. ArguAna y FiQA están marcados porque el profesor Stella declara contacto de entrenamiento o evaluación con esos conjuntos.

| Sistema | NFCorpus | SCIDOCS | SciFact | TREC-COVID | ArguAna* | FiQA* |
|---|---:|---:|---:|---:|---:|---:|
| constella-zero | 0,3124 | 0,1677 | 0,6101 | 0,5490 | 0,5916 | 0,3728 |
| constella-nano | 0,363080 | 0,217710 | 0,721097 | 0,787116 | 0,623296 | 0,477765 |
| BM25 | 0,3180 | 0,1565 | 0,6791 | 0,6099 | 0,4878 | 0,2532 |
| Codificador de consultas Stella | 0,4134 | 0,2395 | 0,7796 | 0,8234 | 0,6369 | 0,5536 |

Con la configuración híbrida recomendada (Zero + BM25 con DBSF, prefetch 100), constella-zero alcanza un nDCG@10 medio de 0,4887 en los seis conjuntos y de 0,4912 en los cuatro sin contacto declarado de Stella. El lado léxico se evaluó con `bm25s` y valores por defecto de Lucene. La evaluación completa de BEIR está en curso y no se incluye en la model card.

## Requisitos de hardware

- VRAM estimada: muy baja. La tabla int8 de 30.522 x 1.024 ocupa aproximadamente 31 MB; el repositorio completo pesa 0,3 GB.
- GPU recomendadas: no requiere GPU. Funciona en CPU; cualquier GPU consumer (RTX 3060 o superior) es más que suficiente y en la práctica innecesaria.
- Cabe en cualquier GPU consumer y en dispositivos de borde con CPU modesta.
- Opciones de despliegue: FastEmbed (rama de previsualización de Constella, `fastembed>=0.9.0`), ONNX Runtime, implementación de referencia en NumPy (`zero_encoder.py`), integración con Qdrant mediante `qdrant-client`; los vectores son compatibles con cualquier base de datos vectorial que use similitud coseno.
- Latencia y throughput: no se publican cifras concretas en la información disponible; por diseño, la codificación de consulta es una búsqueda en tabla más normalización, sin pasada de transformador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 medio (6 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| constella-zero | 31,3 M | 512 tokens | 0,3124 / 0,1677 / 0,6101 / 0,5490 / 0,5916 / 0,3728 por conjunto | MIT | Hugging Face, FastEmbed (preview) |
| constella-nano | No disponible | No disponible | 0,363080 / 0,217710 / 0,721097 / 0,787116 / 0,623296 / 0,477765 | No disponible | Hugging Face (Qdrant) |
| Codificador de consultas Stella (stella_en_400M_v5) | ~400 M | 512 tokens | 0,4134 / 0,2395 / 0,7796 / 0,8234 / 0,6369 / 0,5536 | No disponible en la información | Hugging Face (NovaSearch) |
| BM25 (referencia léxica) | No aplica | No aplica | 0,3180 / 0,1565 / 0,6791 / 0,6099 / 0,4878 / 0,2532 | No aplica | `bm25s` |

constella-zero ocupa el extremo de latencia mínima de la familia: pierde calidad frente a Nano y Stella en los seis conjuntos, pero comparte índice con ellos y puede combinarse con BM25 para superar a BM25 en solitario en la mayoría de los conjuntos.

## Limitaciones y advertencias

- Modelo de bolsa de tokens: no representa orden de palabras, sintaxis ni negación; las consultas con estructura gramatical o negaciones pueden degradar la recuperación.
- Calidad de recuperación inferior a constella-nano y al codificador de consultas Stella en todos los conjuntos evaluados.
- Evaluación limitada: solo seis conjuntos; el benchmark completo de BEIR está en curso y no se ha publicado.
- ArguAna y FiQA tienen contacto declarado de entrenamiento o evaluación con el profesor Stella, por lo que sus resultados deben interpretarse por separado.
- Solo inglés; no hay soporte multilingüe documentado.
- Longitud máxima de entrada de 512 tokens; consultas más largas se truncan.
- No usar el codificador de documentos como codificador de consultas sin prompt: hay que usar constella-zero, constella-nano o la ruta con prompt de Stella.
- Soporte nativo en FastEmbed requiere la rama de previsualización de Constella; la API puede cambiar.
- Estado de research preview: no hay garantías de estabilidad para producción.
- Licencia MIT, permisiva para uso comercial, pero sin garantías explícitas del autor.
- Los resultados híbridos dependen de la implementación de BM25 (`bm25s` con valores por defecto de Lucene); otras implementaciones pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DylanCouzon/zero-query-encoder-v1
- Modelo base: https://huggingface.co/NovaSearch/stella_en_400M_v5
- Codificador de documentos: https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx
- constella-nano: https://huggingface.co/Qdrant/constella-nano
- Repositorio Constella de Qdrant (banner y assets): https://huggingface.co/Qdrant/constella-zero
- Qdrant (base de datos vectorial): https://qdrant.tech
- FastEmbed: https://github.com/qdrant/fastembed
