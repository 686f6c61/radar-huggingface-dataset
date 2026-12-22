# mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF

## Resumen

BLACKBOX-Guard-Inkling-26B es un modelo de lenguaje de 26.070.385.152 parámetros (aproximadamente 26,07 mil millones) desarrollado por Blackbox AI y orientado a tareas de ciberseguridad, seguridad de agentes, guardrails y auditoría de trayectorias. Su propósito principal es actuar como capa de protección y análisis en sistemas basados en agentes, detectando inyecciones de prompt, comportamientos anómalos y trayectorias sospechosas. La model card lo etiqueta como un modelo de arquitectura "looped MoE", aunque no se detallan más especificaciones de la arquitectura en la información disponible.

La ficha que nos ocupa corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos locales y con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo base está publicado bajo licencia Apache 2.0 y soporta únicamente el idioma inglés según los metadatos del Hub. Su relevancia actual radica en la creciente necesidad de mecanismos de guardrail especializados para agentes autónomos, un área donde los modelos generalistas suelen mostrar carencias.

La versión GGUF incluye múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de IQ4_XS) y suplementos multimodales mmproj, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria según el hardware disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped MoE (según etiquetas de la model card; detalles adicionales no disponibles) |
| Parámetros totales | 26.070.385.152 (~26,07 B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (GGUF); mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors vía transformers |
| Tamaño del repositorio | 190,5 GB |
| Modelo base | blackboxai-org/BLACKBOX-Guard-Inkling-26B |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "looped MoE" (mezcla de expertos con bucle), lo que sugiere una arquitectura de mezcla de expertos con mecanismos de iteración o reutilización de capas. Sin embargo, no se proporcionan detalles sobre el número de expertos, la configuración de capas, el mecanismo de enrutamiento ni el número de parámetros activos por token. Tampoco se especifica la longitud de contexto nativa del modelo.

No hay información disponible sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas concretas más allá de las etiquetas de la model card (guardrail, auditoría de trayectorias, detección de inyección de prompt). La versión publicada por mradermacher es una cuantización estática del modelo base de Blackbox AI, generada con herramientas de conversión a GGUF, e incluye suplementos multimodales mmproj que sugieren capacidad de procesamiento de visión, aunque este extremo no se detalla en la documentación.

## Capacidades

- Análisis de seguridad y guardrails: el modelo está especializado en funciones de protección, según las etiquetas "guardrail" y "cybersecurity".
- Auditoría de trayectorias de agentes: etiqueta "trajectory-auditing", orientada a supervisar secuencias de acciones de agentes autónomos.
- Detección de inyección de prompt: etiqueta "prompt-injection", para identificar intentos de manipulación de instrucciones.
- Seguridad de agentes: etiqueta "agent-safety", enfocada a la supervisión de comportamiento de agentes.
- Capacidad multimodal: los archivos mmproj incluidos en la cuantización indican soporte de entrada visual, aunque no se detalla el alcance.
- Generación de texto conversacional: el pipeline se etiqueta como "conversational".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Guardrail en pipelines de agentes LLM: el modelo puede colocarse como capa de validación entre el agente y las herramientas externas para detectar instrucciones maliciosas o intentos de inyección de prompt antes de ejecutar acciones. Su especialización en "agent-safety" lo hace adecuado para este rol.
- Auditoría de trayectorias en sistemas multi-agente: permite revisar secuencias de pasos ejecutados por agentes autónomos y señalar patrones anómalos o desviaciones respecto a políticas definidas, gracias a su orientación a "trajectory-auditing".
- Monitorización de seguridad en aplicaciones conversacionales: integrado como filtro en asistentes virtuales para identificar intentos de manipulación de instrucciones del sistema (prompt injection) y bloquear respuestas no seguras.
- Evaluación de seguridad en entornos de desarrollo: usar el modelo en pipelines de CI/CD para analizar prompts y respuestas generadas por otros modelos y detectar vulnerabilidades antes de desplegar.
- Análisis de registros de interacción: procesar logs de conversaciones y clasificar episodios sospechosos, aprovechando su capacitación en ciberseguridad.
- Despliegue local con cuantización Q4_K_M: en entornos con GPU de consumo (por ejemplo, RTX 4090 con 24 GB de VRAM) es posible ejecutar la versión Q4_K_M de 17,6 GB mediante llama.cpp u Ollama, lo que facilita prototipos de guardrail sin depender de la nube.
- Filtrado multimodal de contenido: gracias a los suplementos mmproj, puede emplearse para revisar capturas de pantalla o imágenes adjuntas en flujos de agentes que procesan entradas visuales, aunque el alcance exacto no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del archivo):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB (recomendado por el cuantizador como "fast, recommended")
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - Suplementos mmproj: 0,4 GB (Q8_0) y 0,7 GB (f16)
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de consumo de gama alta (RTX 4090 de 24 GB) y en GPUs profesionales como A100 (40/80 GB) o H100 (80 GB) para las cuantizaciones superiores.
- Cabe en GPU de consumo: sí, en GPUs con al menos 18-24 GB de VRAM para cuantizaciones Q4/Q5; las cuantizaciones Q8_0 (~28 GB) requieren GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con GGUF; el modelo base admite transformers. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a aspectos estructurales:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BLACKBOX-Guard-Inkling-26B (GGUF) | ~26,07 B | No disponible | Apache 2.0 | GGUF | Especializado en guardrails y seguridad de agentes |
| Modelos guardrail generalistas (p. ej. Llama Guard) | No disponible en esta ficha | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |
| Modelos MoE abiertos de tamaño similar | No disponible en esta ficha | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

No disponible información comparativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado únicamente en inglés, su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación; en tareas de guardrail, los falsos negativos y falsos positivos son un riesgo relevante y no cuantificado.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está especificada, lo que dificulta planificar su uso en trayectorias largas de agentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo se distribuye "tal cual".
- Caveats para producción: la cuantización GGUF introduce pérdida de calidad respecto al modelo base, especialmente en Q2_K y Q3; el cuantizador recomienda Q4_K_M o superiores para producción. Los archivos mmproj sugieren multimodalidad, pero no hay documentación sobre su funcionamiento ni evaluación. No hay benchmarks publicados que respalden el rendimiento en tareas de seguridad, por lo que conviene validar el modelo en el dominio concreto antes de desplegarlo.
- El repositorio ocupa 190,5 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-i1-GGUF
- Página de resumen del modelo (cuantizador): https://hf.tst.eu/model#BLACKBOX-Guard-Inkling-26B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador: https://www.nethype.de/
