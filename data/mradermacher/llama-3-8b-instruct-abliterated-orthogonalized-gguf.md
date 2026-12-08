# mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized`, una variante del Llama 3 8B Instruct de Meta sometida a un proceso de "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) combinado con ortogonalización de pesos. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source, que distribuye los pesos en múltiples niveles de compresión para su uso con llama.cpp y herramientas compatibles.

El modelo subyacente parte de Llama 3 8B Instruct, un transformer decoder-only denso de 8.030.261.248 parámetros con una ventana de contexto de 8.192 tokens (según la especificación de Llama 3). La modificación "abliterated" busca reducir los mecanismos de rechazo del modelo mediante técnicas de interpretabilidad mecanicista (steering de activaciones), y la "Orthogonalized" indica una intervención adicional sobre los pesos para preservar capacidades tras la edición. Es relevante para investigadores en seguridad de IA y alineación que estudian cómo se pueden eliminar comportamientos de rechazo sin reentrenar.

El repositorio ofrece ocho cuantizaciones que van desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite ejecutar el modelo en hardware de consumo. La licencia es la Llama 3 Community License, heredada del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (especificacion de Llama 3; no confirmado en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Llama 3 8B Instruct, un transformer decoder-only con 32 capas, atención con RoPE, normalización RMSNorm y activación SwiGLU, entrenado por Meta sobre aproximadamente 15 billones de tokens (dato público de Llama 3, no presente en la model card). Sobre esa base, el autor `Ravindudil5han` aplicó un proceso de abliteración: identificación de la dirección de rechazo en el espacio de activaciones y proyección ortogonal de los pesos para eliminar dicha dirección, seguido de una ortogonalización adicional de pesos que busca minimizar el daño colateral en las capacidades del modelo.

La model card del repositorio de cuantización no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicional. Los tags (`mechanistic-interpretability`, `ai-safety`, `activation-steering`, `weight-orthogonalization`, `abliterated`) confirman el enfoque técnico, pero no se aportan datos cuantitativos sobre el procedimiento ni sobre la evaluación del impacto en capacidades. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3 8B Instruct (formato de chat con etiquetas especiales de Llama 3).
- Razonamiento general y respuesta a instrucciones, con el comportamiento de rechazo reducido por la abliteración.
- Generación de código y matemáticas básicas, en la medida en que Llama 3 8B las soporta.
- Tool calling y function calling: no documentado en la model card; Llama 3 Instruct soporta plantillas de herramientas, pero no se confirma en esta variante.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas a inglés según la model card (Llama 3 base soporta más idiomas, pero la ficha declara solo `en`).
- Sin soporte de visión, audio ni modo "thinking" (etiquetas think) documentado.

## Casos de uso

- Investigación en seguridad y alineación: estudiar cómo la abliteración afecta a la distribución de respuestas del modelo y qué capacidades se degradan, usando las distintas cuantizaciones para comparar fidelidad frente al modelo original.
- Análisis de interpretabilidad mecanicista: reproducir el proceso de ortogonalización de pesos y medir la dirección de rechazo residual en las activaciones, con el GGUF f16 como referencia de alta fidelidad.
- Evaluación de robustez de filtros: probar sistemas de moderación de contenido frente a un modelo con rechazo reducido para calibrar detectores de contenido dañino.
- Despliegue local en hardware de consumo: usar Q4_K_S (4,8 GB) o Q3_K_S (3,8 GB) en portátiles con GPU de 6-8 GB para experimentos de generación de texto en inglés sin conexión.
- Generación de texto creativo y roleplay sin restricciones temáticas: escenario típico de los modelos abliterated, con la advertencia de que requiere revisión humana del contenido.
- Prototipado rápido de chatbots en inglés: con Q8_0 (8,6 GB) en una GPU de 12 GB se obtiene una calidad cercana al modelo original para pruebas de concepto.
- Benchmarking de cuantizaciones: comparar la perplejidad y la calidad de Q2_K frente a Q8_0 en un modelo editado, donde las intervenciones sobre pesos pueden amplificar el error de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye overhead de contexto reducido): Q2_K ~4 GB, Q3_K_S ~4,5 GB, Q4_K_S ~5,5 GB, Q6_K ~7,5 GB, Q8_0 ~9,5 GB, f16 ~17 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4-Q8; RTX 4090 24 GB para f16 con contexto largo; A100/H100 solo si se necesita throughput alto o contexto completo de 8K con f16.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6 GB (con contexto corto) hasta Q8_0 en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato (requerirían los safetensors del modelo base).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Llama 3 8B abliterated Orthogonalized, GGUF) | 8,03 B | 8.192 (Llama 3) | llama3 | GGUF | Rechazo reducido, solo inglés |
| Llama 3 8B Instruct (original) | 8,03 B | 8.192 | llama3 | safetensors, GGUF | Comportamiento de rechazo estándar |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 | llama3.1 | safetensors, GGUF | Contexto mucho mayor, multilingüe |
| Mistral 7B Instruct | 7,24 B | 32.768 | Apache 2.0 | safetensors, GGUF | Licencia permisiva, contexto mayor |

No se dispone de datos de rendimiento comparativo para esta variante abliterated; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La abliteración elimina o reduce los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; no es apto para producción sin moderación externa.
- Riesgo elevado de alucinación, inherente a Llama 3 8B y potencialmente agravado por las intervenciones sobre pesos.
- Solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- La licencia Llama 3 Community License impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama 3") y prohíbe usos concretos; debe revisarse antes de cualquier despliegue.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) degradan la calidad de forma notable, especialmente en un modelo ya editado.
- No hay cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la ficha; solo estáticas.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria de calidad.
- No se documentan sesgos específicos, pero hereda los sesgos de Llama 3 y los datos de entrenamiento de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/llama-3-8b-instruct-abliterated-Orthogonalized-GGUF
- Modelo base (safetensors): https://huggingface.co/Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized
- Página de descargas del autor: https://hf.tst.eu/model#llama-3-8b-instruct-abliterated-Orthogonalized-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
