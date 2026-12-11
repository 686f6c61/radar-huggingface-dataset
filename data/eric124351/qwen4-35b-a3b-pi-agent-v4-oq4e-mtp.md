# eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp es un checkpoint en formato MLX derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. Lo publica el usuario eric124351 y se construye fusionando el adaptador LoRA Pi-Agent v4 de jamesarslan sobre la cuantización oQ4e de mlx-community, manteniendo la cabeza MTP (multi-token prediction), el codificador de visión y el embedding n-gram del build original. El resultado es un modelo cuantizado a ~4.96 bits por peso, orientado a tool calling y agentes de código, ejecutable en Apple Silicon mediante MLX.

El modelo conserva las capacidades multimodales (image-text-to-text) y de decodificación especulativa del checkpoint base, pero incorpora el ajuste fino del LoRA en 310 tensores: atención completa, capas Gated DeltaNet y el MLP de expertos compartidos. El resto de tensores (expertos enrutados, embeddings, lm_head, visión, MTP) permanece byte-idéntico al build de mlx-community.

Es relevante para desarrolladores que trabajan en macOS con Apple Silicon y necesitan un modelo agéntico con soporte de herramientas, entrada de imagen y decodificación especulativa, sin renunciar a la licencia Apache 2.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención completa + Gated DeltaNet) con cabeza MTP y codificador de visión |
| Parámetros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ4e (~4.96 bits por peso); tensores del LoRA en affine 8-bit (group size 64, expertos compartidos group size 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas: 10 de atención completa y 30 de Gated DeltaNet (atención lineal con estado recurrente). Incluye expertos compartidos en las 40 capas y una cabeza MTP que permite decodificación especulativa. El checkpoint aquí descrito parte del build oQ4e de mlx-community (oMLX v0.8.5), que ya cuantiza los pesos a ~4.96 bits y conserva visión y embedding n-gram.

El ajuste fino Pi-Agent v4 es un LoRA PEFT con r=32 y alpha=64 que afecta a 310 tensores: 40 de atención completa (q/k/v/o_proj), 150 de Gated DeltaNet (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj) y 120 del MLP de expertos compartidos. La fusión se realizó en FP32 con la fórmula estándar `W' = W + (alpha/r)·B@A`, redondeo a BF16 y recuantización con el cuantizador oQ de oMLX. El delta relativo medio de los pesos fusionados es 0.01004 y el 78.93% de los elementos BF16 cambian. El error medio de reconstrucción a 8 bits es 0.0073.

Limitación importante del proceso: no es una re-ejecución completa de oQ4e sobre el modelo BF16 fusionado. Los 310 tensores fusionados se cuantizaron con importancia uniforme (la imatrix del build de mlx-community no está publicada), y el resto de tensores mantiene la asignación de bits calculada sobre el modelo base, no sobre el ajustado.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think) activable.
- Generación de código (Python y otros lenguajes) y salida estructurada en JSON.
- Tool calling / function calling: el checkpoint pasa 10/10 comprobaciones sin thinking y 9/10 con thinking en la evaluación del autor.
- Razonamiento multi-paso y uso como agente de código.
- Entrada de imagen (pipeline image-text-to-text) gracias al codificador de visión heredado.
- Decodificación especulativa mediante la cabeza MTP, con aceptación de borradores del 76.4%.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de código en local sobre Apple Silicon: el modelo puede integrarse en flujos de edición y refactorización de código con tool calling, aprovechando los ~96 tok/s de decodificación en M1 Ultra y la salida JSON fiable para invocar herramientas.
- Automatización de tareas con salida estructurada: la generación de JSON a 108 tok/s sin thinking lo hace adecuado para pipelines que requieren respuestas parseables (extracción de datos, clasificación, formateo).
- Asistente de terminal o IDE en macOS: al ejecutarse con MLX y ocupar unos 22.4 GB residentes con SSD N-gram Offload, cabe en equipos con 64 GB de memoria unificada y puede correr junto a otras aplicaciones.
- Procesamiento de documentos con imagen: el codificador de visión permite tareas image-text-to-text como descripción de capturas, extracción de texto de imágenes o respuesta a preguntas sobre figuras.
- Razonamiento con thinking en tareas cortas: el modo thinking mantiene velocidades de ~103 tok/s, útil para depuración lógica, planificación de pasos o verificación de código.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP con 2.2–2.8 tokens por ciclo de verificación acelera la generación en flujos agénticos donde la latencia importa.
- Evaluación comparativa de fine-tunes: sirve como referencia para medir el efecto del LoRA Pi-Agent v4 frente al base oQ4e-mtp en las mismas condiciones de hardware.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M1 Ultra de 64 GB, oMLX 0.8.5 con MTP, SSD N-gram Offload y KV TurboQuant de 4 bits, una petición a la vez y sin reutilizar caché de prompt. Cada fila es una única ejecución.

| Métrica | Pi-Agent v4 (este) | Base oQ4e-mtp |
|---|---|---|
| Decode prosa sin thinking (tok/s) | 78.3 | 77.8 |
| Decode código Python sin thinking (tok/s) | 95.6 | 102.0 |
| Decode JSON sin thinking (tok/s) | 108.1 | 106.4 |
| Decode razonamiento corto con thinking (tok/s) | 103.6 | 98.6 |
| Decode media (tok/s) | 96.4 | 96.2 |
| Aceptación de borradores MTP | 76.4% | 77.4% |
| Tokens MTP por ciclo de verificación | 2.2–2.8 | 2.0–2.6 |
| Prefill prompt ~2k tokens (tok/s) | 1134 | 1156 |
| Prefill prompt ~8k tokens (tok/s) | 1216 | 1218 |
| Tool calling sin thinking | 10/10 | 10/10 |
| Tool calling con thinking | 9/10 | 10/10 |
| Tokens de salida en 10 tareas de tools (sin/con thinking) | 423 / 839 | 552 / 1034 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos: 35.2 GB en disco (~4.96 bits por peso).
- Memoria residente: unos 22.4 GB con SSD N-gram Offload activado; la tabla n-gram de 12.8 GB se lee desde SSD.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el benchmark se hizo en M1 Ultra de 64 GB.
- No está pensado para GPU NVIDIA: el formato es MLX y la librería es mlx, no compatible con CUDA.
- Cabe en equipos Apple con 32 GB o más de memoria unificada, aunque 64 GB es el entorno validado.
- Despliegue: oMLX 0.8.5 o superior; requiere Trust Remote Code para el tokenizer y el renderizado de chat.
- Throughput estimado: ~96 tok/s de decodificación media y ~1.2k tok/s de prefill en M1 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Pi-Agent v4 oQ4e-mtp) | 56.8B totales, 3B activos | no disponible | Apache 2.0 | MLX safetensors | Fine-tune agéntico, visión, MTP |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56.8B totales, 3B activos | no disponible | Apache 2.0 | MLX safetensors | Base sin LoRA; mismas capacidades |
| Qwen/Qwen4-35B-A3B | 56.8B totales, 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA | no disponible | no disponible | no disponible | PEFT LoRA | Adaptador sin fusionar |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan código Python incluido en el repositorio.
- Cuantización no óptima: los 310 tensores fusionados se cuantizaron con importancia uniforme, sin imatrix ni refinamiento Hessiano, lo que puede degradar ligeramente la calidad frente a una re-cuantización completa.
- El resto de tensores conserva la asignación de bits calculada sobre el modelo base, no sobre el ajustado.
- El tool calling con thinking baja a 9/10 frente a 10/10 del base; conviene validar en producción.
- Solo ejecutable en MLX/Apple Silicon; no hay builds GGUF ni CUDA de este checkpoint.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el fine-tune.
- Los benchmarks son ejecuciones únicas en un solo equipo; no hay repeticiones ni intervalos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/eric124351/Qwen4-35B-A3B-Pi-Agent-v4-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent v4: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Build oQ4e de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
