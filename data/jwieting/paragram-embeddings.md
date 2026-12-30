# jwieting/paragram-embeddings

## Resumen

Paragram es un conjunto de vectores de palabras (word embeddings) de 300 dimensiones afinados especificamente para similitud parafrastica: el objetivo es que dos palabras con significado equivalente queden proximas en el espacio vectorial, y no solo las que aparecen en contextos parecidos. Los desarrolla John Wieting y se publicaron junto al articulo "From Paraphrase Database to Compositional Paraphrase Model and Back" (TACL 2015).

Parte de los vectores GloVe de 300 dimensiones entrenados sobre 840.000 millones de tokens de Common Crawl y se ajusta con pares de palabras del PPDB XL, usando una funcion de perdida basada en margen y similitud coseno. La innovacion clave es la seleccion de hiperparametros con la metrica 2*(WS-S) - (WS-R), que premia la similitud y penaliza la mera relacion semantica. En SimLex-999 alcanza una correlacion de Spearman de 0,685, por encima del acuerdo interanotador (0,67) y casi el doble que GloVe (0,376).

El repositorio distribuye dos variantes de 300 dimensiones, `paragram_300_sl999.txt` y `paragram_300_ws353.txt`, con vocabulario identico de 1.703.756 filas (1.703.755 claves unicas) y unas 4,56 GB sin comprimir cada una. Es relevante para tareas de similitud lexica, sustitucion de palabras y como inicializacion o componente de modelos de embeddings de frase y documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos de palabras (sin transformer, sin red neuronal en tiempo de inferencia) |
| Parametros totales | 1.703.756 filas x 300 dimensiones; numero exacto de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay contexto: un vector por token) |
| Tipos de cuantizacion | No disponible (formatos en texto plano float y zip) |
| Idiomas soportados | Ingles (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Archivos de texto plano (`paragram_300_sl999.txt`, `paragram_300_ws353.txt`) en zip; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

No es una red neuronal de inferencia: son matrices de embeddings de palabras. Cada archivo asigna un vector de 300 componentes a cada clave del vocabulario. La inicializacion son los vectores GloVe de 300 dimensiones entrenados sobre 840.000 millones de tokens de Common Crawl.

El ajuste se realiza sobre la porcion lexica del PPDB XL, filtrando a pares en vocabulario y eliminando redundancias: 169.591 pares, entrenados durante 10 epocas. La funcion objetivo es de margen con similitud coseno (no producto escalar) y el optimizador es AdaGrad, con tamano de paso, tamano de minibatch, margen y regularizacion ajustados. Los hiperparametros se seleccionaron maximizando 2*(WS-S) - (WS-R): el ajuste sobre WordSim-353 produce `paragram-ws353` y el ajuste sobre SimLex-999 produce `paragram-sl999`, manteniendo el otro conjunto como hold-out. El articulo justifica usar PPDB XL en lugar de XXL porque XL tiene mejor calidad global siendo lo bastante grande para permitir selectividad.

Un detalle tecnico importante del formato: 27 filas contienen un espacio duro (U+00A0) o NEL (U+0085) dentro del propio token, por lo que hay que separar por el espacio ASCII (`line.rstrip("\n").split(" ")`) y no con `str.split()`, que fragmenta esas claves y produce filas de 299 a 304 dimensiones. Las dos variantes comparten vocabulario y orden de lineas identicos (incluidas las mismas 27 lineas irregulares) y cada una contiene exactamente una fila duplicada, cuya clave es una secuencia de caracteres de reemplazo Unicode. Los zips originales declaran mal su tamano descomprimido por desbordamiento del campo de cabecera (lecturas de 261.002.007 y 262.039.183 bytes, cada una 4.294.967.296 bytes por debajo del real), aunque la extraccion no se ve afectada.

## Capacidades

- Representacion de palabras como vectores de 300 dimensiones utilizables para similitud coseno o euclidea.
- Captura de similitud parafrastica (palabras intercambiables en un contexto) por encima de la mera asociacion contextual.
- Vocabulario de 1.703.755 claves unicas en ingles, con cobertura amplia derivada de GloVe 840B Common Crawl.
- Base para construir embeddings de frases y documentos, por ejemplo mediante composicion o promedio de vectores.
- Soporte de sustitucion lexica y generacion de parafrases a nivel de palabra.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni comportamiento de agente: no es un modelo generativo.
- No incluye modo de razonamiento ni etiquetas think.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Evaluacion de similitud lexica: calculo de correlacion de Spearman frente a conjuntos como SimLex-999 o WordSim-353 usando distancia coseno entre vectores, para comparar sistemas de representacion.
- Sustitucion de palabras en aumentacion de datos: reemplazar terminos por sus vecinos mas cercanos en el espacio Paragram para generar variantes parafrasticas de oraciones de entrenamiento.
- Deteccion de parafrasis a nivel de palabra: construir pares candidatos (palabra, parafraseo) ordenando por similitud coseno y filtrando por umbral, util en pipelines de normalizacion de consultas.
- Inicializacion de modelos de embeddings de frases y documentos: cargar los vectores como capa de embedding inicial o como componente de composicion (por ejemplo, medias ponderadas) en modelos supervisados posteriores.
- Counter-fitting y ajuste de embeddings: usar `paragram-sl999` como punto de partida (es la variante estandarizada en la literatura como PSL) para incorporar restricciones adicionales de sinonimos y antonimos.
- Extension de vocabulario de modelos de parafraseo de nivel frase: combinar `paragram-sl999` con `paragram-phrase-XXL` (57.403 tipos de palabra) para cubrir terminos ausentes del vocabulario del modelo mayor.
- Analisis de relacion semantica en recuperacion de informacion: puntuar la cercania lexica entre terminos de consulta y terminos de indice como senal auxiliar de expansion de consultas.
- Ajuste de hiperparametros sin contaminacion: usar `paragram-ws353` cuando se evalue en SimLex-999, para evitar que el conjunto de evaluacion coincida con el de seleccion de hiperparametros.

## Benchmarks y rendimiento

Resultados de la Tabla 10 del articulo, correlacion de Spearman:

| Vectores | Dim | SL999 | WS353 | WS-S | WS-R |
|---|---|---|---|---|---|
| GloVe | 300 | 0,376 | 0,579 | 0,630 | 0,571 |
| paragram-ws353 | 300 | 0,667 | 0,769 | 0,814 | 0,730 |
| paragram-sl999 | 300 | 0,685 | 0,720 | 0,779 | 0,652 |
| Acuerdo interanotador | — | 0,67 | 0,756 | — | — |

`paragram-sl999` obtiene 0,685 en SimLex-999, por encima del acuerdo interanotador de 0,67; ambas variantes casi duplican el 0,376 de GloVe en esa tarea. La afirmacion de nivel humano requiere matiz: en SL999 el acuerdo es la correlacion media por pares entre anotadores (0,67) y se supera; en WS353 el acuerdo es la correlacion media de cada anotador con la media de los demas (0,756), que ninguna variante supera, aunque bajo la medida alternativa por pares (0,611) ambas lo superan ampliamente.

## Requisitos de hardware

- Inferencia en CPU: los archivos son texto plano y se cargan en memoria principal; 1.703.756 vectores de 300 componentes en float de texto ocupan del orden de 4,56 GB descomprimidos por variante, y bastante menos si se almacenan en float32 binario o float16.
- No se requiere GPU para consultar los vectores; la similitud coseno por consulta sobre el vocabulario completo es una operacion de busqueda matricial.
- GPU recomendadas: no aplica; cualquier GPU consumer (por ejemplo RTX 4090) o incluso CPU sirve para operaciones de busqueda de vecinos mas cercanos.
- Cabe en GPU consumer: si, en cualquiera con memoria suficiente para la matriz (una carga adicional de la matriz en memoria unificada o en VRAM de 8 GB o mas en float16).
- Opciones de despliegue: librerias como Gensim (carga del formato de texto), NumPy o FAISS para busqueda aproximada de vecinos; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Advertencia de carga: al ser texto plano de unos 4,56 GB, el parseo lineal con Python es la fase dominante en el arranque; conviene convertir a un formato binario propio tras la primera carga.

## Comparativa con modelos similares

| Modelo | Dimension | Vocabulario | Enfoque | SL999 (Spearman) | Licencia |
|---|---|---|---|---|---|
| paragram-sl999 (este) | 300 | 1.703.755 | Similitud parafrastica (ajuste PPDB XL) | 0,685 | BSD-3-Clause |
| GloVe 840B | 300 | no disponible | Coocurrencia de contexto (Common Crawl) | 0,376 | no disponible en la informacion |
| paragram-25d | 25 | no disponible | Parafrastico, inicializacion y formato distintos | no disponible | BSD-3-Clause (misma familia) |
| paragram-phrase-XXL | no disponible | 57.403 tipos de palabra | Parafrasis de nivel frase | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Solo ingles: el vocabulario y el ajuste estan limitados a terminos ingleses.
- Riesgo de sesgo: los vectores heredan sesgos de GloVe 840B Common Crawl y del PPDB; no se reportan analisis de sesgo en la informacion disponible.
- No es un modelo generativo: no produce texto ni razona; cualquier expectativa de ese tipo es erronea.
- Calidad dependiente de la variante: `paragram-ws353` esta ajustada en WordSim-353 y no conviene usarla si se evalua en ese conjunto; a la inversa con `paragram-sl999` y SimLex-999.
- Trampa de parseo: usar `str.split()` en lugar de separar por espacio ASCII corrompe 27 filas y altera el conteo de duplicados (de 1 a 99).
- Tamano de cabecera de zip incorrecto: herramientas que confien en el campo de tamano descomprimido reportaran valores erroneos en unos 4,29 GB.
- Fila duplicada con clave de caracteres de reemplazo Unicode: puede generar una entrada basura en los diccionarios si no se filtra.
- Licencia BSD-3-Clause: permite uso comercial, pero impone atribucion y prohibe promocionar productos derivados con el nombre de los autores; conviene revisar los terminos exactos antes de redistribuir.
- Advertencia de vocabulario: 1.703.756 filas frente a 1.703.755 claves unicas; el conteo de dimensiones debe validarse por histograma tras la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jwieting/paragram-embeddings
- Variante de 25 dimensiones: https://huggingface.co/jwieting/paragram-25d
- Modelo de nivel frase: https://huggingface.co/jwieting/paragram-phrase-xxl
- Codigo de entrenamiento: https://github.com/jwieting/paragram-word
- Articulo de referencia: "From Paraphrase Database to Compositional Paraphrase Model and Back", TACL 2015 (enlace directo no disponible en la informacion proporcionada)
