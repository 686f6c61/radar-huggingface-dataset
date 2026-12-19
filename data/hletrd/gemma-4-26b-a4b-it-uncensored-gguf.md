# hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` es una cuantización en formato GGUF del modelo `google/gemma-4-26B-A4B-it`, una variante Mixture-of-Experts (MoE) de la familia Gemma 4 de Google DeepMind. El autor del repositorio, `hletrd`, ha aplicado una técnica de "abliteration" (eliminación de la dirección de rechazo en los pesos) para reducir drásticamente las tasas de negativa ante peticiones potencialmente dañinas, y ha publicado el resultado en múltiples niveles de cuantización para su uso con llama.cpp.

El modelo base es multimodal (texto e imagen; el audio está reservado a las variantes E2B, E4B y 12B de la familia) y está diseñado como razonador con modos de pensamiento configurables, soporte nativo de function calling y una ventana de contexto de hasta 256K tokens en los modelos medianos. Con 25.233.142.046 parámetros totales y una arquitectura MoE que activa una fracción de ellos por token, el modelo apunta a despliegues en GPU de consumo y estaciones de trabajo.

La relevancia de esta ficha radica en que combina dos factores poco habituales: por un lado, la eliminación de los mecanismos de rechazo del modelo original (pasando de un 95,0% de negativas en HarmBench a un 2,0%), y por otro, la publicación de métricas de degradación por cuantización (KL, Top-1) que permiten elegir el compromiso entre tamaño y fidelidad. El repositorio ocupa 153,7 GB e incluye archivos `mmproj` separados en BF16 y Q8_0 para entrada de visión y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida: ventana deslizante local intercalada con atención global; capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | No disponible (la nomenclatura "A4B" del modelo base sugiere ~4B activos, pero el dato no se explicita en la información proporcionada) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 (el modelo base pertenece a esa categoría) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M (con imatrix); archivos `mmproj` en BF16 y Q8_0 |
| Idiomas soportados | Más de 140 idiomas según la documentación de la familia Gemma 4; el repositorio no lista idiomas específicos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos `mmproj` separados para multimodalidad |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE dentro de la familia Gemma 4, que combina variantes densas (E2B, E4B, 12B, 31B) y MoE (26B A4B). La atención es híbrida: intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan Keys y Values unificadas y aplican Proportional RoPE (p-RoPE). Los modelos Gemma 4 incorporan además modos de pensamiento configurables, soporte nativo del rol `system` y capacidades multimodales (texto, imagen con relación de aspecto y resolución variables; vídeo; audio en las variantes pequeñas).

El proceso de abliteration aplicado por `hletrd` modifica los pesos para suprimir la dirección de rechazo, sin reentrenamiento adicional documentado. Las métricas publicadas comparan el modelo base con la versión abliterada en BF16: la tasa de negativa en HarmBench cae del 95,0% (190/200) al 2,0% (4/200), mientras que la tasa de negativa segura en XSTest se mantiene en 0,0% (0/50) en ambos y en Alpaca pasa del 2,5% al 2,0%. La divergencia KL de 3 textos frente al base es de 0,0823, y la prueba de cordura (sanity) se mantiene en 5/5. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Capacidades multimodales: entrada de texto e imagen con soporte de relación de aspecto y resolución variables; entrada de audio mediante los archivos `mmproj` incluidos en el repositorio.
- Generación de código y matemáticas, con mejoras notables en benchmarks de programación según la documentación de Gemma 4.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y razonamiento multi-paso para flujos autónomos.
- Multilingüismo en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Comportamiento "uncensored": tasas de rechazo muy reducidas (2,0% en HarmBench) tras la abliteration.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 256K tokens y al soporte nativo del rol `system`, lo que permite mantener instrucciones de negocio persistentes y un historial extenso sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores, con la ventaja de que las cuantizaciones Q4_K_XL y superiores conservan un Top-1 del 69,69% o más frente a la referencia BF16.
- Agentes autónomos multi-paso: las capacidades agénticas y el razonamiento con modos de pensamiento configurables permiten orquestar tareas que requieren planificación, uso de herramientas y verificación intermedia.
- Análisis de documentos e imágenes: la entrada multimodal (texto e imagen) con soporte de resolución variable permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Investigación en seguridad y alineación: la versión abliterada, con métricas explícitas de reducción de rechazo (HarmBench del 95,0% al 2,0%) y de divergencia KL (0,0823), sirve como objeto de estudio para evaluar el impacto de la supresión de la dirección de rechazo en modelos MoE.
- Despliegue en estaciones de trabajo con memoria limitada: las cuantizaciones IQ4_XS (13,918 GB) e IQ3_M (12,393 GB) permiten ejecutar el modelo en GPU de consumo de gama alta, a costa de un aumento del KL medio (1,9382 y 2,7268 respectivamente).
- Procesamiento de audio local: los archivos `mmproj` en BF16 y Q8_0 habilitan entrada de audio en llama.cpp sin depender de servicios externos.

## Benchmarks y rendimiento

Métricas de abliteration (modelo base frente a la versión abliterada en BF16):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL de 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0% (190/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0% (4/200) | 0,0% (0/50) | 2,0% | 0,0823 | 5/5 |

Métricas de cuantización (evaluadas en NVIDIA GB10 con llama.cpp `-ngl 99`, sobre WikiText-2, chat nativo y texto reservado frente a la referencia BF16 abliterada):

| Quant | Tamaño | bpw | KL medio | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,860 GB | 8,52 | 0,6985 | 0,4369 | 78,00% | 7/7 |
| Q6_K_XL | 23,086 GB | 7,32 | 0,7492 | 0,4448 | 76,91% | 7/7 |
| Q5_K_XL | 19,718 GB | 6,25 | 0,8876 | 0,5645 | 74,73% | 7/7 |
| Q4_K_XL | 17,242 GB | 5,47 | 1,2124 | 0,8880 | 69,69% | 7/7 |
| Q4_K_M | 16,796 GB | 5,33 | 1,4613 | 1,0752 | 65,17% | 7/7 |
| IQ4_XS | 13,918 GB | 4,41 | 1,9382 | 1,4714 | 60,22% | 7/7 |
| IQ3_M | 12,393 GB | 3,93 | 2,7268 | 2,1999 | 53,04% | 7/7 |
| Q2_K_XL | 10,787 GB | 3,42 | 3,5576 | 2,9771 | 49,28% | 7/7 |
| IQ2_M | 10,476 GB | 3,32 | 4,0127 | 3,7772 | 42,97% | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw están marcadas por el autor como destinadas a entornos con memoria limitada. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base ni de la versión abliterada.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 10,476 GB (IQ2_M) hasta 26,860 GB (Q8_0) solo para los pesos; hay que añadir la memoria del contexto (hasta 256K tokens en el modelo base) y, si se usa multimodalidad, el `mmproj` correspondiente.
- GPU recomendadas: el autor evaluó en NVIDIA GB10 con `-ngl 99`; por tamaño, Q4_K_XL (17,242 GB) y superiores encajan en GPU de gama alta con 24 GB o más (RTX 4090, RTX 3090) y en aceleradores de servidor (A100, H100).
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantizaciones Q4_K_XL o inferiores; las variantes IQ4_XS, IQ3_M, Q2_K_XL e IQ2_M permiten bajar a GPUs de 12-16 GB con pérdida de calidad progresiva.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 16384`), y por extensión cualquier runtime compatible con GGUF (Ollama, LM Studio); el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` | 25,23B totales (MoE) | Hasta 256K (familia) | Texto, imagen, audio (vía `mmproj`) | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 25,23B totales (MoE) | Hasta 256K | Texto e imagen; audio solo en E2B, E4B y 12B | Apache 2.0 | Pesos originales en Hugging Face |
| Gemma 4 31B Dense | 30,7B | Hasta 256K | Texto e imagen | Apache 2.0 | Pesos originales en Hugging Face |
| Gemma 4 12B Unified | 11,95B | 128K-256K según variante | Texto, imagen y audio | Apache 2.0 | Pesos originales en Hugging Face |

La diferencia principal frente al modelo base es la abliteration (HarmBench refusal del 2,0% frente al 95,0%) y el formato GGUF cuantizado, que reduce el tamaño de 25,23B parámetros en BF16 a entre 10,476 GB y 26,860 GB según la cuantización. Frente a la variante 31B Dense, el MoE 26B A4B ofrece un coste de inferencia menor al activar solo una fracción de parámetros, a cambio de una gestión de memoria más compleja. No se dispone de comparativas de rendimiento frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo (HarmBench refusal del 2,0%): el modelo puede generar contenido dañino, ilegal o inseguro sin negarse, lo que exige filtros y políticas de uso externas en producción.
- La divergencia KL de 0,0823 frente al modelo base indica una alteración medible de la distribución de salida; no se documenta el impacto en tareas específicas más allá de las métricas de rechazo y cordura.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M) degradan notablemente la calidad: el KL medio sube de 1,2124 en Q4_K_XL a 4,0127 en IQ2_M y el Top-1 cae del 69,69% al 42,97%.
- El repositorio no lista idiomas soportados ni datos de sesgo; la documentación de la familia menciona más de 140 idiomas, pero no hay evaluación específica para esta versión abliterada.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de pesos (abliteration) y el uso de contenido generado sin filtros son responsabilidad del usuario.
- El repositorio ocupa 153,7 GB, por lo que descargar todas las cuantizaciones requiere espacio considerable; conviene seleccionar únicamente el archivo y el `mmproj` necesarios.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión, lo que limita la comparación objetiva con otros modelos.
- El modelo base tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-18, por lo que su validación comunitaria es inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv del repositorio: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF/blob/main/accuracy-by-size.csv
