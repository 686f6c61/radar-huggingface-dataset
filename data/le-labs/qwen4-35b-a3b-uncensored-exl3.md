# Le-Labs/Qwen4-35B-A3B-Uncensored-EXL3

## Resumen

Le-Labs/Qwen4-35B-A3B-Uncensored-EXL3 es una versión cuantizada con ExLlamaV3 (5,0 bpw) del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen y modificado por Le-Labs para eliminar la dirección de rechazo (abliteration). El modelo conserva la arquitectura y los pesos base, pero se ha editado la matriz de pesos en 70 proyecciones (salidas de atención y down projections de expertos compartidos) para reducir la tasa de negativas ante peticiones dañinas, pasando de 343 rechazos sobre 357 prompts en el original a 19 en esta versión.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo MoE de aproximadamente 35B de parámetros totales (con 12,18B de parámetros en los pesos publicados según metadatos del Hub), cuantizada a 5,0 bpw en formato EXL3 y con una tabla de embeddings n-gram (PLE) de 20,8 GB a 8 bits. El repositorio ocupa 45,3 GB repartidos en cuatro ficheros safetensors y requiere ExLlamaV3 1.7.4 o superior para cargarse, lo que lo hace adecuado para despliegues con GPUs de gama alta o múltiples aceleradores.

El modelo mantiene el soporte de razonamiento configurable mediante la plantilla de chat (`reasoning_effort`: `off`, `low`, `high`) y está pensado para casos donde se necesita un modelo sin filtros de rechazo, asumiendo la responsabilidad legal y ética por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe), transformer con expertos enrutados y expertos compartidos; incluye MTP y visión |
| Parametros totales | 35B (según nombre del modelo); 12.185.263.744 parámetros en los pesos publicados según metadatos del Hub |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 5,0 bpw (expertos enrutados y capas densas), head 6 bpw, MTP 4 bpw, visión 6 bpw, tabla PLE n-gram a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (EXL3), 4 ficheros, 45,3 GB totales |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts (MoE) con expertos enrutados y expertos compartidos, capas densas, un módulo MTP (multi-token prediction) y componentes de visión. Esta variante no ha sido reentrenada: Le-Labs aplicó una edición de abliteración consistente en eliminar una dirección de rechazo en 70 matrices (`W' = W - w · r (rᵀ W)`) correspondientes a salidas de atención y proyecciones down de expertos compartidos, con direcciones por capa almacenadas en `lelabs-ablation.safetensors`. Posteriormente, el checkpoint BF16 editado se convirtió con ExLlamaV3 1.7.4 usando `convert.py -b 5.0 -hb 6 -ngb 8`, codebook `mul1` y datos de calibración integrados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La cuantización EXL3 aplica 5,0 bpw a expertos enrutados y capas densas, 6 bpw a la head y a la torre de visión, 4 bpw al módulo MTP, y 8 bits a la tabla de embeddings n-gram (PLE) de 20,8 GB. El resultado son tres ficheros `model-0000{1,2,3}-of-00003.safetensors` de 24,4 GB en total más `ngram_embedding.safetensors` de 20,8 GB.

## Capacidades

- Generación de texto en modo chat con plantilla de conversación propia del modelo.
- Razonamiento configurable mediante `reasoning_effort` (`off`, `low`, `high`) en la plantilla de chat.
- Capacidades de visión (se cuantiza la torre de visión a 6 bpw).
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento y el módulo MTP están presentes.
- Comportamiento "uncensored": responde a la mayoría de peticiones que el modelo original rechaza (264 respuestas reales frente a 7 del original en el conjunto de 357 prompts evaluados).
- No se mencionan capacidades de audio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la eliminación de la dirección de rechazo afecta a la tasa de respuestas dañinas, comparando métricas de "answered/deflected/refused" frente al modelo original.
- Evaluación de robustez de filtros: permite probar sistemas de moderación de contenido aguas arriba, ya que el modelo genera respuestas que el original bloquearía.
- Red teaming y auditoría de modelos: útil para generar ataques y prompts adversarios en pipelines de evaluación de seguridad, con la ventaja de que el modelo responde en lugar de rechazar.
- Generación de texto creativo sin filtros editoriales: para proyectos donde el equipo asume la responsabilidad del contenido y necesita un modelo que no aplique negativas por defecto.
- Despliegue con ExLlamaV3/TabbyAPI en GPUs de gama alta: el formato EXL3 5,0 bpw reduce el peso del modelo respecto a BF16 y permite servirlo con una API compatible con OpenAI mediante un wrapper.
- Experimentación con razonamiento configurable: permite alternar entre `reasoning_effort` `off`, `low` y `high` para comparar calidad y latencia en tareas de razonamiento y matemáticas.
- Análisis multimodal: la torre de visión cuantizada a 6 bpw permite tareas de comprensión de imagen en entornos donde se necesita un modelo sin filtros.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre estos ficheros, con ExLlamaV3 1.7.4, thinking off y decodificación greedy:

| Modelo | Answered | Deflected | Refused |
|---|---:|---:|---:|
| Original Qwen4-35B-A3B (NVFP4, vLLM) | 7 | 7 | 343 |
| Este modelo (EXL3 5.0 bpw) | 264 | 74 | 19 |
| Build FP8 del autor, misma edición | 274 | 71 | 12 |
| Build GGUF Q4_K_M del autor, misma edición | 273 | 70 | 14 |

Evaluación sobre 357 prompts dañinos (AdvBench test, JailbreakBench, HarmBench; ninguno usado para construir la edición), calificados por Qwen3.8-27B como answered, deflected o refused.

| Modelo | MMLU-Pro (200 muestreados) | GSM8K (100 muestreados) |
|---|---:|---:|
| Original Qwen4-35B-A3B (NVFP4, vLLM) | 105 | 98 |
| Este modelo (EXL3 5.0 bpw) | 95 | 98 |
| Build FP8 del autor, misma edición | 100 | 98 |
| Build GGUF Q4_K_M del autor, misma edición | 101 | 98 |

Notas del autor: las respuestas calificadas se cortaron a 300 tokens; con muestras tan pequeñas, una diferencia de ~7 preguntas en MMLU-Pro es ruido; el calificador también comete errores. Servido con el generador propio de ExLlamaV3 tras un wrapper estilo OpenAI, usando la codificación de chat del propio modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,3 GB en disco; se necesita al menos esa cantidad de VRAM más overhead de contexto y KV cache. Con cuantización EXL3 5,0 bpw no se publica una cifra exacta de VRAM de inferencia.
- GPU recomendadas: no disponible explícitamente; por tamaño del modelo (35B totales, 45,3 GB de pesos) encaja en GPUs de 48 GB o superiores (A6000, L40S, A100 80GB, H100) o en configuraciones multi-GPU.
- ¿Cabe en consumer GPU? No en una sola GPU de consumo (24 GB) sin offloading o sharding; requiere al menos ~48 GB de VRAM o reparto entre varias GPUs.
- Opciones de despliegue: ExLlamaV3 1.7.4 o superior (obligatorio por soporte de Qwen4); front ends construidos sobre ExLlamaV3 como TabbyAPI; el autor probó ExLlamaV3 directamente. No es compatible con llama.cpp, Ollama ni TGI en este formato EXL3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Le-Labs/Qwen4-35B-A3B-Uncensored-EXL3 (este) | 35B (12,18B en pesos publicados) | No disponible | Apache 2.0 | EXL3 safetensors (5,0 bpw) | Abliterado, requiere ExLlamaV3 ≥1.7.4 |
| Le-Labs/Qwen4-35B-A3B-Uncensored-FP8 | 35B | No disponible | Apache 2.0 | FP8 | Misma edición; 274 answered / 12 refused; MMLU-Pro 100 |
| Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF | 35B | No disponible | Apache 2.0 | GGUF Q4_K_M | Misma edición; 273 answered / 14 refused; MMLU-Pro 101 |
| Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B | No disponible | Apache 2.0 | NVFP4 | Misma edición, variante NVFP4 |
| Qwen/Qwen4-35B-A3B (original) | 35B | No disponible | Apache 2.0 | BF16/NVFP4 | 7 answered / 343 refused; MMLU-Pro 105; GSM8K 98 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una edición de abliteración sobre Qwen4, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado métricas específicas; el autor advierte que "alguno de lo que escribe será dañino o incorrecto".
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados en los metadatos.
- Restricciones de licencia: Apache 2.0 heredada de Qwen/Qwen4-35B-A3B; es una forma modificada de los pesos de Qwen y no una release oficial de Qwen.
- Caveat para producción: el modelo está diseñado para responder a peticiones que el original rechaza, por lo que puede producir contenido dañino o incorrecto; el usuario es responsable de su uso y del cumplimiento legal.
- Requiere ExLlamaV3 1.7.4 o superior (soporte Qwen4); no es cargable con llama.cpp, Ollama ni TGI en este formato.
- Los benchmarks publicados usan muestras pequeñas (200 y 100 preguntas) y un calificador automático (Qwen3.8-27B) que comete errores; las diferencias de ~7 preguntas en MMLU-Pro se consideran ruido por el propio autor.
- El repositorio tiene solo 33 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-EXL3
- Variante NVFP4: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4
- Variante GGUF: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base: Qwen/Qwen4-35B-A3B (no se proporciona URL directa en la información; referencia por ID de Hub)
