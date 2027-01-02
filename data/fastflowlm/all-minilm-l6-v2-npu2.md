# FastFlowLM/All-MiniLM-L6-v2-NPU2

## Resumen

All-MiniLM-L6-v2-NPU2 es un paquete de pesos preconvertidos a INT8 del conocido modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, empaquetado por FastFlowLM para ejecutarse en la NPU2 (arquitectura `aie2p`) de los procesadores AMD Ryzen AI. El modelo original es un encoder BERT/MiniLM de 6 capas que produce embeddings de 384 dimensiones con pooling de medias y normalizacion L2, con una longitud maxima de 512 tokens.

La finalidad de esta publicacion no es entrenar un modelo nuevo, sino ofrecer una version fusionada y cuantizada en INT8 que se despacha en una sola llamada sobre la AIE2P de la NPU, reduciendo la latencia y el consumo energetico frente a la inferencia en CPU o GPU. Es relevante ahora porque permite usar embeddings semanticos en portatiles y equipos de sobremesa con Ryzen AI sin depender de la nube ni de una GPU dedicada.

El paquete requiere FastFlowLM (FLM) version 1.0.19 o superior y se distribuye bajo licencia Apache-2.0, heredada del modelo base sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MiniLM/BERT de 6 capas con pooling de medias y normalizacion L2 |
| Parametros totales | No disponible (el modelo base all-MiniLM-L6-v2 tiene aproximadamente 22,7 M de parametros; no se indica el recuento en el paquete) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos |
| Tipos de cuantizacion | INT8 por filas con escalas BF16; LayerNorm y sesgos en FP32 |
| Idiomas soportados | No disponible (el modelo base esta orientado a ingles; la model card no lo confirma) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete preconverted de FastFlowLM para NPU2 (`bert_384_256` / `bert_384_512`); no se indica si los ficheros son GGUF u otro formato |

## Arquitectura y entrenamiento

El paquete deriva directamente de `sentence-transformers/all-MiniLM-L6-v2`, un encoder tipo BERT de 6 capas con dimensionalidad oculta de 384, entrenado originalmente con destilacion de conocimiento a partir de modelos mayores (MiniLM). Produce embeddings de 384 dimensiones aplicando mean pooling sobre la salida del encoder y normalizacion L2, con ventana maxima de 512 tokens.

La contribucion de FastFlowLM es de conversion e integracion: pesos cuantizados a INT8 por filas con escalas BF16, LayerNorm y sesgos mantenidos en FP32, y un encoder fusionado que se despacha en una sola operacion sobre el bloque AIE2P de la NPU2. Segun la model card, la similitud coseno frente a la referencia FP32 de Hugging Face es de al menos 0,9994 en entradas cortas, medias y largas. No se detalla en la informacion disponible el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases y parrafos (feature-extraction) de 384 dimensiones.
- Similitud semantica, recuperacion de informacion y busqueda vectorial.
- Clustering y deduplicacion de textos.
- Clasificacion zero-shot mediante comparacion de embeddings con etiquetas descriptivas.
- Soporte de entradas de hasta 512 tokens.
- Ejecucion nativa en NPU2 (AMD Ryzen AI, AIE2P) mediante FastFlowLM, con API compatible con el endpoint `/v1/embeddings`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio: indexar documentos del usuario y consultar por similitud vectorial usando la NPU sin enviar datos a la nube, gracias a los embeddings normalizados de 384 dimensiones.
- RAG en equipos Ryzen AI: generar embeddings de chunks de hasta 512 tokens para alimentar una base vectorial en un asistente local, con bajo consumo energetico al ejecutarse en NPU2.
- Deduplicacion de registros y tickets: calcular similitud coseno entre textos para detectar duplicados en bases de datos de soporte o CRM.
- Clasificacion de correos y mensajes: asignar categorias comparando el embedding del texto con embeddings de prototipos por categoria.
- Moderacion y filtrado de contenido: detectar mensajes similares a patrones marcados como problematicos mediante vecinos mas cercanos.
- Clusterizacion de encuestas o resenas: agrupar respuestas abiertas por temas sin etiquetas previas en pipelines de analisis locales.
- Recomendacion de articulos o productos: construir un indice de embeddings de catalogo y recuperar los elementos mas proximos a la consulta del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica indicada es la similitud coseno frente a la referencia FP32 de Hugging Face, de al menos 0,9994 en entradas cortas, medias y largas.

## Requisitos de hardware

- NPU integrada AMD Ryzen AI con arquitectura AIE2P (NPU2); el paquete no esta pensado para ejecutarse en GPU o CPU convencionales.
- Tamano del repositorio de 0,1 GB, lo que permite cargar los pesos en memoria sin problemas en equipos de sobremesa y portatiles actuales.
- Software requerido: FastFlowLM version 1.0.19 o superior.
- Despliegue mediante la CLI de FLM (`flm pull all-minilm:l6-v2` y `flm serve all-minilm:l6-v2`) con endpoint HTTP local en `127.0.0.1:52625/v1/embeddings`.
- No se indican latencias ni throughput estimados; al ejecutarse en NPU con un encoder fusionado de una sola llamada, el objetivo es reducir el coste frente a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| All-MiniLM-L6-v2-NPU2 | No disponible (base: aprox. 22,7 M) | 512 tokens | 384 | Apache-2.0 | NPU2 AMD AIE2P |
| sentence-transformers/all-MiniLM-L6-v2 | Aprox. 22,7 M | 512 tokens | 384 | Apache-2.0 | CPU/GPU genericos |
| all-mpnet-base-v2 (referencia generalista de mayor calidad) | Aprox. 109 M | 512 tokens | 768 | Apache-2.0 | CPU/GPU genericos |

La ventaja del paquete de FastFlowLM es la ejecucion nativa en NPU con cuantizacion INT8 y una degradacion minima de similitud coseno (>= 0,9994) frente a la referencia FP32; el modelo base ofrece portabilidad a cualquier plataforma con su libreria estandar.

## Limitaciones y advertencias

- Dependencia estricta de hardware AMD Ryzen AI con NPU2 y de FastFlowLM >= v1.0.19; no es portable a GPU CUDA ni a equipos sin AIE2P.
- Longitud maxima de 512 tokens: textos mas largos deben trocearse antes de generar embeddings.
- El modelo base esta orientado principalmente al ingles; no se especifican idiomas soportados, por lo que el rendimiento en castellano no esta verificado en esta publicacion.
- Es un modelo de embeddings: no genera texto ni mantiene conversaciones, y no soporta tool calling ni agentes.
- Riesgo de sesgo heredado del modelo base y de sus datos de entrenamiento originales, no detallados en la model card.
- El repositorio se publico el 1 de enero de 2027 y no registra descargas ni likes; el soporte de la comunidad y las garantias de mantenimiento son limitadas.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/All-MiniLM-L6-v2-NPU2
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
