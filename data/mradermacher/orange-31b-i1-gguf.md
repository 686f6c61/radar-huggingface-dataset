# mradermacher/orange-31b-i1-GGUF

## Resumen

orange-31b-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base selfembargo/orange-31b, un modelo de lenguaje de aproximadamente 30.700 millones de parámetros (30,697,345,596 según los pesos en safetensors). El repositorio no contiene pesos en formato transformers sino exclusivamente ficheros GGUF cuantizados con la técnica i1 (imatrix), pensados para su uso en llama.cpp, Ollama y otros runners compatibles con GGUF. El modelo base está etiquetado por el autor como conversational, personality, persistent-persona y long-horizon, y se asocia a la familia Gemma 4, de ahí que la licencia sea la de Gemma.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~31B en hardware de consumo mediante cuantizaciones que van desde los 7,3 GB (i1-IQ1_S) hasta los 25,3 GB (i1-Q6_K), con un punto dulce recomendado por el autor en i1-Q4_K_M (18,8 GB). Además, el autor indica que el modelo base es multimodal (visión), aunque los ficheros mmproj no están en este repositorio sino en el repositorio estático paralelo.

El modelo está orientado a conversación con persona persistente y horizontes largos de interacción, lo que lo diferencia de un asistente genérico. La información disponible es limitada en cuanto a arquitectura interna, datos de entrenamiento y benchmarks, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags del autor); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base original en safetensors |
| Tamano del repo | 334,8 GB |
| Modelo base | selfembargo/orange-31b |
| Descargas | 9.925 |
| Likes | 1 |
| Fecha de creacion | 2026-11-30 |
| Fecha de actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base selfembargo/orange-31b más allá de la etiqueta "gemma4" y del recuento de parámetros (30.697.345.596). No se especifica número de capas, dimensión oculta, mecanismo de atención, ni si emplea técnicas como decodificación especulativa o atención lineal. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor del modelo base etiqueta el modelo como conversacional con persona persistente y long-horizon, lo que sugiere un entrenamiento orientado a mantener coherencia de personaje en conversaciones extensas, pero no se aportan detalles técnicos verificables.

En cuanto al proceso de cuantización, mradermacher aplica cuantización con matrices de importancia (imatrix, versión i1) sobre los pesos del modelo base, lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estáticas. El repositorio incluye además el fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. El autor indica que el modelo base es multimodal (visión) y que los ficheros mmproj, si existen, se alojan en el repositorio estático paralelo.

## Capacidades

- Generación de texto conversacional en inglés, con énfasis en mantener una persona persistente a lo largo de la conversación.
- Razonamiento multi-turno y coherencia en horizontes largos de interacción (long-horizon), según los tags del autor.
- Capacidad multimodal de visión en el modelo base (el autor indica "This is a vision model"), aunque los ficheros mmproj no están en este repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el tag long-horizon sugiere orientación a tareas prolongadas.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistentes conversacionales con personalidad consistente: el modelo está entrenado para mantener una persona persistente, lo que lo hace adecuado para chatbots de marca o compañeros virtuales donde la coherencia de carácter a lo largo de sesiones largas es crítica.
- Role-play y narrativa interactiva: la combinación de persona persistente y horizonte largo permite mantener tramas y personajes coherentes en sesiones extensas, desplegando la cuantización i1-Q4_K_M (18,8 GB) en una GPU de 24 GB.
- Simulación de entrevistas o entrenamiento de habilidades sociales: el modelo puede sostener diálogos multi-turno con un rol definido, útil en plataformas de formación que requieren un interlocutor estable.
- Prototipado en local con llama.cpp u Ollama: al estar disponible en GGUF, se puede ejecutar en estaciones de trabajo sin infraestructura cloud, usando i1-IQ3_S (13,9 GB) en GPUs de 16 GB.
- Investigación sobre personalidad y coherencia en LLM: el modelo sirve como objeto de estudio para medir deriva de persona y consistencia en conversaciones largas, gracias a su orientación explícita a long-horizon.
- Generación de contenido conversacional en inglés para blogs o guiones: con la cuantización i1-Q5_K_M (21,9 GB) se obtiene mayor fidelidad al modelo original para tareas de redacción creativa.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantización, lo que permite estudiar el impacto de la precisión en la calidad conversacional sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~7,3 GB (i1-IQ1_S) hasta ~25,3 GB (i1-Q6_K); el punto recomendado por el autor, i1-Q4_K_M, ocupa 18,8 GB.
- GPU recomendadas: para i1-Q4_K_M o superiores, GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 con 24 GB); para i1-Q3_S o i1-IQ3_M, GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB); para cuantizaciones IQ2, GPU de 12 GB (RTX 3060 12 GB).
- Caben en GPU de consumo: sí, las cuantizaciones IQ2 y IQ3 caben en GPUs de 12-16 GB; i1-Q4_K_M cabe en 24 GB; i1-Q6_K requiere 24 GB con margen ajustado o 32 GB para contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runner compatible con GGUF; el repositorio declara endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| orange-31b-i1-GGUF | 30,7B | no disponible | gemma | GGUF | Hugging Face |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor desaconseja IQ1 salvo como último recurso.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la Gemma License antes de desplegar en producción.
- Riesgo de alucinación inherente a los modelos de ~31B, sin datos específicos de mitigación.
- La orientación a persona persistente puede derivar en respuestas menos neutrales o más sesgadas hacia el personaje entrenado.
- El repositorio ocupa 334,8 GB, lo que exige planificar el almacenamiento si se descargan varias cuantizaciones.
- Los ficheros mmproj para visión no están en este repositorio; para uso multimodal hay que acudir al repositorio estático paralelo.
- No hay información sobre sesgos conocidos ni sobre evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/orange-31b-i1-GGUF
- Modelo base: https://huggingface.co/selfembargo/orange-31b
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/orange-31b-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#orange-31b-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor: https://www.nethype.de/
