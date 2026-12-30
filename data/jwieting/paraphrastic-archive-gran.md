# jwieting/paraphrastic-archive-gran

## Resumen

GRAN (Gated Recurrent Averaging Network) es un modelo de embeddings de frases propuesto por John Wieting y Kevin Gimpel en el articulo "Revisiting Recurrent Networks for Paraphrastic Sentence Embeddings" (ACL 2017). El modelo fue disenado para producir representaciones de frases utiles para tareas de parafrasis y similitud semantica de frases, y originalmente se distributed junto a un paquete de demostracion (`acl2017-demo.zip`).

Este repositorio de Hugging Face (`jwieting/paraphrastic-archive-gran`) no contiene un modelo operativo, sino una copia de archivo del paquete de demostracion original publicado en 2017. El propio autor indica explicitamente que el archivo `gran.pickle` es un pickle de Python 2 con Theano y no carga en versiones actuales de Python, por lo que debe tratarse como material de preservacion historica.

Su relevancia actual es fundamentalmente archivista: preserva un artefacto que vivio en servidores de universidad durante casi una decada y que, como ocurrio con otro paquete de la misma familia (`paraphrase-at-scale.zip`), podria desaparecer sin rastro. El repositorio documenta la procedencia, el tamano y el hash SHA-256 del archivo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated Recurrent Averaging Network (GRAN), red recurrente con compuertas y pooling por promedio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / ppdb-derived (ver LICENSE.md) |
| Formato de pesos | `gran.pickle` (pickle de Python 2 / Theano, no cargable en Python actual) |
| Tamano del repositorio | 0,4 GB |
| Tamano del zip original | 383 MB (728 MB descomprimido, 6 archivos) |
| SHA-256 del zip original | `a07bd5acb666359e0591d1823e96883d5fd8d9428ab1e0e785990178e2988a47` |

## Arquitectura y entrenamiento

GRAN (Gated Recurrent Averaging Network) combina una capa recurrente con compuertas con un pooling de tipo promedio sobre las representaciones de la secuencia, de ahi su nombre. El articulo de ACL 2017 la presenta como una revision de las redes recurrentes para embeddings de frases parafrasticas, un area que en ese momento habia sido desplazada por enfoques mas simples basados en LSTM promedio.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del corpus, ni el uso de tecnicas como RLHF o DPO (que por otra parte no eran estandar en 2017). El paquete archivado incluye `paragram_sl999_small.txt`, que apunta a embeddings de palabras Paragram-SL999, y los splits de desarrollo y test del Annotated-PPDB, junto con `ppdb-xl-phrasal-preprocessed.txt`, lo que sugiere el uso de PPDB (Paraphrase Database) como fuente de pares parafrasticos. Los pesos del modelo se almacenan en `gran.pickle`, un pickle de Python 2 con Theano que no es compatible con versiones actuales de Python.

## Capacidades

- Generacion de embeddings de frases para tareas de similitud semantica y parafrasis.
- Evaluacion sobre los splits de desarrollo y test del Annotated-PPDB incluidos en el paquete.
- Entrenamiento y ajuste con datos de PPDB XL (`ppdb-xl-phrasal-preprocessed.txt`).
- No dispone de capacidad de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No dispone de modo de pensamiento ni de capacidades multilingues documentadas.
- El modelo no es ejecutable en entornos actuales: el pickle Python 2/Theano no carga.

## Casos de uso

- Preservacion historica de artefactos de investigacion: el repositorio sirve para conservar el paquete `acl2017-demo.zip` con su hash y procedencia, de modo que futuros investigadores puedan verificar la integridad del material original.
- Reproducibilidad de resultados de ACL 2017: los splits de Annotated-PPDB y los ficheros de datos permiten reproducir las evaluaciones del articulo, aunque el modelo en si no sea cargable.
- Estudio de arquitecturas recurrentes para embeddings de frases: el codigo asociado en `jwieting/acl2017` y la descripcion del articulo permiten reimplementar GRAN en frameworks modernos (PyTorch, JAX) si se desea.
- Referencia para fines docentes: util como ejemplo de diseno de modelos de embeddings de frases basados en redes recurrentes con compuertas y pooling promedio.
- Verificacion de integridad de datasets: los ficheros `ppdb-xl-phrasal-preprocessed.txt` y los splits de Annotated-PPDB pueden reutilizarse en experimentos de parafrasis independientemente del modelo.
- Base para estudios de obsolescencia de artefactos: el repositorio documenta un caso real de riesgo de perdida de material academico, util como referencia metodologica en iniciativas de preservacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (por ejemplo, correlaciones en Annotated-PPDB, STS o tasas de acierto en tareas de parafrasis). El articulo original de ACL 2017 contiene dichos resultados, pero no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no es cargable en Python actual, por lo que no hay requisitos de inferencia aplicables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue: no disponible. No es compatible con vLLM, llama.cpp, Ollama, TGI ni con servidores de inferencia actuales; el formato `gran.pickle` es un pickle de Python 2 con Theano.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 0,4 GB; el zip original 383 MB y 728 MB descomprimido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| GRAN (este repositorio) | RNN con compuertas + pooling promedio | no disponible | no disponible | other / ppdb-derived | Archivo historico, no ejecutable en Python actual |
| InferSent (2017) | BiLSTM con pooling max/mean | no disponible en esta ficha | no disponible | no disponible | Modelo historico de embeddings de frases |
| USE (Universal Sentence Encoder, 2018) | Transformer / DAN | no disponible en esta ficha | no disponible | no disponible | Ampliamente extendido y mantenido |
| Sentence-BERT (2019) | BERT siames | no disponible en esta ficha | no disponible | no disponible | Estandar moderno para embeddings de frases |

Los modelos comparables se citan a titulo orientativo; no se dispone en la informacion proporcionada de sus especificaciones detalladas para una comparacion numerica rigurosa.

## Limitaciones y advertencias

- El modelo no es ejecutable: `gran.pickle` es un pickle de Python 2 con Theano y no carga en ninguna version de Python actualmente soportada, tal como advierte el propio autor.
- No debe tratarse como un modelo en produccion: es un archivo de preservacion, no un artefacto operativo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con PPDB puede introducir sesgos propios de esa base de datos.
- Riesgo de alucinacion: no aplicable, dado que el modelo no genera texto.
- Limitaciones de idioma: los datos de PPDB y Paragram-SL999 son predominantemente en ingles, aunque no se documenta explicitamente en la model card.
- Restriccion de licencia: la licencia es `other` con nombre `ppdb-derived`; es necesario revisar `LICENSE.md` antes de cualquier uso, especialmente comercial, por las condiciones derivadas de PPDB.
- El zip original se aloja en un servidor universitario que podria desaparecer; el repositorio de Hugging Face pretende mitigar ese riesgo, pero no garantiza la disponibilidad futura.
- Verificar siempre el SHA-256 `a07bd5acb666359e0591d1823e96883d5fd8d9428ab1e0e785990178e2988a47` al descargar el zip original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jwieting/paraphrastic-archive-gran
- Articulo ACL 2017: https://aclanthology.org/P17-1190/
- Codigo asociado: https://github.com/jwieting/acl2017
- URL original del paquete (posiblemente no disponible): http://ttic.uchicago.edu/~wieting/acl2017-demo.zip
