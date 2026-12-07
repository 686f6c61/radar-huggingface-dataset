# brunibrun/atlas-goodfire-llama-3.1-8b-it-l19

## Resumen

Atlas-Alignment es un artefacto de interpretabilidad, no un modelo generativo. Se trata de un conjunto de matrices de alineamiento que proyectan las activaciones internas de dos modelos sujeto (Gemma 2 2B y Gemma 2 9B Instruct) sobre el espacio de caracteristicas de un atlas conceptual preexistente: el autoencoder disperso (SAE) `Goodfire/Llama-3.1-8B-Instruct-SAE-l19`, que contiene 65.536 caracteristicas en la capa 19 de Llama 3.1 8B Instruct. El repositorio lo publica brunibrun (Bruno Puri) junto a Jim Berend, Sebastian Lapuschkin y Wojciech Samek, en el marco del articulo arXiv:2510.27413.

El problema que resuelve es la transferibilidad de la interpretabilidad: en lugar de entrenar un SAE nuevo para cada modelo, el alineamiento permite buscar, describir y dirigir caracteristicas de un modelo sujeto usando el vocabulario de caracteristicas ya descrito del atlas de Goodfire. Tecnicamente, cada alineamiento es una matriz cuyas filas son las direcciones en el espacio del atlas correspondientes a las caracteristicas del modelo sujeto.

Es relevante porque abarata el analisis mecanicista de modelos pequenos: con una matriz de 2.304 x 65.536 o 3.584 x 65.536 se puede mapear cualquier activacion del sujeto al espacio del atlas y reutilizar sus 45.383 descripciones en lenguaje natural. El repositorio ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0, si bien los modelos sujeto, el SAE y las descripciones conservan sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de alineamiento (Procrustes ortogonal) sobre activaciones de transformers; no es un modelo neuronal |
| Parametros totales | No aplica (matrices de 2.304 x 65.536 y 3.584 x 65.536) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo sujeto) |
| Tipos de cuantizacion | No disponible (los tensores se distribuyen en el formato nativo de la libreria atlas-alignment) |
| Idiomas soportados | No disponible (las descripciones del atlas estan en ingles) |
| Licencia | Apache 2.0 (modelos sujeto, SAE y descripciones conservan sus licencias propias) |
| Formato de pesos | Ficheros de la libreria `atlas-alignment` (subcarpetas por modelo/capa/metodo, con `config.json`); `atlas.json` para descripciones |
| Modelos sujeto | google/gemma-2-2b (capa 20), google/gemma-2-9b-it (capa 31) |
| Atlas de referencia | Goodfire/Llama-3.1-8B-Instruct-SAE-l19 (65.536 caracteristicas, capa 19 de Llama-3.1-8B-Instruct) |
| Metodo de ajuste | Orthogonal Procrustes con activaciones normalizadas por muestra |
| Datos de ajuste | 500.000 textos de The Pile (Uncopyrighted), max pooling sobre tokens, sin token BOS en el atlas |
| Descripciones de caracteristicas | 45.383 de 65.536 (dataset scaleinvariant/sae-activations-llama-3.1-8b-layer19-lmsys-chat-1m, CC-BY-4.0) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer: ajusta una transformacion lineal entre dos espacios de activacion. Para cada modelo sujeto y capa concreta se extraen activaciones sobre 500.000 textos de The Pile (Uncopyrighted), aplicando max pooling sobre los tokens de cada texto y normalizando cada vector de activacion a norma unitaria. Sobre esos pares de activaciones (sujeto y atlas) se resuelve un problema de Procrustes ortogonal, que busca la rotacion (y reflexion) optima que mejor alinea ambos espacios preservando las distancias.

El atlas de destino es el SAE de Goodfire sobre la capa 19 de Llama 3.1 8B Instruct, con 65.536 caracteristicas y descripciones en lenguaje natural para 45.383 de ellas. La innovacion es que el alineamiento es lineal y ortogonal, lo que lo hace barato de calcular y de aplicar, y permite reutilizar un unico vocabulario de caracteristicas para varios modelos. El repositorio incluye un `config.json` por subcarpeta que registra modelo sujeto, capa, atlas e hiperparametros, lo que facilita la reproducibilidad. No se documentan pasos de RLHF, DPO ni ajuste fino adicional, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Proyeccion de activaciones de Gemma 2 2B (capa 20) y Gemma 2 9B Instruct (capa 31) al espacio del atlas de Llama 3.1 8B.
- Busqueda de caracteristicas: dada una direccion de activacion del sujeto, recuperar las caracteristicas del atlas mas cercanas y sus descripciones.
- Descripcion en lenguaje natural de direcciones internas del modelo sujeto, reutilizando las 45.383 descripciones del atlas.
- Steering o direccionamiento de la conducta del modelo sujeto mediante las direcciones del atlas.
- Analisis comparativo entre modelos: al compartir espacio, permite contrastar caracteristicas de Gemma 2 2B frente a Gemma 2 9B.
- No incluye generacion de texto, tool calling, agentes, vision ni audio: es una herramienta de analisis, no un modelo de inferencia.

## Casos de uso

- Auditoria de representaciones internas: cargar el alineamiento de Gemma 2 2B y proyectar las activaciones de un prompt para identificar que caracteristicas del atlas se activan, lo que permite auditar sesgos o conceptos latentes sin entrenar un SAE propio.
- Interpretabilidad comparada entre escalas: alinear Gemma 2 2B y Gemma 2 9B al mismo atlas y comparar que caracteristicas emergen en cada tamano, util para estudiar como cambia la representacion con la escala.
- Steering controlado en investigacion: usar las direcciones del atlas para modificar la activacion de una capa del sujeto y medir el efecto en la salida, con la ventaja de disponer de descripciones legibles para cada direccion.
- Analisis de seguridad y alineamiento: localizar caracteristicas relacionadas con toxicidad, rechazo o sycophancy en el espacio del atlas y comprobar su presencia en el modelo sujeto.
- Docencia y divulgacion: explicar mecanicamente la interpretabilidad con un vocabulario de caracteristicas ya descrito en ingles, sin necesidad de infraestructura de entrenamiento de SAEs.
- Investigacion de transferibilidad: validar la hipotesis del articulo de que un atlas entrenado en un modelo (Llama 3.1 8B) sirve para describir otros modelos mediante alineamientos lineales, replicando el experimento con los datos de The Pile.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo asociado (arXiv:2510.27413) evalua la calidad de los alineamientos, pero el repositorio no incluye metricas numericas en la model card.

## Requisitos de hardware

- VRAM: las matrices de alineamiento son pequenas (2.304 x 65.536 y 3.584 x 65.536 en precision nativa); el coste real lo determina el modelo sujeto que se quiera analizar.
- Para usar el alineamiento con Gemma 2 2B: inferencia en GPU consumer de 8-12 GB (RTX 3060, RTX 4060 Ti) en fp16, o en CPU con cuantizacion.
- Para Gemma 2 9B: 16-24 GB de VRAM (RTX 4090, A10G, L4) en fp16; cuantizado en 4 bits cabe en 8-12 GB.
- El atlas de referencia (SAE de Goodfire sobre Llama 3.1 8B) requiere cargar Llama 3.1 8B para extraer activaciones, con 16-24 GB de VRAM.
- Despliegue: la libreria `atlas-alignment` (Python) es el unico runtime documentado; para el modelo sujeto se puede usar transformers, vLLM o llama.cpp segun el caso.
- Latencia y throughput: no disponibles; dependen enteramente del modelo sujeto y del hardware.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Caracteristicas | Licencia |
|---|---|---|---|---|
| Atlas-Alignment (este repo) | Gemma 2 2B, Gemma 2 9B | Matriz de alineamiento | 65.536 (atlas compartido) | Apache 2.0 |
| Goodfire SAE Llama-3.1-8B-l19 | Llama 3.1 8B Instruct | SAE | 65.536 | No disponible en la informacion |
| SAE especifico por modelo (entrenamiento propio) | Cualquiera | SAE | Configurable | Depende del autor |

La comparativa directa con otros repositorios de alineamiento no esta disponible en la informacion proporcionada. La diferencia clave frente a un SAE convencional es que aqui no se entrena un diccionario nuevo, sino que se reutiliza el de Llama 3.1 8B mediante una transformacion lineal.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; usarlo como tal es un error de uso.
- El alineamiento es lineal y ortogonal, por lo que solo captura relaciones que se aproximen a una rotacion entre espacios; relaciones no lineales pueden perderse.
- Solo cubre dos capas concretas (capa 20 de Gemma 2 2B y capa 31 de Gemma 2 9B); no hay alineamientos para otras capas ni modelos.
- El atlas de destino esta entrenado sobre Llama 3.1 8B Instruct, de modo que las descripciones heredan los sesgos y el vocabulario de ese modelo y de su dataset (LMSYS-Chat-1M).
- Solo 45.383 de las 65.536 caracteristicas tienen descripcion; el resto carece de etiqueta legible.
- El ajuste usa The Pile (Uncopyrighted), un corpus en ingles principalmente; la calidad del alineamiento en otros idiomas no esta documentada.
- Las descripciones del atlas estan en ingles y bajo CC-BY-4.0, con obligacion de atribucion.
- Los modelos sujeto (Gemma) tienen sus propias licencias de uso, que pueden restringir el uso comercial aunque el alineamiento sea Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brunibrun/atlas-goodfire-llama-3.1-8b-it-l19
- Articulo: https://arxiv.org/abs/2510.27413
- Codigo: https://github.com/brunibrun/atlas-alignment
- SAE de referencia: https://huggingface.co/Goodfire/Llama-3.1-8B-Instruct-SAE-l19
- Dataset de descripciones: https://huggingface.co/datasets/scaleinvariant/sae-activations-llama-3.1-8b-layer19-lmsys-chat-1m
- Modelo sujeto Gemma 2 2B: https://huggingface.co/google/gemma-2-2b
- Modelo sujeto Gemma 2 9B Instruct: https://huggingface.co/google/gemma-2-9b-it
- Modelo base del atlas: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
