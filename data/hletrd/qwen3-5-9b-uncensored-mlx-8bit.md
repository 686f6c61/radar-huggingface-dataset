# hletrd/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. El autor ha aplicado una técnica de "abliteración" (eliminación de la dirección de rechazo por capas) sobre los pesos originales, de modo que el modelo resultante reduce drásticamente su tasa de negativas ante peticiones que el modelo base rechazaría. El resultado se distribuye como un checkpoint MLX de 8 bits, pensado para ejecutarse en hardware Apple Silicon mediante la librería mlx-lm.

El modelo conserva la arquitectura y capacidades del Qwen3.5-9B original (un transformer multimodal de unos 8.950 millones de parámetros, con pipeline image-text-to-text), pero sustituye el comportamiento de alineación por una variante sin censura. La intervención se aplicó sobre las capas 6 a 27 con una escala de 0,9 y 44 tensores modificados, según indica la model card.

Es relevante para desarrolladores que necesitan un modelo de ~9B ejecutable localmente en Mac con cuantización de alta fidelidad (KL de 0,0024 frente al BF16 original) y que quieran evitar los rechazos del modelo alineado, asumiendo las implicaciones éticas y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5 |
| Parametros totales | 8.953.801.728 (~8,95B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor menciona también una build de 4 bits en la model card |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-9B (revisión `c20223623576`), por lo que hereda la arquitectura del modelo base: un transformer multimodal capaz de procesar imagen y texto. Sobre esos pesos, el autor aplicó una dirección de rechazo por capas ("per-layer refusal direction") eliminada en las capas 6 a 27, con escala 0,9 y 44 tensores afectados. Esta técnica de abliteración no requiere reentrenamiento: modifica directamente los pesos para suprimir la dirección que el modelo alineado utiliza para negarse a responder.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de lo que herede de Qwen3.5-9B. La cuantización a 8 bits se realizó con MLX, y el autor reporta métricas de fidelidad frente al BF16 original: divergencia KL de 0,0024 en WikiText-2 y 0,0014 en un conjunto held-out, con una concordancia top-1 del 97,62% y 97,75% respectivamente.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que puede recibir entradas visuales junto con prompts textuales.
- Razonamiento y respuesta a instrucciones, con reducción drástica de rechazos (0,5% en HarmBench-200 frente al 98,5% del original, según la model card).
- Capacidad de "thinking mode" heredada del base (la model card menciona "thinking off" en la medición de rechazos, lo que implica que el modo existe).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüe: limitado a inglés según el campo `language`.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar empíricamente el efecto de la abliteración comparando el comportamiento del modelo original con esta variante en tareas de evaluación de rechazos (HarmBench, Alpaca).
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde el modelo alineado impondría negativas, ejecutándose localmente en un Mac.
- Prototipado rápido en Apple Silicon: gracias a mlx-lm, se puede lanzar con un solo comando (`mlx_lm.generate`) sin infraestructura GPU dedicada, ideal para iterar en local.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, puede emplearse para tareas de captioning o VQA en entornos de investigación.
- Evaluación de robustez de filtros: útil para equipos que construyen capas de moderación y necesitan un modelo "adversario" que no se autolimite, para probar sus salvaguardas.
- Benchmarking de cuantización: el checkpoint 8-bit sirve como referencia para medir la pérdida de fidelidad (KL, top-1) frente a BF16 en pipelines MLX.

## Benchmarks y rendimiento

Datos publicados en la model card (tasa de rechazo y fidelidad de cuantización):

| Modelo / build | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-9B) | 98,5% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

| Build | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| 8-bit | 9,51 GB | 0,0024 | 97,62% | 0,0014 | 97,75% |
| 4-bit | 5,14 GB | 0,0764 | 87,47% | 0,0749 | 87,19% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repo pesa 9,5 GB; en Apple Silicon se necesita al menos ~10 GB de memoria unificada libre para cargar el checkpoint 8-bit, más overhead de contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con suficiente memoria unificada). No está pensado para CUDA; requiere MLX.
- Cabe en consumer GPU: sí, en Macs con 16 GB o más de memoria unificada; en GPUs NVIDIA no es directamente compatible por el formato MLX.
- Opciones de despliegue: mlx-lm (librería oficial), con `mlx_lm.generate`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-MLX-8bit | ~8,95B | no disponible | Apache 2.0 | MLX safetensors 8-bit | Abliterado, solo inglés, Apple Silicon |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | Apache 2.0 | safetensors BF16 | Alineado, rechaza 98,5% en HarmBench |
| Build 4-bit del mismo autor | ~8,95B | no disponible | Apache 2.0 | MLX safetensors 4-bit | Menor fidelidad (KL 0,0764), 5,14 GB |

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina la dirección de rechazo, por lo que puede generar contenido dañino, ilegal o éticamente problemático. No apto para producción sin capas de moderación externas.
- Solo inglés: el campo `language` indica únicamente `en`; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente al modelo base; la cuantización 8-bit introduce una divergencia mínima (KL 0,0024) pero no la elimina.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; conviene revisar el NOTICE.
- Compatibilidad limitada: formato MLX restringe el despliegue a Apple Silicon; no hay conversión documentada a GGUF u otros formatos.
- Sin datos de benchmarks de capacidades: no se puede evaluar su rendimiento en tareas estándar (MMLU, código, matemáticas) a partir de la información disponible.
- Advertencia ética: el uso de modelos abliterados puede contravenir políticas de plataformas y acarrear responsabilidad legal según el contexto de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de la técnica (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit/blob/main/LICENSE
