# EthicalSecurity-Agency-ceo/gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking`, un fine-tune de la familia Gemma 4 (variante E4B, "effective 4B") publicado por DavidAU y cuantizado por mradermacher en formato imatrix/i1. El modelo base ha sido sometido a un proceso de "abliteration" (eliminación de las capas de rechazo) y etiquetado como HERETIC y uncensored, orientado a usos donde las restricciones de seguridad del modelo original resultan limitantes. El repositorio concreto está alojado bajo la cuenta `EthicalSecurity-Agency-ceo`, con licencia Apache 2.0 y 7.518.069.290 parámetros según los metadatos del Hub.

La relevancia de esta ficha es acotada: se trata de una cuantización derivada (no de un modelo original), con 0 descargas y 0 likes en el momento de la consulta, creada el 16 de diciembre de 2026. El modelo base declara capacidades de visión (la model card indica explícitamente "This is a vision model") y de razonamiento con etiquetas think, y está etiquetado únicamente para inglés. El valor práctico reside en poder ejecutar un modelo de ~7.500 millones de parámetros en hardware de consumo mediante los distintos niveles de cuantización ofrecidos (desde ~4,5 GB en Q2_K hasta ~6,3 GB en Q6_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles de capas y atención no disponibles |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas del fichero imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors en transformers |

## Arquitectura y entrenamiento

La model card disponible corresponde a la cuantización de mradermacher y no documenta la arquitectura del modelo base: no se especifican número de capas, dimensiones ocultas, tipo de atención ni longitud de contexto. Los metadatos del Hub indican la librería `transformers` y el pipeline no está definido. El modelo base pertenece a la familia Gemma 4 en su variante E4B, y el nombre indica que se trata de un fine-tune de DavidAU sobre esa base, seguido de un proceso de abliteration (HERETIC/uncensored) y de un ajuste orientado a razonamiento con etiquetas think.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el fine-tune empleó RLHF, DPO u otras técnicas de alineación. El tag `unsloth` en la model card sugiere que el fine-tune pudo realizarse con Unsloth, pero no se detalla el procedimiento. Las cuantizaciones son de tipo imatrix/i1 (weighted/imatrix quants), generadas a partir del modelo base con técnica de importancia de pesos, lo que suele mejorar la calidad respecto a cuantizaciones estáticas del mismo tamaño. El modelo base es multimodal (visión), y la model card advierte de que los ficheros `mmproj` (proyección multimodal), si existen, se encuentran en el repositorio estático de mradermacher, no en este.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Razonamiento con modo thinking (etiquetas think en el nombre del modelo y en el base).
- Capacidades de visión, según la advertencia de la model card ("This is a vision model"), aunque los ficheros mmproj no están en este repositorio.
- Comportamiento "uncensored": el proceso de abliteration elimina total o parcialmente los mecanismos de rechazo del modelo original.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar el efecto de la abliteration comparando sus respuestas con las del Gemma 4 original, por ejemplo midiendo tasas de cumplimiento ante peticiones que el modelo base rechazaría.
- Evaluación de cuantizaciones en hardware de consumo: con rangos de 4,5 GB (Q2_K) a 6,3 GB (Q6_K), permite medir la degradación de calidad por nivel de cuantización en un modelo de ~7.500 millones de parámetros en una GPU de 8-12 GB.
- Generación de texto creativo sin restricciones temáticas: el modelo puede emplearse en tareas de escritura donde el filtrado del modelo base resulta disruptivo, como ficción con contenido sensible, siempre que el usuario asuma la responsabilidad legal y ética.
- Prototipado de asistentes conversacionales en inglés: la etiqueta `conversational` y el formato GGUF permiten desplegar un chatbot local con llama.cpp u Ollama sin dependencia de la nube.
- Pruebas de robustez y red-teaming: útil como modelo "atacante" o como sujeto de pruebas para evaluar filtros y clasificadores de contenido en pipelines de moderación.
- Análisis de imágenes en entornos locales: si se descargan los ficheros mmproj del repositorio estático, puede usarse para descripción o preguntas sobre imágenes en inglés, aunque la documentación de este repositorio no detalla el procedimiento.
- Benchmarking de inferencia GGUF: los distintos niveles permiten caracterizar el compromiso entre tamaño, velocidad y perplejidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB para cuantizaciones Q2_K a Q4_K_M; 5,8-6,3 GB para Q5_K_S a Q6_K. Hay que añadir el overhead de contexto KV, no cuantificado en estas cifras.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM puede ejecutar las cuantizaciones Q4 y superiores; una RTX 3060 de 12 GB o RTX 4070 de 12 GB son suficientes para Q6_K con contexto moderado. Para el modelo sin cuantizar (~15 GB en fp16) se necesitaría una GPU de 24 GB (RTX 4090, A10G) o superior.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, y en GPUs de 8 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. Para el modelo base en transformers se requeriría vLLM o TGI, pero no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 E4B HERETIC i1-GGUF) | ~7.518 M | no disponible | Apache 2.0 | GGUF, 0 descargas | Fine-tune abliterated, solo inglés |
| Gemma 4 E4B-it (base oficial) | ~7.518 M (variante E4B) | no disponible | Gemma Terms (no Apache) | safetensors/GGUF oficiales | Modelo original con filtros de seguridad activos |
| DavidAU/gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking | ~7.518 M | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta cuantización |
| mradermacher/gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking-GGUF | ~7.518 M | no disponible | Apache 2.0 | GGUF estático | Cuantizaciones estáticas (no imatrix) del mismo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina o reduce los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro; el despliegue en producción requiere moderación externa.
- Sesgos conocidos: no documentados en la información disponible, pero al ser un fine-tune sobre Gemma 4 en inglés, es esperable heredar los sesgos del modelo base.
- Riesgo de alucinación: no cuantificado; los modelos de ~7.500 millones de parámetros tienden a alucinar más que modelos mayores, y las cuantizaciones agresivas (Q2_K, IQ3) degradan la calidad.
- Limitaciones de idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a los términos de Google; conviene verificar la cadena de licencias antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 16 de diciembre de 2026, sin historial de mantenimiento; no hay garantía de soporte.
- Los ficheros mmproj (visión) no están en este repositorio, por lo que las capacidades multimodales no están operativas sin descargar el repositorio estático.
- El nombre del modelo incluye "Claude-Opus-4.5", pero no hay evidencia en la información disponible de que se haya destilado o entrenado con datos de Claude; se trata de una etiqueta de marketing.
- La cuantización Q4_0 está marcada en la model card como "fast, low quality"; las cuantizaciones Q2_K e IQ3 tienen advertencias explícitas de calidad inferior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking-GGUF
- Página de resumen de mradermacher: https://hf.tst.eu/model#gemma-4-E4B-it-Claude-Opus-4.5-HERETIC-UNCENSORED-Thinking-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
