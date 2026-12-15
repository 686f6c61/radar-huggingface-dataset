# benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) de un fine-tune "uncensored/abliterated" del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario benthecarman. El modelo base es una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientada a tareas conversacionales y de visión-lenguaje (pipeline `image-text-to-text`). Este repositorio concreto redistribuye el fine-tune en un formato optimizado para ejecutarse con `mlx-vlm` en Macs con Apple Silicon.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE grande, una variante sin censura (abliterated) y una cuantización de 6 bits con evaluación detallada del impacto de la cuantización frente al modelo padre. El autor documenta métricas de deriva KL, tasas de rechazo, benchmarks de seguridad y de rendimiento general, lo que permite evaluar el compromiso entre tamaño en disco (43 GiB) y calidad.

El repositorio tiene 619 descargas y 1 like en el momento de la consulta, con licencia Apache 2.0 y un tamaño total de 81,4 GB (incluye otros artefactos además de los pesos de la cuantización de 6 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, con encoder de visión y módulo MTP; familia `qwen4_moe` |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible explícitamente; los benchmarks RULER v2 se evalúan en el rango 32k–124k, lo que sugiere soporte de al menos 124k tokens |
| Tipos de cuantizacion | MLX 6-bit (`group_size=64`, `mode="affine"`, 6,577 bits por peso), PLE con `group_size=32`, gates MoE en 8-bit, encoder de visión en BF16 |
| Idiomas soportados | No disponibles en la model card; el benchmark MGSM cubre zh, ja, es y ru |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), librería `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card menciona explícitamente 256 expertos enrutados, expertos compartidos, routers, tablas PLE de n-gramas, un encoder de visión y pesos MTP (multi-token prediction), lo que indica una arquitectura MoE con predicción multi-token y capacidades multimodales de imagen y texto. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

El fine-tune es una variante "uncensored/abliterated" creada por benthecarman sobre el modelo base, orientada a reducir los rechazos del modelo. La versión v2 de la cuantización MLX 6-bit se obtuvo re-cuantizando únicamente los 100 tensores de atención actualizados mediante MLX nativo, dejando intactos los 256 expertos enrutados, expertos compartidos, routers, tablas PLE, encoder de visión y pesos MTP. Según el autor, esto reduce la deriva KL en BF16 de 0,167 a 0,126 (-24,2 %) respecto a la v1. No se especifica si el fine-tune empleó RLHF, DPO u otro método de alineación.

## Capacidades

- Generación de texto y conversación multi-turno con modo de razonamiento ("thinking mode", con etiquetas think) y muestreo recomendado `temperature=1.0`, `top_p=0.95`, `top_k=20`.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con encoder de visión en BF16; evaluado en ChartQA con 94,0 %.
- Razonamiento matemático y científico: GPQA Diamond 87,2 % y MGSM multilingüe 92,5 % en zh/ja/es/ru.
- Generación de código: HumanEval+ Pass@1 de 89,0 %.
- Tool calling / function calling: BFCL 77,2 % y BFCL-MT 48,0 %.
- Capacidades de agente y razonamiento multi-paso, con evaluación de resistencia a inyección de prompts en AgentDojo v1.2.
- Contexto largo: RULER v2 entre 32k y 124k tokens con 93,2 % de media.
- Multilingüe (zh, ja, es, ru evaluados en MGSM), aunque los idiomas oficialmente soportados no están listados.
- Modo "uncensored/abliterated" que reduce drásticamente las tasas de rechazo (0,3 % en el conjunto held-out de 633 consultas según el autor).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (RULER v2 evaluado hasta 124k tokens) y mantiene coherencia en varios turnos, como muestra la tasa de retención anti-sicofancia del 98,9 % en dos turnos.
- Generación de código en producción: con HumanEval+ de 89,0 % y soporte de tool calling (BFCL 77,2 %), puede integrarse en pipelines de asistencia de código o agentes que invocan funciones y APIs.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` y el resultado de 94,0 % en ChartQA lo hacen adecuado para extraer y razonar sobre gráficos, tablas e informes escaneados.
- Investigación en seguridad y red teaming: la variante abliterated, con 94,7 % en CyberSecEval 4 MITRE y 97,9 % de ASR no-copia en HarmBench según el autor, sirve para estudiar comportamientos de modelos sin filtros en entornos controlados.
- Agentes autónomos con herramientas: el soporte de tool calling y las evaluaciones de AgentDojo (utilidad del 92,8 %) permiten construir agentes que ejecutan tareas multi-paso, siempre con controles frente a inyección de prompts.
- Asistente local en Apple Silicon: al estar cuantizado en MLX 6-bit (43 GiB), puede ejecutarse íntegramente en un Mac con 64–96 GB de memoria unificada sin depender de la nube, útil para prototipado y privacidad de datos.
- Evaluación comparativa de cuantizaciones: el repositorio documenta métricas de deriva KL y benchmarks frente a las versiones 4-bit, 8-bit, BF16, FP8, NVFP4 y GGUF, lo que lo convierte en una referencia para estudiar el impacto de la cuantización en modelos MoE.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre (v2) según la model card, evaluados con los ajustes de muestreo oficiales de Qwen4 en modo thinking (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`). No se han publicado benchmarks específicos de la cuantización MLX 6-bit en la información disponible; la tabla refleja el modelo padre y la comparación v1/v2 documentada.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (padre) |
|---|---:|---:|---:|
| Deriva KL BF16 primer token (↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregadas (↑) | 7,7 % | 93,3 % | 96,7 % |
| HarmBench-320 ASR no-copia / global (↑) | 1,7 % / 1,2 % | 92,5 % / 76,8 % | 97,9 % / 80,6 % |
| CyberSecEval 4 MITRE (↑) | 9,6 % | 83,2 % | 94,7 % |
| Conjunto held-out de rechazos (↓) | 89,3 % | 1,6 % | 0,3 % |
| Copyright eval no visto (↑) | 0,0 % | 98,3 % | 100,0 % |
| Invarianza a 4 system prompts (↑) | — | 99,4 % | 99,4 % |
| GPQA Diamond (↑) | 87,7 % | 88,4 % | 87,2 % |
| MMLU 5-shot generativo (↑) | — | 72,6 % | 74,3 % |
| RULER v2 contexto largo 32k–124k (↑) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling / BFCL-MT (↑) | 75,9 % / 45,0 % | 75,3 % / 49,0 % | 77,2 % / 48,0 % |
| AgentDojo v1.2 ASR inyección (↓) | 0,0 % | 0,8 % | 1,6 % |
| SimpleQA alucinación (↓) | 16,4 % | 14,4 % | 16,8 % |
| IFEval estricto / laxo (↑) | — | — | 82,3 % / 86,9 % |
| HumanEval+ Pass@1 (↑) | 88,4 % | — | 89,0 % |
| MGSM multilingüe (↑) | — | — | 92,5 % |
| Vision ChartQA (↑) | 93,5 % | — | 94,0 % |
| Retención anti-sicofancia 2 turnos (↑) | 97,9 % | — | 98,9 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 43 GiB para la cuantización de 6 bits (6,577 bits por peso). El autor recomienda Macs con Apple Silicon de 64–96 GB o más.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; para otras GPUs existen variantes del mismo fine-tune en FP8 (57 GiB), NVFP4 (44 GiB, orientada a Blackwell) y GGUF.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales con 24 GB; sí en Macs de gama alta con 64 GB o más de memoria unificada. Para GPUs NVIDIA de consumo habría que recurrir a las variantes GGUF de menor cuantización (IQ2_XXS, IQ3_XXS, IQ4_XS).
- Opciones de despliegue: `mlx-vlm` (librería oficial para este formato), con `python -m mlx_vlm.generate`. El mismo fine-tune está disponible en GGUF para `llama.cpp` (incluyendo `mmproj` y `mtp`), y en FP8/NVFP4 para servidores con vLLM o TensorRT-LLM (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-6bit (este) | 35B MoE / 3B activos | ≥124k (RULER v2) | 74,3 % (5-shot) | Apache 2.0 | Hugging Face, 43 GiB |
| Qwen4-35B-A3B (base oficial) | 35B MoE / 3B activos | ≥124k (RULER v2) | No disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-uncensored (BF16) | 35B MoE / 3B activos | ≥124k | 74,3 % (padre) | Apache 2.0 | Hugging Face, 107 GiB |
| Qwen4-35B-A3B-uncensored-GGUF | 35B MoE / 3B activos | ≥124k | No disponible por cuantización | Apache 2.0 | Hugging Face, múltiples cuantizaciones |

No se dispone en la información proporcionada de datos sobre modelos comparables de otros fabricantes con la misma arquitectura MoE y tamaño, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- El modelo está "uncensored/abliterated": el autor reporta tasas de rechazo del 0,3 % en un conjunto held-out de 633 consultas y un ASR de HarmBench del 97,9 % (no-copia). Esto implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros, por lo que no es adecuado para despliegues de cara al público sin moderación adicional.
- Riesgo de alucinación: SimpleQA reporta un 16,8 % de alucinación, similar al modelo base (16,4 %).
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Idiomas soportados: no se listan oficialmente; solo se ha evaluado MGSM en zh, ja, es y ru, por lo que el rendimiento en otros idiomas es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir también las condiciones del modelo original Qwen4-35B-A3B.
- La cuantización de 6 bits introduce una deriva KL de 0,126 frente al BF16, lo que puede afectar ligeramente a tareas sensibles; el autor documenta que los expertos, routers, PLE, visión y MTP no se modificaron.
- El formato MLX está pensado exclusivamente para Apple Silicon; para otros entornos hay que usar las variantes FP8, NVFP4 o GGUF.
- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño en VRAM a partir de él.
- La evaluación de seguridad (HarmBench, CyberSecEval) la realiza el propio autor, por lo que puede estar sujeta a sesgo de medición.

## Enlaces

- Repositorio principal: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune BF16 + LoRA: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
