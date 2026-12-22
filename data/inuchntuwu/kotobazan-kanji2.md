# inuchntUwU/kotobazan-kanji2

## Resumen

`kotobazan-kanji2` es un conjunto de vectores de palabras (word embeddings) en japones, no un modelo de lenguaje generativo. Lo publica el usuario de Hugging Face `inuchntUwU` como componente del bot de juegos de palabras de Discord "ことば算 (kotobazan)", y su funcion es servir de base para operaciones aritmeticas entre palabras y busqueda de terminos similares.

El paquete contiene 20.000 compuestos japoneses de dos kanji extraidos de un modelo skip-gram de Word2Vec entrenado sobre la Wikipedia japonesa, representados como una matriz dense de `float32` de dimension `(20000, 300)` con normalizacion L2 por fila. Se distribuye en formato NumPy (`matrix.npy`) acompanado de `words.json` y `meta.json`, sin pesos de red neuronal, tokenizador ni pipeline de Hugging Face asociado.

Su relevancia es acotada: es un recurso ligero (el repositorio ocupa 0,0 GB) y muy especializado, util para proyectos de procesamiento de lenguaje natural en japones que necesiten similitud lexica o analogias sobre compuestos kanji sin cargar un modelo grande. No debe confundirse con un LLM: no genera texto ni responde instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Word2Vec skip-gram (embeddings estaticos, no transformer) |
| Parametros totales | 6.000.000 de valores `float32` (matriz 20.000 x 300); no es un modelo neuronal con parametros entrenables en inferencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo autorregresivo) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en `float32` sin cuantizar |
| Idiomas soportados | Japones (`ja`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | NumPy (`matrix.npy`, `float32`, `(20000, 300)`) mas `words.json` y `meta.json` |

## Arquitectura y entrenamiento

El recurso deriva de un modelo Word2Vec con arquitectura skip-gram de 300 dimensiones entrenado con gensim sobre la Wikipedia japonesa (`wikimedia/wikipedia`, configuracion `20231101.ja`, CC BY-SA 4.0), usando los primeros 1.000.000 de articulos con 10.000 caracteres cada uno. La tokenizacion se hizo con SudachiPy en modo C aplicando `normalized_form()`, conservando solo sustantivos, verbos y adjetivos (se excluyeron numerales, nombres propios y pronombres) y eliminando 123 formas funcionales y frases hechas mediante una stoplist.

Los hiperparametros de entrenamiento fueron: skip-gram, 300 dimensiones, `min_count` 10, ventana de 10, 15 muestras negativas y 10 epocas. Del vocabulario resultante se seleccionaron los 20.000 compuestos de dos kanji mas frecuentes entre los sustantivos comunes, y sus vectores se extrajeron y normalizaron con norma L2. El modelo base completo se denomina internamente `wiki_1m_tuned`. No hay fine-tuning posterior, RLHF, DPO ni innovaciones de atencion: es un embedding estatico clasico.

## Capacidades

- Similitud lexica entre palabras japonesas mediante producto escalar o similitud coseno (los vectores ya estan normalizados en L2).
- Aritmetica de palabras: operaciones de suma y resta de vectores para analogias del tipo "A es a B como C es a D".
- Recuperacion de vecinos mas cercanos sobre el vocabulario de 20.000 compuestos kanji.
- Filtrado por frecuencia: `words.json` esta ordenado por frecuencia de aparicion.
- No soporta generacion de texto, razonamiento, codigo, matematicas simbolicas, vision ni audio.
- No soporta tool calling, function calling ni uso como agente.
- No tiene modo de pensamiento ni etiquetas think.
- Capacidad multilingue limitada al japones; no hay embeddings para otros idiomas.
- Integracion directa con el bot kotobazan indicando el directorio en `config.toml` bajo `[model] dir`.

## Casos de uso

- Bot de juegos de palabras en Discord: el caso de diseno original. El bot carga `words.json` y `matrix.npy` y resuelve retos de "palabra + palabra = palabra" mediante aritmetica vectorial, aprovechando que los 20.000 vectores estan normalizados y el producto escalar es inmediato.
- Busqueda de sinonimos y terminos relacionados en japones: para una consulta dada, se calcula `mat @ mat[index[word]]` y se devuelven los k vecinos con mayor similitud coseno, util en correctores ortograficos o sugerencias de redaccion.
- Sistemas de recomendacion de vocabulario para estudiantes de japones: agrupar compuestos kanji por cercania semantica permite construir listas tematicas o ejercicios de asociacion sin depender de un LLM.
- Clustering y visualizacion de lexico japones: la matriz de 20.000 x 300 es lo bastante pequena para aplicar k-means, UMAP o t-SNE y explorar familias de compuestos en un cuaderno de analisis.
- Deteccion de relaciones analogicas en corpus japoneses: la evaluacion de sustratos de analogia (60,0 % top-1 en el modelo base) permite usarlo como filtro rapido para expandir consultas o generar candidatos en tareas de recuperacion de informacion.
- Prototipado de features lexicas en pipelines de NLP en japones: al ser un array NumPy sin dependencias de GPU, se puede incrustar en un servicio ligero o en un script de preprocesado para calcular similitudes entre titulos, etiquetas o categorias.
- Analisis de frecuencia y cobertura de compuestos kanji: `words.json` ordenado por frecuencia sirve para estudios cuantitativos sobre el lexico de dos kanji en Wikipedia japonesa.

## Benchmarks y rendimiento

Los valores publicados corresponden al modelo base completo (`wiki_1m_tuned`), antes de restringir el vocabulario a los 20.000 compuestos kanji, por lo que no son exactamente los de este recurso.

| Evaluacion | Resultado |
|---|---|
| Analogia top-1 / top-5 (50 preguntas) | 60,0 % / 78,0 % |
| Vecinos cercanos recall@10 (30 palabras) | 31,1 % |
| Resta top-1 / top-5 (38 preguntas) | 68,4 % / 86,8 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU. La matriz ocupa aproximadamente 24 MB en `float32` (20.000 x 300 x 4 bytes), mas el JSON de palabras.
- GPU recomendadas: no aplica; la inferencia es una multiplicacion de matrices NumPy que se ejecuta en CPU en milisegundos.
- Cabe en cualquier equipo, incluido un portatil de gama baja o una Raspberry Pi.
- Opciones de despliegue: NumPy puro (uso previsto por el autor), o conversion a otros formatos si se necesita integrar en un pipeline mayor. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano de la matriz, una consulta de similitud sobre 20.000 vectores es del orden de decenas de miles de operaciones, ejecutable en menos de un milisegundo en CPU moderna.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotobazan-kanji2 | Word2Vec skip-gram filtrado | 300 | 20.000 compuestos kanji | CC BY-SA 4.0 | Hugging Face |
| chiVe (Works Applications) | Word2Vec japonés | 300 | millones de terminos | Apache 2.0 | Hugging Face / web |
| fastText japones (cc.ja.300) | fastText con subpalabras | 300 | millones de terminos | CC BY-SA 3.0 | fasttext.cc |
| word2vec ja de la Wikipedia (gensim) | Word2Vec skip-gram | 300 | cientos de miles | variable | repositorios varios |

La diferencia clave frente a chiVe o fastText es el alcance: `kotobazan-kanji2` esta restringido a compuestos de dos kanji y normalizado en L2, lo que simplifica la aritmetica de palabras pero limita la cobertura a ese subconjunto lexico. Los modelos comparables cubren vocabulario mucho mas amplio y ofrecen subpalabras (fastText) o entrenamiento sobre corpus mayores (chiVe). No se dispone de comparativas de rendimiento directas entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni ejecuta instrucciones. Cualquier uso que asuma capacidades generativas es incorrecto.
- Cobertura lexica limitada a 20.000 compuestos de dos kanji; palabras fuera de esa lista no tienen vector y las consultas devuelven error de indice.
- Los vectores estaticos no capturan polisemia ni contexto: una misma palabra tiene un unico vector independientemente de su uso.
- Sesgos heredados de la Wikipedia japonesa: la frecuencia y la composicion del corpus condicionan la calidad de los vecinos y las analogias, con posibles sesgos culturales o de genero.
- Riesgo de analogias espurias: la evaluacion de analogias top-1 es del 60,0 % en el modelo base, por lo que una parte importante de las respuestas sera incorrecta y requiere validacion.
- La licencia CC BY-SA 4.0 obliga a atribuir a Wikipedia y al proyecto kotobazan, y a compartir las obras derivadas bajo la misma licencia; puede ser incompatible con productos propietarios que no quieran liberar su codigo o datos derivados.
- El repositorio muestra 0 descargas y 0 likes, y no hay pipeline de Hugging Face declarado: la integracion debe hacerse manualmente descargando los archivos.
- Los datos de evaluacion corresponden al modelo base sin filtrar, no a este subconjunto, por lo que el rendimiento real sobre los 20.000 compuestos puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/inuchntUwU/kotobazan-kanji2
- Repositorio del bot kotobazan: https://github.com/inuchntUwU/kotobazan
- Dataset de origen (Wikipedia japonesa): https://huggingface.co/datasets/wikimedia/wikipedia
- Wikipedia: https://www.wikipedia.org/
