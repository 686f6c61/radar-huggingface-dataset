# mradermacher/Flux-35B-A3B-CyberAgent-GGUF

## Resumen

Flux-35B-A3B-CyberAgent-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo Flux-35B-A3B-CyberAgent, publicado por el usuario mradermacher. El modelo base, alojado en el repositorio j4n4/Flux-35B-A3B-CyberAgent, sigue una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura "35B-A3B". La información disponible en la model card del repositorio de cuantizaciones es mínima y no detalla el proceso de entrenamiento, los datos utilizados ni las capacidades específicas del modelo.

Este repositorio resuelve un problema práctico: ofrecer versiones comprimidas del modelo original para facilitar su despliegue en entornos con recursos limitados. Las cuantizaciones disponibles abarcan desde Q2_K hasta Q8_0, además de F16, lo que permite ajustar el equilibrio entre calidad y consumo de memoria. El modelo parece orientado a tareas de ciberseguridad, a juzgar por el sufijo "CyberAgent" en su nombre, aunque no se dispone de documentación que confirme esta orientación ni el alcance real de sus capacidades.

La relevancia de esta ficha radica en que documenta un artefacto de cuantización de un modelo del que apenas existe información pública verificable. El repositorio no cuenta con descargas ni valoraciones en el momento de la consulta, y la model card no incluye detalles sobre licencia, idiomas soportados ni benchmarks. Cualquier evaluación rigurosa del modelo requeriría consultar el repositorio original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según nomenclatura del nombre; detalles no disponibles |
| Parametros totales | 446.571.248 (dato real de safetensors del repositorio de cuantización; el nombre indica 35B) |
| Parametros activos | Aproximadamente 3B (según nomenclatura "A3B"); no confirmado en documentación |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base probablemente en safetensors |

Nota: la discrepancia entre los 446.571.248 parámetros reportados por safetensors y los 35B indicados en el nombre sugiere que el dato de safetensors podría corresponder a un componente parcial del modelo (por ejemplo, un módulo de visión o un adaptador) y no al total del modelo. No se dispone de información para resolver esta discrepancia.

## Arquitectura y entrenamiento

La arquitectura del modelo base Flux-35B-A3B-CyberAgent no está documentada en la información disponible. La nomenclatura "35B-A3B" indica un diseño de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, un patrón habitual en modelos MoE eficientes. No obstante, no se confirma el número de expertos, la estrategia de enrutamiento ni la proporción de expertos activados.

Tampoco se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio de cuantizaciones solo documenta los parámetros de conversión (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas. Cualquier dato sobre el entrenamiento debe consultarse en el repositorio del modelo base, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de esta familia, aunque no confirmada por documentación.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible; el sufijo "CyberAgent" podría sugerir orientación a ciberseguridad, pero no hay confirmación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Despliegue en entornos con memoria limitada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo MoE de 35B en GPUs de consumo con 24 GB de VRAM, aprovechando que solo se activan aproximadamente 3B de parámetros por token.
- Experimentación e investigación: el formato GGUF y la variedad de cuantizaciones facilitan probar el modelo en llama.cpp u Ollama sin necesidad de infraestructura de datacenter.
- Evaluación comparativa de cuantizaciones: los distintos niveles (Q2_K a Q8_0) permiten medir la degradación de calidad frente al modelo en F16 en tareas específicas.
- Prototipado rápido de aplicaciones de texto: al ser un modelo de lenguaje, puede integrarse en pipelines de generación de texto para pruebas de concepto, siempre que se valide su calidad previamente.
- Fine-tuning sobre la versión F16: la cuantización F16 del repositorio puede servir como base para adaptaciones posteriores, aunque requeriría recursos considerables.
- Análisis de ciberseguridad (hipotético): si el modelo base está especializado en ciberseguridad, podría emplearse en tareas de análisis de vulnerabilidades o generación de informes técnicos, pero esta capacidad no está confirmada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimación basada en el tamaño nominal de 35B, no confirmada):
  - Q2_K: aproximadamente 12-14 GB.
  - Q4_K_M: aproximadamente 20-22 GB.
  - Q5_K_M: aproximadamente 24-26 GB.
  - Q8_0: aproximadamente 37-40 GB.
  - F16: aproximadamente 70 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y F16; RTX 3090 (24 GB) para cuantizaciones intermedias.
- ¿Cabe en GPU de consumo? Sí, las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 24 GB, siempre que el modelo base confirme el tamaño de 35B.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en la misma categoría (MoE de ~35B con ~3B activos) para establecer una comparación rigurosa. Se sugiere consultar modelos como Mixtral 8x7B, Qwen MoE o DeepSeek MoE como referencia genérica, pero no se aportan datos comparativos verificados.

## Limitaciones y advertencias

- Información muy escasa: la model card del repositorio de cuantizaciones no documenta licencia, idiomas, contexto ni capacidades, lo que impide garantizar su idoneidad para producción.
- Discrepancia de parámetros: el dato de safetensors (446 millones) no coincide con el nombre del modelo (35B), lo que genera incertidumbre sobre el tamaño real y los requisitos de hardware.
- Licencia desconocida: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks ni documentación, no se puede evaluar su fiabilidad.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Repositorio sin descargas ni valoraciones: no hay evidencia de uso comunitario que respalde su calidad.
- Posible especialización en ciberseguridad no confirmada: el nombre "CyberAgent" sugiere un dominio concreto, pero no hay documentación que lo avale.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/Flux-35B-A3B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
