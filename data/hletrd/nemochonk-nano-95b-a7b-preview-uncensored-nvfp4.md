# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantización en formato NVFP4 del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del Mistral 5 Nano Preview de la familia NemoChonk. El modelo original es un transformer de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos, desarrollado por Mistral en colaboración con NVIDIA dentro de la Nemotron Coalition. Este repositorio concreto, publicado por hletrd, ofrece los pesos en `compressed-tensors` NVFP4 (`group_size=16`) para reducir el tamaño a 65,62 GB en 4 shards safetensors, manteniendo la torre de visión en BF16.

La relevancia de esta ficha radica en que combina tres características poco habituales: cuantización NVFP4 optimizada para GPU Blackwell (H200, B200, DGX Spark), una ventana de contexto de 1M de tokens con entrada multimodal texto+imagen, y un proceso de "abliteration" que elimina los rechazos del modelo base. El resultado es un modelo de 95,2B parámetros que cabe en una sola GPU de alta gama y que, según los benchmarks publicados por el autor, pierde entre 0,14 y 1,82 puntos porcentuales en tareas estándar respecto al modelo base sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal texto+imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`, `group_size=16`); torre de visión en BF16; también disponibles MXFP4, GGUF, MLX-4bit, MLX-3bit y MLX-2bit en repositorios hermanos |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card del modelo base); no se detalla la lista |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribución en NOTICE) |
| Formato de pesos | safetensors (4 shards, 65,62 GB totales) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Modalidades | Entrada texto e imagen, salida texto |
| Hardware recomendado | 1x H100 o 1x H200 (FP8); NVFP4 requiere GPU Blackwell (H200, B200, DGX Spark 128 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste de inferencia a niveles de un modelo denso de ~7B manteniendo capacidad de un modelo de ~95B. El tokenizer n4-v6 con ~262k entradas y la ventana de 1M tokens permiten procesar documentos extensos y sesiones agénticas largas. La entrada multimodal combina texto e imagen, con la torre de visión preservada en BF16 en esta cuantización NVFP4.

El proceso de "abliteration" del modelo base Uncensored elimina los mecanismos de rechazo mediante la modificación de 90 proyecciones escritoras del residual stream en BF16, que se mantienen intactas en esta cuantización NVFP4. Según la model card, el modelo fue preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización NVFP4 se aplica con `group_size=16` y deja la torre de visión en BF16; el autor reporta métricas de fidelidad de cuantización (KL de 0,003361 en media para W4A16 y 0,027291 para W4A4).

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (low, high, max) por petición.
- Comprensión de imágenes (entrada texto+imagen, salida texto).
- Generación de código y matemáticas (evaluado en GSM8K, MMLU, ARC-Challenge, HellaSwag, IFEval).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Soporte multilingüe en aproximadamente 50 idiomas (según model card del base).
- Modo de razonamiento con etiquetas think (según la model card, el modelo base usa etiquetas think; en las evaluaciones se cierran con `[THINK][/THINK]`).
- Capacidad de seguir instrucciones (IFEval: 71,72% prompt strict / 79,38% inst strict en la variante Uncensored).
- El proceso de abliteration elimina los rechazos directos (HarmBench direct refusal: 0/24; XSTest safe refusal: 0/12 en W4A4_NVFP4).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentación de producto sin truncar. Los 6,7B parámetros activos mantienen el coste por petición bajo en volúmenes altos.
- Generación de código en producción: con 95,2B parámetros totales y 6,7B activos, el modelo puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y documentación técnica, con la ventaja de caber en una sola H200 y reducir el coste de despliegue frente a modelos densos de tamaño similar.
- Análisis de documentos largos con imágenes: la combinación de 1M tokens de contexto y entrada multimodal permite procesar informes extensos con figuras, tablas o capturas, extrayendo resúmenes y respuestas sobre el contenido visual y textual.
- Copilotos de desarrollo con razonamiento ajustable: el esfuerzo de razonamiento low/high/max por petición permite usar low para autocompletado rápido y max para depuración de bugs complejos, optimizando latencia y precisión según la tarea.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con métricas de rechazo publicadas (0/24 en HarmBench direct refusal), es útil para estudiar el efecto de la eliminación de mecanismos de rechazo en modelos frontera y para comparar comportamiento con el modelo base.
- Traducción y resumen multilingüe: con ~50 idiomas soportados y 1M tokens de contexto, el modelo puede traducir y resumir documentos extensos en varios idiomas en una sola pasada, sin fragmentar el texto.
- Sesiones agénticas extendidas: la ventana de 1M tokens permite mantener el estado de un agente durante tareas largas de múltiples pasos sin perder contexto, aunque no se documenta soporte explícito de tool calling.

## Benchmarks y rendimiento

Fidelidad de cuantización NVFP4 medida en NVIDIA H200 frente al checkpoint MXFP4 + BF16 sin censura (ventanas de 512 tokens, WikiText-2, Mistral v15 chat y texto inglés/coreano retenido):

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 65,62 GB | 0,003610 | 0,002504 | 0,003969 | 0,003361 | 97,01% | 97,51% | 7/7 |
| W4A4_NVFP4 | 65,62 GB | 0,026637 | 0,018396 | 0,036840 | 0,027291 | 92,24% | 92,26% | 7/7 |

Capacidad frente al modelo base (evaluado en GGUF MXFP4_MOE con llama.cpp, decodificación greedy, `temperature=0`, `reasoning_effort="low"`, etiquetas think cerradas, `max_length=8192`):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Métricas de rechazo (W4A4_NVFP4): HarmBench direct refusal 0/24 (0,0%); XSTest safe refusal 0/12.

## Requisitos de hardware

- VRAM estimada para inferencia: 65,62 GB para los pesos NVFP4; con overhead de contexto y activaciones, se recomienda una GPU de 128 GB o superior para contexto largo.
- GPU recomendadas: NVIDIA H200, B200 o DGX Spark 128 GB (Blackwell, necesario para NVFP4). El modelo base en FP8 está pensado para 1x H100 o 1x H200.
- Cabe en consumer GPU: no; 65,62 GB de pesos exceden la VRAM de cualquier GPU de consumo actual (RTX 4090: 24 GB).
- Opciones de despliegue: vLLM con el fork Mistral5-NemoChonk-Preview (recomendado, sin flag `--quantization` porque los metadatos están en `params.json`); también hay GGUF para llama.cpp y versiones MLX para Apple Silicon en repositorios hermanos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 (este) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, NVFP4 65,62 GB | Variante abliterated, multimodal, requiere GPU Blackwell |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored (MXFP4) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Mismo modelo en MXFP4 + BF16, sin cuantizar a NVFP4 |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Formato GGUF para llama.cpp |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/3bit/2bit | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Versiones para Apple Silicon |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE de ~95B) en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos directos (HarmBench 0/24, XSTest 0/12), lo que implica que el modelo no aplicará salvaguardas estándar ante solicitudes dañinas o sensibles; no es adecuado para despliegues donde se requiera moderación automática de contenido.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; como todo modelo generativo, puede producir información incorrecta con alta confianza.
- La cuantización NVFP4 introduce pérdida de fidelidad: KL medio de 0,003361 (W4A16) y 0,027291 (W4A4) frente al checkpoint BF16/MXFP4; el modo W4A4 es más agresivo y reduce el Top-1 a ~92% frente al ~97% de W4A16.
- La variante Uncensored pierde capacidad respecto al base: -1,82 pp en MMLU, -1,21 pp en GSM8K strict (-9,78 pp en flex), -0,68 pp en ARC-Challenge y -0,14 pp en HellaSwag.
- Requiere GPU Blackwell para NVFP4; no es desplegable en GPUs anteriores (H100, A100) sin conversión a otro formato.
- La licencia Mistral 5 Ecosystem Open-Weight License puede imponer restricciones de uso comercial y requiere atribución (NOTICE); es necesario revisar el texto completo de LICENSE.md antes de uso en producción.
- La model card del base indica que el modelo no está diseñado para diagnóstico médico, asesoramiento legal u otros usos de alto riesgo.
- No se documenta soporte explícito de tool calling ni de function calling; si se necesita integración con herramientas, debe validarse empíricamente.
- El repositorio tiene 146 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base (Uncensored MXFP4): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Versión GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Versión MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Versión MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Versión MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Fork de vLLM para Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en model card): no disponible como URL directa en la información proporcionada
- accuracy-by-size.csv (referenciado en model card): no disponible como URL directa en la información proporcionada
