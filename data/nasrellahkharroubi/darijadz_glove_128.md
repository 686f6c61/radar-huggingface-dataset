# nasrellahkharroubi/DarijaDZ_glove_128

## Resumen

DarijaDZ_glove_128 es una coleccion de vectores de palabras GloVe de 128 dimensiones entrenada sobre texto en dariya argelina (codigo de idioma `arq`), una variedad del arabe magrebi escrita habitualmente en alfabeto arabe, en arabizi (transliteracion latina) o en mezcla de ambos. Lo publica el usuario de Hugging Face nasrellahkharroubi, autor tambien del corpus DarijaDZ, y esta pensado como recurso de representacion lexica para tareas de procesamiento del lenguaje natural en un idioma con escasos recursos.

El modelo no es una red neuronal generativa sino una matriz de embeddings estatica de 20.000 palabras por 128 dimensiones (2.560.000 parametros), distribuida en formato `safetensors` junto con un `vocab.json` que mapea cada fila de la matriz a una palabra. Su utilidad practica reside en alimentar modelos de clasificacion, agrupamiento, busqueda semantica o sistemas de etiquetado sobre comentarios de YouTube y TikTok argelinos.

Es relevante porque cubre una lengua practicamente ausente en los modelos multilingues de gran escala y porque el autor publica visualizaciones de validacion (t-SNE y agrupamiento K-Means con ARI de 0,914 sobre palabras de tipo entidad). En el momento de la consulta el repositorio acumula 14 descargas y 0 likes, y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GloVe (vectores de palabras estaticos; no es un transformer) |
| Parametros totales | 2.560.000 (matriz de 20.000 x 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de palabras, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible; el tensor se distribuye presumiblemente en coma flotante estandar sin cuantizacion declarada |
| Idiomas soportados | Dariya argelina (`arq`), en alfabete arabe, arabizi y escritura mixta |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (tensor `embeddings`, 20000 x 128) mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

Se trata de embeddings GloVe clasicos, obtenidos a partir de matrices de coocurrencia a nivel de palabra. La configuracion declarada por el autor es: ventana de contexto de 10 palabras, `x_max` de 100, exponente alpha de 0,75, tasa de aprendizaje de 0,05 con AdaGrad, 50 epocas, tamano de lote de 32.768 y un vocabulario final de 20.000 palabras. La dimension de los vectores es 128.

Los datos de entrenamiento proceden de un subconjunto de 10 millones de documentos del corpus DarijaDZ, filtrados para conservar solo documentos de mas de 9 tokens, lo que suma aproximadamente 308 millones de tokens a nivel de palabra. El corpus esta compuesto por comentarios de YouTube y TikTok en dariya argelina, en escritura arabe, arabizi y mezclas de ambas. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo previsible en un modelo de embeddings. La model card incluye dos validaciones cualitativas: una proyeccion t-SNE de las palabras mas frecuentes del corpus junto con palabras de evaluacion curadas (incluidos grupos de arabizi y frances) y un agrupamiento K-Means con k=4 sobre palabras de tipo entidad (nombres de persona, lugares, instituciones y expresiones de tiempo) que alcanza un indice de Rand ajustado (ARI) de 0,914 frente a las categorias reales.

## Capacidades

- Representacion vectorial de palabras individuales de dariya argelina en un espacio de 128 dimensiones.
- Similitud semantica y recuperacion de vecinos mas cercanos por coseno entre palabras del vocabulario.
- Manejo conjunto de vocabulario en alfabeto arabe y en arabizi gracias a la composicion multi-escritura del corpus.
- Agrupamiento no supervisado de palabras por categoria semantica, validado por el autor con K-Means sobre palabras de tipo entidad (ARI 0,914).
- Entrada de caracteristicas para modelos supervisados de clasificacion de texto, analisis de sentimiento o etiquetado de entidades en dariya.
- Normalizacion basica por minusculas (`word.lower()` como clave de busqueda documentada en el ejemplo de uso).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, modo de pensamiento ni funcionamiento como agente: no es un modelo de lenguaje generativo.
- Las palabras fuera de las 20.000 entradas del vocabulario no tienen vector asociado y carecen de representacion.

## Casos de uso

- Clasificacion de comentarios de redes sociales: convertir cada comentario en la media de los vectores de sus palabras y entrenar un clasificador (regresion logistica, SVM) para deteccion de toxicidad o moderacion en paginas argelinas.
- Busqueda semantica de palabras clave: construir un indice sobre el vocabulario y recuperar terminos cercanos (por ejemplo, sinonimos en arabizi de una palabra escrita en arabe) para normalizar consultas en un buscador interno.
- Etiquetado de entidades en textos informales: usar los vectores como caracteristicas de entrada en un modelo secuencial para reconocer nombres de personas, lugares o instituciones en comentarios, aprovechando que el autor reporta ARI de 0,914 en agrupamiento por tipo de entidad.
- Agrupamiento exploratorio de tematicas: aplicar clustering sobre frases o documentos representados como bolsas de embeddings para segmentar miles de comentarios de YouTube en temas sin supervision previa.
- Analisis de sentimiento adaptado al dialecto: inicializar pesos de una capa de embedding en una red recurrente o CNN de texto con los vectores GloVe para compensar la escasez de datos etiquetados en dariya.
- Expansion de consultas y normalizacion ortografica: emparejar variantes arabizi y arabe de una misma palabra mediante vecinos mas cercanos para unificar buscadores o sistemas de recomendacion sobre contenido argelino.
- Deteccion de palabras de tiempo e indices temporales: utilizar los agrupamientos del espacio para extraer marcadores temporales en corpus de comentarios y clasificarlos como caracteristica de series temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa reportada en la model card es el indice de Rand ajustado (ARI) de 0,914 obtenido al comparar el agrupamiento K-Means con k=4 de vectores de palabras de tipo entidad frente a las categorias reales (nombres de persona, lugares, instituciones y palabras de tiempo). No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra tarea estandar, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en `float32` (2.560.000 parametros x 4 bytes son 10,24 MB, mas la carga del vocabulario y del codigo de Python); es viable en CPU sin GPU.
- GPU recomendadas: ninguna en particular; funciona en cualquier CPU y GPU consumer. No tiene sentido despliegue a escala en A100 o H100.
- Cabe en cualquier GPU consumer, incluso en tarjetas integradas y en entornos sin GPU.
- Opciones de despliegue: carga directa con `safetensors.numpy.local_file` o `load_file` y `huggingface_hub.hf_hub_download`, tal como documenta el autor. No aplica vLLM, llama.cpp, Ollama ni TGI, pues no es un modelo de inferencia generativa.
- Latencia y throughput estimados: no disponible. Por la naturaleza del recurso (busqueda sobre 20.000 vectores de 128 componentes), la similitud coseno contra todo el vocabulario se resuelve en decenas de milisegundos en CPU con NumPy.

## Comparativa con modelos similares

No se han encontrado datos de modelos comparables en la informacion disponible. La familia de referencias habitual seria la de embeddings estaticos multilingues (tipo fastText o word2vec de dariya), pero no hay metricas publicadas en esta ficha que permitan una comparacion cuantitativa.

| Modelo | Parametros | Dimension | Vocabulario | Licencia | Disponibilidad | Datos de comparacion |
|---|---|---|---|---|---|---|
| DarijaDZ_glove_128 | 2.560.000 | 128 | 20.000 palabras | no disponible | Hugging Face, 14 descargas | ARI 0,914 en K-Means de tipos de entidad |
| Alternativas de embeddings para dariya | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Vocabulario cerrado de 20.000 palabras: cualquier termino fuera de esa lista carece de vector, lo que penaliza a los textos informales con alta inventiva lexica, errores ortograficos o variantes arabizi no incluidas.
- No realiza inferencia linguistica a nivel de frase: al ser vectores estaticos, la semantica composicional debe construirla el usuario (medias, pooling, modelos secuenciales).
- Riesgo de sesgo derivado del origen: el corpus son comentarios de YouTube y TikTok argelinos, de modo que estan sobrerrepresentados el registro coloquial, la jerga y los contenidos virales, y las frecuencias lexicales reflejan ese dominio.
- Riesgo de alucinacion: no aplica en sentido generativo; el caveat es que un vecino mas cercano no implica una relacion semanticamente correcta y las agrupaciones pueden reflejar coocurrencias de dominio.
- Cobertura limitada de registro formal: es probable un rendimiento menor en texto administrativo, noticias o literatura en arabe estandar que comparta superficie con la dariya.
- Licencia no declarada en el repositorio: no hay autorizacion explicita para uso comercial, por lo que en produccion debe tratarse como restriccion bloqueante hasta confirmacion con el autor.
- No hay informacion sobre el preprocesamiento (normalizacion de caracteres, tratamiento de diacriticos, tokenizacion de arabizi), lo que dificulta reproducir exactamente las condiciones de entrenamiento.
- Adopcion minima en el repositorio (14 descargas, 0 likes, actualizado en diciembre de 2026), sin evidencia de mantenimiento ni de evaluacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nasrellahkharroubi/DarijaDZ_glove_128
- Corpus de entrenamiento: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Cita indicada por el autor: Nasrellah Kharroubi. DarijaDZ: Algerian Darija Word Embeddings. 2026.
- Imagenes de validacion incluidas en la model card: `tsne_frequent_words.png` y `entity_type_clusters.png` (en el repositorio del modelo).
- No hay paper, repositorio de codigo ni demo adicionales en la informacion disponible.
