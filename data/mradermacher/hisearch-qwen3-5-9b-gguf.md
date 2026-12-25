# mradermacher/HiSearch-Qwen3.5-9B-GGUF

## Resumen

HiSearch-Qwen3.5-9B-GGUF es la version cuantizada en formato GGUF del modelo HiSearch-Qwen3.5-9B, desarrollado por el usuario guosss y cuantizado por mradermacher. Se trata de un modelo de 8.953.803.264 parametros (aproximadamente 9B) afinado mediante aprendizaje por refuerzo para tareas de recuperacion de informacion (retrieval) y respuesta a preguntas (question-answering), construido sobre la base de Qwen3.5. El modelo esta orientado al idioma ingles y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que ofrece versiones GGUF listas para usar en entornos de inferencia local (llama.cpp, Ollama y compatibles), lo que facilita el despliegue del modelo sin necesidad de infraestructura de GPU de gran escala. El repositorio incluye cuantizaciones desde Q2_K (4,0 GB) hasta f16 (18,0 GB), ademas de ficheros mmproj para el componente multimodal.

El pipeline declarado en el Hub es question-answering y los tags incluyen reinforcement-learning, retrieval y conversational, lo que indica un enfoque especifico hacia flujos de busqueda y consulta conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 (componente multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde el modelo base en transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que deriva de Qwen3.5 y que se distribuye en formato GGUF cuantizado. Los metadatos indican que el modelo fue afinado mediante aprendizaje por refuerzo (tag reinforcement-learning) sobre el conjunto de datos guosss/HiSearch-Data, con el objetivo especifico de tareas de retrieval y question-answering.

El proceso de cuantizacion fue realizado por mradermacher con quantize_version 2 y output_tensor_quantised 1, convirtiendo desde el formato de transformers del modelo guosss/HiSearch-Qwen3.5-9B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO mas alla de la mencion generica al aprendizaje por refuerzo.

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles.
- Recuperacion de informacion (retrieval) como tarea principal, segun los tags del modelo.
- Conversacion multi-turno (tag conversational).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (multi-modal supplement), lo que indica soporte para entradas multimodales, aunque no se detalla el tipo concreto (vision, audio, etc.).
- Afinado especifico mediante aprendizaje por refuerzo para tareas de busqueda y consulta.

## Casos de uso

- Sistemas de busqueda y recuperacion documental: el modelo puede utilizarse como componente de reranking o generacion de respuestas sobre documentos recuperados, aprovechando su afinado especifico en retrieval.
- Asistentes de pregunta-respuesta sobre bases de conocimiento: integrado en pipelines RAG (Retrieval-Augmented Generation) para generar respuestas a partir de fragmentos recuperados.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (5,5-5,8 GB) permiten ejecutar el modelo en GPUs de consumo con 8 GB de VRAM o en CPU mediante llama.cpp.
- Chat conversacional en ingles: el tag conversational y el pipeline question-answering lo hacen adecuado para interfaces de dialogo tecnico en ingles.
- Prototipado rapido de aplicaciones de IA: la disponibilidad de multiples cuantizaciones (desde 4,0 GB en Q2_K) facilita pruebas en entornos con recursos limitados.
- Integracion en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0, puede incorporarse en productos comerciales sin restricciones copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: aproximadamente 4,0 GB (Q2_K), 5,5-5,8 GB (Q4_K_S / Q4_K_M), 7,5 GB (Q6_K), 9,6 GB (Q8_0) y 18,0 GB (f16), mas el fichero mmproj (0,7-1,0 GB) si se usa el componente multimodal.
- GPU recomendadas: no especificadas en la informacion; por tamano, las cuantizaciones Q4 caben en GPUs de consumo como RTX 3060/4060 (8 GB) o superiores; Q8_0 requiere 12 GB o mas; f16 requiere 24 GB o mas (RTX 3090/4090, A100, H100).
- Cabe en GPU de consumo: si, en las cuantizaciones Q2 a Q5 con GPUs de 8 GB o mas; Q6 y Q8 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base en transformers es compatible con vLLM/TGI (no confirmado en la informacion proporcionada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables explicitamente citados en la informacion proporcionada. Como referencia estructural, el modelo comparte base con Qwen3.5-9B y se distribuye en GGUF bajo Apache 2.0, pero no se han facilitado metricas que permitan una comparacion cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HiSearch-Qwen3.5-9B-GGUF | ~9B | no disponible | Apache 2.0 | GGUF | Afinado RL para retrieval/QA |
| guosss/HiSearch-Qwen3.5-9B | ~9B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar |
| Alternativas de 9B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta declarado unicamente para ingles (tag language: en); el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se ha publicado informacion sobre sesgos conocidos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de QA y RAG existe riesgo de respuestas no fundamentadas en las fuentes.
- Contexto: la longitud de contexto no esta especificada en la informacion disponible, lo que impide valorar su idoneidad para documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5 subyacente.
- Advertencia de cuantizacion: las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun las notas del autor; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene un tamano de 83,5 GB por incluir todas las variantes; la descarga selectiva de un unico fichero GGUF es necesaria para un uso practico.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/HiSearch-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/guosss/HiSearch-Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/guosss/HiSearch-Data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#HiSearch-Qwen3.5-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
