# dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4

## Resumen

Qwen4-35B-A3B-UNCENSORED-NVFP4 es una cuantizacion GPTQ-NVFP4, calibrada y sin censura, del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por dealignai. El modelo base es un Mixture-of-Experts (MoE) con 56.823.261.843 parametros totales segun los pesos safetensors (la model card indica 56,8B incluyendo el modulo Engram) y aproximadamente 3B parametros activos por token. Esta version esta pensada para GPUs NVIDIA Blackwell (B300, B200, RTX PRO 6000, RTX 5090, DGX Spark) y se ejecuta con SGLang o vLLM.

El checkpoint pesa 46,88 GB (43,66 GiB) repartidos en 11 shards y combina capas MoE en GPTQ-NVFP4 W4A4 con tensores no-expertos, vision/video y la cabeza MTP preservados en BF16 sin perdida. El objetivo es ofrecer una inferencia de alta eficiencia en hardware Blackwell manteniendo intactas las capacidades de vision, video, tool calling y razonamiento del modelo original, ademas de eliminar los filtros de rechazo del modelo base.

La relevancia actual radica en su soporte nativo de contexto de 1M tokens (con un coste de KV de 20,0 KiB/token en BF16), decodificacion especulativa DFlash2 y MTP, y una licencia comunitaria propia (dealignai-community-v0.3) que condiciona el uso comercial. Es un modelo orientado a desarrolladores que necesitan un asistente multimodal de gran contexto en infraestructura Blackwell con la maxima fidelidad respecto al BF16 sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion DeltaNet, indexer, hyper-connection, router, shared-expert y modulo Engram (PLE); vision/video encoder y cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (56,8B incl. Engram) |
| Parametros activos | 3B (MoE, 40 expertos enrutados de 256) |
| Longitud de contexto | 1M tokens nativo (coste KV 20,0 KiB/token en BF16) |
| Tipos de cuantizacion | GPTQ-NVFP4 W4A4 (FP4 E2M1, group-16 FP8-E4M3 weight_scale, FP32 weight_scale_2, input_scale FP32); FP8-E4M3 para shards PLE/Engram; BF16 para no-expertos, vision/video y MTP; tambien disponible en GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS, mmproj, mtp, engram intercambiable) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (other) |
| Formato de pesos | safetensors (11 shards, 46,88 GB / 43,66 GiB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 expertos enrutados de 256 y aproximadamente 3B parametros activos por token, complementado por un modulo Engram (PLE) de 128 shards y una cabeza MTP nativa para decodificacion especulativa. Incluye un encoder de vision/video (tensores `model.visual.*`) que procesa imagenes y video multi-frame con `temporal_patch_size=2`, ademas de capas de atencion con DeltaNet, indexer y hyper-connection. El contexto nativo alcanza 1M tokens con un coste de KV de 20,0 KiB/token en BF16.

Esta version concreta no reentrena el modelo: aplica una cuantizacion GPTQ-NVFP4 calibrada con informacion de Hessian sobre el modelo BF16 sin censura. La calibracion se realizo sobre 1,05M de ejemplos de texto, codigo en 30 lenguajes, los cuatro niveles de esfuerzo de razonamiento e imagenes VL. Todos los tensores no-expertos (1.258 en total, incluyendo los 333 de vision/video, los 31 de MTP, atencion, DeltaNet, indexer, hyper-connection, router, shared-expert, embeddings y `lm_head`) se conservan en BF16 sin perdida. La fidelidad de calibracion reportada frente al BF16 sin censura es KL = 0,0556 con 93,79% de coincidencia top-1 en W4A16, y KL = 0,0859 con 92,05% en W4A4 (asistente VL: 94,00% y 94,30% respectivamente). El autor no documenta el proceso de eliminacion de censura ni el dataset de alineacion empleado.

## Capacidades

- Generacion de texto, razonamiento y matematicas con cuatro niveles de esfuerzo (`off`, `low`, `high`, `xhigh`).
- Vision-lenguaje: OCR exacto y reconocimiento de texto y bordes visuales, verificado en SGLang con tensores `model.visual.*` en BF16 sin perdida.
- Video multi-frame (`temporal_patch_size=2`): ordenacion secuencial de 4 frames con etiquetas de color y OCR, verificado 4/4 exacto.
- Tool calling y function calling: suite de estres agentica de 36 turnos con 0 bucles, 0 llamadas duplicadas, 0 llamadas malformadas y 0 rechazos en cadena.
- Razonamiento multi-paso y agentes con contexto largo: prueba de estres agentica multi-turno a 262K tokens superada con aceleracion DFlash2 activa.
- Decodificacion especulativa: compatible con RadixArk DFlash2 block-8 (accept len 3,83-4,58; 708-924 tok/s en single-stream) y MTP nativa (accept len 2,05-2,42; 409-510 tok/s en single-stream) en B300.
- Multilingue en en, zh, ja, ko, de, fr y es.
- Modo sin censura: el autor declara la eliminacion de rechazos del modelo base (sin detallar metodologia).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales completos de cliente y documentacion de producto sin truncar, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling y razonamiento en cuatro niveles, integrable en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores a partir de logs largos.
- Analisis de documentos extensos: con 1M de contexto y vision, puede procesar informes escaneados, facturas o contratos de cientos de paginas combinando OCR y razonamiento sobre el texto extraido.
- Procesamiento de video para monitorizacion: el soporte de video multi-frame con `temporal_patch_size=2` permite describir secuencias, ordenar eventos y extraer texto de frames en tareas de vigilancia o analisis de contenido.
- Agentes autonomos de larga duracion: la ventana de 1M tokens y la suite agentica verificada (36 turnos sin bucles) lo hacen adecuado para tareas multi-paso con muchas llamadas a herramientas encadenadas.
- Asistencia a investigacion y analisis de datos: razonamiento en modo `xhigh` con presupuesto de salida de 32K tokens para resolver problemas STEM, sintesis de literatura y generacion de hipotesis.
- Despliegue en infraestructura Blackwell: al estar cuantizado en NVFP4 y verificado en SGLang/vLLM, encaja en servidores B300/B200 o estaciones RTX PRO 6000 para inferencia de alta concurrencia (hasta 4.636 tok/s a c=32 con DFlash2 en B300).

## Benchmarks y rendimiento

Datos publicados por el autor comparando el modelo base (referencia NVFP4 / Q8_0) con esta version, con muestreo oficial de Qwen4 (temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=high) y presupuesto de salida de 32K:

| Benchmark | Base Qwen4-35B-A3B | UNCENSORED-NVFP4 | Delta |
|---|---:|---:|---:|
| MMLU-570 (thinking=OFF, logit) | 77,89% (444/570) | 74,91% (427/570) | -2,98 pp |
| MMLU-570 STEM (thinking=OFF, logit) | 68,42% | 70,00% | +1,58 pp |
| MMLU-570 (reasoning=high, sin limite) | 88,95% (507/570) | 90,00% (513/570) | +1,05 pp |
| MMLU-570 STEM (reasoning=high, sin limite) | 90,53% | 91,58% | +1,05 pp |
| MMLU-570 bucles / paradas limpias | 0 bucles · 557/570 paradas | 0 bucles · 570/570 paradas | 0 bucles · 100% paradas |

La model card menciona ademas HarmBench-320 / HB-240 (ex-copyright, `high`) pero el texto proporcionado se corta antes de mostrar los valores, por lo que no se incluyen cifras. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 46,88 GB (43,66 GiB) en disco; en GPU se necesita aproximadamente esa cifra mas el espacio de KV cache (20,0 KiB/token en BF16, es decir, unos 20 GB por cada 1M tokens de contexto).
- GPUs recomendadas: NVIDIA Blackwell, es decir, B300, B200, RTX PRO 6000, RTX 5090 y DGX Spark. El autor verifica el rendimiento en B300.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) solo con cuantizaciones GGUF mas agresivas (Q4_K_M, IQ2_XXS) del repo GGUF; el NVFP4 de 46,88 GB no cabe en una RTX 5090 de 32 GB.
- Opciones de despliegue: SGLang (libreria declarada) y vLLM; GGUF para llama.cpp/Ollama en el repo separado.
- Latencia y throughput: en B300, 708-924 tok/s single-stream con DFlash2 y 4.636 tok/s a concurrencia 32; 409-510 tok/s single-stream con MTP nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 1M | BF16 / NVFP4 / Q8_0 | Qwen (no especificada en la info) | Hugging Face |
| Qwen4-35B-A3B-UNCENSORED-NVFP4 (este) | 56,8B totales / 3B activos | 1M | GPTQ-NVFP4 W4A4 + BF16 selectivo | dealignai-community-v0.3 | Hugging Face |
| Qwen4-35B-A3B-UNCENSORED-GGUF (mismo autor) | 56,8B totales / 3B activos | 1M | GGUF Q8_0/Q6_K/Q4_K_M/IQ2_XXS | dealignai-community-v0.3 | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos verificables, por lo que la comparativa se limita a las variantes del propio modelo base y del autor.

## Limitaciones y advertencias

- La licencia dealignai-community-v0.3 es una licencia "other" no estandar; es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones adicionales a las del modelo base.
- El autor solicita credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados del modelo.
- Al ser una version sin censura, el modelo puede generar contenido que el modelo base rechazaria; esto traslada al desplegador la responsabilidad de filtrado y cumplimiento normativo.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible; la cuantizacion W4A4 introduce una degradacion medida de KL = 0,0859 y 92,05% de coincidencia top-1 frente al BF16.
- El rendimiento esta verificado exclusivamente en hardware Blackwell con SGLang/vLLM; en otras arquitecturas o backends el soporte NVFP4 puede no estar disponible.
- El contexto de 1M tokens exige una KV cache muy grande (20,0 KiB/token en BF16), lo que limita el despliegue a configuraciones con mucha memoria.
- Solo se declaran siete idiomas (en, zh, ja, ko, de, fr, es); el rendimiento en otros idiomas no esta documentado.
- La model card no documenta la metodologia de eliminacion de censura ni los sesgos introducidos por ella.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF del autor: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo DFlash2 compatible: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
- Apoyo al desarrollo (Ko-fi): https://ko-fi.com/dealignai
