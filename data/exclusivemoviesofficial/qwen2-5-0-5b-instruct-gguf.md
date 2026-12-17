# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es una reedición en formato GGUF de los pesos del modelo Qwen2.5-0.5B-Instruct de Alibaba Cloud (Qwen Team), publicada por el usuario ExclusiveMoviesOfficial. Se trata de un modelo de lenguaje causal de 0,49 mil millones de parámetros (0,36B sin contar los embeddings), con 24 capas y ajuste por instrucciones, pensado para ejecutarse en hardware muy modesto mediante llama.cpp.

El repositorio no aporta entrenamiento ni evaluación propios: replica los archivos del repositorio oficial Qwen/Qwen2.5-0.5B-Instruct-GGUF (revisión `9217f5db79a29953eb74d5343926648285ec7e67`) y añade dos ficheros convertidos (`qwen2.5-0.5b-instruct-fp16-conv.gguf` y `qwen2.5-0.5b-instruct-q4_k_m-conv.gguf`). Su relevancia es práctica: permite desplegar un asistente conversacional de contexto largo (32.768 tokens) en CPU o GPU de gama baja con licencia Apache 2.0.

La ficha describe el modelo base subyacente según la model card de los autores originales, indicando explícitamente qué afirmaciones proceden de Qwen Team y no del republicador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV en atención y embeddings ligados |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32.768 tokens (generación de hasta 8.192 tokens) |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0; además fp16-conv y q4_k_m-conv añadidos por el republicador |
| Idiomas soportados | La model card declara más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, etc.); los metadatos del Hub solo etiquetan `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Capas | 24 |
| Cabezas de atención | GQA: 14 para Q y 2 para KV |
| Tamaño del repositorio | 6,8 GB |
| Descargas / likes | 4.313 descargas / 0 likes |

## Arquitectura y entrenamiento

Arquitectura transformer causal estándar con 24 capas, atención con Grouped Query Attention (14 cabezas de consulta y 2 de clave/valor), RoPE para codificación posicional, activación SwiGLU, normalización RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras ligados a la capa de salida. El modelo tiene 0,49B parámetros totales, de los cuales 0,36B son no-embedding.

El entrenamiento fue realizado por Qwen Team en dos fases (pretraining y post-training) sobre el modelo base Qwen2.5-0.5B, con mejoras declaradas frente a Qwen2 en conocimiento, código, matemáticas, seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados y robustez ante diversidad de system prompts. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. El repositorio de ExclusiveMoviesOfficial no modifica los pesos: los ficheros compartidos con el origen son byte-idénticos según hashes sha256 verificados el 2026-12-09.

## Capacidades

- Generación de texto conversacional con ajuste por instrucciones.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 0,5B.
- Generación de código y matemáticas (mejoradas respecto a Qwen2 según los autores).
- Comprensión y generación de datos estructurados, incluido JSON.
- Generación de textos largos (hasta 8K tokens) y contexto de hasta 32.768 tokens.
- Multilingüe según la model card (más de 29 idiomas); los metadatos del Hub solo declaran inglés.
- Soporte de modo conversacional en llama.cpp (`-cnv`).
- No se documenta soporte explícito de tool calling, function calling, agentes o visión en la información disponible.

## Casos de uso

- Asistente conversacional local en CPU: con cuantizaciones q4_K_M o q5_K_M el modelo cabe en unos pocos cientos de MB de RAM y puede ejecutarse con llama.cpp en portátiles sin GPU, gestionando diálogos multi-turno con un contexto de hasta 32.768 tokens.
- Clasificación y etiquetado de texto en pipelines: su tamaño reducido permite procesar grandes volúmenes de documentos en lotes con bajo coste computacional, usando prompts de sistema para fijar categorías.
- Generación de JSON y salidas estructuradas: la model card destaca mejoras en generación de JSON, útil para extraer campos de formularios o respuestas de API en aplicaciones backend.
- Prototipado rápido de chatbots: al ser un GGUF con licencia Apache 2.0, sirve para validar flujos conversacionales antes de migrar a modelos mayores, con la misma interfaz de llama.cpp.
- Educación y demos offline: permite ejecutar un asistente en entornos sin conexión (aulas, dispositivos embebidos) gracias a su huella de memoria mínima.
- Filtrado y resumen de correos o tickets: con 32K de contexto puede resumir hilos largos y extraer acciones, aunque la calidad estará limitada por el tamaño del modelo.
- Generación de código asistida en editores ligeros: puede completar fragmentos y explicar código en entornos con recursos restringidos, aunque no se recomienda para tareas complejas de ingeniería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog de Qwen2.5 y a la documentación de Qwen para evaluaciones detalladas y comparativas de cuantización, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,4-0,6 GB en q4_K_M, 0,7-0,9 GB en q8_0 y alrededor de 1 GB en fp16 (los pesos son 0,49B parámetros).
- GPU recomendadas: cualquier GPU consumer sirve; RTX 3060, RTX 4090 o incluso iGPU con suficiente memoria compartida. En GPU de datacenter (A100, H100) el modelo queda sobredimensionado para la GPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM; también en CPU pura.
- Opciones de despliegue: llama.cpp (recomendado por la model card), Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; la model card enlaza a la documentación de Qwen para benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (GGUF, origen) | 0,49B | 32.768 tokens | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-0.5B-Instruct-GGUF) |
| Qwen2.5-0.5B-Instruct-GGUF (esta réplica) | 0,49B | 32.768 tokens | Apache 2.0 | Hugging Face (ExclusiveMoviesOfficial) |
| Qwen2-0.5B-Instruct | 0,5B | 32.768 tokens | Apache 2.0 | Hugging Face (Qwen) |
| SmolLM2-360M-Instruct | 0,36B | 8.192 tokens (según documentación pública) | Apache 2.0 | Hugging Face (HuggingFaceTB) |

La réplica de ExclusiveMoviesOfficial es funcionalmente idéntica al repositorio oficial de Qwen salvo por dos ficheros convertidos adicionales; la comparativa de rendimiento entre modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Tamaño muy reducido (0,49B): capacidad de razonamiento y conocimiento factual limitada; alta probabilidad de alucinaciones en preguntas abiertas o especializadas.
- Los metadatos del Hub solo etiquetan inglés, aunque la model card declara más de 29 idiomas; el rendimiento real en castellano no está verificado en la información disponible.
- El repositorio no ha sido entrenado, ajustado ni evaluado por el republicador; las afirmaciones de rendimiento son de Qwen Team.
- Los ficheros `-conv.gguf` añadidos no proceden del repositorio oficial y su proceso de conversión no está detallado en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; conviene conservar la atribución a Qwen Team.
- No se documenta soporte de tool calling ni de agentes; para flujos con herramientas conviene usar modelos mayores de la misma familia.
- El contexto de 32.768 tokens es el máximo declarado; la generación está limitada a 8.192 tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF
- Repositorio oficial de origen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía de llama.cpp para Qwen: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantización: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Artículo Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Procedencia detallada de ficheros: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
