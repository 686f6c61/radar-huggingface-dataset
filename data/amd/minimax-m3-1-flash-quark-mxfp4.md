# amd/MiniMax-M3.1-Flash-Quark-MXFP4

## Resumen

MiniMax-M3.1-Flash-Quark-MXFP4 es una versión cuantizada del modelo multimodal MiniMaxAI/MiniMax-M3.1-Flash, publicada por AMD mediante su herramienta de optimización AMD-Quark. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) dispersa con capacidad de entrada de texto, imagen y vídeo, y salida de texto, orientado a tareas de razonamiento, código, matemáticas y comprensión multimodal. La cuantización afecta exclusivamente a los pesos y activaciones de los expertos enrutados (routed experts), que pasan a formato OCP MXFP4 (estático en pesos, dinámico en activaciones), mientras que el resto de capas mantiene la precisión del modelo base.

El modelo cuenta con aproximadamente 220.490 millones de parámetros totales según los safetensors del repositorio, con un tamaño de repositorio de 239,5 GB. Está pensado para despliegue en hardware AMD Instinct MI350/MI355 con ROCm 7.2.3, PyTorch 2.13.0 y Transformers 5.19.0, y es compatible con los motores de inferencia vLLM y SGLang. La licencia declarada es qwen-community-1.0 (etiquetada como "other" en los metadatos de Hugging Face).

Su relevancia actual radica en que permite ejecutar un modelo de escala muy grande con expertos cuantizados a 4 bits en aceleradores AMD, reduciendo el coste de memoria y aprovechando decodificación especulativa (DSPARK) y kernels AITER. Los resultados de evaluación publicados por AMD muestran una degradación mínima frente al modelo base en la mayoría de benchmarks, lo que lo convierte en una opción atractiva para producción en infraestructura AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMaxM3SparseForConditionalGeneration (MoE dispersa, multimodal texto/imagen/video) |
| Parametros totales | 220.490.854.016 (~220,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP) en expertos enrutados: pesos estáticos y activaciones dinámicas; resto de capas en precisión original; KV cache soporta fp8 y nvfp4 en los ejemplos de despliegue |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (custom_code, 8-bit) |

## Arquitectura y entrenamiento

El modelo base MiniMax-M3.1-Flash emplea una arquitectura transformer con mezcla de expertos dispersa (sparse MoE), implementada en la clase MiniMaxM3SparseForConditionalGeneration. Acepta entradas multimodales (texto, imagen y vídeo) y genera texto. La variante publicada por AMD no reentrena el modelo: aplica cuantización post-entrenamiento con AMD-Quark sobre los expertos enrutados, convirtiéndolos de NVFP4 a MXFP4. Las capas excluidas de la cuantización incluyen lm_head, el vision tower, el proyector multimodal, patch_merge_mlp, las capas de self-attention, la puerta del MoE (block_sparse_moe.gate), las tres primeras capas MLP, los expertos compartidos (shared_experts) y el módulo dspark.

La innovación técnica principal de esta versión es la combinación de cuantización MXFP4 en los expertos con decodificación especulativa DSPARK (7 tokens especulativos en la configuración de vLLM), atención con backend FLASHINFER_TS, gestión de KV cache en fp8 o nvfp4 y kernels AITER para ROCm. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante etiquetas think (thinking_mode enabled/disabled).
- Razonamiento matemático avanzado, evidenciado por resultados en GSM8K, AIME26 y GPQA Diamond.
- Generación y razonamiento sobre código, con evaluación en SciCode y DeepSWE.
- Comprensión multimodal de imagen y vídeo (entrada), con benchmarks MMMU Pro en modo estándar y visión.
- Soporte de tool calling / function calling, con parser dedicado (minimax_m3 / minimax-m3) en vLLM y SGLang.
- Soporte de agentes y razonamiento multi-paso, evaluado mediante mini-SWE-agent en DeepSWE.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa integrada (DSPARK) para acelerar la inferencia.

## Casos de uso

- Razonamiento matemático y científico en producción: el modelo obtiene 96,90 en GSM8K (4-shot) y 87,63 en GPQA Diamond (mean@8), por lo que es adecuado para asistentes de resolución de problemas técnicos y tutoría avanzada.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y un rendimiento de 49,27 en SciCode (mean@8), puede integrarse en flujos de revisión de código, generación de tests y corrección automática.
- Agentes autónomos de ingeniería de software: evaluado con mini-SWE-agent en DeepSWE (69,62 mean@3), es apto para tareas de resolución de incidencias en repositorios y automatización de parches.
- Análisis de documentos técnicos con imágenes y vídeo: la entrada multimodal y los resultados en MMMU Pro (79,13 estándar, 77,57 visión) permiten extraer información de diagramas, capturas y material audiovisual.
- Asistentes conversacionales con razonamiento extendido: el modo thinking y el parser de razonamiento permiten desplegar agentes que razonan antes de responder en atención al cliente técnica.
- Evaluación y seguimiento de instrucciones complejas: con 52,87 en IFBench (mean@5), es adecuado para sistemas que deben cumplir restricciones de formato y contenido en tareas de extracción y transformación de datos.
- Despliegue en clústeres AMD Instinct: al estar optimizado para MI350/MI355 con vLLM y SGLang, sirve para inferencia a gran escala en infraestructura AMD con cuantización MXFP4.

## Benchmarks y rendimiento

Resultados publicados por AMD, comparando el modelo base con esta versión cuantizada:

| Benchmark | MiniMax-M3.1-Flash | Quark-MXFP4 (este modelo) |
|---|---|---|
| GSM8K (4-shot) | 97,20 | 96,90 |
| GPQA Diamond (mean@8) | 87,69 | 87,63 |
| AIME26 (mean@16) | 93,54 | 93,75 |
| MMMU Pro, standard (mean@1) | 79,19 | 79,13 |
| MMMU Pro, vision (mean@1) | 76,99 | 77,57 |
| SciCode, subproblem (mean@8) | 48,11 | 49,27 |
| AA-LCR (mean@16) | 76,75 | 77,00 |
| IFBench (mean@5) | 50,53 | 52,87 |
| DeepSWE (mean@3) | 73,45 | 69,62 |

La cuantización MXFP4 mantiene o mejora ligeramente la mayoría de métricas, con una caída notable solo en DeepSWE (de 73,45 a 69,62). El autor advierte que los resultados pueden variar entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 239,5 GB en safetensors, por lo que la inferencia requiere múltiples aceleradores de alta memoria.
- GPU recomendadas: AMD Instinct MI350 y MI355, según la model card.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo y la orientación a MI350/MI355 sugieren que no es viable en GPU de consumo.
- Software: ROCm 7.2.3, PyTorch 2.13.0, Transformers 5.19.0, Linux.
- Opciones de despliegue: vLLM (con VLLM_ROCM_USE_AITER=1, tensor-parallel-size 4, decodificación especulativa DSPARK, block-size 128) y SGLang (con SGLANG_USE_AITER=1, tp 4, speculative-algorithm DSPARK, chunked-prefill-size 32768, max-running-requests 128).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amd/MiniMax-M3.1-Flash-Quark-MXFP4 | ~220,5 mil millones | no disponible | qwen-community-1.0 | Hugging Face, hardware AMD MI350/MI355 |
| MiniMaxAI/MiniMax-M3.1-Flash (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 solo se aplica a los expertos enrutados; otras capas mantienen la precisión original, por lo que el ahorro de memoria es parcial.
- El rendimiento en DeepSWE cae de 73,45 a 69,62 respecto al modelo base, lo que puede afectar a tareas de ingeniería de software agéntica.
- El modelo está validado únicamente para AMD MI350/MI355 con ROCm 7.2.3; no hay garantías de funcionamiento en otras plataformas.
- Requiere Transformers 5.19.0 y código personalizado (custom_code, trust-remote-code), lo que añade complejidad de despliegue.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE para confirmar las restricciones de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Los resultados de benchmarks pueden variar entre ejecuciones, según advierte el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/MiniMax-M3.1-Flash-Quark-MXFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- AMD-Quark: https://quark.docs.amd.com/latest/index.html
- Receta vLLM: https://recipes.vllm.ai/
- Receta vLLM específica: https://recipes.vllm.ai/MiniMaxAI/MiniMax-M3.1-Flash?hardware=mi355x&variant=mxfp4
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/MiniMax/MiniMax-M3.1
