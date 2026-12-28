# algorithm-intelligence-llc/BOGO-Qwen3-8B-Base-OpenThoughts3-NVFP4-GGUF

## Resumen

BOGO-Qwen3-8B-Base-OpenThoughts3-NVFP4-GGUF es una cuantización NVFP4 de 4 bits del modelo Qwen3-8B-Base (Qwen, 8.190.735.612 parámetros), ajustado en todos sus parámetros con el método BOGO de Algorithm Intelligence LLC sobre trazas de razonamiento del dataset OpenThoughts3-1.2M. Su particularidad es que el ajuste fino se realiza directamente en 4 bits y los tensores entrenados se escriben en el GGUF de llama.cpp sin cuantización posterior (PTQ).

Resuelve un problema práctico de despliegue: obtener un modelo de razonamiento de 8B en un único fichero de 5,82 GB que conserva el 99,9% de la ganancia del ajuste fino, frente al 91-93% que retiene cuantizar a posteriori el resultado de un ajuste AdamW8bit en 16 bits. El coste de pasar a 4 bits es de 0,0002 en pérdida frente a los pesos bf16 del propio ajuste.

Es relevante por su eficiencia de entrenamiento (56,6 GB de pico en una NVIDIA H200 a unos 6.850 tokens por segundo, frente a 111,8 GB y 5.800 tokens por segundo del baseline AdamW8bit en la misma tarjeta) y por ofrecer una alternativa abierta (Apache-2.0) de razonamiento en 4 bits lista para llama.cpp. El fichero tiene 5,82 GB y el repo 5,8 GB; se publicó el 25 de diciembre de 2026 y cuenta con 562 descargas y 0 likes en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3-8B-Base), 36 capas con proyecciones de atención y MLP |
| Parámetros totales | 8.190.735.612 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con secuencias de 16.384 tokens; en la fecha del benchmark se evaluó con bloques de 16.384 tokens y el ejemplo de llama-cli usa `-c 16384` |
| Tipos de cuantización | NVFP4 (tipo de tensor GGUF 40) en las 252 matrices de pesos de atención y MLP; embeddings en Q8_0; capa de salida en bf16; normalizaciones en fp32 |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el modelo base Qwen3-8B-Base es multilingüe, pero no se detalla en la información proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, commit `6db905fd7330a1684474c418282effaf8f418a6a` o posterior con soporte NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer denso de 8,19B parámetros y 36 capas. BOGO reemplaza el ajuste fino clásico en 16 bits por un entrenamiento en 4 bits NVFP4 en el que los pesos cuantizados y sus escalas (un scale de 8 bits por cada 16 valores y un factor de 32 bits por matriz, en los tensores `.scale`) se optimizan directamente. Tras una época sobre OpenThoughts3 reasoning traces —2.365 ejemplos, 24,5 millones de tokens entrenados, secuencias de 16.384 tokens en la plantilla de chat de Qwen3—, los tensores resultantes se escriben tal cual en el GGUF. Los 252 tensores NVFP4 decodifican exactamente a los pesos usados durante el entrenamiento; el embedding Q8_0 conserva cada valor entrenado y la capa de salida queda en bf16 (1,24 GB, motivo por el que el fichero es 0,79 GB mayor que un Q4_K_M). En la GPU utilizada, llama.cpp multiplica los pesos cuantizados por activaciones redondeadas a 8 bits, lo que explica la diferencia de 0,0002 entre este fichero y sus propios pesos en bf16. El coste de entrenamiento medido en una H200 fue de 56,6 GB de pico a ~6.850 tokens/s, frente a 111,8 GB y ~5.800 tokens/s del baseline AdamW8bit con Liger fused cross-entropy.

## Capacidades

- Generación de texto autoregresiva con trazas de razonamiento largas (el entrenamiento se hizo sobre pares pregunta-respuesta con razonamiento extenso en la plantilla de chat de Qwen3).
- Razonamiento matemático y de múltiples pasos, heredado de OpenThoughts3 y del base Qwen3-8B-Base; el ejemplo de la model card calcula el número de divisores positivos de 360.
- Conversación multi-turno (tag `conversational`, `endpoints_compatible`).
- Generación de código y resolución de problemas de programación: no hay evaluación específica publicada para este fichero, pero el modelo base Qwen3 es el origen de esa capacidad.
- Soporte multilingüe: no disponible en la información proporcionada (el base Qwen3 lo es, pero este ajuste no documenta idiomas).
- Tool calling / function calling: no documentado en la model card.
- Agentes y razonamiento multi-step: soportado por la naturaleza de las trazas de razonamiento, sin pruebas específicas de tool use.
- Modo thinking: la respuesta incluye trazas de razonamiento largas según el autor; no se documentan etiquetas think explícitas en el fichero.

## Casos de uso

- Razonamiento matemático y STEM en producción: el modelo produce trazas de razonamiento extensas entrenadas en OpenThoughts3 y, al caber en 5,82 GB, puede servirse en una sola GPU de gama media con llama.cpp para consultas de cálculo y verificación paso a paso.
- Asistente conversacional con contexto largo: la ventana de 16.384 tokens cubre conversaciones multi-turno extensas y documentos técnicos medianos; el fichero GGUF se integra en servidores llama.cpp con `-c 16384`.
- Generación de código asistida en herramientas locales: un modelo de 8B en 4 bits cabe en equipos con GPU de consumo (o incluso CPU) y, servido con llama.cpp, puede alimentar asistentes de edición y revisión de código en local sin depender de APIs externas.
- Evaluación de técnicas de cuantización: los desarrolladores que investigan cuantización pueden usar este fichero como referencia de un modelo entrenado y almacenado en NVFP4 sin PTQ, comparándolo con Q4_K_M y Q4_K_S en la misma línea base.
- Despliegue en infraestructura con VRAM restringida: por su tamaño (5,82 GB) cabe en GPUs como RTX 4090 o L40S completas, y el peso de la capa de salida en bf16 mantiene la calidad de la distribución de tokens.
- Bases para ajuste fino posterior en QLoRA: el fichero puede servir de punto de partida para adaptadores sobre el modelo base de Qwen3-8B sin perder la ventaja de los pesos en 4 bits.
- Educacion técnica y experimentación: el ejemplo `llama-cli` con la plantilla de chat permite demos reproducibles de razonamiento con un único fichero y sin infraestructura de peso.

## Benchmarks y rendimiento

Según la model card, todos los ficheros se leyeron con llama.cpp (commit `6db905fd`) en una NVIDIA L40S sobre 232 bloques de 16.384 tokens (3.091.316 tokens puntuados) del conjunto de validación de OpenThoughts3. La métrica es la pérdida media por token puntuado (menor es mejor):

| Fichero | Formato | Tamaño | Pérdida held-out | % de ganancia del ajuste conservada |
|---|---|---|---|---|
| Base Qwen3-8B-Base | bf16 | 16,39 GB | 1,2388 | — |
| **BOGO, este fichero** | **NVFP4, tal cual entrenado** | **5,82 GB** | **1,0388** | **99,9%** |
| BOGO, mismos pesos | bf16 | 16,39 GB | 1,0386 | 100% |
| Ajuste AdamW8bit | bf16 | 16,39 GB | 1,0310 | 100% |
| AdamW8bit redondeado a NVFP4 | NVFP4, PTQ | 6,40 GB | 1,0490 | 91,3% |
| AdamW8bit + `llama-quantize` | Q4_K_M, PTQ | 5,03 GB | 1,0453 | 93,1% |
| NVIDIA ModelOpt quantization-aware fine-tune | NVFP4 | 6,40 GB | 1,0378 | — |
| Base redondeado a NVFP4 | NVFP4, PTQ | 6,40 GB | 1,2668 | — |
| Base + `llama-quantize` | Q4_K_M, PTQ | 5,03 GB | 1,2652 | — |

Lecturas clave: la cuantización a 4 bits cuesta 0,0002 respecto a los bf16 del ajuste; el fichero supera a Q4_K_M PTQ en 0,0065 y a NVFP4 PTQ en 0,0102; queda 0,0077 por detrás del ajuste AdamW8bit en bf16 (2,8 veces más grande) y 0,0010 por detrás del QAT de NVIDIA. El fichero Q8_0 hermano lee 1,0314 frente a 1,0316 del AdamW8bit en Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,8 GB solo de pesos en NVFP4 más la caché KV de 16.384 tokens (docenas de MB a pocos GB según la implementación y el batch). Con contextos de 16K y batch moderado, ~8-10 GB es un presupuesto realista.
- GPU recomendadas: NVIDIA H200 para entrenamiento (56,6 GB de pico); NVIDIA L40S para evaluación y servicio; cualquier GPU Ampere o superior con soporte de cuantización NVFP4 en llama.cpp para inferencia. En tarjetas sin productos nativos de 4 bits, llama.cpp usa activaciones a 8 bits (`general.tensor_extra.prec_a4 = false`).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080/4070 Ti Super (16 GB) y similares con margen para contexto; también en GPUs de 12 GB reduciendo contexto o batch.
- Opciones de despliegue: llama.cpp (obligatorio para NVFP4, commit `6db905fd` o posterior); llama-cli/llama-server; no se documenta soporte en vLLM, TGI ni Ollama en la información disponible, y por el formato específico del tensor NVFP4 conviene comprobar compatibilidad antes de migrar.
- Latencia y throughput: no publicados para inferencia; sí se documenta el throughput de entrenamiento (~6.850 tokens/s en H200). No se han publicado cifras de tokens/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Rendimiento (pérdida held-out en el benchmark citado) |
|---|---|---|---|---|---|
| Este fichero (BOGO Qwen3-8B-Base NVFP4) | 8,19B (dense) | 16.384 | GGUF NVFP4, 5,82 GB | Apache-2.0 | 1,0388 |
| AdamW8bit + Q4_K_M (PTQ) | 8,19B | 16.384 | GGUF Q4_K_M, 5,03 GB | Apache-2.0 | 1,0453 |
| AdamW8bit + NVFP4 (PTQ) | 8,19B | 16.384 | GGUF NVFP4, 6,40 GB | Apache-2.0 | 1,0490 |
| NVIDIA ModelOpt QAT NVFP4 | 8,19B | 16.384 | NVFP4, 6,40 GB | No disponible en la información | 1,0378 |
| Qwen/Qwen3-8B-Base (bf16) | 8,19B | No detallado | safetensors bf16, 16,39 GB | Apache-2.0 | 1,2388 (sin ajuste) |
| BOGO Q8_0 (mismos datos) | 8,19B | 16.384 | GGUF Q8_0 | Apache-2.0 | 1,0314 |

No se dispone en la información proporcionada de comparaciones con otros modelos de razonamiento de 8B (por ejemplo, series Qwen3 con ajuste de instruct/thinking, Llama o DeepSeek distilados), ni de resultados de benchmarks estándar como MMLU o HumanEval para estos ficheros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el ajuste se hizo sobre OpenThoughts3 (Apache-2.0) y hereda los sesgos del modelo base Qwen3-8B-Base y del dataset.
- Riesgo de alucinación: el modelo base no es un instruct/thinking afinado con RLHF o DPO; este fichero se entrenó una época sobre 2.365 ejemplos, por lo que puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio de las trazas vistas.
- Limitaciones de contexto e idioma: la ventana documentada es de 16.384 tokens; no se detalla soporte multilingüe ni calidad por idioma en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las obligaciones de atribución y aviso de licencia; conviene conservar los avisos de Qwen3-8B-Base y de OpenThoughts3.
- Compatibilidad de software: requiere un build de llama.cpp con el tipo de tensor NVFP4 (tipo 40) y la marca de activaciones a 8 bits; versiones antiguas no podrán cargar el fichero. Se recomienda fijar el commit o posterior y validar en el hardware objetivo.
- Diferencia frente al bf16: el fichero está 0,0077 por detrás del ajuste AdamW8bit en bf16; si la precisión es crítica y hay VRAM, evalúese usar la versión bf16 o un fichero Q8_0.
- Capa de salida en bf16: consume 1,24 GB del fichero y no se cuantiza; el tamaño total (5,82 GB) supera a Q4_K_M.
- Resultados limitados: la evaluación es una pérdida de perplejidad sobre datos de validación de OpenThoughts3, no una bateria estándar de benchmarks, por lo que la calidad en tareas concretas (código, matemáticas, agentes) no está medida. No se documenta tool calling ni soporte de agentes, aunque la arquitectura del base lo permita tras ajuste instruct específico.
- Reproducibilidad: el modelo fue evaluado con una versión concreta de llama.cpp y una GPU concreta (L40S); el rendimiento numérico puede variar en otro hardware o build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Qwen3-8B-Base-OpenThoughts3-NVFP4-GGUF
- Versión Q8_0: https://huggingface.co/algorithm-intelligence-llc/BOGO-Qwen3-8B-Base-OpenThoughts3-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Commit de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/commit/6db905fd7330a1684474c418282effaf8f418a6a
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
