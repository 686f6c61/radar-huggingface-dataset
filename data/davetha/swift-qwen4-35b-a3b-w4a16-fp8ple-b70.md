# davetha/Swift-Qwen4-35B-A3B-W4A16-FP8PLE-B70

## Resumen

Swift-Qwen4-35B-A3B-W4A16-FP8PLE-B70 es una cuantización específica del modelo Swift-Qwen4-35B-A3B (desarrollado por ukisai), publicada por el usuario davetha. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, cuantizado a int4 (W4A16) para ejecutarse en una única GPU Intel Arc Pro B70 de 32 GB de VRAM.

La ficha está orientada a un caso de uso muy concreto: servir el modelo con el motor GRIMOIRE (versión v1.10.30) en hardware Intel Arc, con soporte de ventana de contexto de hasta 1M de tokens y decodificación especulativa mediante el drafter DFlash2. La cuantización combina pesos de expertos en int4 simétrico con grupo 128 (procedentes del build AutoRound de Intel), proyecciones densas en BF16 y la tabla PLE (n-gram) en FP8 E4M3 con una escala global, reduciendo el repositorio a 43,8 GB.

Es relevante para desarrolladores que necesiten desplegar un modelo MoE de gran tamaño en GPUs de consumo o estaciones de trabajo con aceleradores Intel Arc, aprovechando el formato GPTQ y el repacker de GRIMOIRE para evitar recuantización. El modelo base es de licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4, transformer con proyecciones de atención y delta-net |
| Parametros totales | 35B (según nomenclatura del modelo base; no verificado en el repo) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), según la configuración de GRIMOIRE |
| Tipos de cuantizacion | W4A16 (int4 simétrico, grupo 128) en expertos enrutados; BF16 en proyecciones densas; FP8 E4M3 en tabla PLE; formato GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, layout GPTQ (`qweight` / `scales` / `qzeros`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE, con expertos enrutados y expertos compartidos. La cuantización aplicada por davetha parte de los expertos calibrados de Intel (build AutoRound `intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound`), que son bit-idénticos a los de Qwen4-35B-A3B estándar según la model card. Las 130 proyecciones de atención y delta-net que Swift modificó respecto al modelo original se copian en BF16, al igual que el resto de componentes no expertos (atención, expertos compartidos, routers, embeddings y `lm_head`).

La tabla PLE n-gram se almacena en FP8 E4M3 con una única escala global, ocupando 19,07 GiB frente a los 38,15 GiB en BF16. El layout se reorganiza desde compressed-tensors al formato GPTQ mediante el repacker de GRIMOIRE, sin recuantización y comparando cada tensor tras el repack. No se incluye la cabeza MTP, ya que GRIMOIRE utiliza el drafter DFlash2 para decodificación especulativa. El tokenizador es el propio de Qwen4, con separación dígito a dígito.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo prosa y código (medido en la model card: 201 tok/s en prosa y 299 tok/s en código con decodificación especulativa).
- Razonamiento aritmético (verificado en los checks de la model card).
- Tool calling / function calling (verificado en los checks de la model card).
- Recuperación de información en contexto largo: needle a 73K tokens con lectura completa del prompt en 7,6 s.
- Ventana de contexto de hasta 1M de tokens según la configuración del motor.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- **Servicio de inferencia local en GPU Intel Arc**: el modelo está empaquetado para ejecutarse en una única Arc Pro B70 de 32 GB con GRIMOIRE, ofreciendo un endpoint compatible con OpenAI en el puerto 8000 y sirviendo el modelo como `qwen4-35b-a3b`. Adecuado para equipos que ya dispongan de hardware Intel Arc y quieran evitar GPUs NVIDIA.
- **Procesamiento de documentos extensos**: con 1M de tokens de contexto y verificación de needle a 73K, el modelo puede analizar contratos, informes o bases de código completas en una sola pasada, manteniendo coherencia en tareas de extracción y resumen.
- **Generación de código asistida**: el rendimiento de 299 tok/s en código y el soporte de tool calling permiten integrarlo en asistentes de programación o pipelines de CI/CD que requieran llamadas a funciones y generación rápida.
- **Agentes multi-paso**: la combinación de tool calling verificado y contexto largo facilita flujos de agente con múltiples iteraciones y memoria extensa de la conversación.
- **Atención al cliente automatizada**: conversaciones multi-turno con contexto muy largo, donde el modelo puede recordar interacciones previas y consultar documentación extensa sin truncar.
- **Prototipado e investigación en cuantización**: el repositorio sirve como referencia reproducible de un pipeline W4A16 + FP8 PLE con layout GPTQ y repacker, útil para investigadores que estudien técnicas de compresión de modelos MoE.
- **Evaluación de motores experimentales**: al estar empaquetado específicamente para GRIMOIRE v1.10.30 con DFlash2, es un caso de prueba para medir latencia y throughput de decodificación especulativa en hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta mediciones de rendimiento en una Arc Pro B70 con GRIMOIRE v1.10.30, DFlash2 y greedy decoding:

| Metrica | Valor |
|---|---|
| Throughput en prosa | 201 tok/s |
| Throughput en código | 299 tok/s |
| Lectura de prompt de 73K tokens | 7,6 s |
| Contexto configurado | 1.048.576 tokens |

## Requisitos de hardware

- **VRAM estimada**: el modelo está diseñado para caber en una única Intel Arc Pro B70 de 32 GB. El repositorio ocupa 43,8 GB en disco, pero la tabla PLE en FP8 (~19 GiB) reside en RAM del host, por lo que se necesitan aproximadamente 20 GiB de RAM libre adicionales.
- **GPU recomendadas**: Intel Arc Pro B70 (32 GB) es el objetivo declarado. No se especifican otras GPU compatibles.
- **Consumer GPU**: no se indica compatibilidad con GPUs de consumo NVIDIA o AMD; el empaquetado es específico para el motor GRIMOIRE y el backend XPU de Intel.
- **Opciones de despliegue**: GRIMOIRE v1.10.30 (imagen `grimoire-b70:v1.10.30`), con servidor compatible con OpenAI en el puerto 8000. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 201 tok/s en prosa y 299 tok/s en código en una sola Arc Pro B70 con decodificación especulativa DFlash2 y greedy decoding.
- **Requisitos adicionales**: nodos `/dev/dri/card*` y `/dev/dri/renderD128` del dispositivo Intel (`vendor 0x8086`), `shm-size=128m` y variables de entorno específicas de GRIMOIRE (`GRIMOIRE_QWEN4=1`, `GRIMOIRE_QWEN4_MODE=one`, `GRIMOIRE_QWEN4_GROUP=128`, `GRIMOIRE_QWEN4_PLE_RAM=0`, `XEN_PLE_DIR`, `UR_L0_USM_RESIDENT=0x001`, `ZE_AFFINITY_MASK=0`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-W4A16-FP8PLE-B70 (este) | 35B totales / 3B activos | 1M (config. GRIMOIRE) | W4A16 + FP8 PLE, GPTQ | Apache 2.0 | Hugging Face, motor GRIMOIRE |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 (presumible) | Apache 2.0 | Hugging Face |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B totales / 3B activos | no disponible | W4A16 + BF16 PLE, AutoRound | no disponible | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Calidad no medida frente a BF16**: la model card indica explícitamente que la calidad no se ha medido contra el modelo en BF16 más allá de los checks básicos (aritmética, tool call y needle).
- **Lectura de prompt con precisión reducida**: GRIMOIRE lee los prompts con expertos W4A8 y proyecciones densas W8A8 por diseño, mientras que la decodificación usa los pesos W4A16; esto puede introducir diferencias respecto a la inferencia en BF16.
- **Motor experimental**: GRIMOIRE es un motor experimental y las cifras proceden de una única máquina con la tabla PLE en RAM del host.
- **Dependencia de hardware específico**: el empaquetado está pensado para Intel Arc Pro B70 y el backend XPU; no hay garantía de funcionamiento en otras GPU o motores.
- **Cabeza MTP ausente**: no se incluye la cabeza MTP, por lo que la decodificación especulativa depende de un drafter externo (DFlash2).
- **Idiomas no especificados**: no se detallan los idiomas soportados, lo que limita la evaluación de cobertura multilingüe.
- **Sesgos y alucinaciones**: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes derivados (expertos AutoRound de Intel) antes de producción.
- **Recuento de parámetros sin verificar**: el tamaño de 35B/3B proviene de la nomenclatura del modelo base; el repositorio no verifica el recuento de parámetros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-W4A16-FP8PLE-B70
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Expertos AutoRound de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor GRIMOIRE: https://github.com/doopeworld/GRIMOIRE
- Comunidad Launch80 (Discord): https://discord.gg/launch80
