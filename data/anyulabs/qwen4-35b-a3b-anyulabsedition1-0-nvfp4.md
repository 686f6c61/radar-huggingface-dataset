# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 es una versión cuantizada en formato NVFP4 (FP4 nativo de NVIDIA Blackwell) del modelo Qwen4-35B-A3B-AnyuLabsEdition1.0, un ajuste posterior (post-training) bilingüe inglés-chino realizado por AnyuLabs sobre la base Qwen/Qwen4-35B-A3B. El modelo mantiene la arquitectura MoE (Mixture of Experts) del original Qwen4, con aproximadamente 43.400 millones de parámetros totales y un pipeline multimodal image-text-to-text, lo que le permite procesar entradas de imagen y texto.

La relevancia de esta ficha radica en su empaquetado específico: una cuantización W4A16_NVFP4 diseñada para explotar los kernels nativos de FP4 de la arquitectura Blackwell (SM120/SM121), con el objetivo de reducir el footprint de pesos manteniendo la fidelidad respecto al maestro BF16. Según la model card, el modelo cuantiza únicamente las proyecciones de los expertos enrutados de las capas MoE intermedias, preservando en BF16 las capas de frontera, atención, routers, expertos compartidos, embeddings, LM head, PLE y el codificador de visión.

El modelo está pensado para despliegue en producción con vLLM y SGLang, con soporte de tool calling y modo de razonamiento (thinking mode), y se distribuye bajo licencia Apache 2.0 sin restricciones comerciales adicionales. Su contexto declarado en la receta de servicio es de 131.072 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal y capas de atención estándar; incluye codificador de visión y cabeza MTP |
| Parámetros totales | 43.435.062.931 (~43,4 B) |
| Parámetros activos | No disponible (el nombre "A3B" sugiere ~3 B activos, pero no se confirma en la información) |
| Longitud de contexto | 131.072 tokens (según `--max-model-len` recomendado) |
| Tipos de cuantización | NVFP4 (W4A16_NVFP4) para proyecciones de expertos MoE enrutados; resto en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 / ModelOpt FP4), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con capas de atención estándar y de atención lineal, e incorpora un codificador de visión nativo (pipeline image-text-to-text) y una cabeza MTP (Multi-Token Prediction). La cuantización NVFP4 se aplica selectivamente a las proyecciones de los expertos enrutados de las capas MoE intermedias, mientras que se conservan en BF16 las capas de frontera, atención, routers, expertos compartidos, embeddings, LM head, las Per-Layer Embeddings (PLE, 39,1 GiB) y el codificador de visión. Este diseño busca preservar la calidad en los componentes sensibles a la cuantización y reducir el coste solo donde es tolerable.

El post-training bilingüe (inglés y chino) fue realizado por AnyuLabs sobre la base Qwen/Qwen4-35B-A3B. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. Sí se documenta la política de calibración de la cuantización, con métricas de divergencia respecto al maestro BF16: ΔKL medio de 0,0375 en cuatro dominios, acuerdo top-1 del 94,09 % y coseno de expertos de 0,9955.

## Capacidades

- Generación de texto y razonamiento en modo thinking (con `reasoning_effort` configurable) y modo no-thinking.
- Procesamiento multimodal image-text-to-text gracias al codificador de visión nativo.
- Soporte de tool calling / function calling (la receta de vLLM incluye `--enable-auto-tool-choice`).
- Capacidades multilingües limitadas a inglés y chino.
- Razonamiento multi-paso y flujos de agente mediante el modo de razonamiento.
- Generación de código y JSON, con métricas de fidelidad de cuantización específicas para ambos dominios.
- Predicción multi-token (cabeza MTP) para decodificación especulativa.

## Casos de uso

- Asistencia conversacional bilingüe inglés-chino: el modelo gestiona diálogos multi-turno con una ventana de 131.072 tokens, adecuada para conversaciones largas o con documentos extensos adjuntos.
- Generación de código en producción: el soporte de tool calling y la fidelidad de cuantización en el dominio Code (ΔKL 0,0213, acuerdo top-1 95,86 %) lo hacen apto para integrarse en pipelines de CI/CD y asistentes de código.
- Extracción y generación de JSON estructurado: el dominio JSON presenta la mayor fidelidad (ΔKL 0,0083, acuerdo 98,84 %), por lo que es adecuado para tareas de parsing y salida estructurada.
- Análisis de documentos con imagen y texto: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Agentes autónomos multi-paso: el modo thinking y el tool calling permiten construir agentes que planifican y ejecutan llamadas a herramientas.
- Despliegue de bajo coste en Blackwell: la cuantización NVFP4 reduce el footprint de pesos a 64,90 GiB, permitiendo servir el modelo en un solo nodo con 72-80 GiB de VRAM o en 2 GPU de 48 GB con tensor parallelism.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente al maestro BF16:

| Dominio | ΔKL medio vs BF16 | Acuerdo top-1 | PPL NVFP4 / BF16 |
|---|---:|---:|---:|
| Code | 0,0213 | 95,86 % | 3,041 / 3,133 |
| JSON | 0,0083 | 98,84 % | 1,533 / 1,823 |
| English | 0,0398 | 94,70 % | 3,249 / 3,250 |
| Chinese | 0,0804 | 86,97 % | 8,116 / 7,421 |
| Media 4 dominios | 0,0375 | 94,09 % | Coseno expertos 0,9955 |

## Requisitos de hardware

- VRAM: requiere al menos 72-80 GiB de VRAM o memoria unificada en un solo nodo (footprint total de pesos de 64,90 GiB, incluidos 39,1 GiB de PLE en BF16).
- Alternativa multi-GPU: despliegue con `--tensor-parallel-size 2` en 2 GPU de 48 GB o más.
- GPU recomendadas: arquitectura NVIDIA Blackwell (SM120/SM121) para kernels NVFP4 nativos; no es compatible de forma nativa con generaciones anteriores.
- No cabe en GPU de consumo convencionales por el requisito de VRAM y de arquitectura Blackwell.
- Despliegue: vLLM (recomendado, con `pip install tiktoken` y `--trust-remote-code`) y SGLang (siguiendo la receta oficial de Qwen4-35B-A3B).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 | ~43,4 B | 131.072 | NVFP4 (W4A16) | Apache 2.0 | Hugging Face (vLLM/SGLang) |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16 maestro) | ~43,4 B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | ~43,4 B | No disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit | ~43,4 B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de fidelidad de cuantización de la propia model card.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- La cuantización NVFP4 degrada especialmente el dominio chino (ΔKL 0,0804, acuerdo top-1 86,97 %), por lo que conviene validar tareas sensibles en ese idioma.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Requiere hardware Blackwell (SM120/SM121); no funciona con kernels NVFP4 nativos en GPU anteriores.
- El tokenizador nativo exige `tiktoken` y `--trust-remote-code`, lo que implica ejecutar código remoto del repositorio.
- La licencia Apache 2.0 no impone restricciones comerciales adicionales, pero se hereda de Qwen/Qwen4-35B-A3B y conviene revisar los términos de la base.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de alineación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- BF16 maestro: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
