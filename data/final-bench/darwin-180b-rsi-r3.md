# FINAL-Bench/Darwin-180B-RSI-R3

## Resumen

Darwin-180B-RSI-R3 es un modelo de lenguaje y visión de tipo mixtura de expertos (MoE) con 180 mil millones de parámetros totales, desarrollado por FINAL-Bench (VIDRAFT) y publicado bajo la licencia Qwen Community 1.0. Se presenta como la tercera iteración de la línea Darwin-180B-RSI, construida mediante un proceso de mejora recursiva (recursive self-improvement) sobre Qwen3.8-Flash-Next: hereda las capas de expertos del modelo padre y reconstruye únicamente las capas de atención y de experto compartido. El resultado es un modelo que, según la model card, supera a su progenitor en razonamiento matemático y científico y en extracción de documentos.

El modelo combina atención híbrida (atención lineal más atención completa) con una ventana de contexto de 262 000 tokens, y acepta entradas de imagen y texto. Está orientado a razonamiento con modo de pensamiento, salida estructurada y extracción documental, y declara soporte para inglés, coreano, chino, japonés y otros idiomas. Su relevancia actual radica en que ocupa el primer puesto de ExtractBench (90,29) y el tercero de EvasionBench (77,83), además de liderar varias categorías de la línea R1 en GPQA Diamond, MMLU-Pro, MMMU-Pro y AIME 2026 según los datos publicados por el autor.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card; los datos de benchmarks proceden de las afirmaciones del autor y de la evaluación de SuperCLUE, no de una verificación independiente por parte de este editor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención híbrida (lineal + completa); visión-lenguaje |
| Parámetros totales | 179 999 981 459 (~180B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262 144 tokens (262K) |
| Tipos de cuantización | BF16 y GGUF de 4 bits (build POCKET, 111 GB); otras no disponibles |
| Idiomas soportados | en, ko, zh, ja, multilingüe |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio POCKET |

## Arquitectura y entrenamiento

El modelo es un MoE disperso de 512 expertos con atención híbrida, que combina mecanismos de atención lineal con atención completa para sostener contextos de hasta 262K tokens con un coste computacional contenido. La model card indica que las capas de expertos provienen de Qwen3.8-Flash-Next y que solo se reconstruyeron las capas de atención y de experto compartido mediante un proceso de mejora recursiva a nivel de modelo (model-level RSI). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Entre las innovaciones declaradas destacan el modo de razonamiento con etiquetas think, la salida estructurada y el mecanismo ZTC (zero-token-confidence), mencionado en las etiquetas y en la model card pero sin especificación técnica pública en la información disponible. Tampoco se detalla la configuración exacta de la decodificación especulativa ni otros detalles de inferencia.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Razonamiento matemático y científico de alto nivel, según los resultados declarados en GPQA Diamond, MMLU-Pro y AIME.
- Comprensión de imagen y texto (pipeline image-text-to-text) y tareas multimodales tipo MMMU-Pro.
- Extracción estructurada de documentos, con resultados destacados en ExtractBench.
- Salida estructurada (structured output) apta para pipelines de extracción y validación.
- Soporte multilingüe declarado en inglés, coreano, chino y japonés.
- Compatibilidad con vLLM y API compatible con OpenAI, según las etiquetas del repositorio.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente autónomo: no confirmadas explícitamente en la información disponible.

## Casos de uso

- Extracción de datos de documentos: el modelo lidera ExtractBench (90,29), por lo que es adecuado para convertir facturas, contratos e informes en JSON validable mediante salida estructurada.
- Análisis de documentación técnica extensa: con 262K tokens de contexto puede procesar manuales completos o expedientes largos sin fragmentación agresiva.
- Asistencia en investigación científica: su rendimiento declarado en GPQA Diamond y MMLU-Pro lo hace útil para responder preguntas de nivel experto en física, química y biología.
- Resolución de problemas matemáticos: los resultados declarados en AIME 2026 y HMMT Feb 2026 lo sitúan como candidato para tutoría avanzada y verificación de demostraciones.
- Procesamiento de documentos escaneados con imágenes: al ser vision-lenguaje, puede leer capturas, formularios y tablas rasterizadas y devolver texto estructurado.
- Automatización de flujos en coreano e inglés: su soporte nativo de coreano lo diferencia de la mayoría de modelos abiertos y lo hace apto para atención al cliente o back office en mercados coreanohablantes.
- Evaluación de robustez y seguridad: su tercer puesto en EvasionBench (77,83) sugiere utilidad en tareas de detección de evasión y análisis adversarial.
- Despliegue en hardware modesto: la build POCKET GGUF de 4 bits (111 GB) permite ejecución en CPU a 18-21 tok/s y en equipos con 32 GB de RAM y 8 GB de VRAM.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y de la evaluación de SuperCLUE (noviembre de 2026); no han sido verificados de forma independiente.

| Benchmark | Darwin-180B-RSI-R3 | Referencia comparada |
|---|---|---|
| ExtractBench | 90,29 (#1) | Qwen3.8-Flash-Next: 89,88 |
| EvasionBench | 77,83 (#3) | no disponible |
| SuperCLUE razonamiento matemático y científico | 73,68 (#1 open-weight, #2 global) | GPT-6.1-Sol: 76,32; Gemini-4-Argon: 71,05; Qwen3.8-Flash: 57,89 |
| SuperCLUE índice global | 43,08 (#9 de 19) | Qwen3.8-Flash: 39,81 (#15) |
| GPQA Diamond (R1) | 94,44 % (#1) | no disponible |
| MMLU-Pro (R1) | 88,12 % (#1) | no disponible |
| MMLU-Pro (R3, BF16 y GGUF 4 bits) | 87,65 % | idéntico en ambas precisiones |
| MMMU-Pro (R1) | 79,48 % (#1) | no disponible |
| AIME 2026 (R1) | 100 % (#1) | no disponible |
| HMMT Feb 2026 (R1) | 100 % (#1) | no disponible |

Nota: los resultados marcados como R1 corresponden a la iteración anterior de la línea, no a R3; se incluyen porque la model card los presenta como parte del historial de la familia.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 360 GB de pesos, por lo que requiere múltiples GPU de 80 GB (por ejemplo, 5× H100 80 GB o 8× A100 80 GB) o nodos con mayor memoria.
- VRAM estimada en GGUF 4 bits: build POCKET de 111 GB; ejecutable en CPU con 32 GB de RAM y GPU de 8 GB, en un mini PC de 128 GB o en una DGX Spark.
- GPU recomendadas: H100, A100 80 GB y clústeres multi-GPU para BF16; RTX 4090 (24 GB) insuficiente para BF16, pero válida como acelerador parcial con la build GGUF.
- Despliegue: vLLM y servidor compatible con OpenAI para BF16; llama.cpp u Ollama para GGUF (no confirmado explícitamente para Ollama en la información disponible).
- Rendimiento declarado: 18-21 tok/s en CPU con la build GGUF de 4 bits; latencia y throughput en GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3 | ~180B MoE | 262K | qwen-community-1.0 | Pesos abiertos | #1 ExtractBench, visión-lenguaje |
| Qwen3.8-Flash-Next (padre) | no disponible | no disponible | Qwen | Pesos abiertos | Base de los expertos; 57,89 en SuperCLUE matemáticas |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | Pesos abiertos | 71,05 en SuperCLUE matemáticas |
| GLM-5.3 | no disponible | no disponible | no disponible | Pesos abiertos | 65,79 en SuperCLUE matemáticas |
| Kimi-K3.1-Pro | no disponible | no disponible | no disponible | Pesos abiertos | 63,16 en SuperCLUE matemáticas |

Los datos de parámetros y contexto de los modelos comparados no figuran en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden del autor y de SuperCLUE; no hay verificación independiente en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en contextos de 262K tokens donde la recuperación de detalles puede degradarse.
- Sesgos desconocidos: no se documentan en la model card ni la composición del dataset ni los procesos de alineación.
- Cobertura idiomática limitada a en, ko, zh y ja; el rendimiento en otras lenguas no está documentado.
- Licencia qwen-community-1.0: conviene revisar el texto completo antes de uso comercial, ya que la model card la etiqueta como "other".
- El proceso de mejora recursiva y el mecanismo ZTC no están descritos técnicamente, lo que dificulta auditar el comportamiento del modelo.
- El tamaño en BF16 (360 GB) exige infraestructura multi-GPU; la build de 4 bits reduce calidad de forma no cuantificada más allá de MMLU-Pro.
- No se confirma soporte de tool calling ni de agentes, pese a las etiquetas del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Iteración R1: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- Build GGUF 4 bits: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- Build POCKET de Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- ExtractBench: https://huggingface.co/datasets/llamaindex/ExtractBench
- EvasionBench: https://huggingface.co/datasets/FutureMa/EvasionBench
- GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- MMMU-Pro: https://huggingface.co/datasets/MMMU/MMMU_Pro
- AIME 2026: https://huggingface.co/datasets/MathArena/aime_2026
- HMMT Feb 2026: https://huggingface.co/datasets/MathArena/hmmt_feb_2026
- SuperCLUE: https://www.superclueai.com/homepage
- Sitio del desarrollador: https://vidraft.net
- Paper citado (arXiv 2605.14386): https://arxiv.org/abs/2605.14386
- Paper citado (arXiv 2609.20269): https://arxiv.org/abs/2609.20269
