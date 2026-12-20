# mradermacher/Fonzie0.2-4B-GGUF

## Resumen

Fonzie0.2-4B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Fonzie0.2-4B, un modelo de lenguaje de aproximadamente 4.000 millones de parametros desarrollado por Haki0x y cuantizado por mradermacher. El modelo base esta construido sobre la arquitectura Qwen 3.5 y ha sido ajustado mediante LoRA para especializarse en tareas de agente, uso de herramientas (tool-use) y busqueda web, con soporte para italiano e ingles y capacidades de vision.

La relevancia de esta publicacion radica en que ofrece el modelo en un formato optimizado para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que permite desplegar un modelo de 4B con capacidades de agente y vision en hardware de consumo. El repositorio incluye 13 cuantizaciones estaticas que van desde Q2_K (2,1 GB) hasta f16 (8,8 GB), ademas de dos ficheros mmproj para el componente multimodal.

La licencia Apache 2.0 facilita el uso comercial y la integracion en productos, aunque la informacion disponible sobre el entrenamiento, los datos utilizados y el rendimiento en benchmarks es muy limitada en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags) |
| Parametros totales | ~4B (indicado en el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base Haki0x/Fonzie0.2-4B se construye sobre la arquitectura Qwen 3.5, segun los tags del repositorio, y emplea un ajuste LoRA (adaptador de bajo rango) para especializarse en tareas de agente, uso de herramientas y busqueda web. Los tags indican tambien capacidades de vision, lo que se confirma por la presencia de ficheros mmproj (multi-modal projection) en el repositorio GGUF, necesarios para el procesamiento de imagenes en llama.cpp.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones son estaticas, generadas por mradermacher, y no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion. El repositorio ocupa 41,0 GB en total, lo que incluye todas las variantes y los ficheros multimodales.

## Capacidades

- Generacion de texto conversacional en italiano e ingles.
- Razonamiento y respuesta a instrucciones complejas (modelo de tipo instruct/chat).
- Uso de herramientas (tool calling / function calling), segun los tags del modelo.
- Flujos de agente y razonamiento multi-paso, incluyendo busqueda web.
- Capacidades de vision mediante los ficheros mmproj (procesamiento de imagenes).
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de conversacion multi-turno.

## Casos de uso

- Agente de busqueda web en local: el modelo puede orquestar llamadas a herramientas de busqueda y sintetizar resultados en italiano o ingles, adecuado para asistentes personales desplegados en estaciones de trabajo sin conexion a la nube.
- Asistente conversacional en italiano: gracias a su ajuste especifico para italiano, puede gestionar dialogos multi-turno en atencion al cliente o soporte interno con un coste de inferencia muy bajo (2,7-3,3 GB en cuantizaciones Q4/Q5).
- Procesamiento de imagenes con vision: los ficheros mmproj permiten extraer texto o describir imagenes en pipelines de accesibilidad o digitalizacion de documentos, ejecutandose en GPUs de consumo.
- Automatizacion de tareas con tool calling: integrable en flujos de automatizacion (por ejemplo, consulta de APIs, ejecucion de comandos) mediante function calling, con el modelo actuando como planificador.
- Prototipado rapido de agentes: su tamano de 4B permite iterar rapidamente en local con llama.cpp u Ollama antes de escalar a modelos mayores, reduciendo costes de desarrollo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con pesos GGUF y licencia Apache 2.0, es apto para entornos donde los datos no pueden salir de la organizacion.
- Educacion e investigacion: util como modelo de referencia para estudiar ajustes LoRA sobre Qwen 3.5 y el comportamiento de agentes de 4B con vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,1 GB (Q2_K) hasta 8,8 GB (f16). Las cuantizaciones recomendadas Q4_K_M (2,9 GB) y Q5_K_M (3,3 GB) dejan margen para la cache KV.
- Con vision activada, anadir el tamano del mmproj: 0,5 GB (Q8_0) o 0,8 GB (f16).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En GPUs de 4 GB solo caben cuantizaciones Q2/Q3.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) puede servirse con transformers/vLLM/TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fonzie0.2-4B-GGUF | ~4B | no disponible | Apache 2.0 | GGUF | Italiano/ingles, agente, vision, tool-use |
| Qwen 3.5 4B (base) | ~4B | no disponible | no disponible | transformers | Arquitectura base sobre la que se ajusta Fonzie |
| Modelos 4B de proposito general (p. ej. Llama 3.2 3B, Gemma 2 2B) | 2-4B | 8K-128K (segun modelo) | licencias variables | GGUF/safetensors | Sin especializacion en italiano ni tool-use/web-search |

Nota: no se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el proceso de ajuste, lo que dificulta evaluar sesgos y calidad real.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o busqueda web.
- Idiomas soportados limitados a italiano e ingles; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta especificada, lo que impide planificar casos de uso con ventanas largas.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Las cuantizaciones ponderadas/imatrix no estan disponibles, lo que puede afectar la calidad en cuantizaciones bajas.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base Qwen 3.5 subyacente antes de uso comercial.
- El recuento de parametros de 4B proviene del nombre del modelo y no ha sido verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fonzie0.2-4B-GGUF
- Modelo base: https://huggingface.co/Haki0x/Fonzie0.2-4B
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Fonzie0.2-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
