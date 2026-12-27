# beileng/rewrite4-flash-in-brpo-nvfp4

## Resumen
`rewrite4-flash-in-brpo-nvfp4` es un checkpoint intermedio (Wave 29) del modelo `rewrite4-flash`, desarrollado por el usuario `beileng`, especializado en la reescritura de novelas y web novels en chino para eliminar el estilo "de IA" (八股, manierismo de plantilla) de los textos generados artificialmente. Parte de `Qwen/Qwen4-35B-A3B`, una arquitectura Mixture of Experts con unos 35B parámetros totales y aproximadamente 3B activos por token.

El aspecto más relevante es que se trata de un checkpoint obtenido mediante aprendizaje por refuerzo (RL) a partir de una fase previa de SFT. El autor afirma que, respecto al checkpoint de SFT, el RL ha reducido los errores lógicos y de coherencia en más del 50%, ha estabilizado el tratamiento de las personas gramaticales y ha potenciado notablemente la eliminación de patrones estereotipados de IA. La versión presente del repositorio está cuantizada en formato NVFP4 de precisión mixta mediante ModelOpt, lo cual reduce la huella de memoria respecto a BF16.

Es relevante ahora porque ofrece una alternativa de inferencia local para tareas de edición estilística en chino con requisitos de hardware menos exigentes que el modelo base en BF16, y porque incorpora un cabezal nativo MTP (multi-token prediction) para decodificación especulativa, además de un backend companion open source (`bei-leng/rewrite`) que incluye la detección de cuerpo de texto (`locate`) y puntuación por frases con `JEVnovel`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con cabezal nativo MTP; checkpoint RL (BRPO) sobre SFT |
| Parametros totales | ~35B (según el modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B por token (MoE), según indica la model card |
| Longitud de contexto | Recomendada 14.336-16.384 tokens (por defecto se usa `max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt mixed precision) en este repo; la familia ofrece BF16, MLX 4-bit, GGUF Q4_K_M y GGUF Q3_K_M |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~43,7 GiB) |

## Arquitectura y entrenamiento
El modelo se apoya en `Qwen/Qwen4-35B-A3B`, un transformer de tipo Mixture of Experts con unos 35B parámetros totales y aproximadamente 3B activos por token, e incluye un módulo PLE (probablemente "per-layer embedding" o lookup table) de aproximadamente 20,5B parámetros que la model card recomienda descargar a memoria de CPU cuando el VRAM es limitado. También incorpora un cabezal MTP nativo para decodificación especulativa, configurable en vLLM con `speculative-config '{"method":"mtp","num_speculative_tokens":2}'`.

El proceso de entrenamiento parte de un checkpoint SFT (no documentado en la model card) y se continúa con aprendizaje por refuerzo (etiquetado como `brpo` y `divpo` en los tags), calibrado a `temperature = 0.85` y `min_p = 0.08`. Esta fase RL se enmarca como entrenamiento "online" en rodajas ("Wave 29") y se centra en reducir errores de lógica, hacer la persona gramatical más estable y eliminar palabras de plantilla "de IA". El autor afirma que la reducción de errores lógicos y de estilo supera el 50% respecto al checkpoint SFT, si bien no se han publicado los datos concretos del entrenamiento (número de pasos, tamaño del dataset, composición).

La versión publicada en este repo utiliza cuantización NVFP4 de precisión mixta con ModelOpt, con el objetivo de reducir el espacio de memoria y habilitar despliegue con vLLM en GPUs Blackwell con 48 GiB o más.

## Capacidades
- Reescritura estilística de texto en chino orientada a eliminar expresiones y estructuras típicas de las web novels generadas por IA.
- Tareas de edición de novelas y textos narrativos largos, conservando la trama y equilibrar el tono narrativo.
- Modo de razonamiento visible previo a la respuesta de reescritura (la salida incluye texto con etiquetas think).
- Razonamiento multi-paso: la model card indica que tras RL se ha estabilizado la persona y la coherencia lógica en textos de varios párrafos.
- Uso dentro de un pipeline de preprocessing con `locate` y `jevnovel3 0.8B` (sistema externo del autor que proporciona identificadores y puntuación por frases).
- Integración con SillyTavern (según el backend companion) y exposición de API HTTP de reescritura.
- Capacidad de réplica en modo "asistente de novela" con rol y persona configurados por instrucción textual.

## Casos de uso
- **Reescritura de web novels generadas o asistidas por IA**: para eliminar clichés narrativos ("de repente", "una luz brillante", "no pudo evitar sonreír") y sustituirlos por construcciones naturales en chino, reduciendo el "sabor IA" antes de publicar.
- **Limpieza de textos de role-play extensos**: usando la ventana de contexto recomendada de 16.384 tokens, se pueden procesar escenas completas manteniendo los marcadores de puntuación por frase generados por `jevnovel3 0.8B`.
- **Integración en pipelines editoriales con SillyTavern**: el backend `bei-leng/rewrite` permite conectar el modelo como endpoint de reescritura detrás del cliente de chat, de modo que cada respuesta de un personaje se reescribe automáticamente.
- **Servicio HTTP de reescritura**: exponer el modelo con vLLM + backend companion para que editores y escritores envíen fragmentos de texto y reciban la versión "des-IA-izada" con la misma estructura narrativa.
- **Preprocesado para evaluación A/B de estilo**: la puntuación por frases (`JEVnovel`) y la respuesta del modelo pueden compararse con la versión original, permitiendo a un equipo editorial medir la reducción de expresiones de plantilla.
- **Prototipado de herramientas de escritura**: al admitir llamadas en lote con `max-num-seqs=32` en vLLM, es posible procesar varios capítulos en paralelo para probar cambios en el prompt de sistema del usuario.
- **Filtro editorial antes de revisión humana**: siguiendo la indicación de baja temperatura (0.85 / min_p 0.08), el modelo produce ediciones conservadoras con menos errores de persona que un LLM generalista con muestreo habitual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

El autor únicamente indica de forma cualitativa que el checkpoint RL reduce los errores lógicos y de coherencia "más de la mitad" respecto al checkpoint de SFT, sin tablas numéricas de MMLU, HumanEval, GSM8K u otros conjuntos. Tampoco hay datos de evaluación por pares (double-blind) accesibles desde la información proporcionada.

## Requisitos de hardware
- **VRAM**: según el tamaño del repo (~43,7 GiB en NVFP4) y las notas del autor, se recomienda **48 GiB o más** en GPU Blackwell (RTX PRO 5000, RTX PRO 6000), lo que cubre el checkpoint completo, incluyendo el PLE de ~20,5B y el backbone MoE.
- **GPUs recomendadas**: RTX PRO 5000 / RTX PRO 6000 (Blackwell, ≥48 GiB). No soportado en este formato por GPUs de 16 o 24 GiB.
- **GPUs de consumo**: 16 GiB y 24 GiB requieren cambiar a las variantes GGUF del mismo checkpoint (`q3km` o `q4km`) y usar `-ot "per_layer_token_embd=CPU"` en `llama.cpp` para descargar el PLE a memoria de sistema.
- **Despliegue**: vLLM es el framework principal documentado, con `--quantization modelopt_mixed --language-model-only --trust-remote-code --max-model-len 16384 --max-num-seqs 32 --gpu-memory-utilization 0.90`. El cabezal MTP habilita decodificación especulativa (`num_speculative_tokens=2`). Para hardware con menos VRAM, las variantes GGUF están pensadas para `llama.cpp`.
- **Paralelismo y throughput**: no se publican cifras de latencia o tokens/s. La configuración de 32 secuencias concurrentes y MTP sugiere orientación a alta concurrencia, sin mediciones concretas.
- **Requisito de contexto**: el autor recomienda contexto ≥14.336 tokens (16.384 recomendado) y `max_tokens=10240` de salida para evitar truncar razonamientos y respuestas largas.

## Comparativa con modelos similares
| Modelo | Parametros totales / activos | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rewrite4-flash-in-brpo-nvfp4` (este) | ~35B / ~3B | Recomendado 16K | Reescritura de novelas en chino, checkpoint RL NVFP4 | Apache 2.0 | HF, variantes BF16, MLX 4-bit, GGUF Q4/Q3 |
| `Qwen/Qwen4-35B-A3B` (base) | ~35B / ~3B | No disponible | Modelo generalista multilingüe | Según Qwen (no disponible en la información) | HF |
| `beileng/rewrite4-flash-in-brpo-bf16` | ~35B / ~3B | Recomendado 16K | Mismo checkpoint en BF16, sin cuantizar | Apache 2.0 | HF |
| `beileng/rewrite4-flash-in-brpo-mlx-4bit` | ~35B / ~3B | No disponible | Variante Apple Silicon | Apache 2.0 | HF |
| `beileng/rewrite4-flash-in-brpo-q3km / q4km` | ~35B / ~3B | No disponible | Variantes GGUF para consumo | Apache 2.0 | HF |

Comparado con el modelo base Qwen4-35B-A3B, este checkpoint cambia el objetivo: agrega un sesgo fuerte hacia la reescritura estilística en chino, con parámetros de muestreo calibrados a `temperature=0.85` y `min_p=0.08`. No hay una evaluación numérica de calidad disponible que permita cuantificar esa ganancia frente al base.

## Limitaciones y advertencias
- **Solo chino**: la model card declara únicamente `zh` como idioma soportado; no debe esperarse calidad multilingüe.
- **Uso restringido al dominio**: es un modelo de reescritura de novelas y web novels, no un generador general ni un creador "desde cero". No está entrenado para responder preguntas factuales ni para razonamiento fuera del dominio.
- **Alucinación en contexto narrativo**: aunque el autor reporta menos errores lógicos que en la fase SFT, no hay benchmarks que cuantifiquen la tasa de alucinación en contenido narrativo.
- **Parámetros de muestreo críticos**: usar `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0` y `min_p=0.08` es obligatorio según el autor; desplazarse hacia temperaturas más altas provoca errores de persona gramatical y reintroducción de expresiones estereotipadas.
- **Longitud de contexto**: el rendimiento se degrada si `max-model-len` es inferior a 14.336 o si la salida supera los 10.240 tokens, lo que puede truncar el modo "thinking".
- **Checkpoint intermedio**: este repositorio es un estado intermedio ("Wave 29") de entrenamiento online; no es un modelo final y puede ser sustituido por checkpoints posteriores.
- **Prompting específico**: se debe usar una única mansaje `user`, sin `system`, y concatenar literalmente `INSTRUCTION.txt` con el texto marcado por `jevnovel3 0.8B`. Omitir el marcado o usar otro system prompt degrada la calidad.
- **Licencia**: Apache 2.0 en los pesos de este repo, pero el autor recuerda que los términos de Qwen prevan para el modelo base; verificar antes de uso comercial.
- **Integración con backend externo**: el flujo esperado depende de `bei-leng/rewrite` y del modelo `jevnovel3 0.8B`; sin ellos, el modelo funciona peor o no aplica el preprocesado para el que fue entrenado.
- **Restricción de uso**: el autor indica explícitamente "uso de investigación", sin usos ilegales o abusivos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Informe técnico (TECHNICAL_REPORT.md): https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura (EXAMPLES.md): https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4/blob/main/EXAMPLES.md
- Colección de checkpoints intermedios: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante BF16: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16
- Variante MLX 4-bit: https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Backend open source companion: https://github.com/bei-leng/rewrite
- Modelo de puntuación por frases JEVnovel (enlace referenciado en model card, truncado): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
