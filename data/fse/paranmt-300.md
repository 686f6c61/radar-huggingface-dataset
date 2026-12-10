# fse/paranmt-300

## Resumen

ParaNMT-300 es un conjunto de embeddings de palabra de 300 dimensiones para 77.224 palabras en inglés, derivado del trabajo "ParaNMT-50M: Pushing the Limits of Paraphrastic Sentence Embeddings with Millions of Machine Translations" de Wieting y Gimpel (2018). No es un modelo generativo ni un transformer: son vectores estáticos de palabra obtenidos a partir de millones de traducciones automáticas usadas como corpus de paráfrasis. El repositorio lo redistribuye el proyecto fse (Fast Sentence Embeddings) de Oliver Borchers en formato gensim, listo para convertirse en embeddings de frase mediante CBOW averaging, SIF o uSIF.

Su relevancia actual es acotada pero concreta: ofrece un baseline ligero y determinista para similitud semántica de frases en inglés, sin necesidad de GPU ni de infraestructura de inferencia neuronal. El paquete ocupa aproximadamente 0,1 GB y los vectores en sí son una matriz de 77.224 × 300 en float32 (unos 93 MB). Está pensado para la API de fse 1.x (`fse<2`); para fse 2.0 el autor remite a `fse/paranmt-300-raw`.

La licencia no está declarada: la página original de Wieting en la Universidad Carnegie Mellon no especifica ninguna, y el repositorio de Hugging Face tampoco la añade. Esto condiciona seriamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de palabra estáticos (gensim `KeyedVectors`), sin red neuronal profunda; se convierten en embeddings de frase con CBOW averaging, SIF o uSIF |
| Parametros totales | 77.224 × 300 = 23.167.200 valores float32 (no es un modelo con parametros entrenables en el sentido habitual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de contexto; el tamaño de frase lo fija el encoder fse) |
| Tipos de cuantizacion | no disponible (vectores float32; `Vectors.from_pretrained(..., mmap="r")` permite mapear en memoria en lugar de cargar en RAM) |
| Idiomas soportados | en (inglés) |
| Licencia | unknown (la fuente original no declara licencia) |
| Formato de pesos | gensim (`paranmt-300.model` + `paranmt-300.model.vectors.npy`) |
| Dimension de embedding | 300 |
| Tamano de vocabulario | 77.224 palabras |
| Tamano del repositorio | 0,1 GB |
| Libreria | fse 1.x (requiere `fse<2`) |

## Arquitectura y entrenamiento

No se trata de una arquitectura transformer ni de un modelo de lenguaje. Son vectores de palabra obtenidos con el método ParaNMT descrito por Wieting y Gimpel: se parte de un corpus de millones de traducciones automáticas (ParaNMT-50M) que se emplean como pares de paráfrasis, y se entrena un encoder que produce representaciones de frase. El resultado que aquí se distribuye son los vectores de palabra subyacentes, empaquetados como `KeyedVectors` de gensim.

La innovación del trabajo original es el uso de traducciones automáticas masivas como fuente de pares parafrásticos para superar las limitaciones de los datasets de paráfrasis manuales. No hay información en la documentación disponible sobre número exacto de tokens, composición del dataset, ni sobre si se aplicó RLHF o DPO (no aplica en este tipo de modelo). El paquete fse añade la capa práctica: convierte los vectores de palabra en vectores de frase mediante promediado CBOW, SIF (smooth inverse frequency) o uSIF.

## Capacidades

- Generación de embeddings de palabra de 300 dimensiones para vocabulario inglés de 77.224 entradas.
- Generación de embeddings de frase mediante CBOW averaging, SIF y uSIF a través de la librería fse.
- Cálculo de similitud semántica entre frases y oraciones en inglés (base para tareas de STS).
- Soporte de carga con memory-mapping (`mmap="r"`) para reducir el consumo de RAM.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Baseline de similitud semántica: usar `SIF(vectors)` o `uSIF` sobre pares de frases en inglés para obtener una puntuación de similitud; útil como referencia rápida frente a modelos neuronales en experimentos de STS.
- Deduplicación de textos en pipelines de datos: agrupar titulares, comentarios o descripciones casi idénticas calculando similitud coseno entre embeddings de frase, sin GPU.
- Búsqueda semántica ligera en entornos con recursos limitados: indexar frases cortas en inglés y recuperar las más cercanas mediante similitud vectorial, dado el reducido tamaño (93 MB de vectores).
- Clasificación de texto por prototipos: representar cada clase como la media de embeddings de sus ejemplos y asignar nuevas frases por cercanía, útil en entornos embebidos o sin acceso a modelos grandes.
- Filtrado previo en pipelines de anotación: descartar pares de frases redundantes antes de pasarlos a un modelo generativo o a un anotador humano, reduciendo coste.
- Evaluación de sistemas de paráfrasis: comparar la salida de un generador de paráfrasis con la referencia usando similitud de embeddings como métrica complementaria.
- Prototipado docente o de investigación: ilustrar el funcionamiento de SIF y uSIF con un modelo pequeño y determinista antes de pasar a encoders neuronales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de CPU. Los vectores ocupan unos 93 MB en float32.
- RAM: aproximadamente 93 MB si se cargan en memoria; con `mmap="r"` el consumo se reduce al mínimo necesario para las páginas accedidas.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y dispositivos con poca memoria.
- Opciones de despliegue: librería fse 1.x (`pip install "fse<2"`), gensim para cargar los `KeyedVectors` directamente, o cualquier stack que lea el formato `.npy`/gensim.
- Latencia y throughput: no disponibles de forma oficial; al ser operaciones de promedio y similitud coseno sobre 300 dimensiones, la latencia es del orden de microsegundos a milisegundos por frase en CPU, dependiendo del número de tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ParaNMT-300 (este) | Embeddings estáticos de palabra + encoder fse | 300 | 77.224 palabras (inglés) | no aplica | unknown | Hugging Face (fse/paranmt-300) |
| GloVe (por ejemplo, 300d) | Embeddings estáticos de palabra | 300 | variable según versión | no aplica | según versión (frecuentemente permisiva) | Stanford NLP / Hugging Face |
| fastText (por ejemplo, 300d) | Embeddings de palabra con subpalabras | 300 | variable; multilingüe en algunas versiones | no aplica | MIT en el código; licencia de vectores variable | fastText / Hugging Face |
| Sentence-BERT (por ejemplo, all-MiniLM-L6-v2) | Transformer encoder para frases | 384 | tokenizador subword | 256-512 tokens | Apache 2.0 (versión MiniLM) | Hugging Face |

La comparación es aproximada: ParaNMT-300 y GloVe/fastText son embeddings de palabra que requieren una capa de agregación para frases, mientras que Sentence-BERT produce directamente embeddings de frase y captura contexto, a cambio de mucho más cómputo. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia desconocida: la fuente original no declara licencia, por lo que no hay garantía legal para uso comercial ni para redistribución; conviene contactar con el autor original antes de usarlo en producción.
- Solo inglés: el vocabulario cubre 77.224 palabras inglesas; cualquier otro idioma queda fuera.
- Sin contexto: al ser vectores de palabra estáticos, una misma palabra tiene un único vector independientemente del contexto; la desambiguación es nula.
- Cobertura de vocabulario limitada: palabras fuera de las 77.224 entradas no tendrán vector (no hay subpalabras como en fastText), lo que afecta a dominios técnicos, nombres propios y neologismos.
- Sensible a la tokenización: el resultado del encoder fse depende de cómo se dividan las frases en tokens; errores de tokenización degradan la calidad.
- Compatibilidad: requiere `fse<2`; con fse 2.0 hay que migrar a `fse/paranmt-300-raw`, y la guía de migración es obligatoria.
- Riesgo de sesgos: los vectores heredan los sesgos presentes en el corpus de traducciones automáticas de ParaNMT-50M; no se documenta ninguna mitigación.
- No es un modelo generativo: no puede producir texto, responder preguntas ni razonar; cualquier expectativa de ese tipo es un error de uso.
- Sin benchmarks publicados en la información disponible: no se puede comparar su calidad de forma rigurosa con alternativas sin evaluarlo uno mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fse/paranmt-300
- Versión para fse 2.0: https://huggingface.co/fse/paranmt-300-raw
- Repositorio fse (Fast Sentence Embeddings): https://github.com/oborchers/Fast_Sentence_Embeddings
- Guía de migración de fse 1.x a 2.0: https://github.com/oborchers/Fast_Sentence_Embeddings/blob/master/docs/migrating-from-1x.md
- Página de John Wieting en CMU (fuente original de los vectores): https://www.cs.cmu.edu/~jwieting/
- Paper ParaNMT-50M (Wieting y Gimpel, 2018): https://www.cs.cmu.edu/~jwieting/wieting2017Millions.pdf
- Documentación de gensim: https://radimrehurek.com/gensim/
- Perfil de Oliver Borchers: https://www.drborchers.com/
