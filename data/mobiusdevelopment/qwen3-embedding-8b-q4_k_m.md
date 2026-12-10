# MobiusDevelopment/Qwen3-Embedding-8B-Q4_K_M

## Resumen

Qwen3-Embedding-8B-Q4_K_M es una cuantización GGUF en formato Q4_K_M del modelo de embeddings Qwen3-Embedding-8B desarrollado por el equipo Qwen de Alibaba. Este repositorio, publicado por MobiusDevelopment, no introduce modificaciones sobre los pesos originales: es una copia sin alteraciones del fichero `Qwen3-Embedding-8B-Q4_K_M.gguf` alojado en el repositorio oficial Qwen/Qwen3-Embedding-8B-GGUF (revisión 69d0e58a13e4), mantenida como fuente estable para el motor de búsqueda de memoria del proyecto Daedalus.

Se trata de un modelo especializado en extracción de características (feature-extraction), es decir, en la generación de representaciones vectoriales densas para tareas de recuperación semántica, similitud entre textos, clustering y reranking. Con 7.567.295.488 parámetros (aproximadamente 7,6 mil millones), pertenece a la familia Qwen3 y está pensado para escenarios donde la calidad del embedding importa más que la latencia estricta.

La relevancia de esta ficha radica en que permite ejecutar un modelo de embeddings de 8B en hardware de consumo mediante cuantización de 4 bits, con un tamaño de repositorio de 4,7 GB, y desplegarlo con llama.cpp en modo servidor de embeddings. La licencia Apache-2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), orientado a embeddings |
| Parametros totales | 7.567.295.488 (aprox. 7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (esta variante); el repositorio base Qwen ofrece otras cuantizaciones GGUF |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `Qwen3-Embedding-8B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3-Embedding-8B. Por el pipeline declarado (feature-extraction) y la familia a la que pertenece, se trata de un transformer denso de aproximadamente 7,6 mil millones de parámetros configurado para producir embeddings de texto, no para generación autoregresiva. El repositorio de MobiusDevelopment no aporta datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

La única innovación técnica documentada en esta ficha es la cuantización Q4_K_M aplicada sobre los pesos originales, que reduce el modelo a un fichero de aproximadamente 4,7 GB manteniendo el esquema de pooling indicado por el autor para su uso con llama.cpp (`--embedding --pooling last`). No se han publicado en la información proporcionada detalles sobre atención lineal, decodificación especulativa ni otras optimizaciones.

## Capacidades

- Generación de embeddings de texto densos para búsqueda semántica y recuperación de información.
- Extracción de características (feature-extraction) apta para similitud coseno entre documentos y consultas.
- Soporte de pooling de tipo "last" configurado vía llama.cpp para obtener el vector final.
- Uso como backend de memoria y búsqueda en aplicaciones tipo RAG (el caso documentado es el proyecto Daedalus).
- Capacidades multilingües: no confirmadas en la información proporcionada.
- Tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada (el modelo es de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en bases de conocimiento: indexar documentos con embeddings de 8B y recuperar los pasajes más relevantes para una consulta, aprovechando la mayor capacidad representacional frente a modelos de embeddings pequeños.
- Memoria a largo plazo en asistentes: almacenar interacciones previas como vectores y recuperarlas por similitud, tal como hace el proyecto Daedalus para su búsqueda de memoria.
- RAG (retrieval-augmented generation): generar embeddings de chunks de documentación para alimentar un pipeline de recuperación antes de la generación con un LLM.
- Clustering y deduplicación de textos: agrupar documentos o detectar duplicados semánticos en corpus grandes mediante similitud de embeddings.
- Reranking de resultados: recalcular la relevancia de candidatos recuperados por un buscador léxico o por un modelo de embeddings más ligero.
- Clasificación zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas o prototipos para categorizar sin entrenamiento supervisado.
- Moderación y detección de contenido similar: identificar mensajes o publicaciones semánticamente próximos a patrones conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 4,7 GB; la inferencia requiere en torno a 5-6 GB de VRAM considerando overhead de contexto y buffers.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A100, H100. Cualquier GPU con al menos 8 GB de VRAM puede ejecutarlo en Q4_K_M.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más (RTX 3060, 4060, 4070, 4090, etc.).
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3-Embedding-8B-Q4_K_M.gguf --embedding --pooling last`), Ollama y otros runners compatibles con GGUF. vLLM y TGI no consumen GGUF directamente sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-8B-Q4_K_M (esta ficha) | 7,6B | no disponible | GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-8B (original) | 7,6B | no disponible | safetensors | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3-Embedding-8B-GGUF (oficial) | 7,6B | no disponible | GGUF (varias cuantizaciones) | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparado en la información proporcionada para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo vectores; no debe usarse para chat ni completado.
- Alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios muy especializados o con textos muy cortos.
- Sesgos: no documentados en la información proporcionada; hereda los del modelo base Qwen3-Embedding-8B.
- Idiomas: no confirmados; conviene validar el rendimiento en castellano antes de producción.
- Contexto máximo: no disponible; verificar en la documentación oficial de Qwen antes de indexar documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribución al equipo Qwen y revisar los términos del modelo base.
- Este repositorio concreto tiene 0 descargas y 0 likes en el momento de la consulta; para producción es preferible referenciar el repositorio oficial Qwen o fijar la revisión exacta.
- La cuantización Q4_K_M introduce una pérdida de precisión respecto a los pesos originales en safetensors; para máxima calidad en recuperación, evaluar la versión sin cuantizar.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/MobiusDevelopment/Qwen3-Embedding-8B-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Repositorio GGUF oficial: https://huggingface.co/Qwen/Qwen3-Embedding-8B-GGUF
- Proyecto Daedalus: https://github.com/PantelisAndrianakis/Daedalus
