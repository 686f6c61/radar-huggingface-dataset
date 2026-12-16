# moltherm5/zen-blog

## Resumen

Zen Blog es un ajuste fino (finetune) de Qwen/Qwen3-8B, un modelo denso de 8.190.735.360 parámetros (8,19B) desarrollado por Hanzo AI y la Zoo Labs Foundation sobre la base de Qwen3-8B de Alibaba Qwen. Está especializado en la generación de entradas de blog, contenido SEO y tareas de escritura estructurada, y añade sobre los pesos base un entrenamiento de identidad ("Hanzo identity training"), un ajuste fino con datos agénticos y un proceso de abliteración (eliminación de la dirección de rechazo en el espacio de activaciones).

El modelo se publica bajo licencia Apache 2.0 heredada del base y con un contexto nativo declarado de 40K tokens. Su relevancia es limitada en el momento actual: la propia model card lo marca como experimental y superado por un modelo de escritura más amplio, zenlm/zen-scribe, y los pesos se mantienen únicamente como checkpoint archivado. El repositorio ocupa 16,4 GB y el registro en el Hub no presenta descargas ni likes.

Se trata, por tanto, de una variante de nicho orientada a contenido editorial y conversacional en inglés, útil como referencia para entender cómo se aplican técnicas de abliteración y ajuste de identidad sobre un Qwen3-8B, pero no recomendable como opción principal en producción frente a su sucesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40K tokens (nativo, segun la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en fp/bf16; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-8B (finetune) |
| Tamano del repositorio | 16,4 GB |
| Pipeline | text-generation |
| Estado | experimental, archivado (sustituido por zenlm/zen-scribe) |

## Arquitectura y entrenamiento

Zen Blog hereda la arquitectura Qwen3 densa del modelo base Qwen/Qwen3-8B, con 8,19B parámetros y una ventana de contexto nativa de 40K tokens. No se introduce ningún cambio estructural respecto al base: el trabajo del autor se limita al ajuste fino de los pesos.

Según la model card, el entrenamiento combina tres componentes: entrenamiento de identidad de Hanzo, ajuste fino con datos agénticos y abliteración. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal. La abliteración implica la modificación de los pesos para suprimir la dirección de rechazo aprendida, lo que afecta al comportamiento del modelo ante solicitudes sensibles y debe tenerse en cuenta en despliegues con requisitos de moderación.

## Capacidades

- Generación de texto en inglés orientada a escritura editorial: entradas de blog, artículos estructurados y contenido SEO.
- Generación conversacional multi-turno mediante plantilla de chat (apply_chat_template).
- Escritura estructurada con secciones, encabezados y organización de contenido largo, aprovechando la ventana de 40K tokens.
- Capacidad de razonamiento y código heredada del base Qwen3-8B, aunque no se documenta ni se evalúa en la model card.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible (el base Qwen3 lo soporta, pero el finetune no lo declara).
- Capacidades de agente y razonamiento multi-paso: no documentadas; el ajuste con datos agénticos sugiere cierta orientación, pero no hay evaluación que lo respalde.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo de pensamiento (thinking): no documentado para este finetune.
- Visión y audio: no soportados.

## Casos de uso

- Generación de entradas de blog y artículos editoriales: el modelo está ajustado específicamente para producir texto estructurado con encabezados y secciones, y su ventana de 40K tokens permite mantener coherencia en piezas largas sin truncar el contexto.
- Contenido SEO a escala: adecuado para generar borradores de páginas orientadas a palabras clave, con estructura repetible y en inglés, integrándolo en un pipeline de publicación que aplique revisión humana posterior.
- Redacción de newsletters y boletines: el modelo puede producir resúmenes y secciones temáticas a partir de un brief, aprovechando su orientación conversacional para iterar sobre el tono.
- Asistente de redacción en herramientas editoriales: integrado vía la API compatible con OpenAI de Hanzo (endpoint `/v1/chat/completions`) o mediante transformers, puede servir de motor de sugerencias dentro de un CMS.
- Generación de documentación técnica en inglés: aunque no está especializado en código, hereda la capacidad del base Qwen3-8B para producir texto técnico estructurado, útil para guías y tutoriales.
- Prototipado de agentes de escritura: el ajuste con datos agénticos permite experimentar con flujos de generación por pasos (esquema, borrador, revisión) en entornos de investigación, siempre con validación manual.
- Base para investigación sobre abliteración: al ser un checkpoint público con abliteración aplicada sobre Qwen3-8B, sirve como referencia para estudiar el efecto de esta técnica en el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,4 GB de pesos, por lo que se necesitan del orden de 18-20 GB de VRAM contando caché KV y overhead de ejecución.
- En cuantización de 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits: alrededor de 5-6 GB. No obstante, el autor no publica versiones cuantizadas (no hay GGUF ni AWQ/GPTQ en el repositorio), por lo que habría que generarlas localmente.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en precisión completa sin problemas; una RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado.
- Consumer GPU: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits; en GPUs de 8 GB solo con cuantización agresiva y contexto reducido.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles con la API de Hanzo; vLLM, llama.cpp y Ollama no están documentados para este checkpoint, aunque al ser un Qwen3 estándar deberían poder adaptarse.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Zen Blog (moltherm5/zen-blog) | 8,19B | 40K | Escritura de blog y SEO, inglés | Apache 2.0 | Experimental, archivado |
| zenlm/zen-scribe | no disponible | no disponible | Escritura general (sucesor declarado) | no disponible | Activo segun la model card |
| Qwen/Qwen3-8B | 8,19B | 40K (nativo) | Modelo generalista, multilingue | Apache 2.0 | Activo, referencia del base |
| Qwen3-8B ajustes comunitarios de escritura | ~8B | 40K | Escritura y contenido | variable | variable |

Frente a Qwen/Qwen3-8B, Zen Blog sacrifica cobertura multilingüe y generalidad a cambio de especialización en escritura editorial en inglés, con el coste adicional de la abliteración. Frente a su sucesor zenlm/zen-scribe, la propia model card recomienda este último, por lo que Zen Blog queda como referencia histórica.

## Limitaciones y advertencias

- Modelo marcado como experimental y superado por zenlm/zen-scribe; los pesos se mantienen como checkpoint archivado, sin mantenimiento esperado.
- La abliteración suprime la dirección de rechazo, lo que puede reducir la capacidad del modelo para declinar solicitudes dañinas; requiere capas de moderación externas en producción.
- Solo soporta inglés según los metadatos; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a un modelo de 8B sin evaluación publicada; no hay benchmarks que respalden su calidad.
- Sin datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que dificulta evaluar sesgos y procedencia de los datos.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que obliga a generarlas localmente para despliegues en hardware limitado.
- El acceso a la API de Hanzo requiere clave y depende de un proveedor externo; el endpoint y el crédito gratuito mencionados en la model card no están verificados en esta ficha.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero al ser un finetune conviene revisar también las condiciones del modelo base Qwen3-8B (también Apache 2.0).

## Enlaces

- Hugging Face: https://huggingface.co/moltherm5/zen-blog
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Sucesor declarado: https://huggingface.co/zenlm/zen-scribe
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Consola de API de Hanzo: https://console.hanzo.ai
