# mavis-ai/Qwen4-Small-MoE-Q4T

## Resumen

Qwen4-Small-MoE-Q4T es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B desarrollada por mavis-ai. Se trata de un derivado cuantizado sin datos de calibración (data-free) del checkpoint oficial BF16 publicado por el equipo Qwen, redistribuido bajo licencia Apache 2.0. No es un fine-tune: no se aplicó ningún tipo de entrenamiento sobre los pesos originales, únicamente una recompresión de los mismos.

El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) multimodal con 35.000 millones de parámetros totales y 3.000 millones activos por token, que acepta texto, imágenes y vídeo como entrada. Su arquitectura combina 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention), 256 expertos enrutados con 8 activos por token más un experto compartido, y una longitud de contexto nativa de 1.048.576 tokens. Adicionalmente incorpora una tabla de embeddings n-gram de 20.000 millones de parámetros leída en la capa 2 y un módulo MTP de 2.000 millones para decodificación especulativa.

La relevancia de esta ficha radica en que el paquete Q4T está diseñado exclusivamente para R.E.V.I.S., un sistema operativo cognitivo local para Apple Silicon, y no funciona en mlx-lm, transformers ni vLLM. Requiere obligatoriamente una tabla n-gram almacenada en un repositorio separado, lo que condiciona por completo su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, cada una seguida de mezcla de expertos |
| Parametros totales | 35B en el modelo base; 14.186.551.187 en los safetensors de este paquete (expertos enrutados trellis + lineales 8-bit) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa en el modelo base) |
| Tipos de cuantizacion | Q4T: expertos enrutados con trellis K4 (4 bits por peso) + lineales no-expertos en 8-bit affine (group size 64); router, gates, normas y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 8 archivos de expertos), con decodificación trellis propietaria |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas Qwen Sparse Attention, cada una seguida de un bloque MoE. El tamaño oculto es 2048, con 256 expertos enrutados de tamaño intermedio 512 y 8 activos por token más un experto compartido. El vocabulario es de 248.320 tokens. A esto se suma una tabla de embeddings n-gram de 20.000 millones de parámetros (160.003.584 filas de 128 valores para bigramas y trigramas) leída en la capa 2, y un módulo MTP (multi-token prediction) de 2.000 millones que actúa como drafter para decodificación especulativa.

Esta distribución Q4T no aplica ningún entrenamiento ni calibración: es una recompresión data-free del checkpoint BF16 oficial (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). Los expertos enrutados se almacenan como tensores con codificación trellis que requieren un kernel de decodificación específico, mientras que los 416 lineales restantes (incluidos embeddings de token y LM head) usan cuantización affine de 8 bits con escala y sesgo reajustados por mínimos cuadrados. El router, las puertas del experto compartido, las puertas de escritura residual, las proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet, la proyección del indexador, las normas y los tensores de estado permanecen en BF16, igual que la torre de visión. El paquete incluye el drafter MTP `Qwen4-35B-A3B-Draft-Q8` junto con su `ProposalHead` (1,14 GB en total).

## Capacidades

- Generación de texto multimodal: acepta entradas de texto, imagen y vídeo, con pipeline `image-text-to-text`.
- Razonamiento y conversación multi-turno con ventanas de hasta 1.048.576 tokens.
- Decodificación especulativa mediante el módulo MTP incluido, que acelera la generación al proponer varios tokens por paso.
- Lectura de una tabla de embeddings n-gram de 20B parámetros que aporta información léxica de bigramas y trigramas en la capa 2.
- Capacidades de agente y razonamiento multi-paso, orientadas al sistema R.E.V.I.S. para IA multi-agente local.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas aparece como no disponible).

## Casos de uso

- Asistencia cognitiva local en macOS: el paquete está diseñado para R.E.V.I.S. v1.3.5 o superior en Apple Silicon, de modo que se usaría como motor de razonamiento y conversación totalmente offline, sin enviar datos a la nube.
- Análisis de documentos e imágenes en local: gracias a la torre de visión en BF16 y al contexto de 1M tokens, puede procesar lotes de documentos escaneados o capturas junto con instrucciones extensas en una sola pasada.
- Procesamiento de vídeo para resumen o descripción: el pipeline image-text-to-text admite vídeo como entrada, lo que permite generar descripciones o extraer información de clips sin infraestructura externa.
- Agentes multi-paso sobre código y ficheros locales: dentro de R.E.V.I.S., el modelo puede encadenar razonamientos sobre un repositorio o un conjunto de documentos manteniendo el estado de conversación entre pasos.
- Generación asistida con decodificación especulativa: el drafter MTP incluido permite acelerar la generación en Mac, útil para tareas interactivas donde la latencia importa más que el throughput bruto.
- Investigación sobre cuantización trellis: el paquete sirve como referencia práctica para estudiar el impacto de la codificación trellis K4 en expertos MoE frente a cuantizaciones affine convencionales.
- Despliegue de un asistente privado en estaciones de trabajo Mac: al requerir solo macOS 27 y R.E.V.I.S., se puede montar un asistente sin GPU dedicada ni servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona figuras de KLD y velocidad medidas con la tabla n-gram de 8 bits, pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos del paquete ocupan 20,20 GB (18,8 GiB) repartidos en un archivo core de 3,94 GB y ocho archivos de expertos de 2,03 GB cada uno. El repositorio completo pesa 22,3 GB.
- Tabla n-gram obligatoria: hay que descargar aparte `mavis-ai/Qwen4-Small-NGram-Q8` (23,04 GB, la estándar) o `mavis-ai/Qwen4-Small-NGram` (40,96 GB, bits completos), situada en una carpeta hermana del paquete.
- Drafter MTP incluido: 1,14 GB adicionales.
- GPU recomendadas: el paquete no está pensado para GPU convencionales; requiere Apple Silicon con macOS 27 o superior y el motor de inferencia integrado en R.E.V.I.S. v1.3.5 o posterior.
- Cabe en consumer GPU: no aplica; no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.5+ en macOS 27+. La caché KV en tiempo de ejecución se almacena en 8 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-Small-MoE-Q4T (este) | 35B totales / 3B activos (14,19B en safetensors) | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. en Apple Silicon |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Pesos BF16 oficiales, ecosistema estándar |
| Qwen4-Max | 2,4T totales (MoE con QSA) | 1M | no disponible | no disponible |

La comparación con Qwen4-Max procede únicamente de una nota de prensa que lo describe como MoE con atención dispersa QSA, 2,4 billones de parámetros y contexto de un millón de tokens; no se dispone de datos de rendimiento comparables. No se han identificado otras alternativas cuantizadas directamente comparables en la información disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM. Solo se ejecuta en R.E.V.I.S. v1.3.5 o superior sobre macOS 27 o posterior.
- Dependencia externa obligatoria: sin una tabla n-gram colocada junto al paquete, la carga se rechaza con el código `unsupportedProfile` antes de cargar nada. Una tabla situada dentro del directorio del paquete tampoco se lee.
- Cuantización data-free: al no usar datos de calibración, la fidelidad respecto al BF16 original puede degradarse en tareas sensibles; no se publican métricas de perplejidad ni KLD en la información disponible.
- Idiomas no declarados: no hay información sobre cobertura lingüística, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización puede amplificarlo en dominios especializados.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero mavis-ai no reclama titularidad sobre el modelo y todos los derechos subyacentes pertenecen al equipo Qwen; conviene revisar el archivo LICENSE incluido.
- Estado del repositorio: 855 descargas y 0 likes en el momento de la consulta, con fecha de creación en diciembre de 2026, lo que sugiere un ecosistema aún poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram de 8 bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla n-gram a bits completos: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X de mavis-ai: https://x.com/mavis_ai_jp
- Nota de prensa sobre Qwen4-Max (referencia externa): https://ai-bot.cn/daily-ai-news/
