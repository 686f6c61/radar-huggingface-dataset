# arsentev-ai/arslegal-india

## Resumen

arslegal-india es un modelo de embeddings juridicos para derecho indio, publicado en Hugging Face por el autor arsentev-ai y presentado en la model card como un entrenamiento desde cero sobre un archivo de 19,5 millones de sentencias de tribunales indios. Su proposito concreto es la recuperacion de precedentes: dada una sentencia o consulta, encontrar las decisiones del Tribunal Supremo de la India que deberia citar, una tarea de recuperacion de informacion dentro del pipeline `sentence-similarity` de `sentence-transformers`.

El modelo parte de una arquitectura ModernBERT con 149.014.272 parametros totales, produce vectores de 768 dimensiones y admite hasta 8.192 tokens de contexto, sin prefijos de consulta o documento. Segun la model card, esta pensado como alternativa a InLegalBERT y como modelo de proposito especifico con vocabulario juridico propio ("appellant", "IPC", "SCC"), y se distribuye bajo una licencia comunitaria propia que lo hace gratuito para investigadores, abogados, estudiantes y empresas con ingresos inferiores a un millon de dolares.

Su relevancia actual reside en que, segun los datos declarados por el autor, supera a modelos generalistas mucho mayores en la tarea para la que fue construido: R@10 de 0,647 frente a 0,178 de BM25 y 0,162 de Qwen3-Embedding-0.6B, con apenas 150 millones de parametros y capacidad declarada de ejecutarse en CPU de portatil. Todos los resultados son no verificados y proceden de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador transformer, segun los tags y la model card) |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (maximo declarado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tamano del repo es de 0,6 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | arslegal-india-community-license (etiqueta `license: other`) |
| Formato de pesos | safetensors |
| Dimension de los embeddings | 768 |
| Prefijos requeridos | ninguno |
| Pipeline | sentence-similarity / feature-extraction |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo se entrena desde cero sobre un archivo de 19,5 millones de sentencias de tribunales indios, con un vocabulario juridico propio, y que la arquitectura base es ModernBERT. El resultado es un codificador que genera un vector de 768 dimensiones por texto, con una ventana maxima de 8.192 tokens y sin necesidad de prefijos de tarea. No se detalla en la informacion disponible la composicion exacta del corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron fases de ajuste con datos etiquetados, DPO o similares.

La tarea de entrenamiento es la recuperacion de precedentes: localizar las decisiones del Tribunal Supremo de la India que una sentencia cita. El autor declara que la evaluacion se hizo con 2.000 decisiones retenidas a las que se eliminaron las citas del texto, usando 38.383 decisiones del Tribunal Supremo como candidatos, y que esas mismas 2.000 consultas se emplearon para seleccionar el checkpoint publicado. No consta informacion sobre tecnicas como decodificacion especulativa, atencion lineal u otras innovaciones adicionales.

## Capacidades

- Generacion de embeddings de texto juridico (768 dimensiones) para similitud semantica y extraccion de caracteristicas.
- Recuperacion de precedentes y busqueda de jurisprudencia del Tribunal Supremo de la India.
- Recuperacion de estatutos y disposiciones legales (evaluado en IL-PCSR statutes).
- Busqueda semantica en ingles juridico indio, con manejo de terminologia especializada como "appellant", "IPC" o "SCC".
- Ventana de 8.192 tokens, adecuada para textos largos de sentencias y contratos.
- Integracion directa con `sentence-transformers` y con Text Embeddings Inference (`text-embeddings-inference` figura entre los tags; endpoints compatibles).
- No es un modelo generativo: no realiza razonamiento, tool calling, agentes, vision ni audio. Su salida son vectores.

## Casos de uso

- Recuperacion de precedentes en investigacion juridica: dada la descripcion de un caso, el modelo devuelve en el top 10 las sentencias del Tribunal Supremo potencialmente citables. Segun los datos del autor, coloca correctamente el 64,7 % de las citas en el top 10, frente al 17,8 % de BM25, lo que reduce el trabajo manual de revision.
- Construccion de un motor de busqueda semantica de jurisprudencia: indexar un corpus de sentencias con los embeddings de 768 dimensiones y consultar en lenguaje natural. La ventana de 8.192 tokens permite indexar sentencias completas o secciones extensas sin troceado agresivo.
- Asistencia a abogados litigantes: generar la lista de sentencias candidatas a citar en un escrito antes de que el abogado decida cuales son relevantes, tal como describe el autor en la seccion "Why I built it".
- Recuperacion de estatutos dentro de flujos de investigacion legal: el modelo se evaluo tambien en recuperacion de disposiciones legales (IL-PCSR statutes), por lo que puede usarse para localizar articulos aplicables a los hechos de un caso.
- Sistemas RAG sobre normativa indi­a: usar el modelo como retriever en un pipeline de generacion aumentada, donde un LLM genera la respuesta a partir de las sentencias recuperadas por este encoder, separando la recuperacion del modelo generativo.
- Clasificacion y agrupamiento de documentos legales: los vectores resultantes permiten agrupar sentencias por materia (cheques sin fondos, homicidio, expropiacion, como en los ejemplos de la model card) y detectar duplicados o casos analogos.
- Despliegue en entornos con recursos limitados: con 150 millones de parametros y ejecucion declarada en CPU de portatil, es adecuado para despachos o equipos de investigacion sin GPU dedicada que necesiten busqueda semantica local.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor y estan marcados como no verificados (`verified: false` en el model-index).

Tarea: recuperacion de precedentes sobre 2.000 decisiones retenidas y 38.383 candidatos del Tribunal Supremo de la India (tabla completa publicada por el autor):

| Modelo | R@10 | R@100 | MRR@10 |
|---|---|---|---|
| arslegal-india | 0,647 | 0,788 | 0,638 |
| BM25 | 0,178 | 0,386 | 0,117 |
| Qwen3-Embedding-0.6B | 0,162 | 0,414 | 0,125 |
| bge-m3 | 0,124 | 0,293 | 0,094 |
| multilingual-e5-large | 0,074 | 0,193 | 0,064 |
| nyaya-embed-v1 (derecho indio) | 0,054 | 0,176 | 0,049 |
| InLegalBERT (derecho indio) | 0,013 | 0,043 | 0,011 |

El autor advierte que la tarea es aquella para la que el modelo fue entrenado y que los demas modelos se usaron tal como se publicaron, por lo que la diferencia debe leerse como lo que aporta el entrenamiento especifico para la tarea. Ademas, las mismas 2.000 consultas se usaron para seleccionar el checkpoint, lo que introduce un posible sesgo de seleccion.

Benchmarks externos (Exploration-Lab/IL-TUR), datos del model-index:

| Conjunto de evaluacion | Tarea | R@10 | MAP |
|---|---|---|---|
| IL-PCR (test) | Recuperacion de precedentes | 0,3501 | 0,2865 |
| IL-PCSR precedents (test) | Recuperacion de precedentes | 0,2951 | 0,1516 |
| IL-PCSR statutes (test) | Recuperacion de estatutos | 0,2345 | 0,1592 |

La model card afirma que el modelo esta por delante de InLegalBERT y nyaya-embed-v1 en los tres benchmarks publicados (IL-PCR, IL-PCSR precedentes y statutes). No se incluyen resultados de MMLU, HumanEval, GSM8K ni de conocimiento general, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- Inferencia en CPU: la model card declara que con 150 millones de parametros el modelo se ejecuta en la CPU de un portatil. Con arquitectura ModernBERT y 149.014.272 parametros, el peso en safetensors de 32 bits ronda los 0,6 GB (tamano del repositorio confirmado), carga asequible en memoria RAM convencional.
- VRAM estimada para GPU: no disponible de forma explicita. Por tamano de pesos, la inferencia en FP32 requiere en torno a 1 GB de VRAM una vez cargado el modelo; con FP16/BF16 seria aproximadamente la mitad. No se publican cifras de cuantizacion ni de memoria pico con lotes grandes.
- GPU recomendadas: al ser un codificador de 150 millones de parametros, cualquier GPU consumer moderna (por ejemplo, RTX 4090 o inferiores) o GPU de datacenter (A100, H100) es sobrada para este modelo; no se publican recomendaciones especificas del autor.
- Cabe sin problema en GPU consumer: si, por tamano, aunque no hay cifras de VRAM publicadas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` aparecen en el modelo), y en general cualquier servidor compatible con endpoints de embeddings. No se mencionan GGUF, llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponible. No se publican mediciones de latencia ni de documentos procesados por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@10 (precedentes, prueba del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arslegal-india | 149.014.272 | 8.192 tokens | 0,647 | arslegal-india-community-license (gratis bajo 1 M USD de ingresos) | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6B (segun la model card, ~4x este modelo) | no disponible | 0,162 | no disponible en la informacion | Hugging Face |
| bge-m3 | no disponible | no disponible | 0,124 | no disponible en la informacion | Hugging Face |
| InLegalBERT | no disponible | no disponible | 0,013 | no disponible en la informacion | Hugging Face |
| nyaya-embed-v1 | no disponible | no disponible | 0,054 | no disponible en la informacion | Hugging Face |
| BM25 (referencia no neuronal) | no aplica | no aplica | 0,178 | no aplica | ampliamente disponible |

Nota: los R@10 de Qwen3-Embedding-0.6B, bge-m3, InLegalBERT y nyaya-embed-v1 proceden de la tabla publicada por el autor de arslegal-india, que indica que se usaron tal como se publicaron. Las cifras de parametros y contexto de los demas modelos no figuran en la informacion proporcionada y se marcan como no disponibles. En benchmarks externos (IL-PCR, IL-PCSR) la model card afirma superioridad frente a InLegalBERT y nyaya-embed-v1, sin publicar la tabla comparativa concreta.

## Limitaciones y advertencias

- Todos los benchmarks son autodeclarados y no verificados (`verified: false`). No hay evaluacion independiente publicada en la informacion disponible.
- Los 2.000 ejemplos retenidos se usaron tambien para elegir el checkpoint, por lo que los resultados de la tabla principal pueden estar optimistamente sesgados.
- El modelo solo soporta ingles (idioma declarado: `en`), aunque el corpus sea de derecho indio. No hay garantia de rendimiento en hindi u otras lenguas de la India.
- El rendimiento en benchmarks externos es notablemente inferior al de la prueba propia: R@10 de 0,3501 en IL-PCR y 0,2951 en IL-PCSR precedentes, frente a 0,647 en el conjunto del autor. En recuperacion de estatutos IL-PCSR, R@10 de 0,2345, lo que indica margen claro de mejora en ese caso.
- La licencia es comunitaria (`arslegal-india-community-license`, etiqueta `license: other`): gratuita para investigadores, abogados, estudiantes y empresas con ingresos inferiores a 1 millon de USD segun la model card. Para empresas por encima de ese umbral las condiciones no estan detalladas en la informacion disponible y deben revisarse en el archivo LICENSE.
- Como modelo de embeddings, no genera texto ni razona: no debe usarse como sustituto de un LLM para redactar escritos ni como fuente de consejo legal. El autor indica explicitamente que la decision final corresponde a un abogado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si riesgo de falsos positivos en la recuperacion: el 35 % de las citas correctas quedan fuera del top 10 en la prueba del autor, por lo que no debe usarse como filtro excluyente.
- Los textos de la demo de la model card son inventados; no hay un corpus de ejemplo publico con licencia identificada en la informacion disponible.
- El modelo es muy reciente (repositorio de diciembre de 2026), con 57 descargas y 0 likes en el momento de la consulta: ecosistema de uso y validacion aun inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/arslegal-india
- Repositorio GitHub: https://github.com/arsentev-ai/arslegal-india
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25567509
- Web del autor: https://arsentev.ai
- Qwen3-Embedding-0.6B (comparativa): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- bge-m3 (comparativa): https://huggingface.co/BAAI/bge-m3
- multilingual-e5-large (comparativa): https://huggingface.co/intfloat/multilingual-e5-large
- nyaya-embed-v1 (comparativa, derecho indio): https://huggingface.co/NyayaLabs98/nyaya-embed-v1
- InLegalBERT (comparativa, derecho indio): https://huggingface.co/law-ai/InLegalBERT
- IL-TUR (Exploration-Lab): https://huggingface.co/Exploration-Lab
- IL-PCSR (Exploration-Lab): https://huggingface.co/Exploration-Lab/IL-PCSR
