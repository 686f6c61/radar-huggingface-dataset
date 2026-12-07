# maccelerate/Qwen3.8-27B-UD3-Q6_K_M-MLX

## Resumen

Qwen3.8-27B-UD3-Q6_K_M-MLX es una recodificación nativa en formato MLX del modelo Qwen3.8-27B, desarrollada por el usuario maccelerate. No se trata de un modelo entrenado desde cero, sino de una cuantización mixta que reproduce, tensor a tensor, la asignación de bits del GGUF Unsloth Dynamic v3.0 `Q6_K_M` sobre los pesos limpios en bf16 del modelo original de Qwen. El resultado es un checkpoint de 22,94 GB con 6,716 bits efectivos por peso cuantizado, pensado exclusivamente para inferencia en Apple Silicon mediante el runtime `mlx-serve`.

El modelo conserva la cabeza MTP (multi-token prediction) inline del original, lo que habilita decodificación especulativa, y omite por completo la torre de visión: es una release solo de texto. Con 27.320.697.856 parámetros totales y licencia Apache-2.0, cubre el hueco de quienes quieren ejecutar un modelo de clase 27B en un Mac con memoria unificada, sin depender de CUDA ni de llama.cpp.

Su relevancia es práctica: permite servir localmente un modelo grande en hardware de consumo Apple con un formato de pesos optimizado para Metal, a costa de atarse a un runtime concreto (`mlx-serve`) y renunciar a la paridad numérica exacta con el GGUF de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3.8) con cabeza MTP inline |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine mixta: 8 bits (201 tensores), 6 bits (231), 5 bits (71), 4 bits (3); 6,716 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 11 shards, 22,94 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen3.8-27B` (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), un transformer decoder-only de 27,3B parámetros. La model card no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la ficha oficial de Qwen. Lo que sí se detalla es el pipeline de conversión: maccelerate lee la asignación por tensor del GGUF `Qwen3.8-27B-UD-Q6_K_M.gguf` de Unsloth (revisión `4ca720788d1e01f1bff70c033e0d0028fd02e502`) y recuantiza los pesos bf16 limpios al formato affine de MLX manteniendo la misma anchura por tensor. Se usó una imatrix (`imatrix_unsloth.gguf`) para guiar la asignación.

La innovación destacable es doble. Por un lado, la cuantización mixta no es un preset de la casa: cada uno de los 506 tensores conserva la anchura que eligió el allocator dinámico de Unsloth, lo que concentra bits donde más importa. Por otro, se retiene la cabeza MTP (una capa) del modelo original, habilitando decodificación especulativa con `mlx-serve`. El autor advierte explícitamente que no hay paridad numérica con los codebooks K-quant o IQ de llama.cpp: es una recodificación, no una conversión sin pérdida.

## Capacidades

- Generación de texto y conversación multi-turno en el pipeline `text-generation`.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.8-27B (no cuantificadas en la ficha).
- Generación de código: presumible por la familia Qwen3, aunque no se detalla en la información disponible.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Solo texto: la torre de visión se omite deliberadamente en esta release.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: un desarrollador con un Mac Studio o MacBook Pro de gama alta puede servir el modelo con `mlx-serve` y usarlo como autocompletado y chat de código sin enviar datos a la nube, aprovechando los 6,7 bits efectivos para mantener calidad cercana a bf16.
- Prototipado de agentes en Apple Silicon: la cabeza MTP permite activar decodificación especulativa y reducir la latencia por token, lo que hace viable iterar sobre bucles de razonamiento multi-paso en local.
- Procesamiento de documentos confidenciales: al ejecutarse íntegramente en el equipo, encaja en flujos legales, sanitarios o financieros donde no se permite salida de datos a APIs externas.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la degradación de un Q6_K_M reencodado a MLX frente al bf16 original usando el mismo prompt set, con el `manifest.json` como referencia de reproducibilidad.
- Servicio de chat interno para equipos pequeños: con 22,94 GB de pesos y cuantización KV de 8 bits, un único Mac con memoria unificada suficiente puede atender peticiones concurrentes moderadas.
- Generación de texto y resúmenes de contexto largo: adecuado para pipelines batch nocturnos donde el throughput importa más que la latencia interactiva.
- Base para fine-tuning ligero en MLX: al estar en safetensors y con licencia Apache-2.0, sirve como punto de partida para adaptaciones con LoRA sobre el stack MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con el modelo bf16 o con el GGUF de origen.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: los pesos ocupan 22,94 GB; el total real depende del KV cache, la longitud de contexto y las peticiones concurrentes. La model card no reclama una configuración mínima de memoria.
- GPU: exclusivamente Apple Silicon (Metal). No hay soporte CUDA.
- Cabe en consumer GPU: sí, en Mac con memoria unificada de al menos 32 GB recomendable para dejar margen al KV cache; 24 GB es ajustado y no está garantizado por el autor.
- Almacenamiento: al menos 23 GB de disco para los ficheros, más espacio de trabajo para la descarga.
- Despliegue: `mlx-serve` es el runtime soportado. `mlx-lm` estándar no es compatible con este layout MTP; la carga puede tener éxito sin producir resultados válidos.
- Configuración de referencia: `mlx-serve --model /ruta/al/modelo --kv-quant 8`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-UD3-Q6_K_M-MLX | 27,3B | no disponible | safetensors MLX | Apache-2.0 | mlx-serve (Apple Silicon) |
| Qwen/Qwen3.8-27B (bf16) | 27,3B | no disponible | safetensors | Apache-2.0 | vLLM, TGI, transformers |
| unsloth/Qwen3.8-27B-GGUF (UD-Q6_K_M) | 27,3B | no disponible | GGUF | Apache-2.0 | llama.cpp, Ollama |

La diferencia clave frente al bf16 es el tamaño (22,94 GB frente a aproximadamente 54 GB) y la idoneidad para memoria unificada Apple. Frente al GGUF de Unsloth, comparte asignación de bits pero cambia el runtime y renuncia a la paridad numérica exacta. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Dependencia estricta de `mlx-serve`: `mlx-lm` estándar no está soportado para este layout MTP y puede cargar sin dar resultados válidos.
- Solo Apple Silicon: no hay soporte CUDA ni ROCm, lo que excluye su uso en GPUs NVIDIA o AMD.
- Sin torre de visión: no admite entrada de imágenes.
- Sin paridad numérica con el GGUF de origen: es una recodificación, no una conversión sin pérdida; las diferencias frente a llama.cpp pueden aparecer en evaluaciones finas.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia; no hay evaluación específica publicada para esta cuantización.
- Sesgos: no documentados en la información disponible; deben evaluarse sobre el modelo base.
- Idiomas soportados: no declarados; la cobertura multilingüe no está garantizada por esta ficha.
- Longitud de contexto: no especificada; el consumo de memoria del KV cache crece con ella y con la concurrencia.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las fichas del modelo base y del GGUF de origen para atribuciones.
- Baja adopción: 60 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maccelerate/Qwen3.8-27B-UD3-Q6_K_M-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Runtime mlx-serve: https://github.com/ddalcu/mlx-serve
- Conversor maccelerate: https://github.com/maccelerate-ai/maccelerate
