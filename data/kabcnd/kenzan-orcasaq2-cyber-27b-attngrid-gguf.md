# kabcnd/Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF

## Resumen

Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF es una cuantización GGUF de un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) orientado a ciberseguridad y sin censura, publicado por el usuario kabcnd en Hugging Face. El modelo deriva de orcarouter/OrcaSAQ-2-Cyber-27B-Uncensored-GGUF, que a su vez se construye sobre la base orcarouter/Qwen3.8-27B-Uncensored. La ficha del repositorio lo etiqueta como compatible con Apple Silicon y específicamente optimizado para Mac Mini M6 con 16 GB de memoria unificada, empleando la cuantización IQ2_XXS con calibración imatrix.

La propuesta del modelo es ofrecer un asistente conversacional especializado en tareas de ciberseguridad (análisis de vulnerabilidades, reconocimiento, explicación de técnicas ofensivas y defensivas) sin los filtros de rechazo habituales de los modelos alineados comercialmente. El repositorio incluye además las etiquetas "kenzan", "attngrid" y "pingrid", que sugieren modificaciones de atención o enrutamiento propias del autor, aunque la información pública disponible no detalla su funcionamiento.

La relevancia del modelo es doble: por un lado, demuestra que es posible ejecutar un modelo de 27B en hardware de consumo con memoria unificada de 16 GB mediante cuantizaciones agresivas de 2 bits; por otro, plantea consideraciones éticas y legales importantes al tratarse de un modelo explícitamente "uncensored" en un dominio sensible. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8-27B según el campo base_model); modificaciones "AttnGrid"/"PinGrid" no documentadas |
| Parametros totales | 27.320.697.856 (≈27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS con imatrix (única cuantización publicada en este repo) |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 11,7 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |
| Descargas / likes | 88 / 1 |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del checkpoint orcarouter/OrcaSAQ-2-Cyber-27B-Uncensored, que a su vez parte de orcarouter/Qwen3.8-27B-Uncensored. La arquitectura subyacente es, por tanto, un transformer decoder-only de la familia Qwen (etiquetado como "qwen35"/"qwen3.8" en los tags), con 27.320.697.856 parámetros. Las etiquetas "kenzan", "attngrid" y "pingrid" apuntan a posibles modificaciones en el mecanismo de atención o en el enrutamiento de capas introducidas por el autor de la cuantización o del modelo base, pero no hay documentación pública que describa en qué consisten ni qué efecto tienen sobre el rendimiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. El calificativo "Uncensored" sugiere que se ha reducido o eliminado el ajuste de rechazo, pero no se detalla la metodología. La cuantización IQ2_XXS con imatrix (importance matrix) es una técnica de llama.cpp que usa estadísticas de activación para minimizar la pérdida de calidad a 2 bits, lo que permite comprimir un modelo de 27B a unos 11,7 GB. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, ruso y chino.
- Asistencia en tareas de ciberseguridad: análisis de vulnerabilidades, explicación de técnicas ofensivas y defensivas, reconocimiento, interpretación de herramientas de pentesting.
- Modo "uncensored": ausencia de filtros de rechazo en temas sensibles, incluido contenido de seguridad ofensiva.
- Razonamiento técnico y explicación de conceptos de seguridad, redes y sistemas.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües limitadas a en, ru, zh según los tags.
- Capacidades de visión o audio: no disponibles.
- Modo "thinking" explícito: no documentado.

## Casos de uso

- Formación en ciberseguridad: el modelo puede explicar técnicas de ataque y defensa, vectores de vulnerabilidad y contramedidas en un entorno de laboratorio o aula, sin los bloqueos habituales de modelos alineados, lo que resulta útil para instructores que necesitan material realista.
- Análisis de informes de pentesting: dado un informe técnico, el modelo puede resumir hallazgos, priorizar riesgos y proponer mitigaciones, aprovechando su especialización en el dominio.
- Redacción de políticas de seguridad: generación de borradores de políticas, procedimientos y guías de hardening a partir de requisitos concretos.
- Asistencia en CTFs y laboratorios: explicación paso a paso de retos de explotación, análisis de binarios o interpretación de tráfico, en un contexto controlado y educativo.
- Ejecución local en Apple Silicon: gracias a la cuantización IQ2_XXS (≈11,7 GB) y a la etiqueta "apple-silicon"/"mac-mini-m6"/"16gb", puede desplegarse en un Mac con 16 GB de memoria unificada para uso offline y privado, sin enviar datos sensibles a la nube.
- Investigación sobre alineación y seguridad: estudiar el comportamiento de modelos "uncensored" en dominios sensibles, comparando respuestas con modelos alineados para analizar sesgos y riesgos.
- Traducción técnica en/ru/zh: conversión de documentación de seguridad entre los tres idiomas soportados, aunque con calidad no verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 11,7 GB en IQ2_XXS, por lo que la inferencia requiere aproximadamente 12-14 GB de memoria (pesos + contexto + overhead).
- GPU recomendadas: no hay datos oficiales; por tamaño, cabría en GPUs con 16 GB o más (RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, A100, H100). En GPUs de 8-12 GB no cabría en esta cuantización sin offloading.
- Consumer GPU: sí, en modelos con 16 GB de VRAM o en Apple Silicon con 16 GB de memoria unificada (Mac Mini M6 según los tags del repo).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. En un Mac Mini M6 con 16 GB se espera un rendimiento moderado por el ancho de banda de memoria y la cuantización de 2 bits, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF | 27,3B | no disponible | IQ2_XXS | apache-2.0 | Gated |
| Modelo base OrcaSAQ-2-Cyber-27B-Uncensored | 27,3B (presumible) | no disponible | GGUF (varias) | no disponible | no disponible |
| Qwen3.8-27B-Uncensored (base raíz) | 27B (presumible) | no disponible | safetensors/GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks) ni de especificaciones detalladas de los modelos base en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido ofensivo, peligroso o legalmente sensible en el ámbito de la ciberseguridad; su uso en producción exige supervisión humana y cumplimiento normativo.
- Riesgo elevado de alucinación en detalles técnicos (comandos, exploits, CVEs), especialmente con cuantización IQ2_XXS, que degrada la precisión frente al modelo en alta precisión.
- Idiomas limitados a inglés, ruso y chino; el castellano no está soportado oficialmente y la calidad sería impredecible.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.
- Licencia apache-2.0 declarada, pero el acceso es restringido (gated) y las condiciones del modelo base pueden imponer restricciones adicionales; verificar antes de uso comercial.
- Cuantización de 2 bits: pérdida de calidad esperada en razonamiento complejo y código respecto a FP16/BF16.
- Sin benchmarks publicados: no hay evidencia objetiva de rendimiento frente a alternativas.
- El repositorio tiene muy poca tracción (88 descargas, 1 like) y procede de un autor individual; la fiabilidad y el mantenimiento no están garantizados.
- Las modificaciones "AttnGrid"/"PinGrid" no están documentadas, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF
- Modelo base (GGUF): https://huggingface.co/orcarouter/OrcaSAQ-2-Cyber-27B-Uncensored-GGUF
- Modelo base raíz: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
