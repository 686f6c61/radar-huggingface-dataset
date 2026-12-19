# mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF

## Resumen

BLACKBOX-Guard-Inkling-26B es un modelo de lenguaje de 26.070.385.152 parámetros (aproximadamente 26B) desarrollado por blackboxai-org y especializado en ciberseguridad, seguridad de agentes, guardrails, auditoría de trayectorias y detección de prompt injection. La versión aquí descrita es una cuantización GGUF estática realizada por mradermacher a partir del modelo base original en formato Hugging Face.

El modelo emplea una arquitectura de tipo "looped MoE" (mixture of experts con capas recurrentes o en bucle), según las etiquetas de la model card. Está etiquetado como conversacional ("conversational") y orientado a tareas de moderación y protección de sistemas basados en agentes. Su relevancia radica en cubrir un nicho específico: la auditoría y el filtrado de interacciones en despliegues de agentes LLM, donde la detección de inyecciones de prompt y el análisis de trayectorias de ejecución son críticos.

La información disponible es limitada: la model card de esta cuantización es una plantilla estándar de mradermacher que no incluye detalles sobre entrenamiento, benchmarks ni contexto. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped MoE (mixture of experts con bucle), según tags; detalles no disponibles |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 (según metadatos de la cuantización); mmproj-Q8_0 y mmproj-f16 para multimodal |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantización estática); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La arquitectura se describe en las etiquetas como "looped-moe", un diseño de mezcla de expertos con mecanismo de bucle. No se dispone de información sobre el número de expertos, la dimensión del modelo, el número de capas ni los parámetros activos por token. Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras.

La model card de la cuantización no incluye información sobre innovaciones técnicas específicas más allá de las etiquetas temáticas (ciberseguridad, seguridad de agentes, guardrail, auditoría de trayectorias, prompt injection). No hay detalles sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional en inglés.
- Funciones de guardrail: filtrado y moderación de interacciones en sistemas de agentes.
- Detección de prompt injection.
- Auditoría de trayectorias de ejecución de agentes (trajectory auditing).
- Aplicaciones de ciberseguridad y seguridad de agentes, según los tags.
- Soporte multimodal: la cuantización incluye ficheros mmproj (mmproj-Q8_0 y mmproj-f16), lo que indica capacidad de procesar entradas multimodales, aunque no se detalla qué modalidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: orientado a seguridad de agentes, pero sin detalles de capacidades de razonamiento.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Filtrado de prompt injection en producción: el modelo puede actuar como capa de guardrail que inspecciona las entradas de usuario antes de que lleguen al LLM principal, bloqueando intentos de inyección de prompt. Es adecuado por su especialización declarada en prompt-injection y guardrail.
- Auditoría de trayectorias de agentes: en sistemas multi-agente, el modelo puede analizar la secuencia de acciones y decisiones de un agente para detectar comportamientos anómalos o no autorizados, aprovechando su orientación a trajectory-auditing.
- Moderación de contenido en plataformas conversacionales: como guardrail conversacional en inglés, puede clasificar y filtrar mensajes en chats o foros, integrado en un pipeline de moderación.
- Protección de agentes autónomos en entornos empresariales: validación de llamadas a herramientas y decisiones de agentes antes de ejecutar acciones sensibles, reduciendo riesgos de manipulación.
- Análisis de seguridad en pipelines de CI/CD para agentes: revisión de interacciones y prompts en tests de seguridad de sistemas LLM, verificando que los agentes no sean vulnerables a inyecciones.
- Investigación en seguridad de LLM: como modelo de referencia para estudiar técnicas de detección de prompt injection y auditoría de trayectorias, dado su enfoque específico y licencia Apache 2.0.
- Despliegue local en entornos con requisitos de privacidad: al estar disponible en GGUF, puede ejecutarse en infraestructura propia sin enviar datos a servicios externos, útil para auditoría de seguridad con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamaño de ficheros GGUF: Q4_K_S ocupa 16,2 GB; Q2_K y Q3_K son menores; Q8_0 y x-f16 son mayores (el repo completo ocupa 27,9 GB). La VRAM necesaria será aproximadamente el tamaño del fichero más el overhead de contexto y KV cache.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 26B en Q4_K_S (16,2 GB) requiere al menos una GPU con 24 GB de VRAM (por ejemplo, RTX 3090/4090) para caber con contexto moderado; en cuantizaciones menores (Q2_K, Q3_K) podría caber en GPUs de 12-16 GB.
- Cabe en consumer GPU: previsiblemente sí en cuantizaciones bajas (Q2_K, Q3_K_S) en GPUs de 12-16 GB; en Q4_K_S requiere 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (guardrails de seguridad para agentes LLM). Los datos de parámetros, contexto y rendimiento de alternativas no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BLACKBOX-Guard-Inkling-26B (GGUF) | 26,07B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas de guardrail/seguridad de agentes | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no cuantificado; como modelo de guardrail, una clasificación errónea podría dejar pasar contenido malicioso o bloquear contenido legítimo.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto no disponible, lo que impide evaluar su idoneidad para trayectorias largas de agentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; revisar obligaciones de la licencia (incluir aviso de copyright y licencia).
- Caveats para producción: la cuantización GGUF estática puede degradar la calidad respecto al modelo base en formato Hugging Face; no hay benchmarks publicados que validen el rendimiento tras la cuantización. La model card no documenta el proceso de entrenamiento ni evaluaciones de seguridad, por lo que se recomienda validación propia antes de desplegar en producción.
- El modelo es una cuantización de terceros (mradermacher), no la versión oficial de blackboxai-org; para máxima fidelidad, usar el modelo base.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#BLACKBOX-Guard-Inkling-26B-GGUF
- FAQ de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
