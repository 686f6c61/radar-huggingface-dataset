# jwieting/paragram-25d

## Resumen

`jwieting/paragram-25d` es un conjunto de vectores de palabras (word embeddings) estáticos de 25 dimensiones publicado por John Wieting, procedente del artículo *From Paraphrase Database to Compositional Paraphrase Model and Back* (TACL 2015). El objetivo del modelo es capturar similitud semántica de tipo parafrástico: los vectores se ajustan sobre pares de palabras extraídos del Paraphrase Database, no sobre coocurrencias genéricas.

Su relevancia actual es metodológica más que práctica. Con solo 25 dimensiones, el artículo reporta una correlación de Spearman de 0,56 en SimLex-999 frente a 0,38 de unos vectores skip-gram de 1000 dimensiones, es decir, 40 veces menos tamaño con mejor resultado en esa métrica. Es un caso de estudio de cómo la elección de la función objetivo puede compensar la reducción de dimensionalidad.

El repositorio contiene un único fichero de texto de 24.590.380 bytes con 100.001 filas y 99.906 claves únicas, separado por tabuladores. No es un transformer ni un modelo neuronal de contexto: es una tabla de vectores por tipo de palabra, sin desambiguación de sentidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de palabras estáticos por tipo (word embeddings), inicializados desde skip-gram sobre Wikipedia y ajustados con objetivo basado en margen |
| Parametros totales | No aplica como modelo neuronal; 100.001 filas de vectores de 25 dimensiones (99.906 claves únicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: un vector por tipo de palabra, sin contexto |
| Tipos de cuantizacion | No disponible; el fichero se distribuye en texto plano con valores flotantes |
| Idiomas soportados | inglés (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Texto plano tabulado (`paragram_vectors.txt`), 24.590.380 bytes |

Datos adicionales del fichero: 25 dimensiones, separador de tabulador, primera fila `</s>`, 95 filas duplicadas repartidas en 48 claves distintas (daño de codificación con `\x1a` y caracteres de reemplazo Unicode). No hay cabecera tipo word2vec.

## Arquitectura y entrenamiento

No es un transformer sino un modelo de representación léxica estática. Los vectores se inicializan a partir de vectores skip-gram entrenados sobre Wikipedia y se afinan con un objetivo basado en margen que emplea similitud coseno en lugar de producto escalar, optimizado con AdaGrad y con el tamaño de paso, el tamaño de minibatch, el margen y la regularización ajustados. En esta versión no se aplicaron restricciones (nota al pie 12 del artículo).

Los pares de entrenamiento provienen de la porción léxica de PPDB XL: de 548.085 pares se descartaron 174.766 con dígitos numéricos o palabras fuera de vocabulario y 260.425 pares redundantes, quedando 112.894 pares de palabras. Los autores eligieron XL en lugar de XXL porque "XL tiene mejor calidad general y sigue siendo lo bastante grande" para permitir selectividad.

Un detalle crítico: los hiperparámetros de este fichero concreto se eligieron para maximizar el rendimiento en SimLex-999, alcanzando una correlación ρ de 0,57 en ese conjunto. Por tanto, las filas de la Tabla 3 del artículo (0,56 y 0,58) **no** corresponden a este fichero: esas se ajustaron sobre WordSim-353 con SimLex-999 reservado.

## Capacidades

- Representación léxica estática: un vector de 25 dimensiones por palabra, sin dependencia de contexto.
- Similitud semántica de tipo parafrástico: entrenado explícitamente sobre pares de sinónimos y paráfrasis de PPDB.
- Sin desambiguación de sentidos: una sola entrada por tipo de palabra.
- Sin manejo de subpalabras: las palabras fuera de vocabulario no tienen representación.
- No genera texto, no razona, no ejecuta código, no procesa matemáticas ni visión.
- No soporta tool calling, function calling ni flujos de agentes.
- Multilingüe: no, únicamente inglés (99.906 claves únicas).

## Casos de uso

- Similitud semántica léxica en entornos con presupuesto de memoria mínimo: la tabla completa ocupa unos 24,6 MB, por lo que se integra en aplicaciones de escritorio, dispositivos móviles o sistemas embebidos donde cargar 300 dimensiones es inviable.
- Baselines de baja dimensionalidad en investigación: sirve como referencia reproducible al comparar métodos de embeddings, ya que la correlación publicada (0,57 en SimLex-999) se ha reproducido (0,574 con cobertura de 1025/1028).
- Indexación de sinónimos y expansión de consultas: los pares PPDB de entrenamiento hacen que palabras parafrásticas queden próximas en espacio coseno, útil para ampliar términos en buscadores léxicos.
- Clasificación de sentimiento con CNN sobre vectores estáticos: la Tabla 4 del artículo reporta 80,9 de exactitud en el árbol de sentimiento de Stanford (SST) con una CNN de vectores estáticos (Kim, 2014), por encima de los 79,6 de skip-gram de 50 dimensiones.
- Feature engineering clásico en pipelines de PNL: como características de entrada para modelos de regresión o árboles en tareas de emparejamiento de frases y detección de duplicados.
- Prototipado didáctico de evaluación intrínseca: la diferencia entre ajustar hiperparámetros en WordSim-353 o en SimLex-999 ilustra el problema de la contaminación de benchmarks en estos conjuntos.

## Benchmarks y rendimiento

Resultados reportados en el artículo y verificados en la model card:

| Vectores | Dimensiones | SimLex-999 (ρ) | SST (exactitud) |
|---|---|---|---|
| skip-gram | 25 | 0,21 | 77,0 |
| skip-gram | 50 | No disponible | 79,6 |
| skip-gram | 1000 | 0,38 | No disponible |
| paragram | 25 | 0,56 | 80,9 |
| paragram + constraints | 25 | 0,58 | No disponible |
| paragram (este fichero) | 25 | 0,57 | No disponible |
| paragram 300d | No disponible | 0,685 | No disponible |

Aviso importante: los valores 0,56 y 0,58 de la Tabla 3 se ajustaron con WordSim-353 y SimLex-999 reservado, mientras que este fichero concreto se ajustó maximizando SimLex-999, con ρ de 0,57. Por tanto, 0,57 **no es un resultado reservado**. La verificación independiente reprodujo 0,574 con cobertura de 1025 de las 1028 palabras, lo que confirma la integridad del fichero.

## Requisitos de hardware

- VRAM: no requiere GPU. La tabla completa pesa 24.590.380 bytes en disco y, cargada en un diccionario de Python con 99.906 vectores de 25 floats, ocupa del orden de decenas de megas de RAM.
- GPU recomendadas: no se necesita ninguna GPU; funciona en CPU.
- Cabe en cualquier GPU de consumo, y también en Raspberry Pi, móviles y entornos sin acelerador.
- Despliegue: no procede vLLM, TGI, llama.cpp ni Ollama, que son servidores para modelos generativos o de embeddings contextuales. La carga se hace con un bucle de lectura manual, o con `gensim` si se preprocesa el fichero (el separador por tabulador y la ausencia de cabecera rompen `KeyedVectors.load_word2vec_format(..., no_header=True)` sin modificaciones).
- Latencia y throughput: no hay datos publicados. La consulta se reduce a un `dict` lookup con coste O(1); la operación dominante es el cálculo de similitud coseno entre vectores de 25 componentes.

## Comparativa con modelos similares

| Modelo | Dimensiones | SimLex-999 (ρ) | Separador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paragram-25d (este) | 25 | 0,57 (ajustado en SL999) | Tab | BSD-3-Clause | HF, jwieting/paragram-25d |
| skip-gram (referencia del artículo) | 25 | 0,21 | Espacio | No aplica | Baseline interno del paper |
| skip-gram (referencia del artículo) | 1000 | 0,38 | Espacio | No aplica | Baseline interno del paper |
| paragram 300d | 300 | 0,685 | No disponible | BSD-3-Clause | HF, jwieting/paragram-embeddings |

En términos absolutos, la versión de 300 dimensiones es superior (0,685 frente a 0,57). La versión de 25 dimensiones solo tiene sentido cuando el factor decisivo es el tamaño del espacio vectorial.

## Limitaciones y advertencias

- Vectores estáticos y no contextuales: una única representación por tipo de palabra, sin desambiguación de sentidos ni dependencia del contexto.
- Sin subpalabras: cualquier término fuera de las 99.906 claves únicas carece de vector.
- Esta versión es el resultado de una evaluación contaminada por construcción: SimLex-999 fue el objetivo de ajuste de hiperparámetros, por lo que 0,57 no puede usarse como estimación de generalización. Para un número reservado, usar la variante 300d ajustada en WordSim-353 (0,667).
- El fichero está separado por tabuladores y sin cabecera: los cargadores que asumen espacios (`load_word2vec_format`) fallan silenciosamente. Hay que parsear explícitamente con `split("\t")`.
- Contiene 95 filas duplicadas en 48 claves, con daño de codificación (`\x1a` 29 veces, carácter de reemplazo Unicode 12 veces, mojibake como `m?ller`). Un diccionario en Python conserva la última aparición. Si las claves importan, hay que filtrar caracteres no imprimibles.
- Tres de las 1028 palabras de SimLex-999 no existen en este fichero.
- Sesgos: los pares provienen de PPDB XL, con la distribución y los sesgos de ese recurso; no hay análisis de sesgo publicado en la información disponible.
- Licencia BSD-3-Clause, permisiva para uso comercial con atribución y renuncia de garantías.
- No hay código de servicio ni pipeline asociado en Hugging Face (`pipeline: no disponible`); las 0 descargas y 0 likes reflejan un repositorio de consulta académica, no de producción.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paragram-25d
- Vectores de 300 dimensiones: https://huggingface.co/jwieting/paragram-embeddings
- Vectores de frase XXL: https://huggingface.co/jwieting/paragram-phrase-xxl
- Código de entrenamiento: https://github.com/jwieting/paragram-word
- Artículo (ACL Anthology): https://aclanthology.org/Q15-1025/
