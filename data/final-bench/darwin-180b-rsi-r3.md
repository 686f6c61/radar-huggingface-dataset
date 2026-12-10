# FINAL-Bench/Darwin-180B-RSI-R3

## Resumen

Darwin-180B-RSI-R3 es un modelo de lenguaje y visión de tipo mixtura de expertos (MoE) con 180.000 millones de parámetros totales, desarrollado por FINAL-Bench (asociado al proyecto VIDRAFT). Se construye sobre la arquitectura Qwen3.8-Flash-Next: hereda sus capas de expertos y reconstruye las capas de atención y de expertos compartidos mediante un proceso de auto-mejora recursiva (recursive self-improvement, RSI). El resultado es un modelo multimodal image-text-to-text con ventana de contexto de 262.144 tokens y modo de razonamiento (thinking).

El modelo resulta relevante por tres motivos concretos. Primero, lidera el leaderboard ExtractBench con 90,29 puntos, por delante de su propio modelo padre (89,88), y ocupa el tercer puesto en EvasionBench con 77,83. Segundo, según la model card, en el test privado de SuperCLUE de noviembre de 2026 alcanzó 73,68 en razonamiento matemático y científico, primer puesto entre modelos de pesos abiertos y segundo global por detrás de GPT-6.1-Sol (76,32). Tercero, la línea Darwin-180B-RSI acumula diez primeros puestos oficiales en Hugging Face, nueve de la versión R1 y el de ExtractBench de R3.

La familia incluye una cuantización GGUF de 4 bits (111 GB) publicada como POCKET-Darwin-180B-GGUF, que según el autor puede ejecutarse en CPU a 18-21 tok/s y conserva MMLU-Pro idéntico al BF16 (87,65 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (512 expertos) con atención híbrida (atención lineal + atención completa) |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | BF16 y GGUF de 4 bits (111 GB, vía POCKET-Darwin-180B-GGUF) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (transformers); GGUF en el repo POCKET |

## Arquitectura y entrenamiento

El modelo es un transformer de mixtura de expertos dispersa con 512 expertos y atención híbrida que combina capas de atención lineal con capas de atención completa, lo que permite sostener una ventana de contexto de 262K tokens. La construcción es poco convencional: las capas de expertos se heredan de Qwen3.8-Flash-Next y solo se reconstruyen las capas de atención y los expertos compartidos, todo ello mediante un proceso de auto-mejora recursiva a nivel de modelo (model-level RSI) que da nombre a la línea Darwin. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Entre las innovaciones declaradas destacan el modo de razonamiento (thinking), la salida estructurada para extracción de documentos y el mecanismo ZTC (zero-token-confidence), una señal de confianza asociada a la generación. El modelo se distribuye con soporte para vLLM y una API compatible con OpenAI. La información disponible no permite verificar el detalle del pipeline de auto-mejora ni cuantificar cuántas iteraciones RSI se aplicaron.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking.
- Razonamiento matemático y científico de alto nivel (resultados reportados en AIME 2026, HMMT Feb 2026 y GPQA Diamond).
- Comprensión de imagen y texto (pipeline image-text-to-text), incluyendo documentos y capturas.
- Extracción estructurada de documentos: primer puesto en ExtractBench (90,29).
- Salida estructurada (structured output) para pipelines de extracción y parsing.
- Capacidad de evasión/robustez evaluada en EvasionBench (77,83, tercer puesto).
- Multilingüe con foco en coreano, inglés, chino y japonés.
- Compatibilidad con vLLM y endpoints compatibles con OpenAI.
- Señal de confianza ZTC (zero-token-confidence) asociada a la generación.

## Casos de uso

- Extracción de datos de documentos: el modelo lidera ExtractBench (90,29), por lo que es adecuado para convertir facturas, contratos e informes en JSON estructurado con salida estructurada nativa.
- Atención al cliente multilingüe: con 262K tokens de contexto puede mantener conversaciones multi-turno largas con historial extenso en inglés, coreano, chino y japonés.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, permite procesar PDF escaneados, tablas e infografías junto con su texto en una sola ventana.
- Razonamiento matemático y científico asistido: útil en entornos de investigación para resolver problemas de nivel competición (AIME, HMMT) y preguntas de posgrado (GPQA Diamond).
- Automatización de pipelines de evaluación y QA: su compatibilidad con vLLM y API OpenAI permite integrarlo en CI/CD para validar extracciones y respuestas estructuradas.
- Despliegue en hardware modesto: la versión GGUF de 4 bits (111 GB) permite ejecutar el modelo en CPU a 18-21 tok/s, en un mini PC de 128 GB o en un DGX Spark, para prototipos y entornos sin GPU de datacenter.
- Procesamiento de documentos legales y técnicos en coreano e inglés, aprovechando el contexto largo y la comprensión de imagen.

## Benchmarks y rendimiento

| Benchmark | Darwin-180B-RSI-R3 | Referencia / padre | Fuente |
|---|---|---|---|
| ExtractBench | 90,29 (#1) | Qwen3.8-Flash-Next: 89,88 | Model card (R3) |
| EvasionBench | 77,83 (#3) | no disponible | Model card (R3) |
| SuperCLUE nov 2026, matemáticas y ciencia | 73,68 (#1 open-weight, #2 global) | GPT-6.1-Sol: 76,32; Gemini-4-Argon: 71,05; Qwen3.8-Flash: 57,89 | SuperCLUE (R3) |
| SuperCLUE nov 2026, índice global | 43,08 (9.º de 19) | Qwen3.8-Flash: 39,81 (15.º) | SuperCLUE (R3) |
| GPQA Diamond | 94,44 % (#1) | no disponible | Model card (R1) |
| MMLU-Pro | 88,12 % (#1) | no disponible | Model card (R1) |
| MMMU-Pro | 79,48 % (#1) | no disponible | Model card (R1) |
| AIME 2026 | 100 % (#1) | no disponible | Model card (R1) |
| HMMT Feb 2026 | 100 % (#1) | no disponible | Model card (R1) |
| LEXam | 68,94 % (#1) | no disponible | Model card (R1) |
| MMLU-Pro (GGUF 4 bits) | 87,65 % | idéntico a BF16 según el autor | Model card (R3) |

Nota: los resultados de GPQA, MMLU-Pro, MMMU-Pro, AIME, HMMT y LEXam corresponden a la versión R1 de la línea, no a R3. No se han publicado en la información disponible resultados de HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 360 GB de pesos (tamaño del repo), por lo que requiere múltiples GPU de 80 GB (por ejemplo, 5× H100 o A100 80 GB) o nodos con memoria unificada.
- Cuantización GGUF de 4 bits: 111 GB, ejecutable en CPU a 18-21 tok/s según el autor; cabe en un mini PC de 128 GB de RAM o en un DGX Spark.
- El autor indica que la versión GGUF puede correr en un portátil con GPU de 8 GB y 32 GB de RAM (con descarga de capas a CPU).
- GPU recomendadas para BF16: H100, A100 80 GB, o clústeres multi-GPU; no cabe en una RTX 4090 (24 GB) en BF16.
- Opciones de despliegue: vLLM, transformers, llama.cpp/Ollama para el GGUF; API compatible con OpenAI.
- Latencia y throughput: no disponibles para BF16; para GGUF 4 bits en CPU, 18-21 tok/s según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3 | 180B (MoE, 512 expertos) | 262K | qwen-community-1.0 | Pesos abiertos en HF | #1 ExtractBench (90,29); 73,68 en SuperCLUE matemáticas/ciencia |
| Qwen3.8-Flash-Next (padre) | no disponible | no disponible | no disponible | Pesos abiertos | 89,88 en ExtractBench; 57,89 en SuperCLUE matemáticas/ciencia |
| DeepSeek-V4.1-Flash | no disponible | no disponible | pesos abiertos | Pesos abiertos | 71,05 en SuperCLUE matemáticas/ciencia |
| GLM-5.3 | no disponible | no disponible | pesos abiertos | Pesos abiertos | 65,79 en SuperCLUE matemáticas/ciencia |
| Kimi-K3.1-Pro | no disponible | no disponible | pesos abiertos | Pesos abiertos | 63,16 en SuperCLUE matemáticas/ciencia |

Los datos de parámetros, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo de razonamiento y extracción, conviene validar las salidas estructuradas antes de usarlas en producción.
- Los benchmarks de GPQA, MMLU-Pro, MMMU-Pro, AIME, HMMT y LEXam corresponden a R1, no a R3; no deben atribuirse directamente a esta versión.
- El rendimiento en SuperCLUE procede de un test privado de noviembre de 2026 y de capturas del propio autor; no es una evaluación independiente reproducible.
- La licencia qwen-community-1.0 (license: other) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar.
- El contexto de 262K tokens puede degradar la calidad en usos que exijan recuperación precisa en posiciones muy lejanas; no hay datos publicados al respecto.
- El soporte multilingüe declarado se centra en inglés, coreano, chino y japonés; el rendimiento en castellano no está documentado.
- El proceso de auto-mejora recursiva (RSI) no está descrito con suficiente detalle para auditar su reproducibilidad.
- El despliegue en BF16 exige hardware de varios cientos de GB de memoria; la opción práctica para equipos pequeños es el GGUF de 4 bits, con la pérdida de calidad que ello implica (aunque el autor reporta MMLU-Pro idéntico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Versión R1: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- GGUF 4 bits: https://huggingface.co/FINAL-Bench/POCKET-Darwin-180B-GGUF
- Modelo relacionado: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- GGUF del modelo relacionado: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Web del desarrollador: https://vidraft.net
- Leaderboard SuperCLUE: https://www.superclueai.com/homepage
- Dataset ExtractBench: https://huggingface.co/datasets/llamaindex/ExtractBench
- Dataset EvasionBench: https://huggingface.co/datasets/FutureMa/EvasionBench
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset MMMU-Pro: https://huggingface.co/datasets/MMMU/MMMU_Pro
- Dataset AIME 2026: https://huggingface.co/datasets/MathArena/aime_2026
- Dataset HMMT Feb 2026: https://huggingface.co/datasets/MathArena/hmmt_feb_2026
- Dataset LEXam: https://huggingface.co/datasets/LEXam-Benchmark/LEXam
- Papers citados en los tags: arxiv:2605.14386, arxiv:2609.20269
