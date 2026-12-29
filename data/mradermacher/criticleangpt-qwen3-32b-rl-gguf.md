# mradermacher/CriticLeanGPT-Qwen3-32B-RL-GGUF

## Resumen

CriticLeanGPT-Qwen3-32B-RL-GGUF es la version cuantizada en formato GGUF del modelo m-a-p/CriticLeanGPT-Qwen3-32B-RL, un modelo de lenguaje de 32.762.123.264 parametros (~32,8B) derivado de la familia Qwen3 y ajustado mediante aprendizaje por refuerzo (RL) por el grupo m-a-p. El modelo base esta orientado al rol de "critico" en contextos de demostracion formal (Lean), segun se desprende de su nombre, y esta etiquetado como modelo conversacional en ingles.

Esta publicacion concreta la realiza mradermacher, un cuantizador de referencia en la comunidad open source, que ofrece los pesos del modelo base en 11 variantes GGUF con niveles de compresion desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB). El repo acumula 224,0 GB y 562 descargas, y es la via practica para ejecutar el modelo en hardware de consumo o en entornos con llama.cpp, Ollama o LM Studio.

Su relevancia actual reside en que permite desplegar un modelo de 32B ajustado con RL sin necesidad de GPU de datacenter, aunque la informacion disponible sobre licencia, arquitectura interna, contexto e idiomas es muy limitada y procede casi exclusivamente de los metadatos del Hub y de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (familia Qwen); detalles especificos no disponibles |
| Parametros totales | 32.762.123.264 (~32,8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (version i1 con imatrix disponible en repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (tambien transformers segun tags del Hub) |

## Arquitectura y entrenamiento

El modelo base es m-a-p/CriticLeanGPT-Qwen3-32B-RL, construido sobre la arquitectura de la familia Qwen3 con 32,8 mil millones de parametros, segun los metadatos del Hub. El sufijo "RL" indica que ha recibido un ajuste mediante aprendizaje por refuerzo, y el prefijo "CriticLeanGPT" sugiere una especializacion en el papel de critico para demostraciones formales en Lean. Sin embargo, la model card del cuantizador no documenta la arquitectura detallada (numero de capas, dimensiones de atencion, uso de atencion lineal o GQA), el volumen de tokens de entrenamiento, la composicion del dataset ni el algoritmo exacto de RL empleado.

No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa, modos de razonamiento o la presencia de etiquetas think, aunque al derivar de Qwen3 es plausible que herede el modo de razonamiento de dicha familia; no obstante, no hay confirmacion documental en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y comportamiento conversacional (etiqueta conversational y endpoints_compatible en el Hub).
- Uso como modelo critico en contextos de Lean, segun el nombre del modelo base; no hay descripcion formal de la tarea en la model card.
- Ajustado con RL, lo que orienta su comportamiento hacia tareas de evaluacion o juicio de resultados generados.
- Compatibilidad con inferencia via transformers y GGUF.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion automatica de pruebas formales en Lean: el modelo puede emitir juicios criticos sobre demostraciones generadas por otros modelos, aprovechando su entrenamiento con RL orientado a la tarea de critica.
- Generacion aumentada con verificacion (RAG con reranking): como modelo de 32B cuantizado a Q4_K_M (19,9 GB), es viable usarlo como juez local para filtrar candidatos generados por modelos mas pequenos.
- Despliegue local en estaciones de trabajo con una única GPU de 24 GB: en cuantizaciones Q2_K o Q3_K_S cabe en hardware consumer, util para prototipos sin conexion externa.
- Servicio de chat interno en ingles: su etiqueta conversational y compatibilidad con endpoints permiten integrarlo en aplicaciones de atencion al usuario internas, siempre que se valide la calidad conversacional fuera del dominio Lean.
- Pipelines de investigacion reproducible: el archivo GGUF y las variantes i1 imatrix permiten comparar calidad entre niveles de cuantizacion en experimentos controlados con llama.cpp.
- Servidor de inferencia ligero (llama.cpp server): exposicion de una API compatible con OpenAI (endpoints_compatible) para pruebas internas de evaluacion de demostraciones.
- Formacion y prototipado en entornos educativos: permite a estudiantes estudiar el comportamiento de un modelo ajustado con RL sin acceso a GPU de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de Lean.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~12,4 GB; Q3_K_S ~14,5 GB; Q3_K_M ~16,1 GB; IQ4_XS ~18,0 GB; Q4_K_S ~18,9 GB; Q4_K_M ~19,9 GB; Q5_K_S ~22,7 GB; Q5_K_M ~23,3 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB (tamanos de archivo; la VRAM efectiva depende tambien de la ventana de contexto y de si se cargan capas en RAM).
- Cabe en GPU consumer: RTX 4090 (24 GB) para Q4_K_M o Q5_K_S con contexto moderado; RTX 3090 (24 GB) de forma equivalente; tarjetas de 16 GB solo con Q2_K o Q3_K_S cercanas al limite.
- GPU recomendadas para calidad completa: A100 40/80 GB, H100 80 GB para Q8_0; RTX 6000 Ada (48 GB) para Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; tambien transformers con los pesos del modelo base no cuantizado.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa estandar, un 32B en Q4_K_M rinde del orden de 10-30 tokens/s en una RTX 4090, pero es una estimacion general no verificada para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CriticLeanGPT-Qwen3-32B-RL-GGUF | ~32,8B | No disponible | No disponible | No disponible | Hugging Face (GGUF) |
| Qwen3-32B base (familia origen) | ~32B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| m-a-p/CriticLeanGPT-Qwen3-32B-RL | ~32,8B | No disponible | No disponible | No disponible | Hugging Face (pesos transformers) |
| mradermacher/CriticLeanGPT-Qwen3-32B-RL-i1-GGUF (imatrix) | ~32,8B | No disponible | No disponible | No disponible | Hugging Face (GGUF imatrix) |

La comparativa se limita a las variantes directamente relacionadas que aparecen en la informacion; no hay datos de rendimiento ni de licencia para contrastar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- Licencia no especificada: al no figurar en los metadatos ni en la model card, el uso comercial debe validarse directamente con el modelo base (m-a-p/CriticLeanGPT-Qwen3-32B-RL) antes de desplegarlo en produccion.
- Solo ingles documentado: el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion hacia el dominio "critico Lean": fuera de tareas de evaluacion formal el comportamiento puede degradarse y no hay evaluaciones publicadas que lo confirmen.
- Riesgo de alucinacion no cuantificado: sin benchmarks ni evaluacion de fidelidad, no puede descartarse.
- Cuantizaciones agresivas (Q2_K, Q3_K_M) con perdida de calidad reconocida por el propio cuantizador ("lower quality" en Q3_K_M); se recomienda Q4_K_M o superior para tareas sensibles.
- Longitud de contexto no documentada: el plan de memoria para contextos largos debe medirse empiricamente.
- Sin datos de sesgo ni de seguridad publicados en la informacion disponible.
- El repo de 224 GB incluye todas las variantes; la descarga individual de cada GGUF es independiente y debe seleccionarse segun hardware.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/CriticLeanGPT-Qwen3-32B-RL-GGUF
- Modelo base: https://huggingface.co/m-a-p/CriticLeanGPT-Qwen3-32B-RL
- Variantes imatrix (weighted): https://huggingface.co/mradermacher/CriticLeanGPT-Qwen3-32B-RL-i1-GGUF
- Pagina de vista general y descargas del cuantizador: https://hf.tst.eu/model#CriticLeanGPT-Qwen3-32B-RL-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH (patrocinador del cuantizador): https://www.nethype.de/
