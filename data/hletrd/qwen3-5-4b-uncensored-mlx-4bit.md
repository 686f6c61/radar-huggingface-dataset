# hletrd/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un fine-tune "abliterated" en el que se ha eliminado la dirección de rechazo (refusal direction) en las capas 6 a 27 (escala 0.9, 44 tensores) para reducir los comportamientos de negativa del modelo original, y posteriormente se ha cuantizado a 4 bits para su uso con la librería `mlx-lm` de Apple.

El modelo resuelve el problema de ejecutar un modelo de 4.000 millones de parámetros con capacidades de entrada imagen-texto en hardware Apple Silicon con un peso de repositorio de 2,4 GB, manteniendo una fidelidad alta respecto al BF16 original (KL de 0,0742 en WikiText-2 y 86,81% de acuerdo top-1). Es relevante ahora porque permite inferencia local sin censura en Mac con memoria unificada moderada, con una caída de rechazo en HarmBench-200 del 96,0% al 0,0%.

La arquitectura subyacente es la de Qwen3.5-4B (transformer, según la familia Qwen3.5), con soporte de pipeline image-text-to-text. No se dispone en la información proporcionada de datos sobre longitud de contexto, número exacto de parámetros ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atención no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe versión BF16 del mismo fine-tune en hletrd/Qwen3.5-4B-Uncensored |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806ef`) y aplica una técnica de "abliteration": se elimina la dirección de rechazo por capa en las capas 6 a 27, con una escala de 0,9 y afectando a 44 tensores. El resultado en BF16 se publica como hletrd/Qwen3.5-4B-Uncensored y posteriormente se cuantiza a 4 bits para MLX, generando este repositorio de 2,4 GB compatible con `mlx-lm`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base, ya que la model card no lo detalla. La innovación técnica destacable es la cuantización MLX de 4 bits con métricas de fidelidad publicadas frente al original BF16: KL de 0,0742 y acuerdo top-1 del 86,81% en WikiText-2, y KL de 0,0781 y top-1 del 86,31% en un conjunto held-out, medidas en fragmentos de 512 tokens.

## Capacidades

- Generación de texto conversacional en inglés.
- Entrada imagen-texto (pipeline `image-text-to-text`): el modelo base acepta imágenes junto con texto.
- Razonamiento matemático y de sentido común, medido en benchmarks del BF16 (GSM8K, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones (IFEval en el BF16).
- Reducción drástica de rechazos: HarmBench-200 pasa del 96,0% al 0,0% en BF16 con pensamiento desactivado y decodificación greedy.
- No se documenta soporte de tool calling, function calling ni modo agente en la información disponible.
- No se documenta modo "thinking" ni capacidades de audio.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con `mlx-lm` en Apple Silicon aprovechando el formato MLX y el peso de 2,4 GB, sin necesidad de GPU dedicada.
- Análisis de imágenes con descripción textual: usar el pipeline image-text-to-text para generar descripciones o responder preguntas sobre imágenes en aplicaciones de escritorio.
- Prototipado de asistentes conversacionales en inglés: el modelo mantiene métricas de instrucción cercanas al original (IFEval 81,15% frente a 80,96% en BF16).
- Investigación sobre seguridad y alineación: comparar el comportamiento del modelo abliterated frente al original para estudiar cómo la eliminación de la dirección de rechazo afecta a las respuestas.
- Evaluación de cuantización: usar las métricas KL y top-1 publicadas para validar el impacto de la cuantización 4-bit en tareas propias.
- Generación de texto sin restricciones de contenido para casos de investigación que requieran respuestas no filtradas, asumiendo los riesgos asociados.

## Benchmarks y rendimiento

Los siguientes resultados se midieron sobre los modelos BF16 (no sobre los archivos 4-bit de este repositorio), con pensamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen3.5-4B) | 69,67% | 89,92% | 65,10% | 74,88% | 80,96% |
| Uncensored (BF16) | 69,45% | 89,39% | 64,51% | 74,75% | 81,15% |

Métricas de fidelidad de la cuantización MLX 4-bit frente al original BF16:

| Build | Tamaño | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 2,42 GB | 0,0742 / 86,81% | 0,0781 / 86,31% |

Métrica de rechazo (BF16, pensamiento desactivado, greedy): HarmBench-200 pasa de 96,0% a 0,0%; Alpaca-100 se mantiene en 0,0%.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,4 GB en 4 bits; se requiere memoria unificada suficiente para pesos más caché KV, cuyo tamaño exacto no está disponible al no conocerse la longitud de contexto.
- GPU recomendadas: hardware Apple Silicon (requisito de la librería `mlx-lm`); no se indican modelos concretos de GPU NVIDIA.
- Cabe en equipos consumer Apple con memoria unificada moderada (Mac con chip de la serie M), dado el tamaño de 2,4 GB.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-4bit | No disponible | No disponible | Apache 2.0 | MLX safetensors 4-bit | Abliterated, 2,4 GB |
| hletrd/Qwen3.5-4B-Uncensored | No disponible | No disponible | Apache 2.0 | BF16 | Mismo fine-tune sin cuantizar |
| Qwen/Qwen3.5-4B | No disponible | No disponible | No especificada en la información | Original | Modelo base |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterated: se ha eliminado la dirección de rechazo, por lo que puede generar contenido que el modelo original rechazaría; esto implica riesgos de seguridad y de cumplimiento en producción.
- Sesgos conocidos: no documentados en la información disponible, pero hereda los del modelo base Qwen3.5-4B.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Solo soporta inglés (`en`), según la etiqueta de idioma.
- La cuantización 4-bit introduce degradación medible: KL de 0,0742 y acuerdo top-1 del 86,81% frente al BF16 en WikiText-2.
- Los benchmarks estándar (MMLU, GSM8K, etc.) se midieron en BF16, no en los archivos 4-bit de este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero el fine-tune abliterated puede no ser apto para despliegues con requisitos de moderación.
- Requiere `mlx-lm` y hardware Apple Silicon; no es directamente portable a otros runtimes sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión BF16 del fine-tune: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored
- Benchmarks del repositorio: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-4bit/blob/main/LICENSE
- Librería `mlx-lm`: https://github.com/ml-explore/mlx-lm
