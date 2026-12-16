# mavis-ai/Qwen4-Small-MoE-Q5T

## Resumen

mavis-ai/Qwen4-Small-MoE-Q5T es una cuantización de tipo Q5T del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba. Se trata de un derivado cuantizado sin entrenamiento adicional (data-free) que reduce el peso de los 256 expertos enrutados a 5 bits por peso mediante codificación trellis, manteniendo el resto de matrices lineales del modelo de texto en 8 bits afines con group size 64. El modelo base es un mixto de expertos (MoE) de 35 000 millones de parámetros totales con 3 000 millones activos por token, más una tabla de n-gram embeddings de 20 000 millones de parámetros y un módulo MTP (Multi-Token Prediction) de 2 000 millones para decodificación especulativa.

La relevancia de esta ficha radica en su formato propietario y su ecosistema de ejecución: no funciona con mlx-lm, mlx-vlm, transformers ni vLLM, sino únicamente con R.E.V.I.S. (v1.3.5 o posterior) sobre macOS 27 o superior, mediante el motor de inferencia Q.E.L.V.A.R.I. que proporciona los kernels de decodificación trellis. Además, requiere descargar por separado una tabla de n-gram embeddings (repositorio NGram-Q8 o NGram) que debe colocarse junto al directorio del modelo. El contexto nativo es de 1 048 576 tokens y soporta entrada de texto, imágenes y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mixto de expertos; hidden size 2048; 256 expertos enrutados con 8 activos por token más 1 experto compartido; expert intermediate size 512; vocabulario 248320 |
| Parametros totales | 35B en el modelo base (35 000 millones) más 20B de n-gram embedding más 2B de módulo MTP |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | 1 048 576 tokens (nativo) |
| Tipos de cuantizacion | Q5T: expertos enrutados en trellis de 5 bits por peso (K5); resto de lineales del modelo de texto (416 matrices, embeddings y LM head) en 8 bits afines con group size 64; router, gates, proyecciones Gated DeltaNet, indexer, normas y tensores de estado en BF16; torre de visión en BF16; KV cache en 8 bits en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 archivos: model-core-00001-of-00001.safetensors de 3.94 GB y model-experts-0000{1..8}-of-00008.safetensors de 2.54 GB cada uno); tamaño total de pesos 24.23 GB (22.6 GiB); repo de 25.4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, cada una seguida de un bloque de mezcla de expertos. El MoE contiene 256 expertos enrutados con 8 activos por token y 1 experto compartido, con tamaño intermedio de 512 por experto. Adicionalmente, el modelo lee una tabla de n-gram embeddings de 20 000 millones de parámetros (bigramas y trigramas) en la capa 2, almacenada como 160 003 584 filas de 128 valores, y dispone de un módulo MTP de 2 000 millones de parámetros para decodificación especulativa.

Esta versión Q5T es una cuantización data-free: no se aplicó ningún tipo de entrenamiento ni fine-tuning, solo calibración sin datos. Los expertos enrutados se almacenan como tensores codificados en trellis de 5 bits que requieren los kernels de decodificación trellis de Q.E.L.V.A.R.I. El resto de matrices lineales del modelo de texto se cuantizan a 8 bits afines con group size 64, con escala y sesgo reajustados por mínimos cuadrados. Los componentes sensibles (router, gate del experto compartido, gates de escritura residual, proyecciones `in_proj_a`/`in_proj_b` de Gated DeltaNet, proyección del indexer, normas y tensores de estado) permanecen en BF16, igual que la torre de visión. El modelo incluye un drafter MTP (`Qwen4-35B-A3B-Draft-Q8` más `ProposalHead`) de 1.14 GB para decodificación especulativa.

## Capacidades

- Generación de texto multimodal: acepta texto, imágenes y vídeo como entrada (pipeline image-text-to-text).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B.
- Generación de código: soportada por el modelo base.
- Decodificación especulativa mediante el módulo MTP incluido, que acelera la generación token a token.
- Contexto largo de 1 048 576 tokens nativos, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Mac, lo que sugiere soporte para flujos agénticos, aunque no se detallan capacidades específicas.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Visión: torre de visión en BF16 incluida en el paquete.

## Casos de uso

- Asistente local multiagente en macOS: el modelo está diseñado específicamente para R.E.V.I.S., un sistema operativo cognitivo 100 % local para IA multiagente en Mac, por lo que su uso principal es como motor de razonamiento y generación en flujos agénticos que no salen del dispositivo.
- Análisis de documentos extensos con imágenes: gracias a su contexto nativo de 1 048 576 tokens y a la torre de visión, puede procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada sin fragmentación.
- Procesamiento de vídeo para descripción y resumen: el pipeline image-text-to-text y los preprocesadores de vídeo incluidos permiten generar descripciones, resúmenes o respuestas sobre contenido audiovisual local.
- Generación de código asistida en local: el modelo base Qwen4-35B-A3B soporta generación de código; al ejecutarse en local vía R.E.V.I.S. se evita enviar código propietario a servicios en la nube.
- Investigación y experimentación con cuantización trellis: este repositorio sirve como referencia para estudiar el formato Q5T, la codificación trellis de expertos MoE y la decodificación especulativa con MTP en Apple Silicon.
- Despliegue en entornos con requisitos de privacidad: al ser 100 % local y no requerir conexión externa, es adecuado para organizaciones que necesitan inferencia multimodal sin fuga de datos.
- Evaluación de modelos MoE híbridos con atención lineal: permite comparar el comportamiento de Gated DeltaNet frente a atención dispersa en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: los pesos del modelo suman 24.23 GB (22.6 GiB) en el paquete Q5T; la tabla NGram-Q8 añade 23.04 GB (21.5 GiB), y el drafter MTP 1.14 GB. El total en memoria supera los 48 GB solo en pesos, sin contar KV cache ni activaciones.
- GPU recomendadas: el modelo está orientado a Apple Silicon (tag `apple-silicon`) y requiere macOS 27 o superior; no se especifican modelos concretos de chip.
- Cabe en GPU consumer: no hay datos sobre GPUs NVIDIA; el soporte es exclusivo para Apple Silicon vía R.E.V.I.S. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.5 o posterior con el motor Q.E.L.V.A.R.I. La tabla NGram debe colocarse en un directorio hermano al del paquete; si se coloca dentro del directorio del modelo, la carga se rechaza.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MoE-Q5T | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1 048 576 | Apache 2.0 | safetensors trellis Q5T; solo R.E.V.I.S. / Q.E.L.V.A.R.I. en macOS 27+ | Hugging Face (1660 descargas) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | 1 048 576 | Apache 2.0 | BF16 safetensors; ecosistema estándar (transformers, vLLM, etc.) | Hugging Face |
| mavis-ai/Qwen4-Small-NGram-Q8 | 20B (tabla n-gram) | no aplica | Apache 2.0 | 8 bits afines, group size 32; requerido junto al paquete Q5T | Hugging Face |
| mavis-ai/Qwen4-Small-NGram | 20B (tabla n-gram) | no aplica | Apache 2.0 | BF16 completo; alternativa de mayor precisión | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona con mlx-lm, mlx-vlm, transformers ni vLLM; solo con R.E.V.I.S. v1.3.5+ y Q.E.L.V.A.R.I. sobre macOS 27 o superior.
- Dependencia obligatoria de una tabla NGram externa: sin `mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram` colocada junto al directorio del modelo, la carga se rechaza con el código `unsupportedProfile`.
- La tabla NGram colocada dentro del directorio del paquete no se lee; debe moverse fuera, junto al paquete.
- Cuantización data-free sin calibración: no se aplicó entrenamiento ni ajuste con datos, lo que puede degradar la precisión frente al modelo base BF16 en tareas sensibles.
- Formato propietario trellis: los expertos enrutados requieren kernels específicos de Q.E.L.V.A.R.I., lo que impide su uso en infraestructura estándar de servidores GPU.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o benchmarks; el riesgo es el inherente a los modelos de lenguaje de este tamaño.
- Idiomas soportados no disponibles: no se especifica la cobertura lingüística.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo subyacente pertenecen al equipo Qwen; mavis-ai no reclama propiedad sobre el modelo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El repositorio no incluye la tabla n-gram, por lo que el tamaño real en disco tras la descarga completa supera los 48 GB.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla NGram 8 bits (estándar): mavis-ai/Qwen4-Small-NGram-Q8
- Tabla NGram completa: mavis-ai/Qwen4-Small-NGram
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
