# mlboydaisuke/edge-llm-bench-executorch

## Resumen

`edge-llm-bench-executorch` es un repositorio de artefactos de inferencia en borde publicado por el desarrollador mlboydaisuke, que compila y cuantiza seis modelos de la familia Qwen (Qwen3-0.6B, Qwen3-1.7B, Qwen3-4B, Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B) en formato `.pte` de ExecuTorch. No es un modelo entrenado desde cero, sino un conjunto de binarios cuantizados orientados a ejecutar generación de texto en CPU (XNNPACK) y en GPU de Mac (MLX) sin salir de la librería de PyTorch.

Su propósito principal es servir de referencia reproducible para el proyecto edge-llm-bench: cada modelo se ofrece en tres cuantizaciones alineadas (4 bits del cuerpo con distintos anchos de embedding, 8 bits dinámico y 4 bits con bf16 en MLX), de modo que los tiempos de ejecución puedan compararse con los de otro runtime que use el mismo número de bits en cuerpo, embedding y cabeza de salida. Los Qwen3 incluyen además los ficheros `8da4w-emb8` con la configuración del ejemplo oficial de Qwen3 en ExecuTorch.

El interés actual reside en la popularización de Qwen3.5 y en la demanda de despliegue local en móviles, portátiles y Apple Silicon, donde los formatos nativos de ExecuTorch permiten ejecutar modelos de 0,6 a 4 mil millones de parámetros con ventanas fijas de 2.048 tokens y pesos compactos desde 0,44 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3/Qwen3.5 (detalle de capas no disponible) |
| Parametros totales | 0.6B, 1.7B, 4B (Qwen3); 0.8B, 2B, 4B (Qwen3.5) |
| Parametros activos | no disponible (no es MoE en las variantes listadas) |
| Longitud de contexto | 2048 tokens (entrada + salida combinadas) |
| Tipos de cuantizacion | 4 bit grupo 32/64/128 (8da4w), 8 bit dinamico (dyn8), MLX 4w-g64-bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch) para XNNPACK y MLX |

## Arquitectura y entrenamiento

Este repositorio no publica un proceso de entrenamiento propio: los modelos base son los Qwen3 y Qwen3.5 oficiales de Alibaba (Qwen), y el autor únicamente produce la exportación a ExecuTorch v1.5.1 y la cuantización. La arquitectura subyacente es la de los transformers Qwen3 y Qwen3.5, con atención estándar y sin capas de mezcla de expertos en los tamaños listados (0,6B–4B).

La novedad técnica está en la cadena de cuantización. Se incluyen tres variantes 8da4w (pesos de 4 bits con grupos de 32 o 128 y embeddings a 8 bits, más el `8da4w-emb8` con la configuración del ejemplo oficial), una variante dyn8 de 8 bits para cuerpo, embedding y cabeza, y una variante MLX `4w-g64-bf16` que mantiene los embeddings en 16 bits para la GPU de Mac, siguiendo el ejemplo LFM2 de ExecuTorch. Los ficheros XNNPACK se ejecutan con `llama_main` compilado del tag v1.5.1 de ExecuTorch, y los MLX requieren una compilación con soporte MLX (torch 2.14.0 y pyyaml en el entorno virtual). La ventana está fijada en 2.048 tokens y no hay soporte de visión ni de audio.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles), con plantilla de chat tipo Qwen `im_start`/`im_end`.
- Modo pensamiento opcional: el autor indica que se desactiva con un bloque think vacío en el prompt.
- Razonamiento y respuesta a preguntas cortas, verificados con un conjunto de cuatro preguntas de prueba en CPU x86-64 Linux y en GPU de Mac.
- Solo entrada de texto; no hay soporte de visión, audio ni multimodalidad.
- No se documenta tool calling, function calling ni razonamiento multi-paso en esta model card.

## Casos de uso

- Despliegue en Android e iPhone: el autor indica que los ficheros `8da4w-emb8` se usan en las listas de benchmark de ExecuTorch para Android, iPhone y Mac, lo que permite ejecutar Qwen3-0.6B/1.7B/4B en dispositivo sin red.
- Evaluación comparativa de runtimes: al tener las mismas cuantizaciones que otros runtimes, sirve para medir latencia y throughput de XNNPACK o MLX frente a GGUF/llama.cpp en igualdad de condiciones de bits.
- Asistentes de chat locales en Apple Silicon: los ficheros MLX `4w-g64-bf16` permiten ejecutar Qwen3 en la GPU de un Mac con bf16 en los embeddings y 4 bits en el cuerpo.
- Prototipado en Linux x86-64: los ficheros XNNPACK se validaron con `llama_main` en CPU, por lo que son útiles para pruebas de integración sin GPU.
- Inferencia en dispositivos IoT y single-board computers: las variantes 4 bits de 0,44–0,68 GB caben en memoria de dispositivos modestos para tareas de resumen corto o clasificación.
- Reproducción de benchmarks de investigación: el repo incluye un script de compilación de `llama_main` con MLX y las instrucciones de descarga de tokenizer, lo que facilita reproducir los resultados del proyecto edge-llm-bench.

## Benchmarks y rendimiento

El autor no publica métricas cuantitativas (MMLU, HumanEval, GSM8K ni latencias) en la información disponible. Solo se indica que todos los ficheros XNNPACK superaron una prueba de cuatro preguntas cortas en CPU x86-64 Linux y los MLX en la GPU de un Mac, sin resultados numéricos asociados.

## Requisitos de hardware

- VRAM/RAM estimada por fichero: 0,44–0,76 GB para Qwen3-0.6B; 1,17–2,04 GB para Qwen3-1.7B; 2,47–4,42 GB para Qwen3-4B; 0,59–1,01 GB para Qwen3.5-0.8B (datos de Qwen3.5-2B y 4B no disponibles en el fragmento).
- Cabe en GPU de consumo: sí, las variantes de 4 bits de 0,6B y 1,7B caben en tarjetas con 4–8 GB; las de 4B en 4 bits (2,47–2,92 GB) caben en GPUs con 4 GB o más, y la dyn8 de 4,42 GB requiere 6–8 GB.
- GPUs recomendadas: para XNNPACK basta CPU x86-64 o ARM; para MLX se requiere GPU de Apple Silicon. No se especifican A100, H100 ni RTX 4090.
- Opciones de despliegue: `llama_main` de ExecuTorch v1.5.1 (XNNPACK y MLX); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado datos numéricos.
- Nota de compatibilidad: los ficheros XNNPACK distintos de `8da4w-emb8` no han sido probados en teléfono según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| edge-llm-bench-executorch (este repo) | 0.6B–4B | 2048 | .pte (ExecuTorch) | Apache 2.0 |
| Qwen3 / Qwen3.5 origen (safetensors) | 0.6B–4B | contexto nativo no disponible aquí | safetensors | Apache 2.0 |
| Otros runtimes (GGUF/llama.cpp) | segun modelo | variable | GGUF | depende del modelo |

No se dispone de datos de rendimiento comparativos entre este repositorio y alternativas como GGUF o MLX nativo; la única afirmación del autor es que las cuantizaciones están alineadas en número de bits para permitir comparaciones justas.

## Limitaciones y advertencias

- Ventana fija de 2.048 tokens combinando prompt y respuesta; no admite contextos más largos.
- Solo texto; sin capacidades multimodales.
- No se documentan idiomas soportados ni sesgos conocidos más allá de los heredados de Qwen3.
- Riesgo de alucinación habitual en modelos de 0,6B–4B, agravado por la cuantización a 4 bits.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; revisar los términos de Qwen para los modelos base, ya que el repo solo empaqueta los pesos.
- Los ficheros XNNPACK distintos de `8da4w-emb8` no están probados en dispositivos móviles, por lo que su uso en producción en teléfono requiere validación propia.
- Los ficheros MLX requieren una compilación específica de `llama_main` con MLX y un entorno con torch 2.14.0 y pyyaml.
- El repositorio ocupa 43,3 GB; la descarga completa no es necesaria si solo se emplea un modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/edge-llm-bench-executorch
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Script de compilación con MLX: https://github.com/john-rocky/edge-llm-bench/blob/main/scripts/executorch/build_llama_main_mac_mlx.sh
- Ejemplo de Llama en ExecuTorch v1.5.1: https://github.com/pytorch/executorch/tree/v1.5.1/examples/models/llama
- Modelos base: https://huggingface.co/Qwen/Qwen3-0.6B, https://huggingface.co/Qwen/Qwen3-1.7B, https://huggingface.co/Qwen/Qwen3-4B, https://huggingface.co/Qwen/Qwen3.5-0.8B, https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/Qwen/Qwen3.5-4B
