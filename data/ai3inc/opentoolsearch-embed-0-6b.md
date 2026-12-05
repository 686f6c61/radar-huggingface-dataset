# ai3inc/opentoolsearch-embed-0.6b

## Resumen

OpenToolSearch Embed 0.6B es un modelo de embeddings de texto desarrollado por AI3 Inc. específicamente ajustado para la recuperación de herramientas (tool retrieval) en sistemas de agentes. Parte del modelo base Qwen/Qwen3-Embedding-0.6B y resuelve un problema concreto: cuando un agente dispone de cientos o miles de definiciones de herramientas (declaraciones de funciones, herramientas MCP), incluirlas todas en el prompt consume tokens y degrada la calidad de selección. Este modelo actúa como primera etapa de un pipeline de búsqueda: embebe cada herramienta una sola vez, embebe cada petición y entrega las 25 herramientas más cercanas al reranker.

El modelo forma parte del sistema OpenToolSearch, compuesto por dos modelos de 0.6B con licencia Apache-2.0: este embedder y el reranker ai3inc/opentoolsearch-rerank-0.6b. La propuesta es una alternativa abierta y autoalojable a las funciones de búsqueda de herramientas que ofrecen APIs propietarias, con la ventaja de que la biblioteca de herramientas nunca sale de las máquinas del usuario.

Técnicamente es un transformer de 595.776.512 parámetros en bfloat16 (1,2 GB), que genera vectores de 1.024 dimensiones con pooling de último token y normalización L2. Soporta hasta 512 tokens por definición de herramienta y está entrenado principalmente en inglés, con pruebas adicionales sobre peticiones en coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), sentence-transformers con pooling de último token y normalización L2 |
| Parámetros totales | 595.776.512 (0,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens por definición de herramienta |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (principal); coreano evaluado parcialmente; otros idiomas no evaluados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-Embedding-0.6B, un transformer encoder de 0,6B parámetros, y se ajusta mediante fine-tuning para la tarea específica de recuperación de herramientas. La salida es un vector de 1.024 dimensiones obtenido por pooling del último token y normalización L2, formato estándar en la librería sentence-transformers. El modelo está diseñado como primera etapa de un pipeline de dos fases: recuperación densa de candidatos seguida de reranking.

El entrenamiento se centró en inglés, con definiciones de herramienta de hasta 512 tokens. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal no reside en la arquitectura sino en el propósito: separar la biblioteca de herramientas del prompt del agente y resolver la selección mediante búsqueda semántica en dos etapas, reduciendo coste en tokens y mejorando la precisión de selección.

## Capacidades

- Generación de embeddings de texto para definiciones de herramientas y peticiones de usuario.
- Recuperación semántica de herramientas relevantes (tool search / tool retrieval) mediante similitud vectorial.
- Integración en pipelines de function calling y agentes basados en MCP (Model Context Protocol).
- Primera etapa de un pipeline de dos fases junto al reranker OpenToolSearch.
- Capacidad de identificar hasta el 98% de las herramientas etiquetadas en el top 25 en su conjunto de evaluación propio.
- Soporte multilingüe limitado: entrenado en inglés, con pruebas sobre peticiones en coreano contra descripciones de herramientas en inglés (pérdida de 0,8 puntos en su conjunto propio).
- No genera texto ni razona: es exclusivamente un modelo de extracción de features (embeddings).

## Casos de uso

- Búsqueda de herramientas en agentes con bibliotecas grandes: con cientos o miles de definiciones de funciones o herramientas MCP, el modelo embebe cada herramienta una vez y recupera las 25 más relevantes por petición, evitando inyectar toda la biblioteca en el prompt y reduciendo el consumo de tokens.
- Enrutamiento de peticiones a APIs: en un sistema con múltiples endpoints o funciones expuestas, el embedder selecciona los candidatos adecuados antes de que un LLM decida la llamada concreta, mejorando la precisión de selección.
- Primera etapa de un pipeline de reranking: combinado con ai3inc/opentoolsearch-rerank-0.6b, alcanza 70,8 nDCG@10 en el benchmark público ToolRet con solo 1,2B parámetros totales y un coste estimado de 0,19 dólares por cada 1.000 búsquedas en una GPU B300.
- Agentes autoalojados con requisitos de privacidad: al ejecutarse en infraestructura propia, la biblioteca de herramientas y las peticiones no salen de las máquinas del usuario, adecuado para entornos con datos sensibles.
- Indexación offline de catálogos de herramientas: el embedding de cada herramienta se calcula una sola vez y se almacena en un índice vectorial, de modo que las búsquedas posteriores solo requieren embeber la petición (16 ms por petición, 2 ms en lotes de 8).
- Sistemas de agentes de alto throughput: con una latencia mediana de 66 ms por búsqueda en el par completo y 37.000 búsquedas por hora a plena capacidad, es viable para servicios con volumen elevado.
- Filtrado previo en asistentes de desarrollo: dado un catálogo de herramientas de integración (CI/CD, monitorización, bases de datos), recuperar las relevantes para una tarea descrita en lenguaje natural antes de la ejecución.

## Benchmarks y rendimiento

Resultados en nDCG@10 según la model card. ToolRet es un benchmark público de 769 preguntas; OTS-MCP-1k es un conjunto propio de 1.000 herramientas MCP y 200 peticiones; la columna coreana usa las mismas peticiones con herramientas en inglés.

| Sistema | Tipo | ToolRet (público) | OTS-MCP-1k (propio) | En coreano | Coste / 1.000 búsquedas | Latencia mediana |
|---|---|---|---|---|---|---|
| Gemini tool search (gemini-4-hydrogen) | hosted | 73,5 | 88,3 | 83,8 | 30 $ | 10,0 s |
| Tool-DE (4B + 4B) | pesos abiertos | 72,0 | 91,4 | 89,5 | 0,29 $ | 0,15 s |
| OpenToolSearch (callbus-emb-8b 7,6B + Rerank-0.6B) | pesos abiertos | 71,8 | 89,4 | 89,0 | 0,20 $ | 0,10 s |
| OpenToolSearch (Embed-0.6B + Tool-Rank-4B = 4,6B) | pesos abiertos | 71,8 | 90,8 | 90,8 | 0,49 $ | 0,25 s |
| OpenToolSearch (Embed-0.6B + Rerank-0.6B = 1,2B) | pesos abiertos, este repo | 70,8 | 89,0 | 88,2 | 0,19 $ | 0,10 s |
| Gemini tool search (gemini-3.8-flash) | hosted | 70,6 | 85,6 | 79,0 | 17 $ | 9,95 s |
| callbus-emb-8b (8B, solo embedding) | pesos abiertos | 68,6 | 86,6 | 84,2 | 0,04 $ | 0,02 s |
| OpenAI tool search (gpt-6.2-sol) | hosted | 66,6 | 82,4 | 81,1 | 34 $ | 3,43 s |
| OpenAI tool search (gpt-6-luna) | hosted | 65,5 | 88,2 | 85,5 | 0,35 $ | 3,15 s |
| Claude tool search (Opus 5.5 max effort) | hosted | 60,1 | 61,8 | 58,9 | 62 $ | 11,8 s |
| Claude tool search (Haiku 5.5) | hosted | 53,3 | 57,1 | 56,5 | 0,52 $ | 2,53 s |

Rendimiento del embedder como primera etapa aislada, comparado con su modelo base:

| Primera etapa | Solo (público / propio / coreano) | + reranker OpenToolSearch | Ganancia | Todas las herramientas etiquetadas en el top 25 |
|---|---|---|---|---|
| OpenToolSearch-Embed-0.6B | 66,0 / 85,9 / 80,4 | 70,8 / 89,0 / 88,2 | +4,8 / +3,1 / +7,7 | 83% / 98% / 9X |
| Qwen3-Embedding-0.6B (base) | 63,6 / 83,6 / 79,0 | 70,6 (público) | — | 96% (propio) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16; en torno a 0,6-0,7 GB en cuantización de 8 bits y 0,3-0,4 GB en 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bfloat16. Para el par completo con el reranker, 2,4 GB en bfloat16.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100, B300). Los costes de la model card se calculan sobre una B300.
- Opciones de despliegue: compatible con text-embeddings-inference (tag endpoints_compatible), sentence-transformers, y por tanto integrable en vLLM (modo embedding), Ollama o llama.cpp si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: 16 ms por petición embebida de forma individual, 2 ms por petición en lotes de 8. El par completo responde con mediana de 66 ms y 37.000 búsquedas por hora a plena capacidad en una B300.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto por herramienta | ToolRet (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenToolSearch Embed 0.6B | 0,6B | 512 tokens | 66,0 (solo) / 70,8 (con reranker) | Apache-2.0 | Pesos abiertos en HF |
| Qwen3-Embedding-0.6B (base) | 0,6B | 512 tokens | 63,6 (solo) / 70,6 (con reranker) | Apache-2.0 | Pesos abiertos en HF |
| Nemotron-3-Embed-1B | 1,14B | No disponible | 70,4 (con reranker) | No disponible | Pesos abiertos |
| callbus-emb-8b | 7,6B | No disponible | 68,6 (solo) / 71,8 (con reranker) | No disponible | Pesos abiertos |
| Tool-Embed-4B | 4,0B | No disponible | 67,3 (solo) / 71,0 (con reranker) | No disponible | Pesos abiertos |

El modelo ofrece un rendimiento cercano al de embedders de 4-8B con una fracción de los parámetros, a costa de requerir el reranker para igualar a los mejores sistemas.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto, no razona y no puede usarse como LLM.
- Entrenado principalmente en inglés: las peticiones en otros idiomas distintos del coreano no han sido evaluadas y pueden degradar la recuperación.
- La ventana de 512 tokens por definición de herramienta limita la indexación de herramientas con descripciones muy extensas; las definiciones más largas deben truncarse o resumirse.
- El conjunto de evaluación propio (OTS-MCP-1k) lo construyó el propio autor, por lo que debe ponderarse menos que el benchmark público ToolRet.
- El rendimiento como primera etapa aislada es modesto (66,0 en ToolRet): el sistema está diseñado para funcionar junto al reranker, no de forma independiente.
- Riesgo de recuperación incompleta: aunque el 98% de las herramientas etiquetadas aparecen en el top 25 en el conjunto propio, un 2% de peticiones no recupera todas las herramientas correctas en la primera etapa.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar los términos del modelo base Qwen3-Embedding-0.6B.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica directamente al ser un embedder) ni comportamiento en dominios muy especializados.
- El repositorio tiene un volumen de descargas bajo (156) y un solo like en el momento de la consulta: ecosistema de validación todavía reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai3inc/opentoolsearch-embed-0.6b
- Reranker complementario: https://huggingface.co/ai3inc/opentoolsearch-rerank-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio del proyecto (imágenes de benchmarks): https://github.com/ai3inc/opentoolsearch
