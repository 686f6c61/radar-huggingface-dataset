# mradermacher/arc-decide-0.4b-v0.3-GGUF

## Resumen

arc-decide-0.4b-v0.3 es un modelo de 562.861.056 parametros (~0,56B) desarrollado por Arc53, distribuido en formato GGUF por el cuantizador mradermacher. No es un modelo generativo generalista, sino un modelo especializado en tareas de decision y clasificacion para pipelines de RAG y agentes: reranking, deteccion de prompt injection, deteccion de alucinaciones, clasificacion de intenciones, analisis de conversaciones, enrutamiento, seleccion de herramientas y calibracion.

Su relevancia actual radica en que cubre la capa de "control y enrutamiento" que muchos sistemas RAG y de agentes necesitan antes o despues de invocar a un LLM grande: decidir si una consulta es maliciosa, si una respuesta es fiable, que herramienta usar o como puntuar documentos recuperados. Al tener solo ~0,56B de parametros y cuantizaciones de 0,4-0,7 GB, puede ejecutarse en CPU o en GPUs de consumo, lo que lo hace adecuado como componente ligero de infraestructura.

La model card original esta orientada a uso con transformers y menciona soporte ONNX y CPU, con etiquetas que indican compatibilidad con DocGPT. La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento, por lo que varios campos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer segun la libreria declarada) |
| Parametros totales | 562.861.056 (~0,56B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, sl, es, zh, ru, de, fr, pt, ar, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Arc53/arc-decide-0.4b-v0.3. Los metadatos de la libreria indican transformers y el modelo se etiqueta como reranker y clasificador para multiples tareas de decision, lo que sugiere un transformer encoder o encoder-decoder adaptado a tareas de scoring y clasificacion, pero no se confirma en la documentacion proporcionada.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card de la version GGUF es una ficha de cuantizacion de mradermacher y no incluye informacion de entrenamiento; las etiquetas del Hub (reranker, prompt-injection, hallucination-detection, intent-classification, conversation-analytics, rag, routing, tool-selection, workflow, calibration, docsgpt, onnx, cpu) indican las tareas objetivo, pero no el metodo. Las cuantizaciones son estaticas y, segun el autor, no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Reranking de documentos o pasajes, orientado a pipelines de recuperacion (RAG).
- Deteccion de prompt injection en entradas de usuario.
- Deteccion de alucinaciones en respuestas generadas.
- Clasificacion de intenciones (intent classification).
- Analisis de conversaciones (conversation analytics).
- Enrutamiento (routing) entre componentes o flujos de trabajo.
- Seleccion de herramientas (tool selection) para agentes.
- Calibracion de puntuaciones de decision.
- Soporte multilingue declarado para 10 idiomas: ingles, esloveno, espanol, chino, ruso, aleman, frances, portugues, arabe y japones.
- Compatibilidad declarada con ONNX y ejecucion en CPU.
- Integracion con DocGPT segun las etiquetas del Hub.

## Casos de uso

- Filtro de seguridad en la entrada de un chatbot: antes de enviar la consulta a un LLM grande, se pasa por arc-decide para detectar prompt injection; al ser un modelo de ~0,56B y cuantizable a 0,4-0,5 GB, anade poca latencia y puede ejecutarse en la misma maquina o en CPU.
- Reranking en pipelines RAG: tras la recuperacion inicial de N documentos, el modelo reordena los pasajes por relevancia antes de construir el prompt, mejorando la precision del contexto enviado al LLM generador.
- Deteccion de alucinaciones en respuestas: se evalua la respuesta candidata frente al contexto recuperado para marcar posibles inconsistencias antes de mostrarla al usuario o de registrarla en un sistema de analitica.
- Enrutamiento de consultas en una plataforma multi-herramienta: el modelo clasifica la intencion del usuario y decide que flujo, agente o herramienta debe atender la peticion, reduciendo el coste de invocar a un LLM grande solo para decidir el enrutamiento.
- Seleccion de herramientas en agentes: en un agente con decenas de herramientas disponibles, arc-decide puntua y elige la herramienta adecuada para cada paso, lo que permite mantener el bucle de decision con un modelo pequeno y reservar el modelo grande para la generacion final.
- Analitica de conversaciones: clasificacion de turnos y deteccion de intenciones en registros de conversaciones para construir metricas de uso, temas frecuentes o incidencias, ejecutable en lote sobre CPU.
- Calibracion de umbrales en produccion: al estar orientado a tareas de decision, puede usarse para ajustar umbrales de aceptacion/rechazo en sistemas de moderacion o de verificacion de respuestas.
- Despliegue en entornos con recursos limitados: al caber en cuantizaciones de 0,4-0,7 GB, es viable en contenedores sin GPU o en GPUs de gama baja para tareas de control en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en cuantizaciones Q2_K a Q5_K_M; 0,6 GB en Q6_K; 0,7 GB en Q8_0; 1,2 GB en f16. El tamano del repositorio completo es de 5,4 GB porque incluye todas las cuantizaciones.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100 (estas ultimas muy sobredimensionadas para este modelo).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, variantes de vLLM con soporte GGUF o llama-cpp-python). La model card original menciona tambien ONNX y CPU, y el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (~0,56B) y las cuantizaciones de 4 bits, se espera una latencia baja en CPU y muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de una lista de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos ligeros de clasificacion/reranking, pero no hay cifras verificables para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| arc-decide-0.4b-v0.3 | ~0,56B | no disponible | MIT | GGUF, transformers, ONNX | Especializado en decision: reranking, prompt injection, alucinaciones, routing, tool selection |
| Alternativas ligeras de reranking/clasificacion | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos; al ser un modelo multilingue entrenado con datos no documentados, puede heredar sesgos de esos datos.
- Riesgo de alucinacion: aunque el modelo incluye una tarea de deteccion de alucinaciones, no se dispone de metricas que cuantifiquen su fiabilidad; no debe tratarse como un verificador infalible.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con entradas largas; conviene validar con la documentacion del modelo base Arc53/arc-decide-0.4b-v0.3.
- Licencia MIT: permite uso comercial y modificaciones, pero se recomienda revisar los terminos del modelo base y de los datos de entrenamiento (no documentados).
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de las puntuaciones de decision; para tareas sensibles se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la ficha; solo cuantizaciones estaticas.
- El modelo esta orientado a tareas de decision y clasificacion, no a generacion de texto libre; usarlo como generador generalista no es su proposito declarado.
- No se han publicado benchmarks, por lo que la evaluacion en produccion debe hacerse con un conjunto de validacion propio.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/mradermacher/arc-decide-0.4b-v0.3-GGUF
- Modelo base: https://huggingface.co/Arc53/arc-decide-0.4b-v0.3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#arc-decide-0.4b-v0.3-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
