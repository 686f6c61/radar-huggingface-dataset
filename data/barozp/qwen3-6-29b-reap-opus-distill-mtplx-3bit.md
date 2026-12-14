# barozp/Qwen3.6-29B-REAP-Opus-Distill-MTPLX-3bit

## Resumen

Qwen3.6-29B-REAP-Opus-Distill-MTPLX-3bit es una compilación cuantizada a 3 bits del modelo barozp/Qwen3.6-29B-REAP-Opus-Reasoning-Distill-MTP, un derivado de Qwen3.6-35B-A3B al que se le han podado 51 de sus 256 expertos mediante la técnica REAP, se le ha fusionado un LoRA de razonamiento y se le ha añadido una cabeza MTP (multi-token prediction) para decodificación especulativa. Lo publica el usuario barozp y está empaquetado específicamente para MTPLX, un runtime de inferencia para Apple Silicon basado en MLX que aprovecha la cabeza MTP para generar borradores de tokens.

El problema que resuelve es concreto: los builds MLX convencionales de este modelo descartan la cabeza MTP, de modo que no pueden beneficiarse de la decodificación especulativa con el propio modelo como drafter. Esta compilación conserva la cabeza MTP en BF16 (1,37 GB) mientras cuantiza el tronco a 3 bits afines con grupo de 64, dando un total de 13,74 GB en disco. En un Apple M5 Pro con 24 GB, la decodificación con profundidad 1 alcanza 101,5 tok/s frente a 91,5 tok/s sin borrador (1,11x).

Es relevante ahora porque demuestra una vía práctica de aceleración en hardware de consumo Apple sin GPU dedicada, aunque con un alcance muy acotado: solo MTPLX sobre Metal, sin soporte CUDA y sin pruebas en otros runtimes MLX. La calidad frente al modelo BF16 de origen no se ha medido con KLD; la única validación es la puerta de calidad interna de MTPLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención (familia Qwen3, variante qwen3-next-mtp); arquitectura declarada qwen3_5_moe_text |
| Parametros totales | 29B (denominación del autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afín, grupo 64 (tronco, expertos enrutados y compartidos, atención); 8 bits afín, grupo 64 (router MoE y gate de experto compartido, 40 capas); BF16 (cabeza MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards) + mtp.safetensors + model.safetensors.index.json; layout MTPLX |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 256 expertos. Sobre él se aplicó poda REAP que retiene 205 de 256 expertos, reduciendo el total a 29B según la denominación del autor. Posteriormente se fusionó un LoRA de razonamiento (el sufijo "Opus-Reasoning-Distill" sugiere destilación de razonamiento) y se añadió una cabeza MTP para predicción multi-token. La arquitectura interna declarada en la receta es qwen3-next-mtp con sidecar bf16-qwen-moe.

La cuantización se realizó con mtplx 2.9.1 (mlx 0.32.1, mlx-lm 0.31.3) sobre un Apple M5 Pro de 24 GB, macOS 27.0, el 23 de agosto de 2026. El tronco se cuantizó mediante redondeo al vecino más cercano en modo afín, sin datos de calibración. Los parámetros de la receta incluyen body_bits=3, body_group_size=64, mtp_policy=keep_bf16, concat_orders=embedding_hidden y contract_calibration_depth=1. El contrato MTP especifica base_hidden_variant=pre_norm, hidden_variant=post_norm, concat_order=embedding_hidden y mtp_position_mode=local. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento, heredadas del modelo base con LoRA de razonamiento fusionado.
- Decodificación especulativa mediante cabeza MTP propia, con profundidad de borrador configurable (0 a 3).
- Servidor local compatible con la API de OpenAI mediante `mtplx serve`.
- Soporte de plantilla de chat incluida en el repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.
- Modo thinking: la model card no detalla etiquetas think específicas para este build.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con 13,74 GB en disco, el modelo cabe en un Apple M5 Pro de 24 GB y permite ejecutar un MoE de 29B en hardware de consumo sin GPU dedicada.
- Aceleración de generación interactiva en Apple Silicon: usar profundidad 1 en MTPLX aporta un 1,11x de velocidad (101,5 frente a 91,5 tok/s), adecuado para asistentes de chat locales donde la latencia percibida importa.
- Servicio local compatible con OpenAI: `mtplx serve` expone el modelo en el puerto indicado, lo que permite integrarlo en herramientas que ya consumen la API de OpenAI sin cambios de cliente.
- Prototipado de pipelines de razonamiento: el LoRA de razonamiento fusionado lo hace apto para tareas de razonamiento multi-paso en entornos de desarrollo sin conexión a servicios en la nube.
- Evaluación de decodificación especulativa: sirve como banco de pruebas para medir aceptación de borradores por posición (58,2% en posición 1 con profundidad 1) y ajustar la profundidad según la carga.
- Experimentación con poda de expertos: al ser un derivado REAP con métricas publicadas frente al modelo original y a otra poda (RangerX REAP 0.2), es útil para estudiar el impacto de la poda en calidad.

## Benchmarks y rendimiento

Los datos de calidad corresponden al modelo BF16 de origen, medidos con lm-evaluation-harness (backend HF, bfloat16, sin plantilla de chat, 0-shot; MMLU con unas 855 preguntas, HellaSwag y ARC-Challenge con 500 cada uno) en una RTX PRO 6000 Blackwell en Colab en julio de 2026. Este archivo de 3 bits diferirá en una magnitud no medida.

| Modelo | WikiText PPL (↓) | MMLU acc | HellaSwag acc_norm | ARC-Challenge acc_norm |
|---|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (256 expertos) | 7,85 | 0,8409 | 0,7420 | 0,5320 |
| RangerX REAP 0.2 (sin LoRA) | 10,06 | 0,8152 | 0,7440 | 0,5340 |
| Fuente BF16 (barozp/Qwen3.6-29B-REAP-Opus-Reasoning-Distill-MTP) | 10,0635 | 0,8257 | 0,7340 | 0,6160 |

Rendimiento de decodificación especulativa (MTPLX 2.9.1, Apple M5 Pro 24 GB, macOS 27.0, greedy, presupuesto de 512 tokens, un prompt):

| Profundidad | tok/s | vs profundidad 0 | Aceptación por posición | Puerta de calidad |
|---:|---:|---:|---|---|
| 0 | 91,5 | 1,00x | — | pass |
| 1 | 101,5 | 1,11x | 58,2% | pass |
| 2 | 84,7 | 0,93x | 52,6% / 15,5% | pass |
| 3 | 71,8 | 0,78x | 50,3% / 17,4% / 2,4% | pass |

El veredicto de MTPLX para este build es mtp_depth_wins en profundidad 1. La puerta de calidad es la comprobación de deriva interna de MTPLX (greedy, 512 tokens), no una comparación contra el modelo BF16 de origen.

## Requisitos de hardware

- Espacio en disco: 13,74 GB (3 shards safetensors + mtp.safetensors de 1,37 GB en BF16).
- VRAM/memoria unificada: no se ha publicado una estimación formal de VRAM; el modelo se verificó en un Apple M5 Pro con 24 GB de memoria unificada (18 núcleos CPU, 20 núcleos GPU).
- GPU compatibles: exclusivamente Apple Silicon con Metal. MTPLX no funciona en CUDA.
- GPU de consumo: no aplicable en el sentido x86; requiere Mac con memoria unificada suficiente.
- Opciones de despliegue: MTPLX 2.9.1 (runtime verificado); mlx-lm, LM Studio (MLX) y oMLX no probados con este layout (para mlx-lm existen builds MLX 3-bit y 4-bit separados sin MTP); llama.cpp mediante el repositorio GGUF con MTP del mismo autor.
- Latencia y throughput: 91,5 tok/s en decodificación plana y 101,5 tok/s con profundidad 1 en M5 Pro 24 GB; profundidades 2 y 3 son más lentas que la decodificación plana.
- MTPLX 3.0.1 es la versión actual en PyPI a 14 de diciembre de 2026 y no se ha probado con este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (3 bits MTPLX) | 29B (denominación) | no disponible | no medida para este archivo | Apache 2.0 | Hugging Face, requiere MTPLX |
| barozp/Qwen3.6-29B-REAP-Opus-Reasoning-Distill-MTP (BF16) | 29B | no disponible | 0,8257 | Apache 2.0 | Hugging Face, safetensors |
| barozp/...-MLX-3bit / MLX-4bit | 29B | no disponible | no disponible | Apache 2.0 | Hugging Face, mlx-lm sin MTP |
| barozp/...-MTP-GGUF | 29B | no disponible | no disponible | Apache 2.0 | Hugging Face, llama.cpp con MTP |
| RangerX/Qwen3.6-35B-REAP-Pruned-ratio-0.2 | 35B base podado | no disponible | 0,8152 | no disponible | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B | no disponible | 0,8409 | no disponible | Hugging Face |

El autor indica explícitamente que no se han realizado mediciones frente a otros builds MTPLX o MLX de Qwen3.6-35B-A3B ni de sus variantes podadas.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con Metal a través de MTPLX; no hay soporte CUDA ni verificación en otros runtimes MLX.
- La calidad de este archivo de 3 bits no se ha medido con KLD ni contra el BF16 de origen; la única evidencia es la puerta de deriva interna de MTPLX, que no es una comparación de calidad.
- La cuantización del tronco se hizo por redondeo al vecino más cercano sin datos de calibración, lo que puede degradar la fidelidad frente a métodos con calibración.
- La poda REAP reduce la perplejidad de calidad: el modelo fuente BF16 ya baja de 0,8409 a 0,8257 en MMLU y empeora WikiText PPL de 7,85 a 10,0635 frente al Qwen3.6-35B-A3B original.
- La decodificación especulativa solo aporta ganancia en profundidad 1; profundidades 2 y 3 son más lentas que la decodificación plana.
- Los números de velocidad provienen de un único prompt y una única máquina (M5 Pro 24 GB); no hay datos de latencia en otras configuraciones.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se debe asumir cobertura multilingüe.
- MTPLX 3.0.1 no se ha probado con este repositorio; la compatibilidad verificada es con la versión 2.9.1.
- El recuento de parámetros (29B) no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas de despliegue (solo Metal) restringen su aplicabilidad en producción fuera del ecosistema Apple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Qwen3.6-29B-REAP-Opus-Distill-MTPLX-3bit
- Modelo fuente BF16 con MTP: https://huggingface.co/barozp/Qwen3.6-29B-REAP-Opus-Reasoning-Distill-MTP
- Build MLX 3-bit (sin MTP): https://huggingface.co/barozp/Qwen3.6-29B-REAP-Opus-Reasoning-Distill-MLX-3bit
- Build MLX 4-bit (sin MTP): https://huggingface.co/barozp/Qwen3.6-29B-REAP-Opus-Reasoning-Distill-MLX-4bit
- Build GGUF con MTP para llama.cpp: https://huggingface.co/barozp/Qwen3.6-29B-REAP-Opus-Reasoning-Distill-MTP-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante REAP de referencia: https://huggingface.co/RangerX/Qwen3.6-35B-REAP-Pruned-ratio-0.2
- Repositorio MTPLX: https://github.com/youssofal/mtplx
- Paper de referencia (arXiv): https://arxiv.org/abs/2510.13999
