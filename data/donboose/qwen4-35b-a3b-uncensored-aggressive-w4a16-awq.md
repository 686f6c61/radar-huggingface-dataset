# donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ

## Resumen

Esta ficha describe la cuantizacion AWQ de 4 bits (W4A16) del modelo Qwen4-35B-A3B Uncensored Aggressive, un modelo MoE multimodal de 35.000 millones de parametros (con 3.000 millones activos segun la nomenclatura A3B) derivado del modelo base Qwen/Qwen4-35B-A3B. La cuantizacion ha sido realizada por el usuario donboose a partir del modelo BF16 de HauhauCS, quien aplico tecnicas de abliteracion y fine-tuning para eliminar los filtros de contenido del modelo original. El resultado es una version sin censura, con la parte de vision, la tabla n-gram y la cabeza MTP intactas.

El modelo reduce el peso de los expertos enrutados de 64,42 GB a 16,74 GB aplicando cuantizacion AWQ asimetrica (grupo 128) con `compressed-tensors`. El total del repositorio pasa de 113,65 GB en BF16 a 65,96 GB. Requiere vLLM, junto con bastante memoria de sistema (entre 45 y 72 GB segun la version de vLLM) porque la tabla n-gram permanece en RAM.

Es relevante para equipos que necesitan un MoE multimodal en un solo GPU de 48 GB sin renunciar a la ventana de contexto de 32.768 tokens, aunque con el trade-off de menor calidad frente al original BF16 y la ausencia de filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion, expertos compartidos, router, embeddings, n-gram table y cabecera MTP |
| Parametros totales | 35.000 millones (segun nombre; recuento no verificado) |
| Parametros activos | 3.000 millones (segun nombre A3B; recuento no verificado) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de vLLM de la model card) |
| Tipos de cuantizacion | AWQ 4-bit asimetrico, grupo 128, W4A16 (pesos en INT4, escalas en BF16, activaciones sin cuantizar); formato `compressed-tensors` `pack-quantized` |
| Idiomas soportados | Ingles, chino |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiqueta `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con vision (pipeline `image-text-to-text`), tabla n-gram, expertos enrutados y compartidos, y una cabecera MTP (Multi-Token Prediction) para decodificacion especulativa. Segun la model card, los expertos enrutados ocupan 16,74 GB en INT4 (originalmente 64,42 GB en BF16), la tabla n-gram 40,96 GB en BF16, la atencion, expertos compartidos, router, embeddings, cabecera de salida y normas 5,65 GB en BF16, la cabeza MTP 1,72 GB y la parte de vision 0,89 GB.

El fine-tuning de desbloqueo es obra de HauhauCS, quien segun la model card aplico abliteracion y fine-tuning usando el dataset `mlabonne/open-perfectblend` (indicado en los metadatos del repo). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base original ni sobre composicion detallada del dataset. La cuantizacion AWQ solo afecta a los expertos enrutados; el resto de componentes permanece en BF16. No consta informacion sobre RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y matematicas (medido con GSM8K y MMLU-Pro en la model card).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`, parte de vision incluida aunque no cuantizada).
- Soporte de tool calling / function calling mediante el parser `qwen4` y `qwen3_coder` en vLLM (`--enable-auto-tool-choice`).
- Soporte de razonamiento con parser `qwen4` (`--reasoning-parser`) y modo thinking desactivable en lm-evaluation-harness (los benchmarks publicados son con thinking off).
- Decodificacion especulativa mediante la cabecera MTP incluida (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`).
- Modelo sin censura (abliterado y fine-tuned por HauhauCS para eliminar rechazos de contenido).
- Prompt largo de hasta 32.768 tokens segun la configuracion de vLLM de la model card.

## Casos de uso

- Despliegue en servidor con una sola GPU de 48 GB: el modelo en AWQ 4-bit ocupa aproximadamente 40 GB de memoria GPU con `--gpu-memory-utilization 0.82`, lo que permite servir un MoE multimodal de 35B en una RTX A6000 o RTX 6000 Ada sin necesitar multi-GPU.
- Investigacion sobre modelos sin censura: la version permite estudiar el comportamiento de modelos abliterados en tareas donde los filtros de seguridad del modelo base introducen rechazos.
- Asistencia multimodal de imagen a texto: la parte de vision esta intacta en BF16 y el pipeline declarado es `image-text-to-text`, por lo que se puede usar para descripcion de imagenes, extraccion de informacion de documentos escaneados y VQA.
- Generacion de codigo con tool calling: la compatibilidad con `qwen3_coder` y `--enable-auto-tool-choice` permite integrarlo en agentes que llaman funciones y escriben codigo.
- Ajuste fino con LoRA/QLoRA sobre un modelo cuantizado: los expertos en INT4 permiten experimentar con adaptadores sobre una base compacta, aunque con la perdida de calidad asociada (KL 0,0693 frente al BF16 en wikitext-2).
- Inferencia en produccion con vLLM 0.36: la combinacion de MTP (2 tokens especulativos) y `--kv-cache-dtype fp8` permite mayor throughput sin cambiar de arquitectura.
- Razonamiento matematico en contextos de evaluacion con poca presion de VRAM: GSM8K 92,4-93,0% en modo greedy sin thinking, adecuado para validaciones internas.

## Benchmarks y rendimiento

Los siguientes datos son mediciones del autor de la cuantizacion en una RTX A6000, vLLM 0.36 dev, lm-evaluation-harness 0.4.13, thinking off, greedy, MTP off, con hasta 2048 tokens generados. La model card advierte que diferencias de ~1 punto entre las dos variantes son ruido de ejecucion y que las puntuaciones no son comparables con las de modo thinking on.

| Benchmark | AWQ + GPTQ | AWQ |
|---|---|---|
| GSM8K (5-shot, flex / strict) | 92,42% / 92,34% | 93,03% / 92,87% |
| MMLU-Pro (5-shot) | 78,16% | 78,67% |
| IFEval prompt, strict / loose | 80,04% / 84,47% | 78,93% / 83,36% |
| IFEval instruction, strict / loose | 85,97% / 89,21% | 85,25% / 88,61% |

Calidad frente al BF16 original (KL entre probabilidades y acuerdo top-1):

| Modelo | Conjunto | KL | Acuerdo top-1 | Cambio de perplejidad |
|---|---|---|---|---|
| AWQ + GPTQ | wikitext-2 | 0,0609 | 90,36% | +0,41% |
| AWQ + GPTQ | chats reservados | 0,0969 | 92,15% | -0,66% |
| AWQ | wikitext-2 | 0,0693 | 89,56% | +1,10% |
| AWQ | chats reservados | 0,1265 | 91,01% | -1,46% |

## Requisitos de hardware

- VRAM estimada: alrededor de 40 GB en una sola GPU con `--gpu-memory-utilization 0.82` y `--max-model-len 32768` (medicion de la model card). El peso de los expertos es de 16,74 GB en INT4, pero el resto (n-gram table, atencion, embeddings, MTP, vision) permanece en BF16.
- RAM de sistema: entre 45 GB (vLLM 0.36) y 72 GB (vLLM 0.35) en pico residente sumando procesos, porque la tabla n-gram se mantiene en RAM del sistema segun el comportamiento por defecto de vLLM.
- GPU recomendadas: RTX A6000 48 GB (usada en los benchmarks), RTX 6000 Ada 48 GB (usada para pruebas de `--kv-cache-dtype fp8`), cualquier GPU con 48 GB o mas con precision bfloat16.
- Cabe en GPU consumer: no se han reportado pruebas en tarjetas consumer de 24 GB. Con la configuracion actual no cabe en una RTX 4090 de 24 GB sin quantizacion adicional o multi-GPU.
- Opciones de despliegue: vLLM 0.36 dev (recomendado, con `--trust-remote-code`, parser `qwen4` y MTP) o vLLM 0.35.0 con el script `make_vllm035_view.py` que reetiqueta la arquitectura como `qwen4_exp` sin modificar pesos. No se menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no se proporcionan numeros absolutos. Si se indica que `--kv-cache-dtype fp8 --max-num-batched-tokens 8192` sobre el modelo AWQ + GPTQ en RTX 6000 Ada con vLLM 0.35 reporto hasta un 12% mas de throughput total y una KV cache mayor.
- Requiere `--trust-remote-code` por el tokenizer y encoder de chat propios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ | 35B totales / 3B activos | 32.768 tokens (config vLLM) | AWQ 4-bit W4A16 | apache-2.0-with-hauhaucs-attribution | HF (57 descargas, 2 likes) |
| donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ | 35B / 3B | 32.768 tokens | AWQ + GPTQ 4-bit | apache-2.0-with-hauhaucs-attribution | HF (recomendado por el cuantizador: menor KL, mayor acuerdo top-1) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B / 3B | no disponible | BF16 | misma licencia | HF (modelo fuente) |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 | no disponible | HF (modelo base original) |

## Limitaciones y advertencias

- Es un modelo sin censura: la model card advierte explicitamente que el usuario debe anadir sus propios mecanismos de seguridad donde los necesite. No se proporcionan datos de la evaluacion de rechazos (la model card menciona el envio de 100 comportamientos daninos de JailbreakBench, pero el texto aparece cortado).
- La cuantizacion introduce perdida de calidad en los expertos enrutados: KL de 0,0693 en wikitext-2 y acuerdo top-1 del 89,56% frente al BF16 original. El propio cuantizador recomienda la variante AWQ + GPTQ para la mayoria de usos (KL 0,0609, acuerdo 90,36%).
- Los benchmarks publicados son con thinking off y no son comparables con resultados en modo thinking on.
- La evaluacion de calidad mide solo el error de los pesos 4-bit en transformers; no prueba los kernels de cuantizacion de vLLM, la cabecera MTP ni la entrada de imagenes.
- El contexto maximo de la configuracion documentada es de 32.768 tokens; se desconoce el contexto nativo del modelo base.
- Idiomas limitados a ingles y chino.
- La licencia incluye requisitos de atribucion a HauhauCS; hay que revisar el archivo `LICENSE` del repo antes de uso comercial.
- Requiere `--trust-remote-code` porque el modelo incluye tokenizer y chat encoder propios, lo que implica ejecucion de codigo no auditado en el entorno de inferencia.
- El repo ocupa 66,0 GB y requiere una GPU de 48 GB mas entre 45 y 72 GB de RAM del sistema: despliegue no trivial.
- La model card no indica si el autor ha auditado seguridad, sesgos o comportamiento en produccion; los datos de descargas (57) y likes (2) son muy bajos, lo que reduce la validacion de la comunidad.

## Enlaces

- Repositorio principal: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ
- Variante AWQ + GPTQ recomendada: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ
- Modelo base (BF16, HauhauCS): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset citado: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Licencia (archivo LICENSE del repo): https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ/blob/main/LICENSE
