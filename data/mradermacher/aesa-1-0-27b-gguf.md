# mradermacher/Aesa-1.0-27B-GGUF

## Resumen

Aesa-1.0-27B es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por AesaBlack, especializado en dominios de seguridad informática y pentesting. Está construido sobre la arquitectura Qwen3.5, según indican las etiquetas del repositorio, y ha sido afinado mediante QLoRA y posteriormente fusionado (merged) con el modelo base. La versión aquí descrita es la cuantización GGUF estática producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve la necesidad de un asistente conversacional especializado en tareas de ciberseguridad ofensiva y defensiva, con un enfoque declarado en pentesting. Su licencia Apache 2.0 facilita el uso comercial y la integración en productos propios, algo relevante frente a otros modelos de la misma categoría con licencias más restrictivas. El tamaño de 27B lo sitúa en un punto intermedio entre modelos pequeños de 7-8B, insuficientes para razonamiento técnico complejo, y modelos de 70B o superiores, que exigen infraestructura de servidor.

La relevancia actual del modelo radica en la combinación de tres factores: un tamaño manejable para despliegue en una sola GPU de 24-48 GB con cuantizaciones agresivas, una especialización vertical en seguridad que reduce la necesidad de ingeniería de prompts, y la disponibilidad de un conjunto completo de cuantizaciones GGUF (desde Q2_K de 11,3 GB hasta Q8_0 de 29,1 GB) que cubren desde equipos con 16 GB de VRAM hasta estaciones de trabajo con GPU dedicada. El modelo está etiquetado únicamente para inglés, lo que limita su uso directo en castellano sin ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (según etiquetas del repositorio) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que Aesa-1.0-27B se basa en la arquitectura Qwen3.5, un transformer decoder-only con 27,3 mil millones de parámetros. El proceso de entrenamiento declarado incluye un ajuste fino mediante QLoRA sobre el modelo base AesaBlack/Aesa-1.0-27B, seguido de una fusión (merge) de los adaptadores en los pesos del modelo. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

Las etiquetas del repositorio (security, pentest) y el nombre del modelo sugieren una especialización en tareas de ciberseguridad, aunque la model card no detalla la metodología de curación de datos ni los dominios concretos cubiertos. La presencia de archivos mmproj (suplemento multimodal) en las cuantizaciones indica que el modelo base podría tener capacidades de visión, aunque no se confirma en la documentación disponible. No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a dominios técnicos de seguridad informática.
- Razonamiento especializado en pentesting y tareas de ciberseguridad ofensiva y defensiva, según las etiquetas del modelo.
- Posible soporte multimodal (visión) inferido de la presencia de archivos mmproj en las cuantizaciones, aunque no confirmado en la model card.
- Formato GGUF compatible con llama.cpp, lo que permite integración en pipelines de inferencia locales y entornos con endpoints compatibles (etiqueta endpoints_compatible).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de pentesting en laboratorio: el modelo puede mantener conversaciones multi-turno sobre técnicas de explotación, reconocimiento y post-explotación, sirviendo como copiloto para auditores de seguridad que trabajan en entornos controlados y necesitan consultas rápidas sin salir del aire gap local.
- Análisis de vulnerabilidades y redacción de informes: dado su enfoque en seguridad, puede ayudar a estructurar hallazgos, clasificar severidades y redactar recomendaciones de remediación a partir de notas técnicas, reduciendo el tiempo de documentación en auditorías.
- Formación y concienciación en ciberseguridad: el modelo puede generar escenarios de ataque simulados, preguntas de evaluación y explicaciones de conceptos como MITRE ATT&CK o OWASP Top 10, útil en programas de training interno para equipos de desarrollo.
- Automatización de triaje de alertas: integrado mediante endpoints compatibles en un SOC, el modelo puede clasificar y resumir alertas de seguridad en lenguaje natural, priorizando incidentes según su criticidad y sugiriendo pasos de investigación inicial.
- Generación de scripts de automatización ofensiva: el modelo puede producir scripts en Python o Bash para tareas repetitivas de reconocimiento (escaneo de puertos, enumeración de servicios), que el analista revisa y adapta antes de ejecutar en entornos autorizados.
- Asistente de análisis de código seguro: en pipelines de revisión, el modelo puede señalar patrones de código potencialmente vulnerables (inyección SQL, desbordamientos, uso inseguro de criptografía) y proponer alternativas seguras, aprovechando su especialización en seguridad.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M (17,1 GB) y Q5_K_M (19,7 GB), el modelo puede ejecutarse en una RTX 4090 o RTX 3090 con 24 GB de VRAM, permitiendo uso local sin dependencia de APIs externas para equipos que manejan datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K requiere aproximadamente 11,3 GB; Q4_K_M, unos 17,1 GB; Q8_0, unos 29,1 GB. A estos valores hay que añadir el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 o RTX 3090 (24 GB) es suficiente; para Q8_0, se recomienda una A100 40 GB, H100 o una estación con dos GPU de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo con Q2_K o Q3_K_S ajustando contexto) y GPUs con 24 GB o más para cuantizaciones Q4 en adelante.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; también servidores con endpoints compatibles con OpenAI según la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia orientativa, un modelo de 27B en Q4_K_M sobre una RTX 4090 suele generar entre 15 y 30 tokens por segundo, pero este dato no está confirmado para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| Aesa-1.0-27B (este) | 27,3B | no disponible | Apache 2.0 | GGUF, safetensors | Seguridad y pentesting |
| Qwen2.5-32B-Instruct | 32,5B | 128K (según documentación pública de Qwen) | Apache 2.0 | GGUF, safetensors | Generalista |
| Mistral-Small-24B-Instruct | 24B | 32K (según documentación pública de Mistral) | Apache 2.0 | GGUF, safetensors | Generalista |
| WhiteRabbitNeo-33B | 33B | no disponible | no disponible | GGUF, safetensors | Seguridad ofensiva |

La comparativa se basa en características públicas de modelos de tamaño similar; los datos de contexto de los modelos alternativos provienen de su documentación oficial y no de la información proporcionada para este modelo. Aesa-1.0-27B se distingue por su licencia Apache 2.0 combinada con especialización en seguridad, frente a alternativas como WhiteRabbitNeo cuya licencia puede ser más restrictiva.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente sin ajuste adicional.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en dominios técnicos donde puede inventar CVE, comandos o procedimientos inexistentes; toda salida debe verificarse antes de su uso.
- La especialización en pentesting implica que el modelo puede generar contenido ofensivo; su uso debe limitarse a entornos autorizados y cumplir la legislación aplicable en materia de ciberseguridad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineación en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo en su jurisdicción, especialmente en lo relativo a herramientas de seguridad ofensiva.
- El contexto máximo no está documentado; planificar el despliegue con un contexto conservador hasta confirmar el límite real del modelo base.
- La model card no detalla la composición del dataset de entrenamiento, lo que dificulta evaluar la cobertura y los sesgos del ajuste fino.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Aesa-1.0-27B-GGUF
- Modelo base: https://huggingface.co/AesaBlack/Aesa-1.0-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Aesa-1.0-27B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Aesa-1.0-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
