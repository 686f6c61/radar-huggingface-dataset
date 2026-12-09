# existentialbirds/Inkling-2-Mini-4bit

## Resumen

Inkling-2-Mini-4bit es una cuantización mixta de precisión del checkpoint `thinkingmachines/Inkling-2-Mini`, un modelo de lenguaje y visión (VLM) con arquitectura Mixture-of-Experts (MoE) y capas recurrentes ("looped layer visits") desarrollado originalmente por Thinking Machines Lab. La versión aquí descrita ha sido convertida y optimizada por el usuario existentialbirds para el ecosistema `mlx-vlm` de Apple, con el objetivo de ejecutar el modelo en hardware Apple Silicon (M-series) de forma eficiente en memoria y velocidad.

El modelo cuenta con 26.388.641.280 parámetros totales y procesa cada token a través de 48 visitas a capas recurrentes, lo que le confiere una profundidad efectiva considerable manteniendo un número de parámetros manejable. Está diseñado para tareas de imagen-a-texto, conversación, razonamiento y llamada a herramientas, con soporte multilingüe limitado al inglés según la model card.

La relevancia de esta ficha radica en que documenta una de las pocas implementaciones prácticas de un VLM MoE de ~26B en formato cuantizado 4-bit para MLX, con benchmarks medidos en un M4 Max de 48 GB y soporte para decodificación especulativa mediante un modelo drafter complementario. Es una pieza clave para quien quiera desplegar un modelo de esta categoría en un portátil o estación de trabajo Apple sin depender de GPUs dedicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (inkling2_loop), VLM (image-text-to-text) |
| Parámetros totales | 26.388.641.280 (~26,4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131K tokens (referenciado en la model card; validado hasta 132,8K en pruebas needle) |
| Tipos de cuantización | 4-bit mixto: expertos MoE en nvfp4 (group_size=16, capas 0-19) y mxfp8 (group_size=32, capas 20-23); capas densas de texto en affine 4-bit (group_size=64); vision tower y estado de router/loop en BF16/FP32 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (sujeta a la Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors (layout mlx-vlm: `language_model.*`, `vision_tower.*`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) que incorpora un mecanismo de capas recurrentes ("looped layer visits"): cada token pasa por 48 visitas a capas del bloque recurrente, lo que incrementa la profundidad efectiva sin multiplicar linealmente el número de parámetros. El modelo integra además un vision tower (`inkling2_vision`) para el procesamiento de imágenes, lo que lo convierte en un VLM completo. La cuantización realizada por existentialbirds mantiene los expertos MoE enrutados en sus formatos originales (nvfp4 y mxfp8) para preservar la eficiencia del kernel `inkling2_grouped_expert_qmv`, mientras que las capas densas de texto (atención, `embed_tokens`, `lm_head`) se cuantizan a affine 4-bit con group_size=64, reduciendo la lectura de decodificación de 6,30 a 3,03 GB/token.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del autor de la cuantización no incluye estos datos, y la documentación de entrenamiento queda referida a la model card upstream de Thinking Machines Lab. La innovación técnica destacable de esta versión es la integración con `mlx-vlm` mediante un fork específico (`perf/inkling2-serving`) que optimiza el prefill (paso de 512 para limitar asignaciones de máscara de atención a 6,1 GiB en contexto de 131K), el soporte de decodificación especulativa con un drafter DSpark (54,3 tok/s en generación de código a T=0,6) y la compatibilidad con Merlin, un runtime en Rust + Metal para inferencia solo texto que alcanza 98-103 tok/s en M4 Max.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131K tokens).
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (`none`, `low`, `medium`, `high`; por defecto 0,9), usando etiquetas think en la plantilla de chat.
- Comprensión de imágenes (image-text-to-text) mediante el vision tower integrado, con soporte de `image_url` en las peticiones.
- Llamada a herramientas (tool calling) con formato `inkling`, validado en las pruebas de la model card.
- Generación de código, con soporte opcional de decodificación especulativa para acelerar esta tarea.
- Procesamiento multi-stream concurrente (validado con 2 streams de 67,3K tokens y 6/6 exactitud).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 131K tokens de contexto, lo que permite adjuntar documentos extensos, historiales completos o bases de conocimiento sin truncamiento. Validado con recuperación exacta de aguja en 132,8K tokens.
- Análisis de documentos con imágenes: gracias a su vision tower, puede procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información estructurada en entornos de oficina o investigación.
- Generación de código en producción: el soporte de tool calling y la decodificación especulativa con el drafter DSpark (54,3 tok/s a T=0,6) lo hacen adecuado para pipelines de CI/CD donde se requiera autocompletado o generación de parches con baja latencia.
- Agentes autónomos multi-paso: la combinación de razonamiento con `reasoning_effort` configurable y tool calling permite construir agentes que planifican, invocan APIs y verifican resultados, con la posibilidad de reducir el esfuerzo de razonamiento en pasos simples para ahorrar cómputo.
- Despliegue en estaciones de trabajo Apple: mediante Merlin (Rust + Metal) se obtienen 98-103 tok/s en texto solo en M4 Max, lo que permite servir un asistente local sin GPU dedicada ni conexión a la nube, con requisitos de 23,9 GiB de memoria pico en contexto de hasta 33K.
- Procesamiento concurrente de múltiples sesiones: con `--max-num-seqs 4` y `--cache-limit` configurable, el servidor `mlx-vlm` puede atender varias peticiones simultáneas (validado con 2 streams de 67,3K tokens y 6/6 exactitud), adecuado para equipos pequeños que comparten un único equipo Apple.
- Investigación en eficiencia de modelos: la cuantización mixta (nvfp4, mxfp8, affine 4-bit) y el uso de capas recurrentes ofrecen un caso de estudio práctico para quienes investigan técnicas de compresión y serving de VLMs MoE.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Max 40c GPU, 48 GB, macOS 26.6.1, alimentación por corriente, `mlx 0.32.5`, fork `existential-birds/mlx-vlm@f871d0b7`, T=0,6, `reasoning_effort="none"`:

| Métrica | Base NVFP4 | mlx-vlm stock + 4-bit | perf/inkling2-serving + flags |
|---|---:|---:|---:|
| Decodificación `c1` (mediana de 6) | 33,1 tok/s | 44,1 tok/s | 46,5 tok/s |
| Decodificación agregada `c4` | 16,2-34,7 tok/s (swap) | 79,4 tok/s | 93,3 tok/s |
| Prefill en frío (3,3K / 25,6K) | 333 / 307 tok/s | 551 / 524 tok/s | 591 / 547 tok/s |
| TTFT corto / arranque | 245 ms / 9,2 s | 198 ms / 7,3 s | 196 ms / 5,3 s |
| Memoria pico (≤ 33K ctx) | 34,3 GiB | 29,9 GiB | 23,9 GiB |

Validación adicional (T=0):
- Frente a base NVFP4: coseno del logit del primer token 0,9986-0,9996; KL de softmax 0,00000 nats.
- Recuperación needle: 3/3 exacto a 33,2K (23,9 GiB) y 3/3 exacto a 132,8K (22,7 tok/s de decodificación, 30,1 GiB).
- Soak concurrente: 6/6 exacto en 2 streams de 67,3K (25,2 GiB).
- Modalidades verificadas: chat, razonamiento, tool calls `inkling` y visión (`image_url`).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,27 GB de pesos (16,08 GiB, 5,24 bpw); memoria pico medida de 23,9 GiB en contexto ≤ 33K y 30,1 GiB en contexto de 132,8K.
- GPU recomendadas: Apple Silicon M-series con al menos 32 GB de memoria unificada (M4 Max de 48 GB es el entorno de referencia); en GPUs NVIDIA/AMD no hay soporte nativo de este checkpoint MLX.
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada suficiente; no está pensado para GPUs de consumo tipo RTX 4090 (formato MLX).
- Opciones de despliegue: `mlx-vlm` (servidor con `--prefill-step-size`, `--cache-limit`, `--max-num-seqs`, `--draft-model`), Merlin (Rust + Metal, solo texto, requiere macOS, Rust 1.92+ y Xcode/Metal Toolchain), y el drafter `Inkling-2-Mini-DSpark-mlx-vlm-4bit` para decodificación especulativa.
- Latencia y throughput: decodificación `c1` de 46,5 tok/s (mlx-vlm con flags) y 98-103 tok/s (Merlin, solo texto, M4 Max); decodificación agregada `c4` de 93,3 tok/s; TTFT corto de 196 ms; arranque de 5,3 s; prefill de 591 tok/s (3,3K) y 547 tok/s (25,6K).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-4bit (esta ficha) | ~26,4B | 131K | Apache 2.0 | Hugging Face, formato MLX | Cuantización 4-bit mixta para Apple Silicon; VLM con tool calling |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4B | no disponible | Apache 2.0 | Hugging Face | Checkpoint original sin cuantizar; referencia de calidad |
| Inkling-2-Mini-DSpark-mlx-vlm-4bit | no disponible | no disponible | no disponible | Hugging Face | Drafter complementario para decodificación especulativa |

No se dispone de información sobre otros modelos comparables de la misma categoría (VLM MoE ~26B) en la documentación proporcionada; los datos de rendimiento de alternativas no están disponibles.

## Limitaciones y advertencias

- Idiomas: la model card solo declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está validado y puede degradarse notablemente.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo base de Thinking Machines Lab, hereda los sesgos de sus datos de entrenamiento, no detallados aquí.
- Alucinación: no hay métricas publicadas de tasa de alucinación; como todo modelo generativo, puede producir información falsa, especialmente en contextos largos o con imágenes ambiguas.
- Licencia: Apache 2.0 permite uso comercial, pero está sujeta a la Acceptable Use Policy de Thinking Machines Lab; es necesario revisar dicha política antes de desplegar en producción.
- Hardware: el checkpoint está en formato MLX y solo es utilizable en Apple Silicon; no es portable a CUDA sin reconversión.
- Contexto: aunque se valida hasta 132,8K tokens, la memoria pico crece con el contexto (30,1 GiB a 132,8K) y el prefill se degrada ligeramente (547 tok/s a 25,6K frente a 591 tok/s a 3,3K).
- Decodificación especulativa: el drafter DSpark solo se recomienda para generación de código a T=0,6; desactivarlo para prosa muestreada o lotes `c4`.
- Cuantización: la mezcla de precisiones (nvfp4, mxfp8, affine 4-bit) puede introducir pequeñas diferencias frente al modelo base; la validación reportada muestra KL de 0,00000 nats, pero no se cubren todos los casos de uso.
- Producción: el fork `perf/inkling2-serving` de `mlx-vlm` es una dependencia no estándar; conviene fijar la revisión (`f871d0b7`) para reproducibilidad.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/existentialbirds/Inkling-2-Mini-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter complementario: https://huggingface.co/existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit
- Repositorio Peregrine (benchmarks): https://github.com/existential-birds/peregrine
- Repositorio Merlin (runtime Rust + Metal): https://github.com/existential-birds/merlin
- Fork mlx-vlm (rama perf/inkling2-serving): https://github.com/existential-birds/mlx-vlm/tree/perf/inkling2-serving
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentación de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/
