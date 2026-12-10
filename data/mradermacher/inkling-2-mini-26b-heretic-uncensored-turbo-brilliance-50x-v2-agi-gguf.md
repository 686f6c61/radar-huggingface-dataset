# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un modelo de lenguaje de tipo mixture of experts (MoE) con 26.070.385.152 parametros totales, publicado en formato GGUF por el usuario mradermacher. Se trata de una cuantizacion estatica del modelo base DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X, un fine-tuning "abliterated" y sin censura orientado a razonamiento, generacion de codigo y escritura creativa. El autor original (DavidAU) lo presenta como un modelo con 27 modos de razonamiento, 27 modos de instruccion y un conjunto de "AI Constructs" especializados.

El modelo resuelve el problema de disponer de un LLM local sin las restricciones de alineamiento habituales, con enfasis en usos creativos (ficcion, roleplay, generacion literaria) y en tareas de razonamiento con etiquetas think. La publicacion de mradermacher aporta el ecosistema de cuantizaciones GGUF (Q2_K a Q8_0, IQ4_XS) y un proyector multimodal mmproj, lo que permite ejecutarlo en llama.cpp y herramientas compatibles sin necesidad de GPU de datacenter.

Su relevancia actual reside en la combinacion de tamano contenido (26B totales, con activacion MoE reducida), licencia Apache 2.0 y disponibilidad de cuantizaciones de 11 a 28 GB, lo que lo hace desplegable en hardware de consumo. No obstante, la model card es escasa en datos tecnicos verificables (contexto, composicion del dataset, benchmarks), por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer; etiquetado como "moe" en la model card |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16; versiones imatrix en repo i1 |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en bfloat16 |

## Arquitectura y entrenamiento

La model card identifica el modelo como mixture of experts, pero no detalla el numero de expertos, la topologia de enrutamiento ni el numero de parametros activos por token. El modelo base del que deriva (DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X) es un fine-tuning sobre un modelo previo, con tecnicas de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para retirar el alineamiento de seguridad. El sufijo "50X" y "Turbo-Brilliance" aluden a un entrenamiento orientado a reforzar modos de razonamiento y estilos de respuesta, aunque no se documenta el volumen de tokens ni la composicion del dataset.

Las innovaciones tecnicas declaradas se limitan a la organizacion en "modos": 27 modos de razonamiento (9 de ellos etiquetados como Xhigh), 27 modos de instruccion, 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs, con constructos especificos para brainstorming, docencia, agentes y codigo. No se especifica si hubo RLHF, DPO o decodificacion especulativa. La cuantizacion de mradermacher emplea el formato GGUF estandar con soporte de proyector multimodal (mmproj), lo que sugiere que el modelo base incorpora capacidades de vision, aunque la model card no lo confirma de forma explicita.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con etiquetas think (modos de razonamiento declarados, incluidos 9 modos Xhigh).
- Generacion de codigo (constructo "Coder AI Construct").
- Escritura creativa: ficcion, relatos, todos los generos y roleplay.
- Modos de instruccion especializados (27 en total) y constructos de agente, docencia y brainstorming.
- Soporte multimodal probable: el repo incluye ficheros mmproj Q8_0 y f16, lo que indica entrada de imagenes en el modelo base.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Modelo sin censura ("heretic", "uncensored", "abliterated"): responde a peticiones que modelos alineados rechazarian.

## Casos de uso

- Escritura creativa y ficcion: el modelo esta entrenado explicitamente para "todos los generos", relato y roleplay, por lo que se puede usar para generar borradores de novela, dialogos de personajes o tramas ramificadas sin las restricciones de contenido de modelos alineados.
- Roleplay y simulacion de personajes: los modos de instruccion y los constructos permiten fijar personalidad y estilo; util en prototipos de videojuegos narrativos o chatbots de entretenimiento.
- Generacion de codigo en local: el constructo "Coder AI Construct" y la cuantizacion Q4_K_M (17,6 GB) permiten integrarlo en editores o pipelines de CI/CD en una estacion de trabajo con GPU de consumo.
- Asistencia a docencia y explicaciones: el "Universal Teacher AI Construct" esta pensado para generar material didactico y explicaciones paso a paso; adecuado para herramientas de estudio internas.
- Agentes y razonamiento multi-paso: los constructos de agente y los modos de razonamiento permiten encadenar pasos en tareas de planificacion, siempre que se valide la salida por la tendencia a alucinar de los modelos sin alinear.
- Analisis de imagenes: gracias al proyector mmproj, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion visual en local, aunque la model card no documenta el rendimiento en vision.
- Experimentacion en investigacion sobre alineamiento: al ser un modelo "abliterated", sirve como objeto de estudio para medir como varia la tasa de rechazo y la calidad tras eliminar el alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K ~11 GB; Q3_K_M ~13,8 GB; IQ4_XS ~14,9 GB; Q4_K_M ~17,6 GB; Q5_K_M ~20 GB; Q6_K ~23,6 GB; Q8_0 ~27,9 GB. La KV cache depende del contexto, que no esta documentado.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q8_0 con contexto largo; configuraciones multi-GPU para Q8_0 con contexto extendido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo incluye mmproj para inferencia multimodal en llama.cpp.
- Latencia y throughput: no disponibles; al ser MoE con parametros activos desconocidos, no se puede estimar con fiabilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI (este) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Sin censura, multilingue en/zh, constructos especializados |
| Modelo base DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X | 26,07 B (MoE) | no disponible | Apache 2.0 | bfloat16 | Version sin cuantizar del mismo modelo |
| Mixtral 8x7B (referencia MoE) | 46,7 B (12,9 B activos) | 32k | Apache 2.0 | safetensors, GGUF | Referencia de la categoria MoE abierta; contexto y activos documentados |
| Qwen2.5-32B-Instruct | 32,5 B (denso) | 128k | Apache 2.0 | safetensors, GGUF | Alternativa densa con contexto largo y benchmarks publicados |

La comparacion con Mixtral y Qwen2.5 es orientativa: no hay datos de rendimiento del modelo de esta ficha que permitan una confrontacion cuantitativa.

## Limitaciones y advertencias

- Modelo "abliterated" y sin censura: puede generar contenido ofensivo, ilegal o peligroso; no es apto para produccion orientada al publico sin filtros externos.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Riesgo elevado de alucinacion, agravado por el entrenamiento orientado a creatividad y la falta de alineamiento.
- Contexto no documentado: no se puede planificar el uso en tareas de contexto largo sin medirlo empiricamente.
- Soporte idiomatico limitado a ingles y chino; el castellano no esta declarado y su rendimiento es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativa si se emplea sin moderacion.
- La model card contiene afirmaciones de marketing ("27 modos", "AGI Constructs") sin respaldo tecnico verificable; conviene tratarlas como etiquetas descriptivas, no como garantias.
- Repo de 190,5 GB: la descarga completa es costosa; conviene bajar solo la cuantizacion necesaria.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
