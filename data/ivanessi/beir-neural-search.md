# ivanessi/beir-neural-search

## Resumen

BEIR Neural Search es un conjunto de pesos publicado por el usuario ivanessi bajo el identificador `ivanessi/beir-neural-search`, orientado a busqueda neuronal y reranking sobre benchmarks del ecosistema BEIR. El repositorio contiene bloques de codificador de consultas (query encoder blocks) entrenados junto con una red residual de reranking, con semilla fija 42, y se distribuye acompanado de indices BGE y BM42 para los conjuntos SciFact, NFCorpus, FiQA, SciDocs y Quora.

El modelo esta pensado para integrarse en una aplicacion Gradio publicada por el mismo autor (Space `ivanessi/beir-neural-search`) y no como un modelo generativo generalista. Resuelve el problema de recuperacion de documentos relevantes y reordenacion de candidatos sobre corpus cientificos, financieros y de preguntas y respuestas, un caso habitual en sistemas RAG y motores de busqueda semantica.

Su relevancia actual es limitada pero especifica: es un artefacto experimental de reproduccion (seed 42) con 0 descargas y 0 likes, sin licencia declarada, sin idiomas declarados y sin resultados de evaluacion publicados en la informacion disponible. El tamano del repositorio es de 2,2 GB, lo que sugiere Inclusion de pesos de encoder y red de reranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de transformador (bloques de query encoder) mas red residual de reranking; no se especifica la topologia exacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no declarados en la model card ni en los tags) |
| Licencia | no disponible (la model card remite a las licencias de los datasets BEIR) |
| Formato de pesos | pesos PyTorch (library_name: pytorch); tamano del repo 2,2 GB |

## Arquitectura y entrenamiento

La model card describe el artefacto como un conjunto de "query encoder blocks" junto con una "residual reranking network", entrenados con semilla 42. No se detalla el numero de capas, dimensiones ocultas, funcion de perdida ni el esquema de entrenamiento (contrastivo, distilled o supervisado). Tampoco se indica si se parte de un modelo base preexistente o de una inicializacion desde cero, aunque la nota "base models are retrieved separately" sugiere que los modelos base no se incluyen en el repositorio y deben obtenerse por separado.

El entrenamiento se asocia a cinco conjuntos del benchmark BEIR: SciFact, NFCorpus, FiQA, SciDocs y Quora. El autor menciona indices BGE y BM42, lo que implica una etapa de indexacion previa con esos metodos y un pipeline de recuperacion en dos fases: recuperacion de candidatos con los indices y reranking posterior con la red residual. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Recuperacion de informacion y busqueda semantica sobre corpus de BEIR (SciFact, NFCorpus, FiQA, SciDocs, Quora).
- Codificacion de consultas (query encoding) para generar representaciones vectoriales.
- Reranking de candidatos mediante una red residual que reordena resultados recuperados por indices BGE o BM42.
- Integracion con una aplicacion Gradio de demostracion.
- Uso de pesos en PyTorch dentro de pipelines personalizados de information retrieval.
- Soporte de tool calling: no disponible / no declarado.
- Soporte de agentes y razonamiento multi-paso: no disponible / no declarado.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Generacion de texto, codigo, matematicas, vision o audio: no declaradas; el artefacto se orienta a tareas de recuperacion.

## Casos de uso

- Busqueda semantica sobre literatura cientifica: usando los indices para SciFact y SciDocs se puede recuperar evidencia clinica o articulos academicos relevantes para una consulta y refinar el orden con la red residual.
- Busqueda en dominios financieros: NFCorpus y FiQA permiten construir un motor de consulta sobre documentos financieros y preguntas de opinion en finanzas, con recuperacion de candidatos seguida de reranking.
- RAG en asistencia interna: el modelo puede actuar como recuperador para un pipeline de generacion aumentada, entregando pasajes reordenados a un LLM que redacte la respuesta final.
- Deteccion de duplicados y preguntas similares: sobre el corpus de Quora, el codificador de consultas permite agrupar o emparejar preguntas semanticamente equivalentes.
- Evaluacion reproducible de recuperadores: al ser un entrenamiento con semilla 42 sobre conjuntos BEIR, sirve como linea base controlada para comparar estrategias de indexacion (BGE frente a BM42).
- Prototipado en demo interactiva: la integracion con el Space de Gradio permite probar consultas sobre los corpus sin levantar infraestructura propia.
- Re-ranking de resultados de motores lexicos: la red residual puede aplicarse sobre salidas de un retriever BM25 o BM42 para mejorar la precision en las primeras posiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de nDCG, recall, MRR ni comparativas sobre los conjuntos BEIR citados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 2,2 GB en pesos PyTorch sin cuantizar, por lo que el requisito minimo de memoria se situa en torno a esos 2,2 GB si se cargan todos los tensores en memoria (estimacion aproximada, no confirmada por el autor).
- GPU recomendadas: no especificadas. Un artefacto de ~2,2 GB cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 si la arquitectura real no es mayor de lo que sugiere el tamano.
- Cabe en consumer GPU: probablemente si, en tarjetas con 4-8 GB de VRAM o mas, pero no esta verificado.
- Opciones de despliegue: el autor solo indica uso con PyTorch y con una aplicacion Gradio. No se mencionan vLLM, llama.cpp, Ollama ni TGI; para un modelo de recuperacion no generativo estos son normalmente innecesarios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ivanessi/beir-neural-search | no disponible (repo 2,2 GB) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas, 0 likes |
| Modelos base BEIR (p. ej. checkpoints de sentence-transformers sobre BEIR) | no disponible en esta ficha | no disponible | no disponible en esta ficha | segun el modelo base | ampliamente disponibles |
| Indices BGE / BM42 | no aplica (metodos de indexacion) | no disponible | no disponible en esta ficha | no disponible | disponibles por separado segun el autor |

No se dispone de datos suficientes para una comparativa cuantitativa; el autor indica que los modelos base se obtienen por separado y no los nombra.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial; la model card solo remite a las licencias y terminos de los datasets BEIR, lo que no cubre los pesos entrenados.
- Idiomas no declarados: se desconoce si el entrenamiento cubre solo ingles u otros idiomas, pese a que los conjuntos BEIR citados son mayoritariamente en ingles.
- Ausencia total de evaluacion: sin metricas publicadas no se puede confirmar la calidad de la recuperacion ni del reranking.
- Repositorio sin traccion: 0 descargas y 0 likes, sin pipeline declarado, lo que reduce la confianza en el mantenimiento y en la reproducibilidad externa.
- Dependencia de artefactos externos: los textos de corpus y los modelos base no estan incluidos y deben obtenerse por separado, con el riesgo de desalineacion de versiones.
- Riesgo de alucinacion: no aplica directamente al componente de recuperacion, pero cualquier generacion posterior en un pipeline RAG depende de otros modelos.
- Uso en produccion: no se documentan arquitectura exacta, requisitos de hardware ni latencia, por lo que no es un artefacto listo para produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/ivanessi/beir-neural-search
- Aplicacion Gradio: https://huggingface.co/spaces/ivanessi/beir-neural-search
- Repositorio BEIR: https://github.com/beir-cellar/beir
