# fabiendupont/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada a 4 bits (weight-only) del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicada por el usuario fabiendupont. La compresión se ha realizado con LLM Compressor 0.15.0 mediante la receta `model_free_ptq` y el esquema NVFP4 (pesos de 4 bits en coma flotante, grupo de 16, escalas FP8E4M3, simétrico). El resultado se distribuye en formato `compressed-tensors` (`nvfp4-pack-quantized`) y está pensado para servirse con vLLM 0.34 o superior.

El modelo base es un MoE con 35B parámetros nominales y 3B activos por token, aunque el checkpoint real en safetensors declara 56.823.261.843 parámetros totales, un dato que incluye la tabla n-gram "engram" de 20B parámetros utilizada para decodificación especulativa MTP-3. La compresión reduce el tamaño en disco de 57 GB (FP8 original) a 44 GB, un 23% menos, manteniendo una recuperación de calidad del 98,5-101% en GSM8K-Platinum y MMLU-Pro según el autor.

La relevancia de esta ficha es doble: por un lado, muestra una técnica de cuantización NVFP4 aplicada a un MoE con módulos protegidos a mayor precisión; por otro, documenta un problema real de carga de pesos (el fix PLE para el engram) que puede producir salidas corruptas si no se aplica el parche de `config.json` incluido. Es un ejemplo útil de los riesgos de las cuantizaciones publicadas por terceros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con engram n-gram (MTP-3); derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (incluye engram de 20B) |
| Parametros activos | 3B (nominal, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (4-bit, group_size 16, escalas FP8E4M3); módulos protegidos en FP8/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors (`nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros nominales y 3B activos por token. Incluye una tabla n-gram de 20B parámetros denominada "engram", empleada para decodificación especulativa MTP-3 (multi-token prediction con 3 tokens). Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La contribución de esta versión es exclusivamente de cuantización: no se ha reentrenado ni ajustado el modelo. Se han cuantizado a NVFP4 todos los módulos `Linear`, dejando 1.923 módulos protegidos a mayor precisión: embeddings, `lm_head`, el engram, las puertas del router, las proyecciones de expertos compartidos, 99 proyecciones de atención, la hyper-connection y todas las capas de normalización. Las activaciones no se cuantizan (weight-only). El checkpoint incluye un parche de cinco líneas en `config.json` que registra la escala global del engram para que el cargador de vLLM la aplique al convertir a BF16; sin ese parche, según el autor, la salida es formalmente correcta pero basura.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: el autor reporta 89,91 en GSM8K-Platinum 5-shot, lo que indica capacidad sólida en aritmética multi-paso.
- Conocimiento general y profesional: 66,00 en MMLU-Pro 5-shot CoT.
- Decodificación especulativa MTP-3 soportada mediante el engram incluido, con aceleración en serving.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Serving de alto throughput en un único nodo: con 371 tok/s saturado a 512 streams en una GB10, es adecuado para APIs internas con muchos usuarios concurrentes donde el coste por token importa más que la latencia individual.
- Despliegue en hardware con memoria limitada: los 44 GB en disco y la cuantización NVFP4 permiten servir un MoE de 35B nominales en GPUs de 48-80 GB, algo inviable con el checkpoint FP8 de 57 GB en algunos entornos.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia reproducible para medir la recuperación de calidad NVFP4 frente a FP8 en tareas de matemáticas y conocimiento, usando lm-evaluation-harness.
- Razonamiento matemático en producción: los resultados en GSM8K-Platinum (89,91) lo hacen apto para asistentes de resolución de problemas aritméticos y verificación de cálculos.
- Investigación sobre decodificación especulativa: el engram y el fix PLE documentado permiten estudiar el impacto de MTP-3 en latencia y throughput con vLLM.
- Prototipado de asistentes conversacionales de dominio general: el rendimiento en MMLU-Pro (66,00) es suficiente para tareas de pregunta-respuesta y resumen, aunque conviene validar con datos propios.

## Benchmarks y rendimiento

| Benchmark | Base FP8 | NVFP4 | Recuperación |
|---|---|---|---|
| GSM8K-Platinum, 5-shot, 1.209 preguntas | 89,00 | 89,91 | 101,0% |
| MMLU-Pro, 5-shot CoT, 1.400 preguntas | 67,00 | 66,00 | 98,5% |

Rendimiento de serving (GuideLLM 0.8.1, GB10, vLLM 0.34, TP=1, MTP-3):

| Métrica | NVFP4 (disco) | MXFP4 (re-cuantización online) |
|---|---|---|
| Single-stream, texto real | 52,9 tok/s | 54,6 tok/s |
| Saturado a 512 streams | 371 tok/s | 288 tok/s |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 44 GB en disco; en serving con vLLM se necesita al menos esa cantidad más overhead de KV cache y activaciones, por lo que se recomienda 48 GB o más.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma validada por el autor; por tamaño, encaja en A100 80 GB, H100 80 GB, L40S 48 GB y RTX 6000 Ada 48 GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB; requiere al menos 48 GB.
- Despliegue: vLLM ≥ 0.34 con `--trust-remote-code`; soporta MTP-3 con el engram incluido. No se mencionan otras opciones (llama.cpp, Ollama, TGI) para este formato.
- Throughput: 371 tok/s saturado a 512 streams y 52,9 tok/s single-stream en una GB10 con TP=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | compressed-tensors NVFP4 | 44 GB, 371 tok/s saturado |
| Qwen4-35B-A3B-FP8 (base) | 35B nominales / 3B activos | no disponible | Apache 2.0 | FP8 | 57 GB, referencia de calidad |
| MXFP4 online (re-cuantización en carga) | 35B nominales / 3B activos | no disponible | Apache 2.0 | MXFP4 en runtime | 54,6 tok/s single, 288 tok/s saturado |

## Limitaciones y advertencias

- El fix PLE es obligatorio: sin el parche de `config.json`, vLLM carga el engram sin aplicar su escala global y la salida es basura pese a ser formalmente válida. Verificar siempre la integridad de la salida tras el despliegue.
- Cuantización publicada por un tercero (fabiendupont), no por Qwen; no hay garantía de mantenimiento ni de auditoría independiente.
- Solo se han publicado dos benchmarks (GSM8K-Platinum y MMLU-Pro); no hay datos de HumanEval, código, multilingüe ni tareas de agente.
- La cuantización es weight-only: las activaciones permanecen en mayor precisión, lo que limita parte del ahorro de memoria frente a esquemas W4A4.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Idiomas soportados no documentados; no asumir cobertura multilingüe sin validación.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B-FP8 por si añaden restricciones adicionales.
- Sin descargas ni likes en el momento de la ficha: no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fabiendupont/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- GuideLLM: https://github.com/vllm-project/guidellm
- Organización Qwen: https://huggingface.co/Qwen
