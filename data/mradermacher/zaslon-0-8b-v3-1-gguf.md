# mradermacher/Zaslon-0.8B-v3.1-GGUF

## Resumen

Zaslon-0.8B-v3.1-GGUF es la version cuantizada en formato GGUF del modelo Zaslon-0.8B-v3.1, desarrollado por EvaRnimtb y cuantizado por mradermacher. Se trata de un modelo de 772.845.888 parametros (aproximadamente 0,8B) orientado a tareas de seguridad: deteccion de prompt injection, prompt injection indirecta, proteccion de agentes y guardrails en entornos MCP (Model Context Protocol). La model card lo etiqueta con los tags security, prompt-injection, indirect-prompt-injection, mcp, agent-safety y guardrail, ademas de grpo, lo que sugiere un ajuste fino mediante Group Relative Policy Optimization.

El modelo esta construido sobre una base etiquetada como qwen3.5 en los tags y soporta cinco idiomas: ingles, frances, ruso, aleman y espanol. Su licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El repositorio ocupa 8,0 GB e incluye 13 ficheros GGUF con cuantizaciones desde Q2_K hasta f16, ademas de dos variantes mmproj (multi-modal supplement), lo que indica capacidad de procesamiento multimodal en el modelo base.

Su relevancia actual radica en que cubre una necesidad especifica y creciente: disponer de un clasificador o guardrail ligero (menos de 1B de parametros) que pueda desplegarse en local o en el borde para filtrar intentos de inyeccion de prompts en agentes conectados a herramientas externas, sin depender de modelos grandes ni de APIs de terceros. Con 1.757 descargas en el Hub desde su creacion el 25 de diciembre de 2026, es un modelo reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base qwen3.5 segun tags; detalles no disponibles) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, fr, ru, de, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers/GGUF); modelo base en safetensors presumiblemente, aunque no confirmado |

## Arquitectura y entrenamiento

La informacion disponible sobre la arquitectura es limitada. Los tags del Hub indican que el modelo deriva de una base etiquetada como qwen3.5 y que el ajuste se realizo mediante grpo (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza respuestas relativas dentro de grupos de candidatos. El modelo es conversacional (tag conversational) y esta disenado especificamente para clasificar o detectar ataques de prompt injection en flujos de agente.

La model card del repositorio GGUF (mradermacher) es una card de cuantizacion generica: describe los ficheros GGUF proporcionados y sugiere usar las cuantizaciones Q4_K_S o Q4_K_M como recomendadas por velocidad y calidad. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO adicionales, ni innovaciones tecnicas concretas. Los ficheros mmproj confirman que el modelo base tiene componente visual/multimodal, aunque su uso dentro del guardrail no se especifica.

## Capacidades

- Deteccion de prompt injection directa e indirecta en entradas de texto.
- Actuacion como guardrail o filtro de seguridad en pipelines de agentes y sistemas MCP.
- Clasificacion o etiquetado de contenido malicioso orientado a seguridad de agentes.
- Capacidad conversacional (tag conversational), apta para interacciones multi-turno.
- Soporte multilingue en ingles, frances, ruso, aleman y espanol.
- Soporte multimodal mediante los ficheros mmproj (Q8_0 y f16) del modelo base, aunque el uso especifico no esta documentado.
- Compatible con endpoints (tag endpoints_compatible) y despliegue en vLLM y Ollama segun los tags.
- Entrenamiento con GRPO, orientado a optimizar decisiones de seguridad.

No se documentan en la informacion disponible capacidades de generacion de codigo, razonamiento matematico avanzado, tool calling generico ni modo de razonamiento explicito.

## Casos de uso

- Filtro de entrada para agentes con acceso a herramientas: el modelo evalua cada mensaje del usuario o cada salida de herramienta externa antes de que llegue al LLM principal, bloqueando patrones de inyeccion directa o indirecta. Su tamano de 0,8B permite ejecutarlo como pre-filtro en cada peticion con coste minimo.
- Seguridad en servidores MCP: integrado como guardrail en un servidor MCP, inspecciona las respuestas de terceros (documentos, correos, resultados web) para detectar instrucciones maliciosas antes de que el agente las consuma.
- Despliegue en el borde o en local: con cuantizaciones Q4_K_M de 0,6 GB, puede ejecutarse en portatiles y dispositivos sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo filtrado de seguridad sin conexion ni envio de datos a la nube.
- Moderacion previa en aplicaciones conversacionales multilingues: al cubrir ingles, frances, ruso, aleman y espanol, puede clasificar intentos de manipulacion en chatbots de atencion al cliente europeos sin desplegar un modelo por idioma.
- Evaluacion offline de datasets de ataques: como clasificador ligero, permite etiquetar a gran escala conjuntos de prompts maliciosos o benignos para construir benchmarks de seguridad de agentes, ejecutandose en vLLM con alto throughput.
- Capa de defensa en profundidad en pipelines de CI/CD de agentes: se puede incluir en pruebas automatizadas que verifiquen que las herramientas y prompts del sistema resisten ataques conocidos, usando el modelo como juez de seguridad en cada build.
- Proteccion de asistentes con acceso a correo o documentacion: detecta instrucciones ocultas en archivos procesados (prompt injection indirecta) antes de que el agente ejecute acciones como envios o modificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0) para los pesos; el f16 ocupa 1,7 GB. Con overhead de contexto, planificar entre 1 y 2 GB de memoria total.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.). Para alto throughput, A100, H100 o L40S permiten procesar muchas peticiones concurrentes en vLLM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (tag vllm), y cualquier runtime compatible con GGUF. Los tags tambien mencionan endpoints_compatible y transformers como libreria del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (0,8B) y las cuantizaciones de 0,6 GB, es esperable una latencia muy baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Los modelos comparables mas cercanos por categoria serian clasificadores de seguridad ligeros del ecosistema (por ejemplo, variantes de guardrails basados en modelos de ~0,5-1B), pero no hay datos verificables para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zaslon-0.8B-v3.1-GGUF | 772.845.888 | no disponible | apache-2.0 | Hub, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos publicados de benchmarks, evaluaciones de falsos positivos/negativos ni tasas de deteccion, lo que impide validar su eficacia real como guardrail.
- Riesgo de alucinacion inherente a modelos de 0,8B: puede clasificar erroneamente entradas benignas o maliciosas, especialmente en casos ambiguos o dominios poco representados.
- Cobertura linguistica limitada a cinco idiomas; el rendimiento fuera de ellos no esta documentado.
- La longitud de contexto no esta disponible, lo que dificulta dimensionar el filtrado de documentos largos.
- La model card del repositorio GGUF es generica y no documenta umbrales de decision, formato de salida ni procedimiento de clasificacion; sera necesario consultar la card del modelo base (EvaRnimtb/Zaslon-0.8B-v3.1).
- La cuantizacion puede degradar la precision de deteccion; el autor recomienda Q4_K_M o Q8_0 para calidad y advierte que Q3_K_M es de menor calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento no documentados en la informacion disponible.
- Es un modelo de nicho reciente (creado el 25 de diciembre de 2026) con 0 likes y documentacion escasa; debe validarse en cada caso de uso antes de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zaslon-0.8B-v3.1-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-0.8B-v3.1
- Listado de ficheros y resumen: https://hf.tst.eu/model#Zaslon-0.8B-v3.1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
