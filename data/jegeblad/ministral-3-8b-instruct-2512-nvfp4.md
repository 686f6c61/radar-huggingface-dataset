# jegeblad/Ministral-3-8B-Instruct-2512-NVFP4

## Resumen

Ministral-3-8B-Instruct-2512-NVFP4 es una cuantización en NVFP4 (coma flotante de 4 bits con activaciones también en 4 bits, W4A4) del modelo multimodal Ministral-3-8B-Instruct-2512-BF16 de Mistral AI. La publica el usuario jegeblad (no Mistral AI) y transforma únicamente el formato numérico de los pesos, manteniendo tokenizer, plantilla de chat y prompt de sistema sin cambios respecto al repositorio original.

El modelo base es un modelo de 8.000 millones de parámetros de la familia Mistral 3 con capacidad image-text-to-text, es decir, acepta imágenes y texto como entrada. La cuantización se ha realizado con llm-compressor (GPTQModifier, esquema NVFP4, tamaño de bloque 128, dampening 0.01) y se almacena en formato compressed-tensors, lo que permite servirlo directamente con vLLM.

Es relevante porque reduce el peso de los pesos del modelo a un repositorio de 7,2 GB (6,8 GB según la model card) y habilita inferencia W4A4 nativa en GPU NVIDIA Blackwell (B200, RTX PRO 6000, serie RTX 50), con una recuperación del rendimiento respecto al BF16 superior al 97 % en los benchmarks medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Mistral 3, tag `mistral3`); torre de visión y proyector multimodal en BF16 |
| Parametros totales | 8B (según nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de uso con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en pesos y activaciones, escala FP8 E4M3 por cada 16 valores, escala FP32 por tensor); `lm_head`, torre de visión y proyector en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mistral 3 de tipo transformer multimodal, con una torre de visión y un proyector multimodal que se mantienen en BF16 tras la cuantización. La cuantización se aplica a todas las capas lineales del modelo de lenguaje con el esquema NVFP4 (pesos y activaciones en FP4, escalado FP8 por bloque de 16 valores y escala FP32 por tensor), usando el `GPTQModifier` de llm-compressor 0.16 con tamaño de bloque 128 y dampening 0.01.

La calibración se realizó con 512 conversaciones del dataset `HuggingFaceH4/ultrachat_200k` (split `train_sft`), con hasta 2.048 tokens por muestra, formateadas con la plantilla de chat del modelo. No se proporciona información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO); esos datos corresponden a la model card de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, no a este repositorio.

## Capacidades

- Generación de texto y conversación multilingüe en 11 idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con torre de visión y proyector multimodal sin cuantizar.
- Razonamiento y matemáticas: se evalúa GSM8K con 5-shot strict match.
- Formato conversacional con plantilla de chat y prompt de sistema heredados del modelo original.
- Compatible con motores vLLM para servir el modelo con decodificación por lotes.
- No se documentan en la información disponible capacidades de tool calling, function calling, modo agente, audio ni modo «thinking» (etiquetas think).

## Casos de uso

- Despliegue de bajo coste en GPU Blackwell: el formato NVFP4 permite servir el modelo W4A4 en B200, RTX PRO 6000 o RTX 50, reduciendo el peso a 6,8 GB y aprovechando las unidades FP4 del hardware.
- Clasificación y descripción de imágenes: al conservar la torre de visión en BF16, el modelo puede recibir imágenes junto con texto y generar descripciones o respuestas conversacionales sobre ellas.
- Chat multilingüe para atención al cliente: soporta 11 idiomas y una ventana de 32.768 tokens, adecuada para conversaciones multi-turno con historial largo.
- Asistente de documentación técnica: la ventana de 32.768 tokens permite incorporar extractos largos de manuales o especificaciones en el prompt.
- Prototipado en vLLM: se sirve directamente con `vllm serve jegeblad/Ministral-3-8B-Instruct-2512-NVFP4 --max-model-len 32768`, lo que facilita integrarlo en servicios HTTP compatibles con la API de OpenAI.
- Evaluación comparativa de cuantización: útil como referencia para medir la pérdida de calidad de NVFP4 frente al BF16 del mismo modelo en tareas de texto (ARC, GSM8K, Winogrande, TruthfulQA).

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness 0.4.13 y backend vLLM, con los ajustes few-shot de Open LLM Leaderboard v1, comparando el modelo BF16 original con esta cuantización NVFP4:

| Benchmark | BF16 | NVFP4 (este modelo) | Recuperación |
|---|---:|---:|---:|
| ARC-Challenge (25-shot, acc_norm) | 69,0 | 68,4 | 99,1 % |
| TruthfulQA mc2 (0-shot) | 60,4 | 61,0 | 101,0 % |
| Winogrande (5-shot) | 77,4 | 76,4 | 98,7 % |
| GSM8K (5-shot, strict match) | 84,9 | 82,9 | 97,6 % |

Perplejidad en WikiText-2 (raw, test), 64 secuencias de 2.048 tokens: 6,67 en BF16 y 6,97 en NVFP4.

No se midió la calidad en tareas de visión (la torre de visión no está cuantizada) y no se ejecutaron MMLU ni HellaSwag.

## Requisitos de hardware

- GPU con soporte nativo de FP4: NVIDIA Blackwell (B200, RTX PRO 6000, RTX 50). Probado con vLLM 0.36.0 sobre RTX PRO 6000 Blackwell.
- Tamaño del repositorio: 7,2 GB; el modelo cuantizado ocupa 6,8 GB según la model card. La VRAM adicional depende de la longitud de contexto y del tamaño de lote; no se proporciona una cifra concreta.
- No cabe en GPU consumer sin soporte FP4: las RTX 4090 y anteriores no disponen de FP4 nativo. La model card no detalla un fallback en otras arquitecturas.
- Opciones de despliegue: vLLM (única opción documentada y probada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Importante al cargar: no pasar `--tokenizer-mode mistral --config-format mistral --load-format mistral`, porque este repositorio no contiene `consolidated.safetensors`.
- Muestreo recomendado: temperatura aproximada de 0,15, igual que en el modelo original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512-NVFP4 (este) | 8B (no verificado) | 32.768 | GSM8K 82,9; ARC-C 68,4 | Apache 2.0 | Hugging Face, vLLM |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B (no verificado) | no disponible | GSM8K 84,9; ARC-C 69,0 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

La única comparación directamente medida en la información disponible es frente al modelo BF16 original; el resto de alternativas de la misma categoría no se documentan.

## Limitaciones y advertencias

- Requiere hardware con FP4 nativo (Blackwell); en GPUs anteriores no hay garantía de funcionamiento con esta cuantización.
- La model card no evalúa la calidad multimodal: el rendimiento en visión no está medido.
- MMLU y HellaSwag no se han ejecutado; los benchmarks disponibles se limitan a cuatro tareas de texto.
- La cuantización introduce pérdida de precisión: la perplejidad en WikiText-2 sube de 6,67 a 6,97 y GSM8K cae 2 puntos.
- Riesgo de alucinación propio de un modelo de 8B; no se documenta mitigación específica en el repositorio.
- Licencia Apache 2.0, igual que el modelo original, lo que permite uso comercial con las obligaciones de la licencia.
- Este repositorio no lo publica Mistral AI: es una cuantización de un tercero, por lo que la responsabilidad sobre el artefacto recae en jegeblad.
- La plantilla de chat y el prompt de sistema están copiados del repositorio original sin modificar.
- Alcance del recuento de parámetros sin verificar: el tamaño de 8B procede del nombre del modelo y no de un recuento comprobado.

## Enlaces

- [Hugging Face: jegeblad/Ministral-3-8B-Instruct-2512-NVFP4](https://huggingface.co/jegeblad/Ministral-3-8B-Instruct-2512-NVFP4)
- [Modelo base: mistralai/Ministral-3-8B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16)
- [llm-compressor](https://github.com/vllm-project/llm-compressor)
- [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)
- [HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)
