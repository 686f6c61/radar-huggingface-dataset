# mradermacher/OFL-26B-Uncensored-i1-GGUF

## Resumen

OFL-26B-Uncensored-i1-GGUF es la versión cuantizada en formato GGUF del modelo OFL-26B-Uncensored, desarrollado por OpenferenceLabs y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 26.070 millones de parámetros con arquitectura de transformer con bucles (looped-transformer) y mezcla de expertos (MoE), entrenado con un enfoque de reducción de rechazos y sin censura (reduced-refusal, uncensored), orientado a casos de uso conversacionales y de seguridad.

El modelo base emplea innovaciones técnicas poco habituales como el bucle de capas (inkling2_loop), cuantización nativa nvfp4/mxfp8 y ajuste fino mediante LoRA. Esta versión i1-GGUF aplica cuantización con matriz de importancia (imatrix) para preservar la calidad en tamaños reducidos, ofreciendo un abanico de cuantizaciones desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), lo que permite desplegarlo en hardware de consumo.

La relevancia actual del modelo radica en su combinación de tamaño medio (26B), licencia Apache 2.0 permisiva para uso comercial y un perfil de rechazo reducido, lo que lo hace atractivo para investigadores y desarrolladores que necesitan un modelo conversacional sin las restricciones típicas de los modelos alineados convencionales, aunque con las advertencias de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base OFL-26B-Uncensored emplea una arquitectura de transformer con bucles (looped-transformer), identificada en las etiquetas como inkling2_loop, combinada con mezcla de expertos (MoE). Esta configuración de bucle implica que ciertas capas se reutilizan iterativamente, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. La presencia de etiquetas nvfp4 y mxfp8 sugiere el uso de formatos de cuantización de baja precisión durante el entrenamiento o el ajuste, y la etiqueta lora indica que el modelo base incorpora adaptadores LoRA.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El perfil uncensored y reduced-refusal indica un ajuste deliberado para minimizar los rechazos en las respuestas, probablemente mediante fine-tuning supervisado sobre datos filtrados para eliminar comportamientos de negativa. Esta versión i1-GGUF ha sido cuantizada por mradermacher utilizando matrices de importancia (imatrix) para optimizar la preservación de calidad en cada nivel de compresión.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a instrucciones con perfil de rechazo reducido (reduced-refusal).
- Capacidades de visión: la model card indica que es un modelo de visión y que los archivos mmproj, si existen, se encuentran en el repositorio estático.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidad especial: modo de razonamiento (thinking mode) no confirmado en la información disponible.
- Perfil de seguridad: orientado a casos de uso de seguridad y análisis sin las restricciones habituales de los modelos alineados.

## Casos de uso

- Investigación en seguridad de IA: el modelo permite estudiar comportamientos de rechazo reducido y analizar cómo responde ante prompts que otros modelos alineados rechazarían, útil para evaluar mecanismos de seguridad y alineación.
- Atención al cliente automatizada: con 26B parámetros y arquitectura MoE, puede gestionar conversaciones multi-turno en inglés con un coste computacional moderado gracias a su naturaleza de mezcla de expertos.
- Generación de contenido creativo sin restricciones: adecuado para escritura de ficción, guiones o narrativa que requiera temáticas sensibles sin las negativas típicas de modelos censurados.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (17,6 GB) e IQ4_XS (14,5 GB) permiten ejecutar el modelo en GPUs de consumo con 16-24 GB de VRAM mediante llama.cpp u Ollama.
- Análisis de texto y extracción de información: su ventana de contexto (no especificada) y capacidad conversacional lo hacen apto para tareas de resumen y extracción en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 variantes de cuantización, lo que permite a investigadores medir el impacto de la compresión en la calidad de salida.
- Prototipado rápido de aplicaciones conversacionales: la licencia Apache 2.0 facilita su integración en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - IQ1_S (8,7 GB): ~10 GB de VRAM.
  - IQ2_M (10,8 GB): ~12 GB de VRAM.
  - IQ3_M (13,0 GB): ~14-15 GB de VRAM.
  - IQ4_XS (14,5 GB): ~16 GB de VRAM.
  - Q4_K_M (17,6 GB): ~19-20 GB de VRAM.
  - Q5_K_M (20,0 GB): ~22 GB de VRAM.
  - Q6_K (23,6 GB): ~26 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones hasta Q4_K_M/Q5_K_S; A100 40 GB o H100 para cuantizaciones altas y contexto largo; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizaciones IQ3 o inferiores, y en GPUs de 12 GB con IQ2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta arquitectura looped-transformer).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFL-26B-Uncensored-i1-GGUF | 26,07B (MoE) | no disponible | Apache 2.0 | GGUF | Perfil uncensored, visión, looped-transformer |
| Modelos densos de ~27B (p. ej. Gemma 2 27B) | ~27B | 8K | Gemma license | safetensors, GGUF | No uncensored, sin MoE |
| Modelos MoE de ~30B (p. ej. Mixtral 8x7B) | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE, multilingüe, alineado |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; los modelos citados son referencias de categoría similar en tamaño o arquitectura.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo uncensored y entrenado principalmente en inglés, puede reproducir sesgos presentes en los datos de entrenamiento sin los filtros habituales de los modelos alineados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el perfil reduced-refusal puede aumentar la probabilidad de respuestas plausibles pero incorrectas en dominios especializados.
- Limitaciones de contexto e idioma: solo soporta inglés según la etiqueta de idioma; la longitud de contexto no está especificada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el carácter uncensored traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo.
- Caveat para producción: la ausencia de benchmarks publicados y de documentación sobre el entrenamiento (tokens, dataset, alineación) dificulta la evaluación de calidad; se recomienda validación empírica antes de desplegar.
- La arquitectura looped-transformer puede no estar soportada por todos los frameworks de inferencia; verificar compatibilidad con vLLM/TGI antes de usar safetensors.
- El repositorio ocupa 311,6 GB, lo que requiere espacio de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face (GGUF i1): https://huggingface.co/mradermacher/OFL-26B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-26B-Uncensored
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/OFL-26B-Uncensored-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#OFL-26B-Uncensored-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
