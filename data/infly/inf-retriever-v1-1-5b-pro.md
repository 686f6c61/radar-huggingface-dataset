# infly/inf-retriever-v1-1.5b-pro

## Resumen

inf-retriever-v1-1.5b-pro es un modelo de recuperacion densa (dense retrieval) de 1.5B parametros desarrollado por infly, construido como fine-tuning de Qwen/Qwen2.5-1.5B-Instruct. Su proposito es transformar consultas de usuario complejas, verbosas o con carga de razonamiento en embeddings optimizados para busqueda, sirviendo como retriever dentro de sistemas RAG (retrieval-augmented generation). El modelo emplea la arquitectura transformer de Qwen2.5 con codigo personalizado, genera embeddings de 1536 dimensiones y acepta hasta 32768 tokens de entrada.

La relevancia del modelo radica en su posicion en la frontera de Pareto entre calidad de recuperacion y tamano: con 1.5B parametros reporta un NDCG@10 medio de 77.18 en MTEB(Code, v1), compitiendo con modelos de recuperacion de 7B a un coste de despliegue mucho menor. Ademas de recuperacion web bilingue (ingles y chino), su mezcla de entrenamiento cubre recuperacion de codigo, recuperacion cruzada chino-ingles, recuperacion sobre datos estructurados (tablas y esquemas de base de datos) y una cantidad pequena de datos en otros 13 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, fine-tuning de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.268.864 (~1.5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32768 tokens maximos de entrada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles y chino (entrenamiento en 13 idiomas adicionales: arabe, bengali, aleman, espanol, persa, frances, hindi, indonesio, japones, coreano y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 1536 |
| Tamano del repositorio | 3.1 GB |
| Requisitos de software | transformers==4.51.0, trust_remote_code=True |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer causal adaptado como encoder de recuperacion mediante pooling del ultimo token (last-token pooling con manejo de padding izquierdo y derecho, segun el codigo de ejemplo de la model card). Las consultas se formatean con una instruccion de tarea en el formato "Instruct: {task_description}\nQuery: {query}", mientras que los documentos se codifican sin instruccion. La similitud se calcula como producto escalar entre embeddings de consulta y documento (escalado por 100 en el ejemplo).

No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card si describe las areas enfatizadas en la mezcla de datos: recuperacion de codigo (busqueda, completado y QA de codigo en varios lenguajes), recuperacion cruzada chino-ingles, recuperacion sobre datos estructurados (tablas, informes financieros, esquemas y columnas de bases de datos), recuperacion con razonamiento intensivo (benchmark BRIGHT) y datos de QA adicionales en 13 idiomas. Para todos los experimentos se aplico un unico prompt canonico de consulta ("Given a web search query, retrieve relevant passages that answer the query") para garantizar consistencia y reproducibilidad.

## Capacidades

- Generacion de embeddings densos para recuperacion de texto (pipeline sentence-similarity).
- Recuperacion bilingue chino-ingles, incluyendo recuperacion cruzada cuando consulta y documento estan en idiomas distintos.
- Recuperacion de codigo: busqueda, completado y preguntas y respuestas sobre codigo en multiples lenguajes de programacion.
- Recuperacion sobre datos estructurados: tablas, informes financieros y esquemas o columnas de bases de datos.
- Recuperacion con razonamiento intensivo, evaluada en el benchmark BRIGHT.
- Recuperacion especifica de dominios: finanzas, sanidad, derecho, noticias y wiki.
- Uso efectivo en otros idiomas (13 idiomas con datos de entrenamiento adicionales), aunque el soporte declarado es ingles y chino.
- Soporte de instruccion de tarea por consulta para adaptar el comportamiento de recuperacion.
- No es un modelo generativo de chat: su salida es un vector de embedding de 1536 dimensiones. No dispone de tool calling, agentes ni modo thinking.

## Casos de uso

- Busqueda semantica en RAG empresarial: el modelo convierte consultas de usuario verbosas o ambiguas en embeddings optimizados para recuperar fragmentos relevantes de una base documental, integrable en pipelines existentes mediante sentence-transformers o transformers con trust_remote_code.
- Recuperacion de codigo en asistentes de desarrollo: indexacion de repositorios para busqueda semantica de funciones y fragmentos, completado de codigo y QA sobre documentacion tecnica, gracias a su entrenamiento especifico en recuperacion de codigo multim lenguaje.
- Recuperacion cruzada chino-ingles: atencion al cliente o soporte tecnico internacional donde el usuario consulta en chino mientras la documentacion esta en ingles (o viceversa), evitando traducir documentos o consultas.
- Recuperacion sobre informes financieros y bases de datos: localizacion de columnas, esquemas o pasajes de informes financieros mediante consultas en lenguaje natural, al cubrir datos tabulares y estructurados.
- Recuperacion con razonamiento intensivo: busqueda sobre corpus cientificos o tecnicos donde la consulta requiere inferencia para identificar pasajes relevantes (escenario evaluado en BRIGHT).
- Busqueda de noticias y documentacion legal o sanitaria: recuperacion semantica dentro de dominios regulados donde la precision en la localizacion de pasajes es critica.
- Ingenieria de re-ranking en dos etapas: uso como retriever en primera fase con ventana de hasta 32768 tokens para pasajes largos, combinado con re-rankers posteriores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| MTEB(Code, v1) | NDCG@10 medio | 77.18 | Segun la model card; no se detallan resultados por conjunto de datos |

No se han publicado resultados de benchmarks individualizados (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings) en la informacion disponible. La model card afirma que el modelo se situa en la frontera de Pareto de calidad de recuperacion frente a tamano, pero no incluye la curva ni las comparaciones numericas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en precision completa (~3.1 GB de repositorio en safetensors, probablemente bf16/fp16 para los ~1.54B parametros) se requieren aproximadamente 3-4 GB de VRAM, mas la memoria de activaciones segun la longitud de secuencia; con cuantizacion a 8 bits o 4 bits (si se dispone de ella; no documentada en la informacion proporcionada) el consumo bajaria a aproximadamente 2 GB o 1 GB respectivamente.
- GPU recomendadas: el modelo cabe en GPU consumer como RTX 3090, RTX 4090 o inferiores con suficiente VRAM (por ejemplo, RTX 3060 de 12 GB) para secuencias moderadas; para lotes grandes o secuencias de hasta 32768 tokens se recomienda A10G, L4, A100 o H100.
- Despliegue: al ser un modelo de embeddings con codigo personalizado, las opciones naturales son sentence-transformers con trust_remote_code=True, transformers con AutoTokenizer y AutoModel, y servidores compatibles con modelos de embeddings como TEI (Text Embeddings Inference) o vLLM/tgi solo si soportan modelos de embedding con pooling; llama.cpp u Ollama no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card enfatiza que el modelo busca reducir el coste de despliegue en escenarios RAG sensibles a latencia y recursos frente a modelos de 7B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| inf-retriever-v1-1.5b-pro | ~1.5B | 32768 tokens | Apache 2.0 | Hugging Face (infly) | 77.18 NDCG@10 medio en MTEB(Code, v1) |
| Modelos de recuperacion de 7B (mencionados genericamente en la model card) | ~7B | no disponible | no disponible | no disponible | La model card indica que el modelo 1.5B se acerca a su calidad con menor coste, sin cifras concretas |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | ~1.5B | 32768 tokens | Apache 2.0 | Hugging Face | Modelo generativo general; no optimizado como retriever |

No se dispone en la informacion proporcionada de una comparativa numerica con modelos de retrieval concretos, por lo que las alternativas se limitan a las referencias genericas mencionadas.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en sentido generativo (el modelo no produce texto), pero los embeddings pueden devolver pasajes semanticamente cercanos no relevantes; se recomienda validar con re-ranking o umbrales de similitud.
- Cobertura linguistica: el soporte declarado es ingles y chino; para los otros 13 idiomas solo hay "una cantidad pequena" de datos de QA, segun la model card, por lo que el rendimiento fuera de esos dos idiomas es incierto.
- El codigo personalizado (custom_code) exige trust_remote_code=True y transformers==4.51.0; versiones distintas de la libreria pueden presentar incompatibilidades.
- El formato de instruccion por consulta ("Instruct: ...\nQuery: ...") y el pooling del ultimo token condicionan el rendimiento; usos fuera de ese esquema (por ejemplo, media pooling) no estan garantizados.
- La longitud maxima de 32768 tokens puede provocar consumo elevado de memoria en inferencia con secuencias largas; el ejemplo de la model card sugiere reducir max_seq_length a 8192 si se requiere.
- Licencia Apache 2.0: permite uso comercial, pero obliga a conservar avisos de licencia y atribucion; el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0.
- La model card advierte de un prompt canonico usado en evaluacion; prompts de tarea distintos pueden degradar la calidad de recuperacion.
- No hay datos publicados de sesgos ni de rendimiento en idiomas distintos del ingles y el chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infly/inf-retriever-v1-1.5b-pro
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Trabajo y recursos sobre BRIGHT (recuperacion con razonamiento): https://brightbenchmark.github.io/
- Leaderboard MTEB (incluye MTEB(Code, v1)): https://huggingface.co/spaces/mteb/leaderboard
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
