# fastforks/tapnext-pp-fp16

## Resumen

tapnext-pp-fp16 es una conversión a float16 del checkpoint original de TapNext++ (tapnextpp), un modelo de seguimiento de puntos (point tracking) desarrollado por el equipo de TapNet en Google DeepMind. El repositorio no entrena ni modifica el modelo: se limita a recoger el checkpoint oficial en float32 publicado en un bucket de Google Cloud Storage y a reempaquetarlo en un fichero safetensors plano con precisión reducida, manteniendo intactos nombres, formas y tensores enteros. La conversión la firma el usuario fastforks, que declara explícitamente no estar afiliado a los autores originales.

El interés de esta ficha es acotado: no se trata de un modelo de lenguaje, sino de un modelo de visión para tracking de puntos a lo largo de secuencias de vídeo. Su utilidad práctica reside en que reduce el peso del checkpoint de 2532,3 MB a 707,6 MB, lo que facilita su carga en memoria y su distribución, a cambio de que parte de los tensores permanezcan en float32 por motivos de estabilidad numérica.

La información disponible se limita a la model card del repositorio y a los metadatos de Hugging Face. No hay datos sobre arquitectura detallada, número de parámetros, contexto, idiomas ni benchmarks, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el checkpoint contiene bloques `ssm_block` con subbloques `recurrent_block` —`conv_1d`, `rg_lru`— y `mlp_block.ffw_up`, lo que sugiere un modelo híbrido con componentes de espacio de estados recurrentes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no hay indicios de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (103 de 401 tensores flotantes convertidos); el resto permanece en float32 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero único `tapnext-pp-fp16.safetensors`, 707.619.268 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo original. Los nombres de las claves del checkpoint sí revelan parte de la estructura: hay bloques numerados (`blocks.0` a `blocks.11`, es decir, al menos 12 bloques) y cada uno contiene un `ssm_block` con un `recurrent_block` (convolución 1D y `rg_lru`, típico de modelos de espacio de estados) y un `mlp_block` con proyección `ffw_up`. También aparecen tensores especiales como `mask_token`, `point_query_token` y `unknown_token`, coherentes con una tarea de tracking de puntos con consultas y máscaras. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Esta versión concreta no entrena nada: es una conversión determinista de float32 a float16. De los 401 tensores flotantes, 103 se convierten a float16; el resto se mantiene en float32 por decisión explícita del conversor. Se preservan en float32 las estadísticas de normalización, los embeddings de posición y de token, los tensores 0-d y 1-d, cualquier matriz en la que float16 introduciría un error relativo superior a 1e-3 o valores absolutos por encima de 65504, y todos los tensores bajo los prefijos `blocks.N.ssm_block.mlp_block.ffw_up.`, `blocks.N.ssm_block.recurrent_block.conv_1d.` y `blocks.N.ssm_block.recurrent_block.rg_lru.` de los bloques 0 a 11. Además, `mask_token`, `point_query_token` y `unknown_token` se computan en float32 en el runner de fastforks (se pliegan en una convolución y se reempaquetan para un kernel), de modo que convertirlos a float16 alteraría los pesos cargados. Los nombres de claves, las formas y los tensores enteros no cambian.

## Capacidades

- Seguimiento de puntos (point tracking) en secuencias de vídeo, a partir de los tensores de consulta (`point_query_token`) y máscara (`mask_token`) presentes en el checkpoint.
- Procesamiento de secuencias temporales mediante componentes recurrentes de espacio de estados (`rg_lru`, convolución 1D) en cada bloque.
- No se dispone de información sobre generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modos especiales como thinking. La model card no documenta ninguna de estas capacidades.
- La única capacidad inferible con certeza es la propia de un modelo de tracking de puntos, derivada de la estructura del checkpoint y del nombre del modelo.

## Casos de uso

- Seguimiento de puntos en vídeo para investigación en visión por computador: el modelo recibe una secuencia y devuelve la trayectoria de puntos de consulta, lo que permite evaluar algoritmos de tracking sobre datasets de referencia.
- Anotación semiautomática de vídeo: usar el tracking de puntos para propagar anotaciones entre fotogramas y reducir el trabajo manual en pipelines de etiquetado.
- Análisis de movimiento en vídeo deportivo o biomecánico: seguir articulaciones o puntos de interés a lo largo de una secuencia para extraer trayectorias cuantitativas.
- Prototipado de aplicaciones de realidad aumentada: el tracking de puntos permite anclar elementos virtuales a puntos físicos que se mueven en la escena.
- Investigación en modelos de espacio de estados aplicados a vídeo: el checkpoint sirve como referencia para estudiar el comportamiento de bloques `ssm_block` en tareas temporales.
- Despliegue en entornos con memoria limitada: la versión float16 (707,6 MB frente a 2532,3 MB del original) reduce la huella de almacenamiento y facilita la carga en GPUs de gama media para experimentación.
- Reproducción de resultados: al ser una conversión determinista con SHA-256 documentado, permite verificar que la inferencia en float16 reproduce el comportamiento del original en float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El fichero de pesos ocupa 707,6 MB, por lo que la VRAM mínima para cargar los pesos es de aproximadamente 0,7 GB, a la que hay que sumar la memoria de activaciones y del estado recurrente, no documentada.
- GPU recomendadas: no disponible. La model card menciona carga en CUDA, pero no especifica modelos de GPU.
- GPU de consumo: el tamaño de los pesos (menos de 1 GB) sugiere que cabe en GPUs de consumo con al menos 2-4 GB de VRAM, pero no hay confirmación oficial.
- Opciones de despliegue: el repositorio usa la librería `fastforks` (runner propio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además están orientados a modelos de lenguaje y no a tracking de puntos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de tracking de puntos ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- La conversión a float16 puede introducir diferencias numéricas respecto al original en float32; el autor mitiga el riesgo manteniendo en float32 los tensores sensibles, pero no se documenta una validación exhaustiva de la equivalencia de salidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación por parte de la comunidad.
- fastforks no está afiliado a los autores originales del modelo; la conversión es no oficial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es lingüístico. Cualquier evaluación de sesgo deberá hacerse sobre el modelo original.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint original en su origen (Google Cloud Storage) antes de redistribuir o desplegar.
- No hay información sobre el pipeline de inferencia, los requisitos de preprocesado de vídeo ni el formato exacto de las entradas y salidas, lo que dificulta su uso directo sin consultar el código de fastforks.
- El campo `base_model_relation: quantized` indica que es una cuantización, no un modelo nuevo; no debe citarse como un modelo distinto en comparativas de rendimiento sin aclarar que es una conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/tapnext-pp-fp16
- Checkpoint original (float32): https://storage.googleapis.com/dm-tapnet/tapnextpp/tapnextpp_ckpt.pt
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` en el repositorio de fastforks (commit `0b15f09b9`)
