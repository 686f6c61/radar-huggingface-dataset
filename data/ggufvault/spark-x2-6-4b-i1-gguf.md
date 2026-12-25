# ggufvault/Spark-X2.6-4B-i1-GGUF

## Resumen

Spark-X2.6-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, publicada por el usuario ggufvault el 15 de diciembre de 2026. El modelo base cuenta con 4.112.079.360 parámetros (4,11B) y una arquitectura propietaria denominada Spark2_5ForCausalLM, orientada a generación de texto conversacional con una longitud de contexto máxima declarada de 1.048.576 tokens, lo que lo sitúa como un modelo compacto con ventana de contexto extremadamente amplia.

El problema que resuelve es el despliegue local de un modelo de 4B parámetros con contexto ultra largo y capacidad de razonamiento: al distribuirse en cuantizaciones IQ* (Image Quant), el repositorio ocupa únicamente 7,2 GB, permitiendo ejecutar el modelo en hardware de consumo con herramientas como llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin necesidad de GPUs de datacenter. La licencia Apache 2.0 y la compatibilidad con plantillas Jinja (soporte de bloques de herramientas y razonamiento configurable) facilitan su integración en flujos de desarrollo.

Esta ficha es relevante ahora porque el ecosistema de modelos abiertos de 4B con contexto de 1M tokens es todavía escaso, y la cuantización permite aprovechar dicha ventana en estaciones de trabajo individuales. No obstante, los datos de rendimiento y la arquitectura interna no están publicados en la información disponible, lo que exige cautela en su evaluación en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (custom_code, transformers) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales compactas con protección Q8_0 en embeddings y tensores de salida); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado ggufvault/Spark-X2.6-4B-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (biblioteca declarada: transformers; runtime llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

Metadatos adicionales: repositorio de 7,2 GB; etiquetas custom_code, conversational, endpoints_compatible; perfil de cuantización "sota_protect" con corpus de referencia bartowski_v6; configuración de muestreo por defecto: temperature=1.0, top_p=0.95, top_k=-1, repetition_penalty=1.0.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Spark2_5ForCausalLM, una implementación de transformer causal con tokenizador y plantilla de chat propios (heredados de XHToken/Spark-X2.6-4B), dada de alta en transformers con código personalizado (custom_code). La plantilla Jinja embebida en los archivos GGUF expone dos capacidades de diseño: un canal de razonamiento ("thinking channel") con esfuerzo configurable entre "low" y "high", y un bloque de definición de herramientas (`<tools>`) que permite function calling estructurado. El token de fin de secuencia es `<｜end▁of▁sentence｜>` y se recomienda su uso con el modo `--jinja`.

Los datos de entrenamiento del modelo base no están publicados en la información disponible (tokens entrenados, composición del dataset, uso de RLHF o DPO: no disponible). Sí se documenta el proceso de cuantización: se utilizó el corpus de calibración "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibración). Las cuantizaciones IQ* aplican protección en tensores de salida y embeddings mediante Q8_0. La innovación técnica destacable a nivel de repositorio es la ventana de 1M tokens combinada con cuantizaciones no lineales que mantienen el tamaño total en 7,2 GB.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja2 embebida en el GGUF.
- Modo de razonamiento explícito gestionado mediante etiquetas think, con dos niveles de esfuerzo declarados (low y high).
- Soporte de tool calling / function calling estructurado (bloque `<tools>` y serialización JSON de funciones en la plantilla).
- Contexto de hasta 1.048.576 tokens, adecuado para tareas de recuperación documental y conversaciones muy largas.
- Capacidad matemática y de código sugerida por el corpus de calibración (GSM8K y Python code instructions); el rendimiento real no está publicado.
- Multilingüe limitado a inglés y chino (en, zh).
- Compatibilidad con endpoints de inferencia estándar (etiqueta endpoints_compatible) y con los principales runtimes GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se documentan capacidades de visión, audio ni agentes autónomos de múltiples pasos; no disponible.

## Casos de uso

- Generación de código asistida en local: la ventana de 1M tokens permite cargar repositorios o ficheros extensos en el prompt, y el soporte de tool calling permite orquestar llamadas a linters, compiladores o APIs desde un IDE conectado a Ollama o llama.cpp.
- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto muy largo, lo que permite adjuntar historiales completos de incidencias y políticas internas sin truncados agresivos, útil en despliegues On-Prem con licencia Apache 2.0.
- Razonamiento matemático y tutoría: el canal de razonamiento con esfuerzo configurable (high/low) permite ajustar el coste de cómputo en problemas tipo GSM8K frente a respuestas rápidas en preguntas simples.
- Procesamiento de documentos extensos en inglés o chino: resúmenes, extracción de datos y preguntas sobre PDFs o contratos de hasta un millón de tokens, aprovechando la ventana declarada; se recomienda validar empíricamente la calidad en contextos tan largos.
- Integración en pipelines de CI/CD para revisión de código: el modelo puede actuar como revisor estático invocando herramientas a través del bloque `<tools>` y devolver comentarios estructurados, con una huella de VRAM reducida respecto a modelos de 30B+.
- Asistentes de escritorio y entornos sin GPU de datacenter: al caber en cuantización IQ3_M o IQ4_XS en GPUs de consumo (RTX 4090, e incluso tarjetas con 6-8 GB), permite desplegar un chatbot con razonamiento y herramientas en estaciones de desarrollador usando LM Studio o Jan.
- Aplicaciones de búsqueda y resumen sobre corpus personales: mediante RAG con ventana de 1M tokens se pueden concatenar decenas de documentos antes de preguntar, con preferencia por inglés y chino dado el soporte idiomático declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se incluyen métricas de MMLU, HumanEval, GSM8K ni de evaluación de contexto largo, por lo que no es posible comparar numéricamente la calidad del modelo cuantizado con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 7,2 GB; con cuantizaciones IQ3_M o IQ4_XS el peso se reduce y cabría en GPUs de consumo con 6-8 GB de VRAM, dejando margen para la caché KV (que crecerá con el contexto usado; a 1M tokens la caché KV puede superar los propios pesos, por lo que el contexto efectivo dependerá de la VRAM disponible).
- GPUs recomendadas: no hay especificaciones del autor; en términos generales, RTX 4090 (24 GB) o superiores permiten IQ4_NL con contexto medio-alto; A100/H100 permitirían aprovechar contextos mucho mayores.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en cuantizaciones IQ3_M/IQ4_XS; el contexto máximo real estará limitado por la VRAM.
- Opciones de despliegue: llama.cpp (referencia del autor), Ollama, LM Studio, Jan y Open WebUI; se indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se han encontrado en la información disponible comparativas oficiales con modelos de la misma categoría; no obstante, se ofrecen alternativas generales de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-i1-GGUF | 4,11B | 1.048.576 tokens | apache-2.0 | GGUF IQ4_NL/IQ4_XS/IQ3_M y K-quants en repo separado | Ventana de 1M y razonamiento configurable; sin benchmarks publicados |
| Llama-3.2-3B-Instruct (referencia) | ~3,2B | 128K tokens | Llama Community License | Amplia (GGUF oficial) | Menor contexto; ecosistema maduro |
| Qwen2.5-3B-Instruct (referencia) | ~3B | 32K tokens | Apache 2.0 | Amplia (GGUF oficial) | Soporte multilingüe amplio; contexto reducido |
| Gemma-3-4B-it (referencia) | ~4B | 128K tokens | Gemma Terms of Use | Amplia | Multimodal en algunas variantes; licencia restrictiva |

Los datos de rendimiento de los modelos comparados no se han incluido en la información proporcionada; las filas se basan en conocimiento general y deben verificarse antes de usarse en una decisión de producción.

## Limitaciones y advertencias

- No se han publicado benchmarks del modelo base ni del cuantizado: la calidad real (razonamiento, matemáticas, código) es una incógnita y debe validarse empíricamente.
- La etiqueta custom_code indica que la arquitectura Spark2_5ForCausalLM requiere código personalizado; su soporte en algunos frameworks (vLLM, TGI) no está confirmado, y la opción segura es llama.cpp y derivados.
- El contexto máximo de 1M tokens es una declaración del autor; el uso efectivo estará limitado por la VRAM para la caché KV y por la posible degradación de la atención en longitudes extremas, que no ha sido evaluada.
- Idiomas limitados a ingestión y chino (en, zh); el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Riesgo de alucinación estándar en modelos de 4B; el modo de razonamiento y las herramientas no eliminan el riesgo y pueden requerir validación externa.
- Licencia Apache 2.0: uso comercial permitido con atribución, pero conviene revisar los términos del modelo base y del tokenizador (heredados de XHToken/Spark-X2.6-4B).
- Los cuantizados IQ3_M pueden degradar tareas sensibles al detalle (matemáticas, código); para producción se recomienda IQ4_NL o las K-quants del repositorio ggufvault/Spark-X2.6-4B-GGUF.
- El repositorio tiene 0 likes y 2.120 descargas; no existe validación comunitaria extensa de la calidad de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face (cuantizaciones IQ*): https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Cuantizaciones estándar K-quants: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base preentrenado: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales del modelo.
