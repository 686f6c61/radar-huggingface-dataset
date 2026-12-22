# Man3682/mainblock-2b

## Resumen

mainblock-2b es un modelo de lenguaje de 2.000 millones de parametros especializado en extraccion de contenido principal de paginas web. Lo desarrolla el usuario Man3682 y es un fine-tuning de Qwen/Qwen3.5-2B, publicado bajo licencia Apache-2.0. Su tarea concreta es identificar que bloques de una pagina HTML contienen el articulo, descripcion de producto, hilo de foro o documentacion, y descartar menus, pies de pagina, banners de cookies, anuncios y listas de "articulos relacionados".

El enfoque es de seleccion y no de reescritura: el HTML se limpia y se segmenta en bloques numerados, el modelo responde unicamente con rangos de numeros de bloque (por ejemplo, `12-13, 15-40`) y un convertidor del paquete `mainblock` transforma esos bloques en Markdown. Al no generar texto libre, el modelo no puede inventar contenido que no este en la pagina, lo que reduce el riesgo de alucinacion practicamente a cero en la salida final.

Es relevante porque ofrece un rendimiento superior a extractores clasicos basados en CPU (Trafilatura, readability-lxml) y a un modelo generalista grande como DeepSeek-V3.2 en la misma tarea, con un modelo pequeno que cabe en una GPU de consumo. En la evaluacion del autor sobre 1.000 paginas retenidas de WebMainBench obtiene un ROUGE-5 F1 de 0,908.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-2B, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las paginas de mas de 16.000 tokens se muestran en forma reducida |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el paquete `mainblock` gestiona la carga) |
| Idiomas soportados | Multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B parametros, y se ha afinado para una tarea de seleccion de bloques. El pipeline de inferencia es determinista en la parte de preprocesado y postprocesado: se eliminan scripts, estilos y elementos ocultos del HTML; se segmenta la pagina en bloques numerados con su ruta de etiquetas y el inicio del texto; el modelo ve una linea por bloque; y responde con rangos de indices. El convertidor de bloques a Markdown forma parte del paquete `mainblock`, tambien bajo Apache-2.0.

El autor evalua sobre WebMainBench (1.000 paginas retenidas, puntuadas una sola vez) y comprueba que ninguna pagina de test comparte id ni contenido con el conjunto de entrenamiento; solo una comparte direccion con una pagina de entrenamiento, y su exclusion cambia el resultado de 0,9077 a 0,9076. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es el diseno de salida restringida a numeros de bloque, que aporta velocidad y elimina la generacion de texto no presente en la pagina.

## Capacidades

- Seleccion de contenido principal en paginas HTML y conversion a Markdown limpio.
- Eliminacion de ruido de plantilla: menus, pies de pagina, banners de cookies, anuncios y listas de articulos relacionados.
- Preservacion de articulos, descripciones de producto, hilos de foro y documentacion tecnica.
- Salida restringida a rangos de numeros de bloque, lo que impide inventar texto.
- Manejo de paginas largas mediante una representacion reducida cuando superan los 16.000 tokens.
- Soporte multilingue segun los metadatos del modelo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de articulos para agregadores de noticias: el modelo recibe el HTML de cada noticia y devuelve solo el cuerpo del articulo en Markdown, descartando cabeceras, menus y recomendaciones; su ventana de contexto y la representacion abreviada de paginas largas permiten procesar articulos extensos sin truncar el contenido principal.
- Limpieza de documentacion tecnica para bases de conocimiento RAG: se aplica sobre paginas de documentacion y se obtiene Markdown limpio listo para indexar, evitando que los menus de navegacion contaminen los fragmentos recuperados.
- Extraccion de descripciones de producto en comercio electronico: el modelo identifica la ficha de producto y descarta banners promocionales, resenas relacionadas y elementos de navegacion, lo que facilita la normalizacion de catalogos.
- Procesamiento de hilos de foro: se seleccionan las publicaciones del hilo y se excluyen firmas, avatares y bloques de "temas similares", util para analisis de opinion o moderacion.
- Archivado web y preservacion: al no generar texto nuevo, cada palabra del Markdown proviene de la pagina original, lo que lo hace adecuado para pipelines de archivo donde la fidelidad al contenido fuente es un requisito.
- Preprocesado para entrenamiento de modelos: se puede usar como etapa previa para convertir grandes volumenes de HTML en texto limpio antes de construir datasets de instrucciones o de continuacion.
- Extraccion en entornos con GPU de consumo: con aproximadamente 1 segundo de mediana por pagina en una RTX 4070 de 8 GB, es viable procesar lotes moderados en estaciones de trabajo sin infraestructura de servidor.

## Benchmarks y rendimiento

Evaluacion del autor sobre WebMainBench, ROUGE-5 F1, solo texto (sin enlaces ni imagenes):

| Paginas | Cantidad | ROUGE-5 F1 | Rango 95% |
|---|---|---|---|
| Todas las paginas retenidas | 1.000 | 0,908 | ±0,011 |
| Sitio web no presente en entrenamiento | 678 | 0,899 | ±0,015 |
| Sitio web presente en entrenamiento (otras paginas) | 322 | 0,927 | ±0,016 |

Comparativa directa sobre las mismas 1.000 paginas, ejecutada por el autor:

| Sistema | Ejecucion | Todas (1.000) | Sitios nuevos (678) |
|---|---|---|---|
| mainblock-2b | GPU | 0,908 | 0,899 |
| htmlsift mini 0.4 | CPU | 0,844 | 0,835 |
| Trafilatura 2.x | CPU | 0,794 | 0,785 |
| readability-lxml | CPU | 0,713 | 0,712 |

Comparativa frente a DeepSeek-V3.2 (thinking off), mismas instrucciones y misma lista de bloques:

| Paginas | Cantidad | mainblock-2b | DeepSeek-V3.2 | Ventaja (rango 95%) |
|---|---|---|---|---|
| Todas las retenidas | 1.000 | 0,908 | 0,859 | 0,049 (0,037 a 0,060) |
| Sitio no presente en entrenamiento | 678 | 0,899 | 0,852 | 0,047 (0,033 a 0,061) |

Sobre las 800 paginas de desarrollo (usadas para elegir ajustes, por lo que favorecen ligeramente a mainblock-2b):

| Sistema | ROUGE-5 F1 |
|---|---|
| mainblock-2b (2B) | 0,898 |
| MinerU-HTML v1.1, con su propio formato de entrada | 0,893 |
| DeepSeek V4.1 Flash (razonamiento bajo), misma lista de bloques | 0,892 |

El autor advierte de que su configuracion y la oficial no siempre coinciden (htmlsift mini obtiene 0,844 aqui frente a 0,846 publicado; Trafilatura y readability puntuan mas alto aqui que en sus cifras publicadas), por lo que las comparaciones deben hacerse dentro de cada tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,88 mil millones de parametros, la inferencia en precision completa ronda los 4 GB y en cuantizacion de 8 bits o 4 bits baja a aproximadamente 2-1 GB, aunque el modelo card no publica cifras de cuantizacion.
- GPU recomendadas: RTX 4070 de 8 GB como referencia del autor (aproximadamente 1 segundo de mediana por pagina tipica); GPUs mayores como A100 o H100 no se mencionan, pero son compatibles.
- Cabe en GPU de consumo: si, el autor lo ejecuta en una RTX 4070 de 8 GB.
- Opciones de despliegue: paquete `mainblock` (`pip install mainblock`, clase `Reader`, usa GPU si esta disponible) y carga directa con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1 segundo de mediana por pagina tipica en RTX 4070; las paginas largas tardan varios segundos. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-5 F1 (sitios nuevos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mainblock-2b | 1,88B | No disponible (abrevia paginas >16.000 tokens) | 0,899 | Apache-2.0 | Hugging Face |
| htmlsift mini 0.4 | No disponible | No disponible | 0,835 | No disponible | No disponible |
| Trafilatura 2.x | No es un modelo neuronal | No aplica | 0,785 | No disponible | No disponible |
| readability-lxml | No es un modelo neuronal | No aplica | 0,712 | No disponible | No disponible |
| DeepSeek-V3.2 (thinking off) | No disponible | No disponible | 0,852 | No disponible | No disponible |

Los tres extractores clasicos corren en CPU y son mucho mas rapidos, por lo que siguen siendo una buena opcion cuando la velocidad pesa mas que la calidad. La comparacion con DeepSeek-V3.2 es en el mismo formato de entrada y no implica que mainblock-2b sea mejor modelo en general.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: bajo por diseno, ya que el modelo solo emite numeros de bloque y el texto final procede de la pagina; el riesgo residual esta en seleccionar bloques incorrectos (contenido de mas o de menos).
- Limitaciones de contexto: las paginas de mas de 16.000 tokens se muestran en forma reducida, lo que puede perder informacion en paginas muy largas; el paquete aplica el mismo criterio por defecto.
- Dependencia del pipeline: el resultado depende del preprocesado (limpieza de HTML, segmentacion en bloques) y del convertidor a Markdown del paquete `mainblock`; cambiar el formato de entrada puede degradar el rendimiento.
- Generalizacion: el rendimiento baja de 0,927 a 0,899 en sitios no vistos durante el entrenamiento; el autor atribuye parte de esa diferencia a las propias paginas, ya que Trafilatura muestra un patron similar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B.
- Caveat de comparacion: el autor indica que su configuracion de evaluacion no coincide siempre con la oficial, por lo que las cifras no deben compararse entre tablas distintas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan cuantizaciones ni despliegues alternativos.
- En aproximadamente el 1% de las respuestas de DeepSeek-V3.2 aparecio texto distinto de numeros de bloque; no se indica si mainblock-2b tiene una tasa equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/Man3682/mainblock-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion WebMainBench: https://huggingface.co/datasets/opendatalab/WebMainBench
- Paper referenciado en las etiquetas: arxiv:2511.23119
