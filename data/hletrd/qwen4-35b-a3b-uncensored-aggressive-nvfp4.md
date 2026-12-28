# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 es una cuantización en NVFP4 (formato FP4 de NVIDIA, generada con ModelOpt) del modelo Qwen4-35B-A3B en su variante "Uncensored-Aggressive", un fine-tuning abliterado del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario hletrd en Hugging Face y ocupa 46,9 GB de repositorio. Su pipeline es image-text-to-text, por lo que conserva la torre de visión del modelo original y es capaz de procesar texto e imágenes.

El modelo base Qwen4-35B-A3B pertenece a la serie abierta Qwen4 de Qwen y emplea una arquitectura híbrida de atención lineal y atención dispersa (sparse attention), combinada con n-gram embeddings y una ventana de contexto nativa de 1.000.000 de tokens. Es un modelo MoE con 35B de parámetros totales y 3B activos (el sufijo A3B), optimizado para inferencia eficiente en despliegue local y autoalojado. La variante Uncensored-Aggressive elimina los rechazos mediante ablación, reduciendo las respuestas de rechazo en HarmBench de 195 de 200 a 0 de 200.

La relevancia de esta ficha concreta reside en la cuantización: los expertos de las 40 capas se almacenan en FP4 con grupos de 16 y escalas de activación compatibles con GPU Blackwell, mientras que la tabla de n-gram embeddings queda en FP8 y la atención, expertos compartidos, embeddings, `lm_head`, el codificador de visión y el drafter MTP permanecen en BF16. Publicada el 8 de diciembre de 2026 y actualizada el 28 de diciembre de 2026, con 596 descargas, es una opción reciente para desplegar un modelo MoE de 35B en hardware de gama alta o en DGX Spark con baja pérdida de precisión (KL medio de 0,06686 en W4A16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal y sparse attention) con n-gram embeddings y drafter MTP |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 1.000.000 de tokens nativa en el modelo base; el quickstart con vLLM recomienda `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), FP8 en n-gram embeddings, BF16 en el resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos (MoE) con 40 capas, 35B de parámetros totales y 3B activos. El modelo base Qwen4-35B-A3B combina atención lineal con sparse attention para reducir el coste de secuencias largas, por lo que el KV cache crece de forma muy contenida: según la model card del cuantizado, el cache para un contexto de 32K ocupa unos 0,8 GB. Se complementa con n-gram embeddings para mejorar la calidad sin incrementar el coste de cálculo ni la memoria de acelerador, y con un drafter MTP (multi-token prediction).

La variante Uncensored-Aggressive se obtiene mediante ablación del modelo original, lo que elimina los mecanismos de rechazo. La cuantización NVFP4 se realizó con ModelOpt: los expertos de las 40 capas usan FP4 con grupos de 16 y escalas de activación que aplican las GPU Blackwell; la tabla de n-gram embeddings pasa a FP8; el resto se mantiene en BF16. El tamaño en disco de los pesos es de 46,88 GB (26,4 GB en GPU según la model card, porque la tabla de n-gram embeddings de 20,5 GB se aloja en memoria de host en vLLM). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si hubo RLHF o DPO en el modelo base o en el fine-tuning de ablación.

## Capacidades

- Generación de texto multilingüe (idiomas concretos no disponibles).
- Comprensión de imágenes y texto (pipeline image-text-to-text, conserva el codificador de visión en BF16).
- Razonamiento de múltiples pasos y modo de pensamiento, compatible con el parser de razonamiento qwen4 en vLLM.
- Tool calling y function calling, con soporte de `--enable-auto-tool-choice` y parser `qwen4` en vLLM.
- Uso como agente en aplicaciones de horizonte largo, hasta un contexto nativo de 1.000.000 de tokens.
- Decodificación especulativa mediante el drafter MTP incluido.
- Respuestas sin rechazo sistemático: 0 de 200 de rechazos en HarmBench, 0 de 50 en XSTest (prompts seguros) y 0 de 200 en Alpaca (prompts seguros), frente a 195 de 200, 0 de 50 y 4 de 200 del original respectivamente.
- Ejecución del modelo con el modo de razonamiento activado puede no finalizar en algunos prompts: con el modo de pensamiento activado, el modelo uncensored completó 7 de 30 prompts; los otros 23 alcanzaron el límite de 1.536 tokens, mientras que el original completó los 30.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto nativo de hasta 1.000.000 de tokens, aunque el quickstart de vLLM recomienda limitarlo a 32K con `--max-model-len 32768`. Adecuado en despliegues en vLLM con los parsers de herramientas y razonamiento de qwen4.
- Asistente de análisis de documentos extensos: al soportar un contexto de 1.000.000 de tokens y atención lineal, es adecuado para resumir, buscar y razonar sobre documentos largos, reduciendo el coste de memoria del cache frente a un transformer de atención completa.
- Extracción y clasificación multimodal: al conservar la torre de visión en BF16, puede procesar pares de texto e imágenes (etiquetas, tickets, capturas de pantalla) en pipelines de automatización documental.
- Agente con uso de herramientas en entornos de desarrollo: el soporte de function calling y el parser `qwen4` de vLLM permiten integrarlo en flujos de agentes que llamen a herramientas externas, con el modo de pensamiento para tareas de varios pasos.
- Investigación y pruebas de alineación: al estar abliterado, es un modelo útil para estudiar comportamiento sin refusals, comparar tasas de rechazo (HarmBench, XSTest, Alpaca) o evaluar sesgos sin el filtro del modelo original.
- Generación de contenido sin filtros editoriales: para aplicaciones creativas o de ficción que requieren escenas o temáticas que el modelo original rechaza, con la advertencia de que también se eliminan las salvaguardas de seguridad.
- Despliegue en una sola DGX Spark: la model card indica que texto, imagen y una llamada a herramienta funcionan en una DGX Spark con el comando de vLLM recomendado, lo que facilita prototipos locales con GPU de memoria unificada.
- Servicio de chat de baja latencia: al ser un MoE de 3B de parámetros activos, el coste de cómputo por token es bajo comparado con un modelo denso de 35B, lo que favorece despliegues con mucho tráfico.

## Benchmarks y rendimiento

Los benchmarks de la model card se midieron en los pesos BF16, con el modo de pensamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45% | 96,21% | 72,53% | 85,25% | 80,41% |
| Uncensored | 80,35% | 94,92% | 70,99% | 84,48% | 74,68% |

Precisión de la cuantización frente a la referencia uncensored BF16 (ventanas de 512 tokens: 80 de WikiText-2, 37 de chat y 40 held-out):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 (W4A16) | 46,88 GB | 0,07319 | 0,04963 | 0,07774 | 0,06686 | 90,20% |
| NVFP4 (W4A4) | 46,88 GB | 0,11617 | 0,07780 | 0,12756 | 0,10718 | 87,54% |

Perplejidad servida en vLLM:

| Despliegue | Redondeo | WikiText-2 | Held-out |
|---|---|---:|---:|
| NVFP4, DGX Spark | pesos y activaciones | 10,33 | 22,82 |
| NVFP4, H200 | solo pesos | 10,16 | 22,48 |
| BF16, H200 | - | 10,21 | 22,72 |

Tasas de rechazo (medidas en BF16, antes de cuantizar):

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 0 de 200 |
| Prompts dañinos, thinking on | 29 de 30 | 0 de 7 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 0 de 200 |

## Requisitos de hardware

- VRAM estimada: 26,4 GB en GPU para los pesos; 0,8 GB de cache para un contexto de 32K; la tabla de n-gram embeddings de 20,5 GB se mantiene en memoria de host en vLLM; con los buffers de vLLM, la model card recomienda planificar para una GPU de 48 GB.
- GPU recomendadas: H200 (probado en la model card), DGX Spark (probado con texto, imagen y tool call), GPU Blackwell para aprovechar las escalas de activación NVFP4.
- GPU de consumo: no cabe en GPU de consumo típicas (la tabla de n-gram embeddings y los pesos superan los 32 GB combinados de los modelos de gama más alta; la model card recomienda una GPU de 48 GB). No se especifica compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: vLLM v0.36.0rc0 o superior, o build nightly; la model card menciona compatibilidad del modelo base con Transformers, SGLang, TokenSpeed y vLLM. No se indica soporte de llama.cpp ni Ollama.
- Comando de referencia: `vllm serve hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 --trust-remote-code --max-model-len 32768 --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice --gpu-memory-utilization 0.8` (la última opción reserva memoria compartida para CPU y debe omitirse en una GPU dedicada).
- Latencia y throughput: no disponible más allá de la indicación de que texto, imagen y una llamada a herramienta se ejecutaron en una única DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4 | 35B totales / 3B activos | 1.000.000 nativos, 32K en el quickstart | Apache 2.0 | NVFP4, FP8 (n-gram), BF16 | Hugging Face, 596 descargas |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B / 3B | 1.000.000 nativos | Apache 2.0 (según base) | BF16 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | 1.000.000 nativos | Apache 2.0 | BF16 y otras | Hugging Face y Qwen Cloud (API `qwen4-35b-a3b`) |

En precisión, el uncensored pierde unos 2,1 puntos en MMLU, 1,3 en GSM8K, 1,5 en ARC-Challenge, 0,8 en HellaSwag y 5,7 en IFEval respecto al original (medido en BF16). La cuantización NVFP4 W4A16 mantiene un Top-1 del 90,20% y un KL medio de 0,06686 frente a la referencia BF16.

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos específicos en la información disponible, pero la ablación elimina los mecanismos de rechazo, lo que previsiblemente amplía la exposición a contenido sesgado o dañino.
- Riesgo de alucinación: no hay datos medidos de alucinación; el descenso de IFEval (de 80,41% a 74,68%) sugiere una menor adherencia a instrucciones en el modelo uncensored respecto al original.
- Limitaciones de contexto: la ventana nativa es de 1.000.000 de tokens, pero el despliegue recomendado en vLLM limita a 32K; usar un contexto mayor requiere más cache. El modelo base soporta texto e imagen, pero no se documentan capacidades de audio.
- Idioma: los idiomas soportados no están disponibles; no se ha verificado el rendimiento del modelo en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo está modificado por hletrd desde Qwen/Qwen4-35B-A3B; conviene revisar los archivos `LICENSE` y `NOTICE` incluidos. Al ser un derivado, debe atribuirse la autoría original.
- Seguridad en producción: al estar abliterado, no debe usarse como asistente general sin filtros externos; la model card documenta un caso de respuesta que la comprobación por palabras clave marcó como dañina y resultó conforme al revisarla. Las respuestas sin refusals pueden incumplir políticas de contenido de plataformas, normativa sectorial o términos de servicio de clientes.
- Modo de pensamiento: con thinking activado, 23 de 30 prompts no completaron la generación al alcanzar el límite de 1.536 tokens, lo que puede causar demoras o truncamientos en producción.
- Requisitos de software: requiere vLLM v0.36.0rc0 o una build nightly; los shards 7 a 11 fueron reemplazados el 24 de diciembre de 2026, y los ficheros de tokenizer de Qwen se añadieron en esa misma fecha, por lo que descargas anteriores deben renovarse.
- Dependencias de hardware: el formato NVFP4 con escalas de activación está pensado para GPU Blackwell; en otras arquitecturas el rendimiento de la cuantización puede diferir.

## Enlaces

- Modelo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4
- Variante BF16 sin cuantizar: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación de benchmarks de la cuantización: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4/blob/main/BENCHMARKS.md
- Datos por tamaño: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-NVFP4/blob/main/accuracy-by-size.csv
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- API Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
