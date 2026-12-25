# bryo-labs/wikirace-reranker

## Resumen

wikirace-reranker es un conjunto de checkpoints y tablas de consulta publicados por bryo-labs para jugar al benchmark LLM-WikiRace (arXiv:2602.16902), un juego de navegacion de Wikipedia en el que un agente debe llegar desde una pagina de origen hasta una pagina objetivo saltando enlaces. No es un modelo de lenguaje generalista: es un pequeño ranker de enlaces (learning-to-rank) que reordena los enlaces candidatos de una pagina para elegir el siguiente salto.

El repositorio contiene cinco checkpoints en formato PyTorch (`.pt`) de entre 1,6 MB y 2,1 MB cada uno, junto con tablas de vectores de titulos generadas con `all-MiniLM-L6-v2` y `bge-small-en-v1.5` (422 MB cada una) y mapas de enlaces aproximados (`graph_out`, `graph_in`, etc.) de 70-141 MB. El conjunto total del repo ocupa 1,4 GB, casi todo correspondiente a tablas derivadas de Wikipedia y no a pesos entrenados.

Su relevancia es metodologica: sirve como referencia reproducible y ligera para evaluar estrategias de navegacion sobre grafos de conocimiento, y el propio autor advierte de que las variantes Reranker 4000 y 5000 memorizaron el grafo de enlaces exacto del benchmark (incluidos enlaces hacia las paginas objetivo), por lo que sus resultados no deben interpretarse como capacidad de navegacion general. Se uso a traves del repositorio de GitHub asociado, no como modelo autonono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ranker de enlaces basado en un encoder de frases (`all-MiniLM-L6-v2` o `bge-small-en-v1.5`) combinado con las tablas de enlaces del grafo |
| Parametros totales | No disponible (los checkpoints pesan entre 1,6 MB y 2,1 MB; el tamao de los encoders base no se indica en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; no se publican versiones GGUF) |
| Idiomas soportados | No disponibles (el grafo procede de Wikipedia en ingles, por el nombre de los encoders y por LLM-WikiRace) |
| Licencia | MIT para codigo y checkpoints; CC BY-SA 4.0 para las tablas derivadas de Wikipedia |
| Formato de pesos | PyTorch (`.pt`), matrices NumPy (`.npy`) y tablas de consulta |

## Arquitectura y entrenamiento

El sistema combina embeddings de titulos de pagina (`emb_all-MiniLM-L6-v2.npy`, `emb_bge-small-en-v1.5.npy`) con matrices de adyacencia aproximadas del grafo de enlaces (`graph_out_k64.npy`, `graph_in_k64.npy`, `graph_out_link128.npy`, `graph_in_link128.npy`, `graph_in2_link128.npy`). Cada fila de las tablas corresponde al orden de las 549.232 paginas del grafo del benchmark, ordenadas por ID de Wikipedia, de modo que el ranker puntua los enlaces salientes candidatos de la pagina actual contra representaciones de los titulos y del grafo.

Los checkpoints (`ranker-a-v1.pt`, `ranker-a-v2.pt`, `ranker-a-bge-v2.pt`, `ranker-c-v4-short.pt`, `ranker-d-v2.pt`) alimentan cinco configuraciones del ranker (Reranker 1000, 2000, 3000, 4000 y 5000). No se detallan en la informacion disponible el numero de capas, la dimension de las representaciones, los datos exactos de entrenamiento, ni si se emplearon tecnicas como RLHF o DPO; dado el caracter del modelo, el entrenamiento parece orientado a una tarea supervisada de ranking (learning-to-rank) sobre pares enlace-objetivo, pero esto no se especifica en la model card.

## Capacidades

- Reordenacion (reranking) de enlaces salientes de una pagina de Wikipedia para elegir el siguiente salto en una ruta de navegacion.
- Recuperacion basada en similitud de titulos mediante embeddings de `all-MiniLM-L6-v2` o `bge-small-en-v1.5`.
- Consulta de enlaces entrantes y salientes del grafo aproximado (`out`, `in`, `in2`) para tres configuraciones concretas.
- Integracion en el benchmark LLM-WikiRace mediante el repositorio `ondrejvala2/wikirace-reranker` y el script `./download.sh`.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento encadenado.
- No hay soporte declarado de tool calling, function calling ni capacidades multimodales en la informacion disponible.
- No se declaran capacidades multilingues mas alla de las derivadas del encoders de frases en ingles.

## Casos de uso

- Reproduccion de LLM-WikiRace: descargar los ficheros con `./download.sh` y evaluar las cinco configuraciones de reranker para comparar estrategias de navegacion sobre el grafo de 549.232 paginas.
- Investigacion sobre learning-to-rank en grafos de conocimiento: usar los checkpoints como linea base ligera y comparar el efecto de distintas tablas de enlaces (`k64` frente a `link128`) en la precision de ranking.
- Analisis de memorizacion frente a generalizacion: las variantes Reranker 4000 y 5000 memorizan el grafo del benchmark, por lo que sirven para ilustrar el problema de contaminacion de datos en evaluaciones de agentes navegadores.
- Sistemas de navegacion asistida en Wikipedia: emplear el ranker como selector de siguiente enlace en un entorno de lectura guiada, combinado con un planificador que fije la pagina objetivo.
- Estudio de tecnicas de recuperacion hibrida: comparar `all-MiniLM-L6-v2` frente a `bge-small-en-v1.5` como representacion de titulos en la ruta de recuperacion.
- Docencia sobre grafos y representaciones vectoriales: el conjunto es pequeno (1,4 GB totales, checkpoints de ~2 MB) y permite demostrar pipelines de embeddings, matrices dispersas y ranking en un aula con recursos limitados.
- Construccion de baselines para nuevos benchmarks de navegacion: reutilizar el esqueleto de `emb_*.npy` y `graph_*.npy` como plantilla para otros dominios si se dispone de un crawler de enlaces propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card recomienda consultar el README del repositorio de GitHub antes de citar cualquier cifra, y advierte explicitamente de que los resultados de Reranker 4000 y 5000 no son representativos fuera del grafo del benchmark.

## Requisitos de hardware

- Los checkpoints de pesos son muy ligeros (1,6-2,1 MB), pero las tablas de vectores de titulos ocupan 422 MB cada una y los mapas de enlaces entre 70 y 141 MB por matriz.
- Para ejecutar el benchmark completo hay que cargar en memoria los 549.232 vectores de titulos: con 384 dimensiones y `float32`, cada tabla ronda los 844 MB efectivos, lo que apunta a un requisito de RAM de al menos 4-8 GB para trabajar con holgura.
- En carga de VRAM: no se especifica requisito de GPU. Con encoders de frases tipo `all-MiniLM-L6-v2` (alrededor de 22 millones de parametros) la inferencia cabe en cualquier GPU consumer reciente (RTX 3060 en adelante) e incluso en CPU.
- No se proporcionan recomendaciones concretas de GPU (A100, H100, RTX 4090) en la informacion disponible.
- Opciones de despliegue: el autor indica usar el repositorio `ondrejvala2/wikirace-reranker` con el script `./download.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no tendria sentido al no haber pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wikirace-reranker (bryo-labs) | Ranker de enlaces para grafo de Wikipedia | No disponible (checkpoints ~2 MB) | No disponible | Sin resultados publicados | MIT / CC BY-SA 4.0 | Hugging Face + GitHub |
| `all-MiniLM-L6-v2` | Encoder de frases | ~22 M | 512 tokens | No aplica al ranking de enlaces; no comparable directamente | Apache 2.0 | Hugging Face |
| `bge-small-en-v1.5` | Encoder de frases | ~33 M | 512 tokens | No aplica al ranking de enlaces; no comparable directamente | MIT | Hugging Face |
| Agentes LLM-WikiRace | Modelos de lenguaje generativos evaluados en el benchmark | Variable | Variable | Condicionados al grafo de Wikipedia | Segmentado | Benchmark arXiv:2602.16902 |

No hay comparativa de rendimiento entre estas opciones en la informacion disponible; la tabla refleja solo la naturaleza de cada componente.

## Limitaciones y advertencias

- Memorizacion del benchmark: Reranker 4000 y 5000 memorizaron el grafo de enlaces exacto, incluidos enlaces hacia las paginas objetivo. Sus resultados no extrapolan a un grafo nuevo.
- No es un modelo generativo ni un asistente: solo puntua enlaces sobre el grafo del benchmark.
- Requiere alineacion exacta con el orden de paginas del benchmark (549.232 filas ordenadas por ID de Wikipedia) para que las tablas sean validas.
- La licencia CC BY-SA 4.0 de las tablas derivadas de Wikipedia impone condiciones de atribucion y comparticion al reutilizarlas; los checkpoints y el codigo son MIT.
- No se documentan sesgos del ranker; heredara los sesgos estructurales del grafo de enlaces de Wikipedia y de los encoders de frases en ingles.
- Riesgo de alucinacion: no aplica directamente porque no genera texto, pero si se usa como selector en un agente puede amplificar rutas sesgadas o erroneas.
- No hay informacion sobre idiomas distintos del ingles, sobre contexto maximo ni sobre cuantizacion.
- El repositorio se creo el 22 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad.
- La arquitectura interna de los checkpoints (numero de capas, dimension oculta, funcion de perdida) no esta descrita en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/bryo-labs/wikirace-reranker
- Repositorio de codigo: https://github.com/ondrejvala2/wikirace-reranker
- Paper LLM-WikiRace: https://arxiv.org/abs/2602.16902
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
