# LibertAIDAI/Qwen4-35B-A3B-EXL3-3.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.5bpw es una cuantización EXL3 de 3,5 bits por peso de los expertos enrutados del modelo Qwen4-35B-A3B, publicada por LibertAIDAI para su uso con ExLlamaV3. El modelo base es un transformer híbrido con arquitectura MoE (mezcla de expertos) desarrollado por el equipo Qwen, que combina capas de atención lineal Gated DeltaNet con capas de Qwen Sparse Attention y una tabla de n-gramas de 20.000 millones de parámetros integrada mediante embeddings de n-gramas (PLE). El checkpoint resultante ocupa 29,87 GiB en disco y requiere 18,8 GiB de VRAM para cargarse, lo que permite ejecutarlo en una única GPU de consumo como la RTX 5090.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo de 56.800 millones de parámetros totales (con solo ~3.000 millones activos por token) en hardware de gama alta para consumidores, gracias a una cuantización selectiva que solo aplica EXL3 a los expertos enrutados y mantiene el resto de tensores en BF16 byte-exacto. El modelo soporta texto e imagen, con una ventana de contexto de 1.048.576 tokens, y se distribuye bajo licencia Apache-2.0.

Esta es una cuantización, no un modelo original: reproduce fielmente el comportamiento del checkpoint oficial Qwen4-35B-A3B en BF16, pero con una reducción de tamaño de 105,84 GiB a 29,87 GiB. La tabla de n-gramas se almacena en un fichero separado y se transmite desde memoria de host o disco en tiempo de ejecución, por lo que no consume VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, con tabla de n-gramas (PLE) y capa MTP |
| Parametros totales | 56,8 B (35 B de lenguaje + 20 B de n-gramas + 2 B de MTP); el safetensors del repo declara 10.754.303.379 parámetros almacenados |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 3,50 bpw en expertos enrutados (30.720 módulos); EXL3 6 bpw en el bloque MTP; BF16 byte-exacto en atención, GDN, QSA, expertos compartidos, router, hyper-connections, proyecciones PLE, embeddings, lm_head y torre de visión; tabla de n-gramas en trellis EXL3 K=4 (4,125 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3 para ExLlamaV3) + fichero `ngram_embedding.safetensors` separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que intercala 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, lo que reduce el coste computacional del contexto largo frente a un transformer denso convencional. La capa MoE contiene 256 expertos enrutados con top-8 más un experto compartido, y cada experto tiene un intermediate de 512. Adicionalmente, el modelo incorpora una tabla de n-gramas (PLE) en la capa 2 con un vocabulario de 10 millones de bigramas/trigramas y una tabla de 160 M × 128, que aporta 20.000 millones de parámetros adicionales. Una capa MTP (multi-token prediction) de 1 capa actúa como drafter para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cuantización EXL3 se calibró sobre 128 filas × 2048 columnas y aplica un codebook `mul1` con `out_scales: auto`. Los tensores no expertos se copiaron byte a byte desde el checkpoint BF16 original, y la tabla de n-gramas se cuantizó con trellis K=4, con un error relativo de Frobenius de 0,0655 (6,55%) sobre 16.384 filas muestreadas. No se publicó un panel de perplejidad o KLD para validar la calidad de la cuantización.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida en BF16.
- Razonamiento matemático y generación de código, heredado del modelo base.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Decodificación especulativa mediante la capa MTP incluida (cuantizada a 6 bpw para preservar su calidad).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada, algo inviable en modelos con ventanas de 32K o 128K.
- Análisis de imágenes con texto asociado: la torre de visión permite extraer información de capturas, diagramas o documentos escaneados y razonar sobre ellos en el mismo contexto que el texto.
- Asistente de código en local: al caber en una RTX 5090 con 18,8 GiB de VRAM, permite desplegar un modelo de 56,8 B totales en una estación de trabajo sin depender de la nube, útil para entornos con requisitos de privacidad.
- Generación aumentada por recuperación (RAG) sobre corpus masivos: la ventana de 1M tokens reduce la necesidad de trocear documentos y permite concatenar múltiples pasajes recuperados sin perder coherencia.
- Investigación en eficiencia de inferencia: la combinación de MoE con ~3 B activos, atención lineal y decodificación especulativa MTP lo convierte en un banco de pruebas para estudiar el equilibrio entre calidad y throughput en hardware de consumo.
- Despliegue en clústeres pequeños con GPUs de 32 o 48 GB: el trunk de 20,03 GiB deja margen para caché KV y procesamiento por lotes en GPUs como la A6000 o la L40S, sin necesidad de tensor parallelism.
- Evaluación comparativa de cuantizaciones: la familia EXL3 de LibertAIDAI (4,0, 3,5, 3,0 y 2,5 bpw) permite medir la degradación de calidad frente al tamaño en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se incluyó un panel de perplejidad o KLD y que los cuatro niveles de bpw se validaron únicamente por carga, generación y integridad de tensores, no por calidad medida en tareas. El único dato de verificación funcional es que el prompt `What is 17*23?` devuelve `391` en las cuatro variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,8 GiB cargados en VRAM (trunk de 20,03 GiB en disco; la tabla de n-gramas de 9,84 GiB se transmite desde host y no ocupa VRAM).
- GPU recomendadas: RTX 5090 (32 GB, medida), RTX 4090 (24 GB, estimada como compatible), A6000 (48 GB), L40S (48 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y en GPUs de 24 GB según las estimaciones de la model card; la variante de 3,0 bpw es más holgada en 24 GB.
- Opciones de despliegue: ExLlamaV3 1.6.7 con el parche `qwen4-exllamav3.patch` incluido en el repo, que registra `Qwen4MoeForConditionalGeneration` y añade soporte para filas de n-gramas de 128 anchos. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta que el modelo genera texto coherente en una RTX 5090 con caché de 2K tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | VRAM aproximada |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.5bpw (esta ficha) | 56,8 B | ~3 B | 1.048.576 | Apache-2.0 | EXL3 | 18,8 GiB |
| Qwen4-35B-A3B-EXL3-4bpw | 56,8 B | ~3 B | 1.048.576 | Apache-2.0 | EXL3 | no medida (trunk 21,91 GiB) |
| Qwen4-35B-A3B-EXL3-3bpw | 56,8 B | ~3 B | 1.048.576 | Apache-2.0 | EXL3 | no medida (trunk 18,16 GiB) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8 B | ~3 B | 1.048.576 | Apache-2.0 | safetensors BF16 | ~105,84 GiB en disco |

La comparativa se limita a las variantes de la misma familia y al checkpoint original, ya que no se dispone de datos de rendimiento en benchmarks que permitan contrastar con modelos de otros autores.

## Limitaciones y advertencias

- No se ha publicado ningún panel de perplejidad o divergencia KL: la calidad real de la cuantización a 3,5 bpw no está medida en tareas, solo verificada por integridad de tensores y generación de texto coherente.
- El error de reconstrucción de la tabla de n-gramas es del 6,55% (Frobenius relativo), lo que puede degradar ligeramente la calidad en tareas que dependan fuertemente de patrones locales de n-gramas.
- Requiere un build específico de ExLlamaV3 (1.6.7 + parche) y recompilar la extensión CUDA; no funciona con versiones estándar ni con otros runtimes sin adaptación.
- Los idiomas soportados no están documentados en la información disponible; no se puede garantizar un rendimiento multilingüe homogéneo.
- Riesgo de alucinación inherente a los modelos generativos; no se dispone de datos específicos sobre tasas de alucinación en esta cuantización.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los términos del checkpoint original Qwen/Qwen4-35B-A3B.
- El rendimiento en GPUs de 24 GB y 48 GB es una estimación de la model card, no una medida; solo se validó en una RTX 5090 de 32 GB.
- La tabla de n-gramas requiere acceso a host memory o disco en tiempo de ejecución; en entornos con almacenamiento lento puede afectar la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección NVFP4 + EXL3: https://huggingface.co/collections/LibertAIDAI/qwen4-35b-a3b-nvfp4-exl3-6b12f53794c117a6b7ccb4cc
- Variante 4,0 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-4bpw
- Variante 3,0 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3bpw
- Variante 2,5 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-2.5bpw
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Parche de soporte Qwen4: `qwen4-exllamav3.patch` (incluido en el repositorio del modelo)
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
