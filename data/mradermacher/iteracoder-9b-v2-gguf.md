# mradermacher/IteraCoder-9B-v2-GGUF

## Resumen

IteraCoder-9B-v2-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-9B-v2, desarrollado por IteraCompute y convertida por mradermacher. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) orientado a generacion de codigo, uso de herramientas (tool calling) y flujos agente multi-paso, con soporte declarado de "adaptive thinking". Los tags de la model card apuntan a una base derivada de Qwen3.5, afinada mediante tecnicas como rsLoRA, LoRA+, ORPO, RLVR y GRPO sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO.

La relevancia de esta publicacion radica en que ofrece el modelo en cuantizaciones estaticas listas para consumir en entornos locales (llama.cpp, Ollama, motores GGUF), con un rango que va desde Q2_K (4,1 GB) hasta f16 (18,5 GB), lo que permite desplegarlo en GPUs de consumo. Ademas, incluye ficheros mmproj (multi-modal supplement), lo que sugiere capacidades de vision, aunque la model card no detalla el alcance de dichas capacidades. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base derivada de Qwen3.5, segun tags); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (ademas de mmproj Q8_0 y f16); variantes i1/imatrix en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base IteraCompute/IteraCoder-9B-v2 emplea una arquitectura tipo transformer con aproximadamente 9,2B de parametros, asociada a la familia Qwen3.5 segun los tags del repositorio. El proceso de ajuste combina tecnicas de adaptacion de bajo rango (rsLoRA, LoRA+), optimizacion por preferencias (ORPO), aprendizaje por refuerzo con verificacion (RLVR) y GRPO, segun los tags declarados. El dataset de entrenamiento citado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, aunque no se detalla su composicion, numero de tokens ni proporcion de datos de codigo frente a datos generales.

La model card no proporciona informacion sobre innovaciones tecnicas concretas (como decodificacion especulativa o atencion lineal), ni sobre el numero de tokens de entrenamiento, ni sobre el proceso de RLHF/DPO mas alla de las etiquetas mencionadas. El tag "adaptive-thinking" sugiere un modo de razonamiento adaptable, pero no se describe su funcionamiento. Los ficheros mmproj incluidos apuntan a soporte multimodal, sin especificacion adicional.

## Capacidades

- Generacion de codigo y asistencia de programacion (el modelo se presenta como "coding").
- Razonamiento y resolucion de problemas, con un posible modo "adaptive thinking" (etiquetas think) segun los tags.
- Tool calling / function calling y uso de herramientas ("tool-use").
- Soporte de agentes y razonamiento multi-paso ("agent").
- Capacidades multilingues limitadas a ingles y chino.
- Posible soporte multimodal (vision) por la presencia de ficheros mmproj, aunque no se detalla su alcance.
- Compatibilidad declarada con motores de inferencia vLLM y SGLang (tags), ademas de llama.cpp/Ollama por ser GGUF.
- Formato conversacional (tag "conversational").

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en ingles y chino, desplegado con llama.cpp u Ollama en una GPU de consumo gracias a las cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB), sin depender de APIs externas.
- Agentes autonomos con tool calling: los tags de agente y tool-use indican que puede encadenar llamadas a funciones y razonamiento multi-paso, adecuado para pipelines de automatizacion que invocan APIs o ejecutan acciones sobre repositorios.
- Integracion en pipelines de CI/CD para revision de codigo: con soporte declarado de vLLM y SGLang, puede servirse como endpoint compatible y usarse en tareas de analisis estatico asistido o generacion de tests.
- Chat conversacional multi-turno en ingles y chino: el tag "conversational" y la licencia Apache 2.0 lo hacen apto para asistentes de atencion al cliente en esos dos idiomas, siempre que se valide su calidad real.
- Prototipado de agentes de investigacion: el modo "adaptive thinking" (etiquetas think) permite separar razonamiento de respuesta final en tareas de analisis o planificacion.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (4,1 GB) y Q3_K_S (4,5 GB) permiten ejecucion en GPUs de gama media o incluso CPU, para pruebas y demos.
- Procesamiento de documentos con componente visual (si se confirma la funcionalidad multimodal): los ficheros mmproj permiten alimentar imagenes junto con texto, util en tareas de extraccion de informacion de capturas o diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV): Q2_K ~4,1 GB; Q3_K_S ~4,5 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB.
- GPU recomendadas: para Q4_K_M/Q5_K_M, GPUs consumer con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080); para Q8_0, GPUs de 12-16 GB (RTX 4080/4090); para f16, GPUs de datacenter como A100 40 GB o H100.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q6_K con GPUs de 8-12 GB; Q8_0 requiere al menos 12 GB; f16 no es practico en consumer.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base declara compatibilidad con vLLM y SGLang (para la version sin cuantizar en formato transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-v2-GGUF (este) | ~9,2B | No disponible | Apache 2.0 | GGUF | Enfoque en codigo, agentes y tool calling; en/zh |
| Qwen3.5 (base declarada) | No disponible | No disponible | No disponible | No disponible | Familia base segun tags; sin datos concretos en la informacion |
| Alternativas de ~9B en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos concretos de la misma categoria; los datos de rendimiento y contexto del modelo base no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad en codigo, matematicas o agentes.
- La longitud de contexto no esta especificada, lo que impide planificar tareas de contexto largo con seguridad.
- La model card no detalla sesgos conocidos ni tasas de alucinacion; en tareas de codigo y agentes el riesgo de generar APIs o llamadas inexistentes es relevante y debe validarse.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun las notas del propio repositorio; para produccion se recomienda Q4_K_M o superior.
- La funcionalidad multimodal (mmproj) no esta documentada en detalle; no asumir soporte de vision sin validacion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y los datos de entrenamiento podrian tener condiciones adicionales no reflejadas en la informacion disponible; conviene revisar el repositorio original de IteraCompute.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-9B-v2-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Variantes i1/imatrix: https://huggingface.co/mradermacher/IteraCoder-9B-v2-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#IteraCoder-9B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
