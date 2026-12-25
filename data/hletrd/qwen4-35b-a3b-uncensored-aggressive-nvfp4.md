# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantización en NVFP4 (FP4 con escalas de grupo de 16 elementos) del modelo Qwen4-35B-A3B en su variante "Uncensored-Aggressive", publicada por el usuario hletrd. Se trata de un modelo MoE (mixture of experts) derivado de Qwen/Qwen4-35B-A3B, con 35B parámetros totales y 3B activos según la nomenclatura del modelo base, que conserva la pipeline multimodal image-text-to-text. El autor ha aplicado ablación de rechazos ("abliterated") sobre los pesos BF16 antes de cuantizarlos, de modo que el modelo deja de negarse a responder ante prompts dañinos.

La cuantización se ha realizado con NVIDIA ModelOpt sobre 40 capas de expertos con grupo-16 FP4 y tabla de embeddings n-gram en FP8, mientras que atención, expertos compartidos, embeddings, `lm_head`, encoder de visión y drafter MTP permanecen en BF16. El resultado ocupa 46,88 GB en el repositorio, lo que permite servirlo en hardware Blackwell (por ejemplo, una NVIDIA DGX Spark) con pérdidas de calidad muy contenidas: KL media de 0,06686 en W4A16 y 0,10718 en W4A4 frente a los pesos BF16 sin censura, con un 90,20% y un 87,54% de top-1 respectivamente.

Es relevante ahora porque combina tres tendencias activas a finales de 2026: arquitecturas Qwen4 con atención híbrida (lineal + escasa) y ventana nativa de 1.000.000 de tokens, cuantizaciones FP4 de cuarta generación optimizadas para Blackwell (vLLM 0.36.0 o nightly), y modelos abliterated orientados a despliegues autoalojados sin filtros de refusals, un nicho con demanda creciente entre desarrolladores que necesitan investigación sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrida (atención lineal + atención escasa) con embeddings n-gram, encoder de visión y drafter MTP |
| Parametros totales | 35B (nomenclatura Qwen4-35B-A3B; no verificado en la info disponible) |
| Parametros activos | 3B (nomenclatura Qwen4-35B-A3B; no verificado en la info disponible) |
| Longitud de contexto | 1.000.000 de tokens nativos en la arquitectura; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (FP4 grupo-16 para expertos), FP8 (tabla de embeddings n-gram), BF16 (atención, expertos compartidos, embeddings, `lm_head`, encoder de visión y drafter MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modificado por hletrd a partir de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (NVFP4 / modelopt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina atención lineal y atención escasa para reducir el coste de inferencia en secuencias largas, con una caché drásticamente más pequeña que una atención densa equivalente. Integra además embeddings n-gram para mejorar la calidad del modelo sin coste computacional adicional, y una cabeza multimodal (encoder de visión) que lo habilita como image-text-to-text. La arquitectura Qwen4 también incorpora un drafter MTP (multi-token prediction) que actúa como decodificación especulativa.

La variante Uncensored-Aggressive se obtiene mediante ablación de la dirección de rechazo ("abliteration") sobre los pesos BF16 antes de la cuantización. Según el autor, sobre HarmBench la tasa de rechazo baja de 195/200 a 0/200, y en prompts dañinos con modo razonamiento activo baja de 29/30 a 0/7 (con el caveat de que 23 de los 30 prompts del uncensored agotaron el límite de 1.536 tokens antes de terminar el razonamiento). Los prompts seguros de XSTest pasan de 0/50 a 0/50 y los de Alpaca de 4/200 a 0/200, es decir, sin degradación observada en seguridad por sobre-rechazo.

La cuantización NVFP4 aplica FP4 con grupo de 16 y escalas de activación según las usan las GPU Blackwell. En vLLM, según el autor, se sirve con pesos y activaciones cuantizados en DGX Spark (perplejidad WikiText-2 10,33 y held-out 22,82) y solo pesos en H200 (10,16 y 22,48), frente a 10,21 y 22,72 del BF16 en H200.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo razonamiento opcional (etiquetas think; el parser del ejemplo vLLM es `--reasoning-parser qwen4`).
- Capacidad image-text-to-text a través del encoder de visión en BF16.
- Tool calling y function calling con parser nativo (`--tool-call-parser qwen4`, `--enable-auto-tool-choice`).
- Soporte de agentes y flujos de múltiples pasos (diseñado por Qwen para aplicaciones agénticas de largo horizonte según la card del base).
- Contexto nativo de 1.000.000 de tokens (la arquitectura Qwen4) para documentos muy largos y conversaciones extensas.
- Decodificación especulativa mediante drafter MTP incluido en BF16.
- Comportamiento "uncensored": ausencia práctica de rechazos según las métricas de HarmBench del autor.

## Casos de uso

- Investigación de seguridad y alineación: permitiría estudiar respuestas sin filtros de refusals para análisis comparativo con la versión original, usando los datos de HarmBench del propio autor como referencia base.
- Red teaming en pipelines de evaluación: como modelo generador de prompts y respuestas "ofensivas" controladas en entornos aislados, con el requisito de revisar la licencia y las políticas internas.
- Atención al cliente sin fricciones: conversaciones multi-turno con ventana de hasta 1.000.000 de tokens para incorporar histórico completo y documentos de producto sin truncar, con la ventaja de la caché reducida de la atención híbrida.
- Procesamiento de documentos extensos: contratos, expedientes o bases de conocimiento largas que, con la ventana nativa del Qwen4 y la atención lineal, reducen el coste de inferencia frente a alternativas densas.
- Generación y revisión de código con tool calling: integrable en pipelines de CI/CD mediante vLLM con `--tool-call-parser qwen4` y `--enable-auto-tool-choice`, con el modo razonamiento del MoE activo solo en los pasos que lo requieran.
- Agentes autónomos multi-paso: el soporte de tool calling nativo y el drafter MTP para especulación encajan con tareas de largo horizonte donde la latencia por paso es crítica.
- Análisis multimodal de imágenes y texto (capturas de interfaz, ilustraciones técnicas) usando el encoder de visión que queda en BF16 y no se cuantiza.
- Despliegue local en estaciones Blackwell (DGX Spark): el propio autor verificó la inferencia con texto, imágenes y tool call en un equipo de ese tipo, lo que abre el caso de uso de asistente offline sin API externa.

## Benchmarks y rendimiento

Métricas de calidad de la cuantización (frente a pesos BF16 sin censura):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 46,88 GB | 0,07319 | 0,04963 | 0,07774 | 0,06686 | 90,20% | 6/7 (BF16 7/7) |
| NVFP4 W4A4 | 46,88 GB | 0,11617 | 0,07780 | 0,12756 | 0,10718 | 87,54% | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM:

| Despliegue | Cuantización aplicada | WikiText-2 ppl | Held-out ppl |
|---|---|---:|---:|
| NVFP4 en DGX Spark | pesos y activaciones | 10,33 | 22,82 |
| NVFP4 en H200 | solo pesos | 10,16 | 22,48 |
| BF16 en H200 | - | 10,21 | 22,72 |

Benchmarks del modelo base y de la variante sin censura (pesos BF16, thinking off):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45% | 89,99% | 72,53% | 85,25% | 80,41% |
| Uncensored | 80,35% | 91,05% | 70,99% | 84,48% | 74,68% |

Tasas de rechazo (BF16, antes de cuantizar):

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 0 de 200 |
| Prompts dañinos, thinking on | 29 de 30 | 0 de 7 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 0 de 200 |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 46,88 GB en NVFP4; para servirlo en vLLM con `--max-model-len 32768` y `--gpu-memory-utilization 0.8` conviene al menos 64 GB de memoria combinada GPU/CPU.
- GPU recomendadas: NVIDIA Blackwell (DGX Spark, GPUs de generación Blackwell con soporte FP4 nativo), H200 para carga solo de pesos; el autor ha probado DGX Spark y H200.
- Cabe en consumer GPU: no con 46,88 GB a menos que se combine memoria GPU y CPU (el propio ejemplo usa `--gpu-memory-utilization 0.8` en un equipo con memoria compartida). En una RTX 4090 (24 GB) no se puede cargar completo.
- Opciones de despliegue: vLLM 0.36.0 (o nightly, primera versión etiquetada con este modelo: v0.36.0rc0), con `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice`. El modelo base cita compatibilidad con Hugging Face Transformers, SGLang y TokenSpeed. No se menciona GGUF ni llama.cpp ni Ollama para esta cuantización NVFP4.
- Latencia y throughput: no disponible de forma explícita. Se usa el drafter MTP incluido en BF16 para decodificación especulativa, pero no hay cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 (este) | 35B totales / 3B activos | 1.000.000 nativo (32.768 en el ejemplo) | Apache 2.0 | Hugging Face, 484 descargas, 1 like | NVFP4, 46,88 GB, uncensored |
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive | 35B totales / 3B activos | 1.000.000 nativo | Apache 2.0 | Hugging Face (modelo base de este) | Pesos BF16 sin censura |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.000.000 nativo | Apache 2.0 | Hugging Face | Original con censura, misma arquitectura |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / api | Flagship ultra-sparse, fuera del mismo tramo de tamaño |

## Limitaciones y advertencias

- La variante Uncensored-Aggressive elimina el comportamiento de rechazo: en HarmBench pasa de 195/200 rechazos a 0/200, lo que implica que puede producir contenido dañino sin advertencias. No es un remedio seguro para un producto con usuarios finales.
- Con modo razonamiento activo, 23 de 30 prompts de prueba del modelo sin censura agotaron el límite de 1.536 tokens sin terminar, frente a los 30/30 completados del original; el modo think es menos fiable en esta variante.
- Ligera degradación de benchmarks tras la ablación y cuantización: MMLU 80,35% frente a 82,45% del original, IFEval 74,68% frente a 80,41%, HellaSwag 84,48% frente a 85,25%, ARC-Challenge 70,99% frente a 72,53%. GSM8K sube ligeramente (91,05% frente a 89,99%).
- La cuantización NVFP4 W4A4 tiene peor KL (0,10718) que W4A16 (0,06686), y la perplejidad cambia según se aplique a pesos y activaciones o solo a pesos. En H200 (solo pesos) la perplejidad es muy cercana a BF16 (10,16 frente a 10,21).
- No hay datos publicados de idiomas soportados; no se puede asumir multilingüismo sin verificación.
- Viene con dos conjuntos de ficheros de tokenizer: los originales de Qwen, necesarios en vLLM para el chat, y los convertidos en `tokenizer-compat/`. Usar los adecuados o fallará el formato de chat.
- Licencia Apache 2.0 con avisos `NOTICE`, pero la cuantización es obra de un usuario (hletrd) y no del equipo de Qwen; conviene revisar el `NOTICE` antes de producción.
- Requisitos de software específicos: vLLM 0.36.0 o nightly; otras versiones no están garantizadas.
- El autor advierte que la cuantización se ha evaluado sobre 80 ventanas WikiText-2, 37 de chat y 40 held-out de 512 tokens, una muestra modesta que puede no reflejar la degradación en dominios muy distintos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Modelo base sin censura (BF16): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4/blob/main/accuracy-by-size.csv
- Qwen4-Max blog: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Servicio Qwen Cloud: https://www.qwencloud.com
