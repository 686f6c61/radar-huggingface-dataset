# mradermacher/ConTra-2B-GGUF

## Resumen

ConTra-2B-GGUF es la version cuantizada en formato GGUF del modelo ConTra-2B, desarrollado originalmente por JJHou1 y convertido a GGUF por mradermacher. Se trata de un modelo de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) disenado especificamente para tareas de recuperacion contextual, generacion de prefijos para RAG (retrieval-augmented generation), reranking y busqueda semantica. Su proposito principal es mejorar la precision en pipelines de recuperacion documental generando prefijos contextuales que enriquecen las consultas antes de la recuperacion.

El modelo esta orientado a un nicho tecnico concreto: la generacion de prefijos y el reranking dentro de sistemas de informacion y recuperacion aumentada. Esto lo hace relevante para desarrolladores que construyen pipelines RAG y necesitan un componente ligero (menos de 2B parametros) que pueda ejecutarse en hardware modesto. La disponibilidad de cuantizaciones GGUF desde Q2_K hasta f16 permite desplegarlo en GPUs de consumo e incluso en CPU.

La ficha se centra en la version GGUF distribuida por mradermacher, que facilita el despliegue con herramientas como llama.cpp u Ollama. El modelo base es JJHou1/ConTra-2B y la informacion disponible proviene de los metadatos del Hub y de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; no disponible) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo transformer de aproximadamente 1,88B de parametros. La model card referencia el articulo arXiv 2611.34366, que presumiblemente describe el metodo de generacion de prefijos contextuales para recuperacion, pero los detalles de arquitectura, datos de entrenamiento, numero de tokens y metodos de alineacion (RLHF/DPO) no estan disponibles en la informacion proporcionada.

El modelo esta especializado en generacion de prefijos y reranking para recuperacion documental. La presencia de archivos mmproj (multi-modal supplement) en el repositorio sugiere algun tipo de capacidad multimodal en el modelo base, aunque no se detalla su naturaleza ni el modulo de vision asociado. El cuantizador indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de prefijos contextuales para consultas en pipelines de recuperacion.
- Reranking de documentos recuperados.
- Busqueda semantica y recuperacion de informacion.
- Soporte para retrieval-augmented generation (RAG).
- Capacidad multimodal indicada por la presencia de archivos mmproj (detalles no disponibles).
- Etiquetado como "conversational" en los metadatos del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Generacion de prefijos para RAG: el modelo puede generar prefijos contextuales que se anaden a las consultas del usuario antes de la recuperacion documental, mejorando la relevancia de los documentos recuperados en pipelines de generacion aumentada.
- Reranking en motores de busqueda semantica: tras una primera fase de recuperacion, el modelo reordena los candidatos segun su relevancia respecto a la consulta, reduciendo falsos positivos antes de pasar los documentos al LLM generador.
- Sistemas de atencion al cliente con base documental: integrado en un pipeline RAG, ayuda a seleccionar los fragmentos de documentacion mas relevantes para responder consultas de usuarios con precision.
- Busqueda documental en entornos corporativos: para indexar y recuperar documentos internos, el modelo genera representaciones de prefijo que mejoran la coincidencia semantica en busquedas sobre grandes volumenes de texto.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF desde Q2_K (1,1 GB) hasta Q8_0 (2,1 GB), puede ejecutarse en GPUs de consumo o en CPU para prototipos y entornos con recursos limitados.
- Componente de pipelines de recuperacion en produccion: su tamano reducido (~1,88B) permite incluirlo como etapa intermedia en sistemas de recuperacion sin incrementar significativamente los costes de inferencia.
- Evaluacion y experimentacion en investigacion: util como modelo de referencia ligero para probar tecnicas de generacion de prefijos y reranking en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,1 GB; Q4_K_M ~1,4 GB; Q8_0 ~2,1 GB; f16 ~3,9 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ConTra-2B-GGUF | ~1,88B | No disponible | No disponible | GGUF | Especializado en prefijos y reranking para RAG |
| Modelos de reranking tipo BGE-reranker | No disponible | No disponible | No disponible | safetensors/GGUF | Categoria similar (reranking), datos no verificados en esta ficha |
| LLMs genericos de ~2B (p. ej. Qwen2-1.5B, Gemma-2B) | ~1,5-2B | Variable | Variable | safetensors/GGUF | Proposito general, no especializados en recuperacion |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; es imprescindible verificar la licencia del modelo base (JJHou1/ConTra-2B) antes de cualquier uso comercial.
- Solo soporta ingles segun los metadatos; no es adecuado para tareas multilingues.
- La longitud de contexto no esta documentada, lo que limita la planificacion de pipelines que requieran ventanas largas.
- Es un modelo especializado en recuperacion y generacion de prefijos; no debe esperarse un rendimiento de proposito general comparable a LLMs conversacionales.
- Riesgo de alucinacion en la generacion de prefijos: los prefijos generados pueden introducir sesgos o terminos no presentes en la consulta original.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de la recuperacion; se recomienda Q4_K_M o superior para produccion.
- No hay datos publicados de benchmarks que permitan validar su rendimiento frente a alternativas.
- El modelo base tiene capacidad multimodal indicada (mmproj), pero no se documenta su uso ni su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ConTra-2B-GGUF
- Modelo base: https://huggingface.co/JJHou1/ConTra-2B
- Articulo arXiv referenciado: https://arxiv.org/abs/2611.34366
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ConTra-2B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
