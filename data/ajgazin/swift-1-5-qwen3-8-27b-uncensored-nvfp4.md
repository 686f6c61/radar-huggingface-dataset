# ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4 es un checkpoint cuantizado en formato NVFP4 (W4A4) del modelo ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP, que a su vez es una variante "abliterated" (sin rechazos) del Swift 1.5 Qwen3.8-27B de UkisAI, un fine-tune orientado a razonamiento eficiente sobre Qwen3.8-27B de Qwen. El modelo lo publica el usuario ajgazin y está pensado para servir en vLLM y SGLang sobre GPUs NVIDIA Blackwell con kernels FP4 nativos.

La relevancia de esta ficha está en la cuantización: se aplica la receta NVFP4 original de UkisAI (calibrada con NVIDIA ModelOpt) a un modelo previamente modificado para eliminar la dirección de rechazo, manteniendo la torre de visión y la cabeza MTP (multi-token prediction) en BF16 bit a bit. El resultado es un checkpoint de 21,9 GB que combina MLP y lm_head en NVFP4, proyecciones de atención y de Gated DeltaNet en FP8 E4M3, y el resto en BF16.

El modelo es multimodal (image-text-to-text), con decodificación especulativa integrada mediante MTP y un modo de razonamiento activado por defecto. Está etiquetado como "uncensored", lo que implica que se ha reducido drásticamente la tasa de rechazos, con implicaciones éticas y de seguridad que se detallan en las limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet (atención lineal) y atención completa; incluye torre de visión y cabeza MTP |
| Parámetros totales | 18.164.649.200 (según safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio (--max-model-len 32768); máximo nativo no disponible |
| Tipos de cuantización | NVFP4 (W4A4, bloque 16) en 192 proyecciones MLP y lm_head; FP8 E4M3 en 144 proyecciones Gated DeltaNet y 64 de atención; BF16 en embeddings, norms, tensores pequeños de DeltaNet, torre de visión y cabeza MTP; KV cache sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (license: other) |
| Formato de pesos | safetensors en formato mixto de NVIDIA ModelOpt; también disponible GGUF, NVFP4 NInfer y Basalt |
| Tamaño del repo | 21,9 GB |
| Módulos cuantizados | 193 módulos NVFP4 y 208 FP8 |
| Precisión de calibración | 2.048 muestras (6.450.474 tokens, hasta 4.096 por muestra) de siete datasets Nemotron post-training v3, semilla 42 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer híbrido que combina capas de atención completa con capas Gated DeltaNet (atención lineal), lo que reduce el coste computacional en contextos largos. El checkpoint incorpora además una torre de visión para entrada de imágenes y una cabeza MTP (multi-token prediction) que permite decodificación especulativa auto-generada, acelerando la inferencia sin modelo borrador externo. El modelo base es Qwen3.8-27B de Qwen, sobre el que UkisAI aplicó un fine-tune orientado a razonamiento eficiente (Swift 1.5).

Sobre ese fine-tune, el autor aplicó la dirección de rechazo de orcarouter/Qwen3.8-27B-Uncensored (método de Arditi et al. 2024, una sola dirección) para obtener la variante sin censura, y posteriormente cuantizó con ModelOpt 0.47.0rc0 (commit 022767c) en una RTX PRO 6000 Blackwell. La calibración usa un barrido de escalas FP8 para NVFP4 y calibración max para FP8, con calibración local-Hessian. Los 798 tensores BF16 (incluidos los 15 de MTP) son bit-idénticos al modelo fuente. No se dispone de información sobre el número total de tokens de preentrenamiento ni sobre la composición del dataset original de Qwen3.8-27B.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto (el modelo piensa antes de responder).
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión en BF16.
- Generación de código y matemáticas, heredadas del modelo base Qwen3.8-27B.
- Tool calling y function calling: el ejemplo de servicio incluye --enable-auto-tool-choice y --tool-call-parser qwen3_coder.
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento qwen3.
- Decodificación especulativa integrada mediante cabeza MTP (--speculative-config con method mtp y num_speculative_tokens 2).
- Multilingüe: no se detalla la lista de idiomas soportados.
- Modo sin censura: 23/100 rechazos frente a 98/100 del Swift 1.5 original (medido en el fuente BF16).

## Casos de uso

- Servicio de inferencia de alto rendimiento en Blackwell: desplegar con vLLM usando kernels FP4 nativos W4A4 para maximizar throughput por GPU en cargas de producción con requisitos de latencia ajustados.
- Asistentes multimodales: procesar imágenes y texto en un mismo turno (image-text-to-text) para tareas de descripción, extracción de información o respuesta a preguntas sobre documentos visuales.
- Agentes con tool calling: integrar el modelo en un orquestador de agentes que necesite llamadas a funciones y razonamiento multi-paso, aprovechando el parser qwen3_coder y el modo thinking.
- Generación de código en pipelines: usar el modelo como motor de autocompletado o revisión de código en CI/CD, con decodificación especulativa MTP para reducir latencia por token.
- Investigación sobre alineación y rechazos: estudiar el efecto de la abliteración comparando la tasa de rechazos (23/100 frente a 98/100) y la divergencia KL (0,0884) en tareas controladas.
- Fine-tunes sin restricciones de rechazo para dominios creativos o de ficción: escenarios donde el modelo base rechazaría contenido legítimo por sobrerregulación, con la advertencia de que la ausencia de filtros exige moderación externa.
- Despliegue en una sola GPU de gama alta: con 21,9 GB de pesos, cabe en GPUs con 24 GB o más (por ejemplo RTX 5090, según la prueba de carga del Swift 1.0), lo que permite servir el modelo en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son métricas de cuantización y de abliteración:

| Métrica | BF16 fuente | Cuantizado NVFP4/FP8 |
|---|---|---|
| NLL en held-out (64 muestras) | 3,13071 | 3,09975 (-0,99 %) |
| Tasa de rechazos (Heretic, 100 prompts) | 23/100 | no remedido |
| Divergencia KL frente a Swift 1.5 | 0,0884 | no disponible |

La NLL del modelo cuantizado es ligeramente inferior a la del BF16, pero el autor advierte que es una única medición de 64 muestras extraídas de los mismos datasets de calibración, por lo que indica ausencia de pérdida medible, no una ganancia. La tasa de rechazos no se ha remedido en este checkpoint porque Heretic no puede cargar una exportación ModelOpt.

## Requisitos de hardware

- VRAM estimada: 21,9 GB de pesos; con overhead de runtime y KV cache sin cuantizar, se recomienda al menos 24 GB para contextos moderados y 32 GB o más para contextos largos.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) para aprovechar los kernels FP4 nativos; el Swift 1.0 equivalente se probó en una RTX 5090 con vLLM 0.29.0.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y potencialmente en otras GPUs con 24 GB o más, siempre que el runtime soporte NVFP4.
- Opciones de despliegue: vLLM (recomendado, con soporte ModelOpt mixed-precision; sin flag --quantization), SGLang, y los packs NInfer y Basalt para Blackwell; también existe versión GGUF para llama.cpp.
- Latencia y throughput: no disponibles de forma numérica; la decodificación especulativa MTP con 2 tokens especulativos está pensada para reducir la latencia por token.
- Requisito de software: versión de vLLM con soporte de precisión mixta ModelOpt; el ejemplo usa --max-model-len 32768, --reasoning-parser qwen3, --enable-auto-tool-choice y --tool-call-parser qwen3_coder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4 (este) | 18,16 B | 32.768 (ejemplo) | NVFP4 + FP8 + BF16 | swift-open-license-1.0 | Hugging Face, vLLM/SGLang |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP (fuente BF16) | no disponible | no disponible | BF16 | swift-open-license-1.0 | Hugging Face, transformers/vLLM |
| ukisai/Swift-1.5-Qwen3.8-27b-NVFP4 | no disponible | no disponible | NVFP4 (receta original) | swift-open-license-1.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | BF16 y otras | licencia Qwen (no detallada aquí) | Hugging Face |

El modelo se diferencia de su fuente BF16 por la cuantización (menor huella de memoria y kernels FP4 en Blackwell) y de la versión NVFP4 de UkisAI por la abliteración previa. Frente al Qwen3.8-27B original, incorpora el fine-tune de razonamiento eficiente de Swift y la eliminación de rechazos. No se dispone de comparativas de rendimiento numéricas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente "uncensored": la tasa de rechazos cae de 98/100 a 23/100, lo que implica que puede generar contenido que el modelo base rechazaría; requiere moderación externa en producción.
- La abliteración introduce una divergencia KL de 0,0884 respecto al Swift 1.5, lo que puede degradar ligeramente la calidad o coherencia en algunas tareas.
- La tasa de rechazos y la calidad tras la abliteración se midieron en el fuente BF16, no en este checkpoint cuantizado.
- La evaluación de cuantización se basa en una única medición de 64 muestras extraídas de los mismos datasets de calibración, por lo que no es concluyente sobre la pérdida real.
- Este checkpoint no se ha probado de forma independiente en carga; solo el Swift 1.0 equivalente se validó en una RTX 5090.
- Requiere hardware Blackwell y una versión de vLLM con soporte ModelOpt; no funciona con kernels FP4 en GPUs anteriores.
- El KV cache no está cuantizado, por lo que la memoria crece con la longitud de contexto.
- Licencia swift-open-license-1.0 (license: other): es necesario revisar los términos exactos antes de uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo heredado del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo thinking por defecto aumenta la latencia y el consumo de tokens.
- La lista de idiomas, el contexto máximo nativo y los detalles del preentrenamiento original no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Modelo fuente BF16: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Versión GGUF: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Pack NInfer: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Pack Basalt: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt
- Swift 1.5 Qwen3.8-27B (UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Swift 1.5 NVFP4 (UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b-NVFP4
- Swift 1.0 NVFP4: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-NVFP4
- Qwen3.8-27B (base): https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de dirección de rechazo: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Commit de ModelOpt usado: https://github.com/NVIDIA/Model-Optimizer/commit/022767c7ab3d7d36211affd85e5c496770cde768
- Heretic (herramienta de abliteración): https://github.com/Vinay-Umrethe/heretic
- Paper de referencia (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
