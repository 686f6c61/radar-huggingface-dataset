# beileng/rewrite4-flash-in-brpo-nvfp4

## Resumen

rewrite4-flash-in-brpo-nvfp4 es un checkpoint intermedio (Wave 29) del modelo rewrite4-flash, un modelo especializado en la reescritura de texto en chino para eliminar el estilo "AI" (八股, plantillas repetitivas) en novelas web, novelas y roleplay. Lo desarrolla el usuario beileng y parte del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE con aproximadamente 35.000 millones de parámetros totales, unos 3.000 millones activos por token y una tabla de embeddings PLE de unos 20.500 millones de parámetros.

El modelo no está pensado para crear texto desde cero, sino para reescribir texto existente con marcas de puntuación por frase (probabilidad de "sabor AI" entre 0 y 1) generadas por un modelo auxiliar (jevnovel3 0.8B). La versión publicada en este repositorio está cuantizada en formato NVFP4 de precisión mixta mediante ModelOpt (33 shards safetensors, unos 43,7 GiB) e incluye una cabeza nativa MTP de decodificación especulativa. Es relevante porque muestra un caso de ajuste por refuerzo (BRPO/DivPO) orientado a una tarea de estilo muy concreta y porque ofrece variantes GGUF Q3_K_M y Q4_K_M para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con tabla PLE y cabeza MTP |
| Parametros totales | ~35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 16.384 recomendado (mínimo sugerido 14.336) |
| Tipos de cuantizacion | NVFP4 de precisión mixta (ModelOpt); GGUF Q3_K_M y Q4_K_M en repositorios hermanos |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los términos de Qwen) |
| Formato de pesos | Safetensors (33 shards, ~43,7 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros por token sobre un total de unos 35.000 millones, más una tabla PLE (per-layer token embedding) de unos 20.500 millones de parámetros que se puede descargar a CPU en despliegues con poca VRAM. Incluye una cabeza MTP (multi-token prediction) nativa para decodificación especulativa.

Sobre esa base se ha aplicado un ajuste por refuerzo en línea (etiquetado como BRPO/DivPO) durante el cual el modelo se ha alineado con `temperature = 0.85` y `min_p = 0.08`. La tarea es reescritura de texto chino con marcas de probabilidad de "sabor AI" por frase, generadas por el modelo auxiliar jevnovel3 0.8B. El autor remite a un informe técnico y a ejemplos de reescritura en el propio repositorio para los detalles de entrenamiento, composición del dataset y métricas de evaluación; no se han incluido esos datos en la información disponible.

## Capacidades

- Reescritura de texto en chino para eliminar plantillas y fórmulas típicas de texto generado por IA (八股).
- Diagnóstico por frase a partir de marcas de probabilidad de "sabor AI" (0,000 a 1,000) o de la marca `【NA】` si no hay modelo puntuador disponible.
- Modo de razonamiento previo mediante etiquetas think: el modelo analiza personajes, punto de vista y párrafos antes de emitir la versión reescrita.
- Salida de reescritura separada del bloque de razonamiento (se obtiene tras la etiqueta de cierre think).
- Generación de texto en chino, orientada a narrativa (novela web, novela, roleplay).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible, pese a que el pipeline declarado en metadatos es image-text-to-text.

## Casos de uso

- Limpieza de capítulos de novela web: se envía un capítulo de 800 a 3.000 caracteres con marcas por frase y el modelo devuelve la versión reescrita sin fórmulas repetitivas, manteniendo coherencia de personajes y punto de vista.
- Revisión editorial asistida: el editor marca las frases con mayor probabilidad de "sabor AI" y el modelo reescribe solo esas zonas, lo que acelera la corrección de manuscritos largos.
- Mantenimiento de estilo en sagas largas: al procesar por escenas de hasta 3.000 caracteres con contexto de 16.384 tokens, el modelo puede conservar registro y voz narrativa entre pasajes consecutivos.
- Preparación de textos para publicación en plataformas con detección de contenido generado: las marcas por frase permiten localizar pasajes problemáticos y el modelo los reescribe para reducir la huella estilística.
- Roleplay y ficción interactiva: el modelo reescribe respuestas de personajes para eliminar muletillas y estructuras repetitivas, útil en sistemas de chat narrativo en chino.
- Integración en pipelines de edición con vLLM: el repositorio incluye configuración de servicio OpenAI-compatible con decodificación especulativa MTP, adecuada para procesar lotes de capítulos en paralelo (`--max-num-seqs 32`).
- Evaluación comparativa de modelos de reescritura: al ser un checkpoint intermedio con variantes GGUF y NVFP4, sirve para medir el efecto de la cuantización y del paso de RL sobre la calidad de reescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 44 GiB para cargar los pesos NVFP4 completos; el autor recomienda 48 GiB o más.
- GPU recomendadas: Blackwell con 48 GiB o más (RTX PRO 5000, RTX PRO 6000) para la versión NVFP4.
- En GPU de consumo de 16 o 24 GiB se recomienda usar las variantes GGUF Q3_K_M o Q4_K_M y descargar la tabla PLE a CPU con `-ot "per_layer_token_embd=CPU"` en llama.cpp.
- Opciones de despliegue: vLLM con `--quantization modelopt_mixed`, `--trust-remote-code` y `--language-model-only`; llama.cpp para las variantes GGUF; el autor no menciona Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de ejemplo usa `--max-model-len 16384`, `--max-num-seqs 32`, `--gpu-memory-utilization 0.90` y decodificación especulativa MTP con 2 tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-nvfp4 | ~35B totales / ~3B activos | 16.384 recomendado | Reescritura china, checkpoint RL intermedio | Apache-2.0 | Hugging Face |
| rewrite4-flash-in-brpo-q4km | ~35B totales / ~3B activos | No disponible | Misma familia, cuantización GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| rewrite4-flash-in-brpo-q3km | ~35B totales / ~3B activos | No disponible | Misma familia, cuantización GGUF Q3_K_M | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | No disponible | Modelo base generalista | Sujeta a términos de Qwen | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de reescritura en chino en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado solo en reescritura: no está diseñado para creación desde cero ni para continuación de texto.
- Solo soporta chino; no se documenta multilingüismo.
- Es un checkpoint intermedio (Wave 29), no una versión final; el comportamiento puede variar entre checkpoints.
- La temperatura recomendada es baja (0,85) con `min_p = 0.08`, `top_p = 1.0`, `top_k = -1` y `repetition_penalty = 1.0`; subir la temperatura provoca errores de persona y reaparición de fórmulas.
- Requiere concatenar manualmente `INSTRUCTION.txt` con el texto marcado y no usa rol `system`; un uso incorrecto del prompt degrada el resultado.
- La calidad depende de las marcas de probabilidad por frase; sin el modelo jevnovel3 se puede usar `【NA】`, con menor precisión de diagnóstico.
- Riesgo de alucinación y de alterar el contenido original al reescribir; conviene revisar la salida en producción.
- Licencia Apache-2.0, pero el autor remite a los términos oficiales de Qwen para el modelo base; uso declarado solo para investigación.
- El autor advierte explícitamente de no usar el modelo para generación ilegal o inapropiada.
- El repositorio no incluye benchmarks públicos ni métricas de evaluación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Informe técnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4/blob/main/EXAMPLES.md
- Colección de checkpoints intermedios: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Modelo puntuador jevnovel3: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
