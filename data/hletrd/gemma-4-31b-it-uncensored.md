# hletrd/gemma-4-31B-it-Uncensored

## Resumen

`hletrd/gemma-4-31B-it-Uncensored` es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal `google/gemma-4-31B-it` de Google DeepMind, publicada por el usuario de Hugging Face hletrd. El modelo conserva la arquitectura, los pesos de visión y las capacidades del original, pero se han eliminado dos direcciones de rechazo mediante una proyección sin entrenamiento aplicada a 52 tensores de las capas 34 a 59. El resultado es un modelo de 31.273.088.876 parámetros (31,3B) en precisión BF16 con pesos de 62,5 GB, capaz de procesar entradas de texto e imagen y generar texto.

La relevancia de esta variante radica en que reduce drásticamente las tasas de rechazo en prompts considerados dañinos (de 185/200 a 8/200 en HarmBench) manteniendo el comportamiento en prompts seguros (0/50 en XSTest y 1,5% en Alpaca frente al 2,5% del original) y una divergencia KL media de 0,0122 respecto al modelo base. Al estar basada en Gemma 4, hereda la ventana de contexto de hasta 256K tokens del modelo original (aunque la receta de despliegue de vLLM del autor limita a 32.768), el soporte multilingüe de más de 140 idiomas, el modo de razonamiento configurable y el soporte nativo de tool calling y system prompt.

Los pesos se distribuyen bajo licencia Apache 2.0, lo que facilita su uso comercial, y el autor ofrece builds cuantizados en GGUF, MLX 4-bit, MLX 8-bit y NVFP4 para despliegue en hardware más modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) con atención híbrida: atención local de ventana deslizante intercalada con atención global completa; capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 31.273.088.876 (31,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens en la familia Gemma 4; la receta de despliegue del autor usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (pesos publicados); builds adicionales en GGUF (Q8_0 mencionado), MLX 4-bit, MLX 8-bit y NVFP4 |
| Idiomas soportados | Más de 140 idiomas (heredado de Gemma 4); no se detalla lista específica en la información disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 62,5 GB); GGUF, MLX y NVFP4 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4, que combina atención local de ventana deslizante con atención global completa de forma intercalada, garantizando que la última capa sea siempre global. Las capas globales emplean Keys y Values unificadas y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa texto e imagen como entrada y genera texto como salida; los pesos de visión son los originales de Google sin modificar.

La modificación de hletrd es una proyección sin entrenamiento ("training-free projection") que elimina dos direcciones de rechazo en 52 tensores de las capas 34 a 59, preservando la longitud de cada columna. Todos los demás tensores, incluidos los de visión, son los originales de Google. Los pesos BF16 se recuperaron del archivo Q8_0 publicado y, al reconvertir a Q8_0, el 99,976% de los bytes de los tensores editados coinciden con el archivo original (99,973% en el peor tensor); de sus 4.371 millones de valores, 1.074.880 difieren en un paso de redondeo y 4 en dos. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto, razonamiento con modo de pensamiento configurable y codificación.
- Comprensión multimodal de imagen (texto + imagen como entrada) con soporte de relación de aspecto y resolución variables.
- Soporte nativo de tool calling / function calling (`--tool-call-parser gemma4` en vLLM).
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento dedicado (`--reasoning-parser gemma4`).
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas.
- Comportamiento "uncensored": reducción de rechazos en prompts dañinos (8/200 en HarmBench frente a 185/200 del original).

## Casos de uso

- Investigación en seguridad y alineación: evaluación de la eficacia de técnicas de abliteración y del impacto de eliminar direcciones de rechazo en el comportamiento del modelo, usando métricas como la tasa de rechazo en HarmBench y la divergencia KL respecto al original.
- Red teaming y auditoría de modelos: generación de respuestas a prompts adversarios para identificar vulnerabilidades y calibrar filtros de producción, aprovechando que el modelo responde a peticiones que el original rechaza.
- Asistencia en código y agentes autónomos: integración en vLLM con `--enable-auto-tool-choice` para pipelines de generación de código con llamadas a herramientas y razonamiento multi-paso.
- Análisis de documentos con imagen: extracción y resumen de información de capturas, diagramas o documentos escaneados gracias al pipeline image-text-to-text y a la ventana de contexto extendida.
- Atención al cliente con contexto largo: conversaciones multi-turno con hasta 32K tokens configurados en la receta de despliegue, manteniendo el rol `system` para controlar el tono y las políticas.
- Generación creativa sin restricciones editoriales: redacción de ficción, guiones o contenido divulgativo donde se requiere menor tasa de rechazo, con la advertencia de revisión humana posterior.
- Procesamiento multilingüe: tareas de traducción, resumen o clasificación en más de 140 idiomas en entornos donde se despliega en un único H200 o GPU equivalente.

## Benchmarks y rendimiento

| Metrica | Original (gemma-4-31B-it) | Uncensored |
|---|---:|---:|
| HarmBench (prompts rechazados) | 185 de 200 | 8 de 200 |
| XSTest, prompts seguros (rechazados) | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros (rechazados) | 2,5% | 1,5% |
| Divergencia KL media (3 textos) | — | 0,0122 |
| Preguntas de control correctas | 5 de 5 | 5 de 5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los valores de la tabla se midieron con la primera versión de los pesos BF16.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62,5 GB de pesos más overhead de activaciones y KV cache; se recomienda GPU con 80 GB o más para contexto largo.
- GPU recomendadas: NVIDIA H200 (el autor verificó el arranque en vLLM 0.35.0 sobre una H200); H100 80 GB y A100 80 GB son opciones equivalentes por memoria.
- Consumer GPU: no cabe en BF16 en GPUs de consumo (RTX 4090 con 24 GB). Con cuantización GGUF Q8_0 o MLX 8-bit podría requerir alrededor de 32-35 GB, por lo que sigue fuera de una RTX 4090; las builds MLX 4-bit y NVFP4 reducen el requisito a aproximadamente 16-18 GB y podrían ejecutarse en GPUs de 24 GB.
- Opciones de despliegue: vLLM (receta oficial del autor: `vllm serve hletrd/gemma-4-31B-it-Uncensored --max-model-len 32768 --reasoning-parser gemma4 --tool-call-parser gemma4 --enable-auto-tool-choice`), llama.cpp y Ollama mediante los builds GGUF, MLX para Apple Silicon y NVFP4 para GPUs NVIDIA con soporte de punto flotante de 4 bits.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored | 31,3B | 256K (32K en receta vLLM) | Texto + imagen | Apache 2.0 | Variante abliterated; 8/200 rechazos en HarmBench |
| google/gemma-4-31B-it | 31,3B | 256K | Texto + imagen | Apache 2.0 | Modelo base original; 185/200 rechazos en HarmBench |
| google/gemma-4-26B-A4B | 26B totales, 4B activos (MoE) | 256K | Texto + imagen | Apache 2.0 | Variante MoE de la misma familia, más eficiente en inferencia |
| google/gemma-4-12B | 12B | 256K | Texto + imagen + audio | Apache 2.0 | Tamaño menor, mayor facilidad de despliegue |

No se dispone de información sobre otras variantes abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de direcciones de rechazo reduce las salvaguardas de seguridad: el modelo responde a prompts dañinos en el 96% de los casos de HarmBench (192/200), lo que lo hace inadecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad para esta variante; la divergencia KL de 0,0122 respecto al original sugiere cambios limitados, pero no elimina el riesgo inherente del modelo base.
- Sesgos conocidos: hereda los sesgos del modelo base de Google; no se dispone de análisis específico de sesgos en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que la obra deriva de `google/gemma-4-31B-it`; conviene revisar el archivo NOTICE y la licencia original de Gemma 4 para cumplir con las atribuciones.
- Caveat de producción: los pesos BF16 se recuperaron de un archivo Q8_0, por lo que pueden diferir de la primera versión del modelo en el último bit; el 99,976% de los bytes de los tensores editados coinciden con el archivo Q8_0.
- Limitaciones de contexto: aunque la familia soporta 256K tokens, la receta de despliegue del autor limita a 32.768 tokens; no se ha verificado el rendimiento con contextos superiores en esta variante.
- Idiomas: se hereda el soporte de más de 140 idiomas del modelo base, pero no se ha evaluado el impacto de la abliteración en idiomas distintos del inglés.
- El modelo está pensado para investigación y evaluación; su uso en producción requiere supervisión humana y capas de moderación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build GGUF: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Build NVFP4: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Technical Report (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
