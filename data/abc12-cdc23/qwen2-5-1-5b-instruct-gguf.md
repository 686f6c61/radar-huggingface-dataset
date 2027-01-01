# ABC12-CDC23/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Qwen2.5-1.5B-Instruct-GGUF es una cuantización en formato GGUF del modelo instructivo Qwen2.5-1.5B-Instruct, desarrollado por el equipo Qwen de Alibaba Cloud y redistribuido en el repositorio ABC12-CDC23. Se trata de un modelo de lenguaje causal de 1.540 millones de parámetros (1.310 millones sin contar los embeddings) orientado a generación de texto conversacional, con soporte de contexto completo de 32.768 tokens y hasta 8.192 tokens de generación.

El modelo resuelve el problema de desplegar un LLM instructivo en entornos con recursos limitados: al estar cuantizado en GGUF (desde q2_K hasta q8_0), puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp, manteniendo las capacidades de instrucción, generación de código, matemáticas, salida estructurada en JSON y comprensión de datos tabulares de la familia Qwen2.5.

Es relevante ahora porque permite integrar un asistente conversacional de contexto largo (32K) en portátiles, dispositivos de borde o servidores sin GPU dedicada, con licencia Apache 2.0 que facilita el uso comercial, y con un tamaño de pesos de 1,78 mil millones de parámetros totales registrados en el Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, bias en QKV y embeddings atados |
| Parametros totales | 1.540 millones (1,78B según metadatos del Hub incluyendo embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (generación hasta 8.192 tokens) |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | Inglés declarado en el repo; la familia Qwen2.5 soporta más de 29 idiomas según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Capas: 28. Atención GQA: 12 cabezas para Q y 2 para KV.

## Arquitectura y entrenamiento

El modelo es un transformer causal con 28 capas, atención con query-key-value bias, RoPE para codificación posicional, activación SwiGLU y normalización RMSNorm, con embeddings de entrada y salida atados. Usa Grouped Query Attention (GQA) con 12 cabezas de query y 2 de key-value, lo que reduce el coste de memoria KV durante la inferencia. El entrenamiento incluyó una fase de preentrenamiento y otra de post-entrenamiento (instrucción), según la model card.

La model card indica que la familia Qwen2.5 incorpora modelos expertos especializados en código y matemáticas, mejoras en seguimiento de instrucciones, generación de textos largos, comprensión de datos estructurados (tablas) y salida JSON. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. El repositorio referencia el informe técnico arXiv:2407.10671 y el blog de Qwen2.5 para los detalles.

## Capacidades

- Generación de texto y conversación multi-turno en inglés (el repo declara `en` como idioma; la familia soporta más de 29 idiomas).
- Razonamiento y resolución de problemas de matemáticas y código (mejoras destacadas en la familia Qwen2.5).
- Generación de texto largo, con hasta 8.192 tokens de salida y contexto de 32.768 tokens.
- Comprensión y generación de datos estructurados, incluyendo tablas y salidas en formato JSON.
- Seguimiento de instrucciones y robustez frente a diversidad de system prompts.
- Soporte de modo conversacional en llama.cpp (`-co -cnv`).
- Capacidades multilingües heredadas de la familia Qwen2.5 (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en equipos sin GPU: el modelo puede ejecutarse con llama.cpp en CPU usando cuantizaciones q4_K_M o q5_K_M, ofreciendo respuestas en modo chat con contexto de 32K tokens, adecuado para aplicaciones de escritorio o de borde.
- Generación y validación de JSON en pipelines de datos: su capacidad para salida estructurada permite usarlo como extractor de entidades o generador de objetos JSON en procesos ETL con requisitos estrictos de formato.
- Resumen de documentos largos: el contexto de 32.768 tokens permite procesar informes o artículos extensos en una sola pasada, sin necesidad de trocear el texto, en tareas de resumen o extracción de información.
- Prototipado rápido de chatbots: al caber en memoria de una GPU de consumo o en un portátil, es adecuado para validar flujos conversacionales y prompts de sistema antes de escalar a modelos mayores.
- Asistencia básica de programación en entornos de desarrollo integrado locales: la familia Qwen2.5 mejora en código, y la cuantización permite autocompletar o explicar fragmentos de código sin conexión a la nube.
- Análisis de tablas y datos estructurados: el modelo puede responder preguntas sobre tablas proporcionadas en el contexto y generar resúmenes o transformaciones en texto o JSON.
- Clasificación y etiquetado de texto en lote: con licencia Apache 2.0 y bajo coste de inferencia, puede usarse en servidores modestos para categorizar tickets, reseñas o correos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card remite al blog de Qwen2.5, a la documentación de benchmarks de cuantización (`qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html`) y a los resultados de memoria y throughput (`qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html`), pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa según cuantización): q2_K en torno a 1 GB, q4_K_M en torno a 1,1-1,2 GB, q5_K_M en torno a 1,3-1,4 GB, q8_0 en torno a 1,8-2 GB, adicionalmente la caché KV para contexto largo.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente para cuantizaciones q4/q5; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente y con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090, etc.), y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (recomendado por la model card, con `llama-cli` y modo conversacional `-co -cnv`), y otros motores compatibles con GGUF como Ollama o servidores compatibles con la API de OpenAI según la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card enlaza a la página de speed benchmark de Qwen para valores de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-GGUF (este repo) | 1.540 M (1,78B en metadatos) | 32.768 tokens | Apache 2.0 | GGUF | Cuantizaciones q2_K a q8_0 |
| Qwen2.5-1.5B-Instruct (original) | 1.540 M | 32.768 tokens | Apache 2.0 | safetensors | Pesos bfloat16/float16 de referencia |
| Llama 3.2 1B Instruct | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | Alternativa de tamaño similar de Meta, no cubierta en la búsqueda |
| Gemma 2 2B | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información | Alternativa de tamaño similar de Google, no cubierta en la búsqueda |

No se dispone de datos de rendimiento comparativo en la información proporcionada; las filas de modelos alternativos se incluyen solo como referencia de categoría y sus especificaciones no están verificadas en esta búsqueda.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM de 1,5B parámetros, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados; requiere validación en producción.
- Idioma declarado: el repositorio indica únicamente `en`, aunque la familia Qwen2.5 soporta más de 29 idiomas; el rendimiento real en español u otros idiomas no está verificado en esta información.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; los modelos entrenados con datos web suelen heredar sesgos de dichos datos.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas en el repositorio.
- Cuantización: las versiones q2_K y q3_K_M degradan la calidad respecto a los pesos originales; para producción se recomienda q4_K_M o superior.
- Longitud de contexto: aunque el contexto es de 32.768 tokens, el rendimiento puede degradarse en ventanas muy largas; la generación máxima es de 8.192 tokens.
- Repositorio de terceros: el repo ABC12-CDC23 redistribuye el modelo de Qwen/Qwen2.5-1.5B-Instruct-GGUF; conviene verificar la integridad de los archivos frente al repositorio oficial.
- Capacidades no documentadas: no hay evidencia en la información disponible de soporte de tool calling, visión o modo de razonamiento extendido en este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ABC12-CDC23/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía de llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantización: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Informe técnico arXiv:2407.10671: https://arxiv.org/abs/2407.10671
