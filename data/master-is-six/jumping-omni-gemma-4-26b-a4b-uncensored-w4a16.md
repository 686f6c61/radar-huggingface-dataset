# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 es una cuantización INT4 del checkpoint Jumping-Omni-Gemma-4-26B-A4B-Uncensored, un modelo multimodal de tipo image-text-to-text construido sobre la familia Gemma 4 y con arquitectura de mezcla de expertos (MoE). Lo publica el usuario master-is-six en Hugging Face, no el equipo de Google DeepMind, y se distribuye con licencia Apache 2.0. El modelo base parte de una variante de 26.000 millones de parámetros totales con solo unos 4.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño.

La versión W4A16 aplica cuantización de pesos a INT4 con grupo de 32 y esquema simétrico MSE-optimal mediante compressed-tensors en formato pack-quantized, manteniendo activaciones en 16 bits. El resultado ocupa 16,01 GiB en cuatro shards safetensors y está pensado para servir en una única GPU de 24 GB con vLLM o SGLang, preservando en BF16 el router, el vision tower, los embeddings y la cabeza de salida. La model card declara una paridad tensorial mínima (min_cos) de 0,99351 respecto al checkpoint original.

El interés actual de esta ficha reside en dos ejes: por un lado, demuestra un flujo de cuantización W4A16 compatible a nivel de esquema con releases AWQ de la misma familia, lo que facilita el despliegue en hardware consumer; por otro, el modelo base ha sido sometido a un proceso de abliteration y post-entrenamiento multietapa orientado a eliminar rechazos, un aspecto que condiciona fuertemente su uso en producción y que se detalla en las advertencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) sobre Gemma 4 |
| Parámetros totales | 25.805.936.206 (~25,8 B) |
| Parámetros activos | ~4 B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card; no se declara un máximo oficial distinto) |
| Tipos de cuantización | W4A16 INT4, grupo 32, simétrico MSE-optimal, compressed-tensors pack-quantized; router, vision tower, embed_vision, embed_tokens y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 35.743 tensores, 16,01 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con capacidades multimodales de entrada imagen-texto. La nomenclatura A4B indica que, de los ~25,8 B de parámetros totales, solo alrededor de 4 B se activan por token, lo que sitúa el coste computacional de inferencia en el rango de un modelo denso de 4 B pese a la capacidad total. La model card menciona explícitamente un vision tower y un router de expertos, ambos preservados en BF16 en esta cuantización, lo que sugiere que la arquitectura conserva el pipeline visual completo del checkpoint original.

El entrenamiento del modelo base combina, según la model card, un proceso de abliteration de baja distorsión con un post-entrenamiento multietapa (multi-stage post-training) orientado a eliminar comportamientos de rechazo y a mantener la calidad en tareas de código y tool calling. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF o DPO. La innovación técnica destacable de esta release concreta es la cuantización W4A16 con esquema pack-quantized compatible bit a bit con el release AWQ-4bit de la misma familia (cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit), lo que permite reutilizar infraestructura de despliegue existente.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y preguntas sobre ellas (pipeline image-text-to-text, vision tower preservado en BF16).
- Generación de código, con resultados declarados de HumanEval 96,3 % y HumanEval+ 92,1 % en el checkpoint padre en Q8_0.
- Tool calling y function calling, con soporte de parser gemma4 en vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser gemma4`), que la model card desactiva para las evaluaciones publicadas.
- Comportamiento "zero-refusal" declarado por el autor (0/12 en su set de evaluación de rechazos).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en local: desplegado con vLLM en una RTX 4090 o 3090 de 24 GB, el modelo puede responder preguntas sobre imágenes y mantener conversaciones multi-turno con 32.768 tokens de contexto, sin depender de APIs externas.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el parser gemma4 permiten integrarlo como agente que invoca herramientas de build, tests o linters; los resultados declarados de HumanEval (96,3 %) lo hacen apto para autocompletado y revisión de parches.
- Agentes multi-paso con function calling: el modelo puede encadenar llamadas a herramientas en flujos de automatización (consulta de APIs, ejecución de scripts, resumen de resultados) gracias a la ventana de contexto y al soporte nativo de tool choice en vLLM y SGLang.
- Procesamiento de documentos con imágenes: extracción de información de capturas, formularios o diagramas combinando el vision tower con generación de texto estructurado.
- Prototipado e investigación sobre alineación: al ser un modelo abliterated con trazas de evaluación publicadas (164 JSONL de HumanEval+), resulta útil para estudiar el efecto de la abliteration sobre refusal y calidad, siempre en entornos controlados.
- Despliegue en hardware consumer para demos: con 16,01 GiB de pesos, cabe en una única GPU de 24 GB con KV cache holgado, lo que permite montar demos interactivas o entornos de evaluación sin clúster.
- Servicio de inferencia en SGLang o vLLM para equipos pequeños: el formato compressed-tensors pack-quantized es compatible con ambos motores, lo que simplifica el escalado horizontal en GPUs L4 o RTX 4090.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint padre en su referencia Q8_0 de 8 bits, con razonamiento desactivado y decodificación greedy. Esta release cuantizada se verifica por paridad tensorial (min_cos = 0,99351), no por una nueva ejecución de benchmarks.

| Benchmark | Resultado (checkpoint padre, Q8_0) |
|---|---|
| HumanEval | 96,3 % |
| HumanEval+ | 92,1 % |
| Tool-Call JSON | 8/10 (80,0 %) |
| Refusal | 0/12 |
| AI-Slop | 0 |

No se han publicado en la información disponible resultados de MMLU, GSM8K ni de benchmarks multimodales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,01 GiB de pesos en W4A16; con KV cache y overhead de runtime, un despliegue con `--gpu-memory-utilization 0.90` y 32.768 tokens de contexto encaja en 24 GB.
- GPU recomendadas: RTX 3090, RTX 4090 y L4 (24 GB) para el formato W4A16; H100 y L40S para el formato FP8 dynamic de la misma familia; RTX 5090/5080 para el formato NVFP4 Basalt.
- Cabe en GPU consumer: sí, en cualquier GPU con 24 GB o más de VRAM. Para GPUs de 8-16 GB, el autor remite al formato GGUF (IQ4_XS de 13,6 GiB a Q8_0 de 26,1 GiB).
- Opciones de despliegue: vLLM y SGLang mediante compressed-tensors; llama.cpp, LM Studio y Ollama mediante el release GGUF; MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La arquitectura MoE con ~4 B activos sugiere un coste por token cercano a un modelo denso de 4 B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 (este) | 25,8 B totales / ~4 B activos | 32.768 | W4A16 INT4, 16,01 GiB | Apache 2.0 | Abliterated, vision en BF16 |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 25,8 B totales / ~4 B activos | no disponible | FP8, 25,30 GiB | Apache 2.0 | min_cos 0,9997, near-lossless |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt | 25,8 B totales / ~4 B activos | no disponible | NVFP4, 16,77 GiB | Apache 2.0 | Nativo Blackwell |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 25,8 B totales / ~4 B activos | no disponible | BF16, 48,07 GiB | Apache 2.0 | Checkpoint fuente con 164 trazas |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration y post-entrenamiento "uncensored" con comportamiento zero-refusal declarado; esto implica que puede generar contenido que los modelos alineados rechazarían, con el riesgo legal y reputacional asociado en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de calibración; los benchmarks disponibles se limitan a código, tool calling y refusal.
- La model card no declara idiomas soportados, por lo que no puede garantizarse un rendimiento multilingüe fiable.
- Los benchmarks publicados corresponden al checkpoint padre en Q8_0, no a esta cuantización INT4; la paridad se argumenta por min_cos = 0,99351, que es una métrica de similitud tensorial, no una medición de calidad de salida.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated ni sobre el cumplimiento normativo del contenido generado.
- El contexto de 32.768 tokens es el usado en el ejemplo de despliegue; no se declara un máximo oficial distinto, por lo que conviene validar el comportamiento en ventanas largas antes de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y procede de un autor individual; no hay evidencia de adopción comunitaria ni de auditoría externa.
- La cuantización preserva router, vision tower, embeddings y lm_head en BF16, pero el resto de pesos en INT4 puede degradar tareas sensibles a precisión numérica no cubiertas por los benchmarks declarados.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Modelo base BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Release GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Release NVFP4 Basalt: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt
- Release FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Release MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Release MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Colección FP8 y W4A16 del autor: https://huggingface.co/collections/master-is-six/uncensored-vllm-sglang-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- Perfil del autor: https://huggingface.co/master-is-six
- Manifiesto del modelo: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16/blob/main/MODEL_MANIFEST.json
- Sumas de verificación: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16/blob/main/SHA256SUMS.txt
- Trazas de evaluación del padre: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Release AWQ de referencia: https://huggingface.co/cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit
