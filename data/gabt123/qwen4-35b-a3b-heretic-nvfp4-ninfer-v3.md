# Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3 es un artefacto de inferencia empaquetado en formato nativo NInfer v3 (`.ninfer`) que contiene una versión abliterated del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4. El autor del empaquetado es Gabt123, mientras que los pesos abliterated subyacentes provienen de synthetic0x/Qwen4-35B-A3B-Heretic, construidos mediante una implementación dedicada de búsqueda de Pareto multiobjetivo inspirada en la herramienta Heretic, que minimiza simultáneamente rechazos y divergencia KL.

El modelo combina 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (top-8 sobre 256 expertos en 40 capas), lo que lo sitúa en la categoría de MoE eficiente en cómputo. Incorpora una torre de visión (ViT de 27 bloques, anchura 1152, proyección a 2048) y un drafter DFlash2 para decodificación especulativa, lo que permite entrada image-text-to-text y aceleración de generación.

La relevancia de este artefacto es doble: por un lado, demuestra un pipeline de cuantización agresiva (NVFP4 para expertos enrutados, FP8 con escalado por fila para lineales densas, NF4 para la tabla PLE) orientado a GPUs Blackwell de 32 GB; por otro, elimina los mecanismos de rechazo del modelo base, lo que lo hace adecuado para investigación sobre alineamiento y para aplicaciones donde las restricciones de contenido del modelo original resultan limitantes. El artefacto no está pensado para inferencia directa desde la Hub (`inference: false`) y requiere el motor NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForCausalLM) con torre ViT y drafter DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (top-8 sobre 256 expertos, 40 capas) |
| Longitud de contexto | Hasta 8192 tokens en los ejemplos de la model card (maximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 e4m3fn con escalado por fila BF16 (lineales GDN/QSA/HC/shared/final, embedding y head), NF4 (tabla PLE, 10.9 GiB), Q4 (proposal head de vocabulario completo), BF16 (torre de vision y drafter) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto propietario NInfer v3, dividido en dos ficheros: 32 GB + 1.7 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4 con 40 capas y 256 expertos por capa, activando los 8 mejores por token (top-8), lo que resulta en aproximadamente 3.000 millones de parámetros activos sobre 35.000 millones totales. La arquitectura incluye componentes denominados GDN, QSA y HC en las lineales densas, ademas de una tabla PLE (probablemente "Per-Layer Embedding" o similar) de 10.9 GiB almacenada en NF4. La torre de visión es un ViT de 27 bloques con anchura 1152 y proyección a 2048 dimensiones en BF16, compatible con el procesador de la familia Qwen3.5.

El proceso de abliteration, llevado a cabo por synthetic0x sobre el Qwen4-35B-A3B original, emplea una implementación dedicada (`qwen4_moe`) de la búsqueda de Pareto multiobjetivo de Heretic, que optimiza conjuntamente la minimización de rechazos y la divergencia KL respecto al modelo original. Los pesos empaquetados corresponden a la revisión V1 en BF16 (17 shards safetensors, revision `8eaf42bdb95da44be1b5bbb58d32ccb73fdd3385`); la V2 posterior de synthetic0x es un LoRA DenseOnly de 1.30 MiB no fusionado en este artefacto. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset original de Qwen4-35B-A3B.

La innovación técnica principal del artefacto es la cuantización mixta: NVFP4 para los expertos enrutados con formato `batched_block_scale_k16_m128x4_v1`, FP8 con escalado por fila para las lineales densas, y decodificación especulativa mediante el drafter DFlash2 con ventana de borrador configurable (1-15 tokens, 7 por defecto) y un proposal head Q4 de vocabulario completo.

## Capacidades

- Generación de texto y razonamiento multi-step, incluyendo modo "thinking" (etiquetas think) con razonamiento explícito antes de la respuesta.
- Razonamiento matemático básico y aritmética (el ejemplo de la model card muestra `17*23 = 391` en modo thinking).
- Comprensión de imágenes: la torre ViT permite entrada image-text-to-text, con ejemplos de lectura de gráficos y descripción de contenido visual.
- Capacidades multimodales limitadas a visión (no se menciona audio).
- Soporte multilingüe restringido a inglés y chino.
- Decodificación especulativa integrada mediante DFlash2, con aceptación medida del 66.7-71.4 % sobre 21 tokens borrador y 5.7-6.0 tokens por paso.
- Sin mecanismos de rechazo (abliterated/uncensored): responde a peticiones que el modelo base rechazaría.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente al original, comparando tasas de rechazo y calidad en tareas sensibles, gracias a que los pesos V1 están verificados contra SHA256SUMS y son reproducibles.
- Generación de código y razonamiento técnico en producción: con 3B parámetros activos y 334.7 tok/s de decodificación en RTX PRO 4500 Blackwell, es viable para autocompletado y generación en pipelines de CI/CD donde el throughput importa más que la calidad absoluta.
- Análisis de documentos con imágenes: la torre ViT y el contexto de hasta 8192 tokens permiten procesar gráficos, tablas e infografías en tareas de extracción de información, como demuestra el ejemplo de lectura de chart.
- Despliegue en GPUs de consumo de gama alta: con 20.2 GiB de pesos en GPU y 9.9 GiB de estado KV en FP8 a 4k contexto, cabe en una RTX 5090 (32 GB) o RTX PRO 4500 Blackwell, lo que facilita prototipado local sin infraestructura de datacenter.
- Atención al cliente automatizada en inglés y chino: el contexto de 8k tokens y la ausencia de rechazos permiten gestionar conversaciones multi-turno sobre temas sensibles (reclamaciones, contenido para adultos) sin bloqueos del modelo.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde el modelo base aplicaría filtros de contenido, aprovechando la abliteration.
- Evaluación de cuantización NVFP4: el artefacto sirve como referencia para medir la degradación de calidad de NVFP4 frente a BF16 en un MoE de 35B, con métricas de aceptación especulativa y velocidad documentadas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son mediciones de validación en una NVIDIA RTX PRO 4500 Blackwell (32,623 MiB, driver 615.71.09), motor `7475be95`, PLE en disco y KV en FP8:

| Prueba | Resultado |
|---|---|
| Arranque | pesos 20.2 GiB, CUDA graph calibrado, motor listo en 13.4 s |
| `17*23` (greedy, sin thinking) | `391` |
| `17*23` (thinking, greedy) | razonamiento `17*23 = 391.` y respuesta `391` |
| Vision chart (`image_chart.json`) | `NIFER VISION 731；3；左侧` (título, círculos rojos, lado) |
| DFlash2, ventana 7 | aceptación 66.7 % y 71.4 % sobre 21 tokens borrador; 5.7-6.0 tokens por paso |
| Velocidad de decodificación | 334.7 tok/s en respuesta corta; prefill 1.41k tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 20.2 GiB para pesos en GPU más 9.9 GiB de estado KV/contexto en FP8 a 4k tokens, total ~30.1 GiB; a 8k contexto el estado KV crece proporcionalmente.
- GPU recomendadas: NVIDIA RTX PRO 4500 Blackwell (32 GB, `sm_120a`), RTX 5090 (32 GB). El motor NInfer está compilado para un target específico (`rtx5090`, `sm_120a`), por lo que otras arquitecturas requieren recompilación.
- Cabe en GPU de consumo de gama alta con 32 GB; no cabe en GPUs de 24 GB (RTX 4090, 3090) sin reducir contexto o mover componentes a host.
- RAM de host: 10.9 GiB para la tabla PLE en modo `auto`, o ninguna con `--ple-placement disk` (requiere `io_uring` y `--security-opt seccomp=unconfined` en contenedores).
- Opciones de despliegue: exclusivamente el motor NInfer (https://github.com/Neroued/ninfer) en versión `7475be95` o posterior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 334.7 tok/s de decodificación y 1.41k tok/s de prefill medidos en RTX PRO 4500 Blackwell con decodificación especulativa DFlash2 activada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3 (este) | 35B totales / ~3B activos | 8k (ejemplos) | Apache 2.0 | Solo motor NInfer, GPU Blackwell 32 GB | Abliterated, multimodal, cuantización NVFP4 |
| Qwen4-35B-A3B-Heretic (base, synthetic0x) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Safetensors BF16, 17 shards | Mismo modelo sin cuantizar, requiere ~70 GB |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Pesos originales | Con mecanismos de rechazo intactos |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / ~3B activos | no disponible | no disponible | Safetensors BF16 | Solo drafter especulativo, no modelo completo |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de rechazos implica que puede generar contenido dañino, ofensivo o inexacto sin filtros; no es apto para aplicaciones orientadas al público sin moderación externa.
- Solo soporta inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a modelos de 3B parámetros activos, especialmente en tareas de conocimiento factual y matemáticas complejas.
- La cuantización NVFP4 y NF4 puede degradar la calidad respecto al BF16 original; no se han publicado evaluaciones comparativas de calidad (solo velocidad y aceptación especulativa).
- El artefacto está atado al motor NInfer y a la arquitectura `sm_120a` (Blackwell); no es portable a otras GPUs sin recompilación y no funciona con frameworks estándar.
- El modo `--ple-placement disk` requiere `io_uring` y configuración especial de contenedores, lo que complica el despliegue en Kubernetes o Docker por defecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener términos adicionales no reflejados en la model card; verificar la licencia del modelo original antes de producción.
- Los pesos corresponden a la revisión V1; la V2 de synthetic0x (LoRA DenseOnly) no está fusionada, por lo que mejoras posteriores del autor original no están incluidas.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3
- Modelo base (synthetic0x/Qwen4-35B-A3B-Heretic): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
