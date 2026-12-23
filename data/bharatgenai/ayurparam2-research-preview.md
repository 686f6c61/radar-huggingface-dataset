# bharatgenai/AyurParam2-research-preview

## Resumen

AyurParam2-research-preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por BharatGen, orientado al dominio de la medicina ayurvédica y a la generación de texto conversacional. Se publica como vista previa de investigación ("research preview") bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y está etiquetado como modelo médico con soporte para inglés y hindi.

Según los metadatos del Hub, el modelo tiene 17.413.269.376 parámetros totales y un tamaño de repositorio de 34,8 GB, lo que es coherente con pesos en precisión de 16 bits. Se distribuye en formato safetensors con código personalizado (`custom_code`) y arquitectura etiquetada como `param2moe`, lo que indica que requiere confiar en código remoto para cargarlo con `transformers`.

Su relevancia radica en ser una propuesta específica de dominio (Ayurveda) construida sobre una arquitectura MoE, un nicho poco cubierto por los modelos generalistas. Al tratarse de una vista previa de investigación con cero descargas y cero likes en el momento de la consulta, debe considerarse un artefacto experimental y no un modelo validado para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (etiqueta `param2moe`), transformer con código personalizado |
| Parametros totales | 17.413.269.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el tamaño de 34,8 GB sugiere 16 bits) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 34,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un mixture-of-experts identificado en los metadatos como `param2moe`, con 17.413.269.376 parámetros totales. El número de parámetros activos por token, el número de expertos, la dimensión del modelo y la longitud de contexto no se detallan en la información disponible. El modelo se carga mediante `transformers` con código personalizado, lo que implica que la implementación de la capa MoE no forma parte del núcleo estándar de la librería.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF, DPO o ajuste supervisado. Las etiquetas del repositorio apuntan a un enfoque de dominio médico ayurvédico, pero no se especifica qué corpus clásicos o modernos se utilizaron. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés e hindi.
- Enfoque de dominio en medicina ayurvédica (etiquetas `Ayurvedic`, `Ayurveda`, `medical`).
- Etiquetado como modelo médico, lo que sugiere entrenamiento o ajuste sobre contenido sanitario.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés e hindi según los metadatos.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de medicina ayurvédica: el modelo puede mantener diálogos multi-turno en inglés y hindi sobre conceptos, prácticas y terminología ayurvédica, aprovechando su ajuste de dominio para responder con vocabulario específico en lugar de traducciones genéricas.
- Educación y divulgación sanitaria: generación de explicaciones divulgativas sobre doshas, hierbas, dietas y rutinas ayurvédicas para materiales formativos, con revisión humana obligatoria por tratarse de contenido médico.
- Apoyo a la documentación clínica: resumen y estructuración de notas de consulta en contextos donde se combine medicina convencional y ayurvédica, siempre como borrador sujeto a validación profesional.
- Investigación en NLP médico de bajos recursos: uso como modelo base para experimentos académicos sobre adaptación de dominio en hindi e inglés, dado su carácter de research preview y su licencia permisiva.
- Sistemas de preguntas y respuestas sobre textos clásicos: integración en pipelines RAG que recuperen pasajes de tratados ayurvédicos y usen el modelo para sintetizar respuestas citando el contexto recuperado.
- Prototipado de chatbots multilingües para mercados de India: despliegue experimental en hindi e inglés para evaluar calidad conversacional antes de decidir un modelo de producción.
- Evaluación comparativa de arquitecturas MoE en dominio médico: referencia para estudiar el comportamiento de un MoE de 17,4 mil millones de parámetros frente a modelos densos en tareas especializadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye dos referencias a arXiv (2510.25409 y 2511.02374), pero no se proporcionan métricas (MMLU, HumanEval, GSM8K ni benchmarks médicos) en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 35 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 48 GB de VRAM para un despliegue cómodo.
- VRAM estimada con cuantización a 8 bits: en torno a 18-20 GB de pesos, viable en GPUs de 24 GB con margen limitado.
- VRAM estimada con cuantización a 4 bits: en torno a 9-10 GB de pesos, aunque no se han publicado ficheros GGUF ni AWQ/GPTQ oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para precisión completa; RTX 4090 (24 GB) o RTX A6000 (48 GB) para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización de 8 bits o inferior, siempre que se genere o consiga una versión cuantizada, ya que el repositorio solo publica safetensors.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada por los metadatos; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura `param2moe` con código personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales y de licencia.

| Modelo | Parametros | Contexto | Licencia | Acceso | Enfoque |
|---|---|---|---|---|---|
| AyurParam2-research-preview | 17,4 B (MoE, activos no disponibles) | no disponible | Apache 2.0 | Gated | Ayurveda, en/hi |
| Modelos médicos generalistas (p. ej. Meditron, BioMistral) | 7-70 B | 2K-32K según versión | Varía (a menudo restrictiva) | Abierto | Medicina general, principalmente inglés |
| Modelos MoE abiertos generalistas (p. ej. Mixtral 8x7B) | 46,7 B (12,9 B activos) | 32K | Apache 2.0 | Abierto | Propósito general, multilingüe |

La comparativa con modelos concretos no puede cerrarse con datos de benchmarks porque no se han publicado métricas para AyurParam2 en la información disponible.

## Limitaciones y advertencias

- Modelo en vista previa de investigación: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación externa.
- Contenido médico: existe riesgo elevado de alucinación en recomendaciones terapéuticas, dosis de hierbas o interacciones; no debe usarse como sustituto de criterio clínico profesional.
- Idiomas limitados a inglés e hindi; el rendimiento en castellano no está soportado ni evaluado.
- Longitud de contexto desconocida, lo que impide planificar casos de uso que requieran ventanas largas.
- Requiere `trust_remote_code=True` por el código personalizado `param2moe`, lo que implica ejecutar código no auditado en el entorno de inferencia.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en CI/CD.
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de benchmarks y de documentación de entrenamiento impide evaluar sesgos y riesgos de dominio.
- No se publican versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin trabajo adicional.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bharatgenai/AyurParam2-research-preview
- Paper 1 (referencia arXiv en metadatos): https://arxiv.org/abs/2510.25409
- Paper 2 (referencia arXiv en metadatos): https://arxiv.org/abs/2511.02374
