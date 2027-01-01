# MrRomzak/Agnes-3.1-Flash

## Resumen
Agnes 3.1 Flash es un modelo multimodal de lenguaje y visión con arquitectura de mezcla de expertos (MoE) dispersa, publicado por Agnes AI (MrRomzak en Hugging Face) bajo licencia Apache 2.0. El modelo está orientado a tareas agénticas, razonamiento de alto nivel, generación de código y comprensión visual, con soporte nativo de llamadas a herramientas y un límite de contexto configurado de 1.048.576 tokens.

La arquitectura destaca por combinar capas de atención lineal (Gated DeltaNet) con capas de atención dispersa, lo que reduce el coste del caché KV en contextos muy largos, y por un bloque MoE con 256 expertos enrutados (top-8) más un experto compartido siempre activo. El modelo empaqueta además una tabla de embeddings n-gram de 20B parámetros que reside en memoria de host durante la inferencia y un codificador visual de 0,45B parámetros que habilita entrada de imagen y vídeo.

Es relevante ahora porque ofrece una ventana de contexto de un millón de tokens con un presupuesto de cómputo reducido (4,4B parámetros activos por token), con resultados competitivos frente a modelos propietarios y abiertos en benchmarks de ingeniería de software, razonamiento y comprensión científica.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con atención híbrida: Gated DeltaNet (atención lineal) y atención dispersa, más MoE dispersa |
| Parametros totales | 63.622.313.235 parámetros en pesos (modelo de lenguaje ~42B; tabla de embeddings n-gram de 20B; módulo MTP de 0,9B; codificador visual de 0,45B) |
| Parametros activos | ~4,4B por token |
| Longitud de contexto | 1.048.576 tokens (límite de configuración) |
| Tipos de cuantizacion | No se especifican formatos cuantizados en la información disponible; pesos originales en BF16 |
| Idiomas soportados | Inglés y chino (destacados por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (37 shards con índice, ~127,2 GB / ~118,5 GiB) |

## Arquitectura y entrenamiento
Agnes 3.1 Flash es un transformer decoder-only con una arquitectura de atención híbrida. Cada grupo de cuatro capas se organiza como tres pares (Gated DeltaNet → MoE) y un par (atención dispersa → MoE). Las capas de atención lineal mantienen un estado recurrente de tamaño constante; las capas de atención dispersa emplean un indexador MQA (4 cabezas de consulta y 1 cabeza de clave compartida) que selecciona un presupuesto de 2.048 tokens por consulta, de modo que el caché KV y el coste de atención se mantienen acotados incluso en contextos de más de un millón de tokens.

La parte de mezcla de expertos enruta cada token a 8 de 256 expertos, además de un experto compartido siempre activo, con un tamaño intermedio de experto de 512. El modelo incorpora además embeddings n-gram por capa (una tabla de 10.000.000 de entradas según la model card), un módulo de predicción multi-token (MTP) de 0,9B parámetros y un codificador visual de 0,45B parámetros con procesadores de imagen y vídeo. El decodificador de texto tiene 48 capas. La implementación se distribuye con código personalizado de Transformers (`trust_remote_code=True`) y un plugin general de vLLM incluido en `vllm_plugin/`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento complejo con esfuerzo de razonamiento seleccionable (modo de pensamiento con etiquetas think y nivel configurable, incluido xhigh).
- Generación y comprensión de código y tareas agénticas de ingeniería de software.
- Llamadas a herramientas nativas (tool calling / function calling), con soporte para agentes y razonamiento multi-paso.
- Comprensión visual: entrada de imágenes y fotogramas de vídeo mediante los procesadores incluidos.
- Capacidades multilingües en inglés y chino.
- Contexto largo de hasta 1.048.576 tokens.
- Salida exclusivamente textual.
- Predicción multi-token (MTP) para decodificación especulativa de forma integrada.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1M tokens, manteniendo el coste de atención bajo gracias a la atención lineal y dispersa.
- Generación de código en producción: con soporte de tool calling nativo y resultados de 73,45 en DeepSWE 1.1, puede integrarse en pipelines de CI/CD para revisión, generación y corrección de parches.
- Agentes autónomos de ingeniería de software: su puntuación en Terminal-Bench (27,87 en Terminal-Bench 4.1) lo hace adecuado para tareas de línea de comandos y entornos de terminal.
- Automatización de tareas científicas: con 85,86 en GPQA-Diamond y 14,90 en Terminal-Bench-Science, resulta útil en flujos de razonamiento técnico y científico asistido.
- Análisis de documentos e imagen: al aceptar imagen y vídeo, puede procesar capturas de pantalla, diagramas y fotogramas para tareas de extracción o verificación, aunque sus resultados en MMMU-Pro (74,05) son inferiores a los de modelos comparables.
- Procesamiento de repositorios y bases de código completas: la ventana de 1M tokens permite ingerir grandes volúmenes de código o documentación en una sola pasada, útil para resumen y migración de proyectos.
- Extracción de información con verificación de alucinaciones: su puntuación de precisión en AA-Omniscience v1.1 (39,33) es la más alta del grupo comparado, aunque su tasa de no alucinación es moderada (28,02), por lo que conviene usarlo con validación externa.

## Benchmarks y rendimiento
Los datos proceden de la model card, con la snapshot del 2026-12-31. Agnes 3.1 Flash se evaluó con su propio arnés (temperatura 1.0, top_p 0.95, top_k 20, esfuerzo de razonamiento xhigh, pensamiento activado). Las puntuaciones comparadas provienen de Artificial Analysis en nivel de razonamiento Max (Xhigh para Qwen4-35B-A3B) y de Mercor para la prueba de Banking de GPT-6 Luna.

| Benchmark | Agnes 3.1 Flash | GPT-6 Luna | Claude Opus 4.8 | Qwen4-35B-A3B | GLM-5.3 Flash | Posición |
|---|---:|---:|---:|---:|---:|:-:|
| DeepSWE 1.1 | 73,45 | 66,6 | 59,0 | 61,8 | 63,4 | 1/5 |
| AA-Omniscience v1.1 · Tasa de no alucinación | 28,02 | 19,02 | — | 80,00 | 61,79 | 3/4 |
| AA-Omniscience v1.1 · Precisión | 39,33 | 38,67 | — | 18,33 | 29,33 | 1/4 |
| AA-Omniscience v1.1 · Puntuación neta | −4,33 | −11,00 | — | 2,00 | 2,33 | 3/4 |
| Terminal-Bench 4.1 | 27,87 | 12,6 | 21,7 | 21,7 | 32,8 | 2/5 |
| τ³-Banking | 28,90 | 40,2 | 34,2 | — | 47,2 | 4/4 |
| HLE-Diamond | 23,80 | 22,2 | — | 11,1 | 18,2 | 1/4 |
| GPQA-Diamond | 85,86 | — | 92,0 | 86,9 | 91,2 | 4/4 |
| OfficeQA Pro v2 | 34,40 | — | 32,2 (Claude Code) / 34,4 (Genie) | — | — | 1/2 |
| MMMU-Pro (estándar) | 74,05 | 80 | 78,9 | 76 | — | 4/4 |
| Terminal-Bench-Science v0.1.0 | 14,90 | 8,6 | — | 5,2 | 4,8 | 1/4 |

Nota: el guion indica que no hay resultado publicado para ese modelo en ese benchmark. Las evaluaciones comparadas pueden usar indicaciones, presupuestos o arneses distintos, por lo que las comparaciones son orientativas.

## Requisitos de hardware
- Peso completo en BF16: ~118,5 GiB en disco (127,2 GB de payload de tensores), lo que exige almacenamiento y memoria muy superiores a los de un modelo convencional de su tamaño activo.
- Inferencia en BF16 requiere al menos 120 GB de VRAM para los pesos del modelo de lenguaje y el codificador visual; la tabla de embeddings n-gram de 20B se aloja en memoria de host, no en VRAM, pero su tráfico de memoria es significativo.
- GPU recomendadas: configuraciones multi-GPU como 8×H100 (80 GB), 4×H200 o clústeres con A100 80 GB. No es viable en una única GPU consumer.
- No cabe en GPU consumer (RTX 4090 de 24 GB, RTX 3090, etc.); incluso con cuantización agresiva, el tamaño total de los pesos lo descarta en una sola tarjeta.
- Opciones de despliegue: vLLM mediante el plugin general incluido en `vllm_plugin/`; Transformers con `trust_remote_code=True`. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Benchmarks destacados |
|---|---|---|---|---|---|
| Agnes 3.1 Flash | ~63,6B (42B LM + 20B n-gram + 0,9B MTP + 0,45B visión) | ~4,4B | 1.048.576 | Apache 2.0 | DeepSWE 1.1: 73,45; HLE-Diamond: 23,80; GPQA-Diamond: 85,86 |
| GPT-6 Luna | No disponible | No disponible | No disponible | Propietaria | DeepSWE 1.1: 66,6; MMMU-Pro: 80; HLE-Diamond: 22,2 |
| Claude Opus 4.8 | No disponible | No disponible | No disponible | Propietaria | GPQA-Diamond: 92,0; MMMU-Pro: 78,9; τ³-Banking: 34,2 |
| Qwen4-35B-A3B | ~35B (familia A3B) | No disponible | No disponible | No disponible | GPQA-Diamond: 86,9; MMMU-Pro: 76; DeepSWE 1.1: 61,8 |
| GLM-5.3 Flash | No disponible | No disponible | No disponible | No disponible | Terminal-Bench 4.1: 32,8; GPQA-Diamond: 91,2; τ³-Banking: 47,2 |

Los datos de los modelos comparados provienen de la model card de Agnes 3.1 Flash y de Artificial Analysis, con arneses y configuraciones de razonamiento potencialmente diferentes. Para los modelos propietarios no se dispone de parámetros, ventana de contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible fuentes específicas de sesgo; al cubrir solo inglés y chino, el rendimiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: la tasa de no alucinación en AA-Omniscience v1.1 (público 300) es de 28,02, la más baja del grupo con resultados, lo que indica un riesgo notable de fabricación de datos y aconseja validación externa en aplicaciones críticas.
- El límite de contexto de 1.048.576 tokens es un valor de configuración y no implica que todas las combinaciones de longitud y modalidad hayan sido evaluadas; la longitud efectiva depende de la memoria del runtime y de la carga.
- La arquitectura usa código personalizado con `trust_remote_code=True`, lo que obliga a auditar el código antes de ejecutarlo en entornos de producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de la ficha, y el repositorio se creó el 2027-01-01; no hay validación independiente de la comunidad ni histórica de producción.
- El tamaño de los pesos (127,2 GB) obliga a infraestructura multi-GPU, lo que limita su uso en entornos con pocos recursos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y la exención de garantías.
- Rendimiento inferior a los comparadores en MMMU-Pro (74,05) y en τ³-Banking (28,90), por lo que no es la mejor opción para tareas visuales de alta exigencia ni para flujos de banca con herramientas.
- La puntuación neta negativa en AA-Omniscience (−4,33) indica que la precisión no compensa la tasa de alucinación en ese benchmark.

## Enlaces
- Hugging Face: https://huggingface.co/MrRomzak/Agnes-3.1-Flash
- README en chino: https://huggingface.co/MrRomzak/Agnes-3.1-Flash/README_zh.md
- JSON de benchmarks: https://huggingface.co/MrRomzak/Agnes-3.1-Flash/assets/benchmarks.json
- CSV de benchmarks: https://huggingface.co/MrRomzak/Agnes-3.1-Flash/assets/benchmarks.csv
- Artificial Analysis: https://artificialanalysis.ai/
