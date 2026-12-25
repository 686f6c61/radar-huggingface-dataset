# mradermacher/Zaslon-0.8B-v3.1-GGUF

## Resumen

Zaslon-0.8B-v3.1 es un modelo de lenguaje de 0,8 mil millones de parámetros orientado a seguridad, desarrollado por EvaRnimtb y cuantizado a GGUF por mradermacher. Su propósito es actuar como guardrail o clasificador de seguridad para detectar inyección de prompts (directa e indirecta), un problema creciente en despliegues de agentes y servidores MCP (Model Context Protocol). La etiqueta `qwen3.5` sugiere que deriva de la familia Qwen3.5, aunque la model card no detalla la arquitectura exacta.

El repositorio publicado es exclusivamente una colección de cuantizaciones GGUF estáticas del modelo base, lo que facilita su despliegue en entornos locales y edge mediante llama.cpp, Ollama o vLLM. El modelo está entrenado con GRPO (Group Relative Policy Optimization), una técnica de RL que suele emplearse para afinar el razonamiento y la robustez frente a entradas adversarias. Soporta cinco idiomas (inglés, francés, ruso, alemán y español) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones.

Su relevancia actual radica en la proliferación de agentes que consumen contenido externo (herramientas, APIs, documentos) y son vulnerables a inyección indirecta de prompts. Un modelo pequeño como este puede ejecutarse en cualquier máquina y filtrar entradas sospechosas antes de que lleguen al modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3.5` sugiere derivación de Qwen3.5) |
| Parametros totales | 0,8B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; además mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en, fr, ru, de, es |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base. La etiqueta `qwen3.5` indica que probablemente se trata de un transformer derivado de la familia Qwen3.5, pero no se especifican detalles como número de capas, dimensión de atención ni mecanismos de atención lineal o decodificación especulativa. Tampoco se detalla el número de tokens de entrenamiento ni la composición del dataset.

Sí se indica que el entrenamiento empleó GRPO (Group Relative Policy Optimization), un método de aprendizaje por refuerzo que compara múltiples respuestas generadas para una misma entrada y optimiza la política relativa a ellas. En el contexto de un modelo de seguridad, GRPO se usa habitualmente para mejorar la detección de casos límite y la robustez frente a ataques de inyección de prompts. El modelo está etiquetado con `security`, `prompt-injection`, `indirect-prompt-injection`, `mcp`, `agent-safety` y `guardrail`, lo que confirma su especialización como filtro de seguridad.

## Capacidades

- Detección de inyección de prompts directa e indirecta.
- Actuación como guardrail en pipelines de agentes y servidores MCP.
- Clasificación de entradas potencialmente maliciosas antes de pasarlas a un modelo principal.
- Soporte multilingüe en inglés, francés, ruso, alemán y español.
- Complemento multimodal mediante archivos `mmproj` (Q8_0 y f16), lo que sugiere capacidad de procesar imágenes junto con texto.
- Compatible con tool calling y flujos de agentes según las etiquetas `mcp` y `agent-safety`.
- Entrenamiento con GRPO orientado a robustez frente a entradas adversarias.
- No se documentan capacidades de razonamiento multi-paso, matemáticas avanzadas ni generación de código como objetivos principales.

## Casos de uso

- Filtrado de entradas en agentes LLM: antes de que un agente ejecute una herramienta o procese un documento externo, Zaslon clasifica la entrada y bloquea intentos de inyección indirecta. Su tamaño reducido permite ejecutarlo en la misma máquina que el agente sin coste apreciable.
- Protección de servidores MCP: en un servidor MCP que expone herramientas a un cliente LLM, el modelo actúa como capa de validación de los argumentos y respuestas, detectando instrucciones ocultas en contenido devuelto por herramientas.
- Guardrail en pipelines RAG: al recuperar documentos de una base vectorial, Zaslon analiza los fragmentos antes de incorporarlos al contexto del modelo principal, mitigando ataques de inyección indirecta almacenados en la base de conocimiento.
- Moderación de contenido en aplicaciones multilingües: con soporte para cinco idiomas, puede desplegarse como filtro previo en chats o foros para detectar intentos de manipulación del modelo.
- Despliegue en edge y entornos con recursos limitados: al ser un modelo de 0,8B cuantizado a Q4_K_M o Q3_K_M, cabe en CPU y en GPUs de consumo, lo que permite integrarlo en aplicaciones de escritorio o dispositivos con poca VRAM.
- Evaluación de seguridad en CI/CD: puede ejecutarse como test automático que verifica que los prompts de sistema y las plantillas de la aplicación no son vulnerables a inyección antes de desplegar cambios.
- Clasificación previa en gateways de API: un proxy entre clientes y modelos grandes puede usar Zaslon para etiquetar y rechazar peticiones sospechosas, reduciendo el coste de invocar modelos mayores con entradas maliciosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,8B, las cuantizaciones Q4_K_M y Q3_K_M ocupan del orden de 0,5-0,7 GB, y Q8_0 alrededor de 0,9-1 GB; el modelo en f16 rondaría 1,6 GB. Estas cifras son estimaciones basadas en el tamaño declarado, no en mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente orientado a hardware modesto.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta `vllm` presente), transformers y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-0.8B-v3.1 | 0,8B | No disponible | Guardrail / anti prompt-injection | Apache 2.0 | GGUF y base en HF |
| Llama Guard 3 (1B/8B) | 1B / 8B | 8K (8B) | Moderación de contenido | Llama Community License | HF, GGUF |
| Granite Guardian 2B/8B | 2B / 8B | 128K (8B) | Guardrail de seguridad y RAG | Apache 2.0 | HF, GGUF |
| ShieldGemma 2B/9B | 2B / 9B | 8K | Moderación de contenido | Gemma Terms | HF, GGUF |

La comparativa se basa en categorías conocidas de modelos guardrail; no se dispone de datos de rendimiento de Zaslon para comparar numéricamente. Frente a Llama Guard y ShieldGemma, Zaslon destaca por su licencia Apache 2.0 y su enfoque específico en inyección de prompts y seguridad de agentes/MCP, mientras que aquellos están más orientados a moderación de contenido general. Granite Guardian es el competidor más cercano en licencia y enfoque de guardrail.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo pequeño entrenado para seguridad, puede presentar sesgos en la clasificación de entradas legítimas como maliciosas (falsos positivos).
- Riesgo de alucinación: no aplica de forma directa si se usa como clasificador, pero si se emplea para generar explicaciones de seguridad, un modelo de 0,8B tiene mayor probabilidad de producir justificaciones incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a cinco idiomas y no hay datos sobre calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base EvaRnimtb/Zaslon-0.8B-v3.1, ya que la model card no la detalla explícitamente.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que el modelo es muy reciente o poco validado por la comunidad; no hay benchmarks publicados que respalden su eficacia. El recuento de parámetros no está verificado y las estimaciones de VRAM son aproximadas. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación.
