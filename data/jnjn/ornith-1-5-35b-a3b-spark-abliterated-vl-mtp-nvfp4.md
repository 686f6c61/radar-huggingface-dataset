# jnjn/Ornith-1.5-35B-A3B-Spark-Abliterated-VL-MTP-NVFP4

## Resumen

Ornith-1.5-35B-A3B-Spark-Abliterated-VL-MTP-NVFP4 es una fusión (merge) de pesos publicada por el usuario jnjn sobre la familia Ornith 1.5 de ornith-ai, un modelo MoE multimodal de 35.951.822.704 parámetros totales con arquitectura declarada Qwen3_5MoeForConditionalGeneration. El resultado combina tres linajes: el núcleo lingüístico "abliterated" de pottokao (variante sin rechazos), la torre de visión y el módulo MTP (multi-token prediction) del modelo original de ornith-ai, y un draft DFlash para decodificación especulativa. Todo empaquetado en NVFP4 (4 bits) para ejecutarse en una DGX Spark u otras máquinas Blackwell con unos 44 GB de VRAM.

El interés práctico es claro: ofrece en un único repositorio de 24,2 GB un modelo de 35B con visión, tool calling, ventana de contexto de 262.144 tokens y decodificación especulativa, listo para servir con vLLM mediante un comando documentado. El autor reporta 70+ tok/s en un solo stream y ~400 tok/s con 16 streams sobre una DGX Spark.

Conviene subrayar que se trata de un modelo derivado y experimental, no de un lanzamiento oficial: mezcla pesos cuantizados de terceros, elimina los mecanismos de rechazo del modelo base y solo declara inglés como idioma. La licencia es MIT, lo que facilita el uso comercial, pero la procedencia del merge exige validación propia antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (MoE multimodal con torre de visión y módulo MTP) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (etiqueta A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | 262.144 tokens (según el comando de servicio con max_model_len) |
| Tipos de cuantizacion | NVFP4 (4 bits), con MTP sin cuantizar según quantization_config.ignore; el repo también declara 8-bit y modelopt en tags |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (94393 tensores, 3 shards, 24,2 GB), con directorio dflash_draft/ |
| Pipeline | image-text-to-text |
| Tensores de visión | 333 (model.visual.*) |
| Tensores MTP | 785 (mtp.*) |
| Descargas / likes | 143 / 3 |
| Creado / actualizado | 2026-09-18 / 2026-11-08 |

## Arquitectura y entrenamiento

La arquitectura es un transformer disperso (mixture of experts) con capacidades multimodales: el núcleo lingüístico incluye LM, lm_head, embeddings y normas; la torre de visión y el merger provienen del modelo ornith-ai original y suman 333 tensores; y el módulo MTP añade 785 tensores que se mantienen sin cuantizar para preservar la calidad de la predicción multi-token. La configuración, tokenizer y processor son los multimodales de ornith-ai, lo que habilita la entrada de imagen y texto en el mismo pipeline.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card del merge se limita a describir la procedencia de cada bloque de pesos. La innovación destacable es la combinación de decodificación especulativa por dos vías: MTP con 3 tokens especulativos y un draft DFlash opcional (--speculative-config method=dflash), además del soporte de caché Mamba con mamba-cache-mode align y mamba-block-size 8, lo que sugiere componentes de estado recurrente en la arquitectura. El prefijo "Abliterated" indica que se han eliminado los comportamientos de rechazo del modelo base mediante la variante de pottokao.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, torre de visión de 333 tensores).
- Tool calling y function calling, con parser qwen3_coder y auto-tool-choice habilitado en vLLM.
- Razonamiento con parser de razonamiento qwen3 (etiquetas think).
- Decodificación especulativa mediante MTP (3 tokens) y draft DFlash.
- Servicio de alto rendimiento con prefix caching, async scheduling y hasta 32 secuencias concurrentes.
- Capacidades multilingües limitadas al inglés según la model card.
- Comportamiento "abliterated": ausencia de rechazos ante peticiones que el modelo base declinaría.

## Casos de uso

- Servicio de inferencia en hardware Blackwell compacto: el modelo está empaquetado en NVFP4 para caber en una DGX Spark o GPU con ~44 GB de VRAM, con un comando vLLM probado que arranca el servidor con contexto de 262.144 tokens y 32 secuencias simultáneas.
- Asistente conversacional de contexto largo: la ventana de 262.144 tokens permite mantener hilos de conversación con documentos extensos o historiales de soporte sin truncar, usando prefix caching para abaratar los turnos repetidos.
- Procesamiento de documentos escaneados con visión: la torre de visión permite extraer información de capturas, formularios o diagramas y continuar la conversación en texto sobre el contenido interpretado.
- Agente con herramientas en pipelines internos: el soporte de tool calling con parser qwen3_coder y auto-tool-choice permite conectar el modelo a APIs, bases de datos o funciones de cálculo dentro de un orquestador de agentes.
- Generación de código asistida en entornos de desarrollo: el parser qwen3_coder y el modo de razonamiento facilitan integrar el modelo como backend de autocompletado o revisión de parches en flujos de CI/CD.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados y comparar con el modelo base original.
- Evaluación de decodificación especulativa: el repositorio incluye tanto MTP como el draft DFlash, lo que permite medir el impacto en throughput de cada método sobre el mismo conjunto de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los del autor en la model card: 70+ tok/s en un solo stream y ~400 tok/s con 16 streams sobre una DGX Spark.

| Metrica | Valor reportado |
|---|---|
| Throughput single-stream | 70+ tok/s (1x DGX Spark) |
| Throughput 16 streams | ~400 tok/s (1x DGX Spark) |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: ~44 GB o más, según la propia model card (Blackwell o superior); el repo pesa 24,2 GB en NVFP4, pero el contexto de 262.144 tokens y las cachés elevan el consumo.
- GPU recomendadas: NVIDIA DGX Spark (probada por el autor), GPUs Blackwell con 44 GB+ de VRAM; H100 y A100 no están validadas para NVFP4 en esta receta.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) con esta configuración de contexto completo; sería necesario reducir max_model_len o emplear otra cuantización.
- Despliegue: vLLM con --load-format fastsafetensors, --trust-remote-code, --async-scheduling, --enable-prefix-caching y --gpu_memory_utilization 0.45. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 70+ tok/s por stream y ~400 tok/s agregados con 16 streams en DGX Spark, con decodificación especulativa MTP de 3 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Spark-Abliterated-VL-MTP-NVFP4 (este) | 35,95B | 262.144 | Si | MIT | Hugging Face, 143 descargas |
| ornith-ai/Ornith-1.5-35B-A3B-NVFP4 | no disponible | no disponible | Si | no disponible | Hugging Face (modelo base) |
| pottokao/Ornith-1.5-35B-A3B-abliterated-NVFP4-DFlash | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| ornith-ai/Ornith-1.5-35B-A3B | no disponible | no disponible | Si | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base en la información proporcionada, por lo que la comparación se limita a procedencia y licencia.

## Limitaciones y advertencias

- Modelo derivado y experimental: es un merge de pesos de terceros, no un lanzamiento oficial de ornith-ai; la calidad final depende de la compatibilidad entre los bloques fusionados.
- Variante abliterated: elimina los mecanismos de rechazo del modelo base, por lo que puede generar contenido dañino, sesgado o inapropiado sin filtros propios; requiere moderación externa en producción.
- Solo inglés declarado: no hay soporte multilingüe documentado, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni benchmarks que permitan acotar la tasa de error.
- Contexto de 262.144 tokens: mantener esa ventana exige memoria adicional y puede degradar el throughput; el propio autor limita gpu_memory_utilization a 0,45.
- Dependencia de hardware Blackwell: NVFP4 y la receta vLLM están pensadas para DGX Spark o GPUs con 44 GB+; no hay validación en A100, H100 ni GPUs de consumo.
- Procedencia de pesos poco documentada: no se detallan los datos de entrenamiento ni el proceso de alineación del modelo original, lo que dificulta auditar sesgos.
- Licencia MIT: permite uso comercial, pero no exime de verificar las licencias de los modelos base y de los pesos cuantizados de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnjn/Ornith-1.5-35B-A3B-Spark-Abliterated-VL-MTP-NVFP4
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base en NVFP4: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-NVFP4
- Variante abliterated con DFlash: https://huggingface.co/pottokao/Ornith-1.5-35B-A3B-abliterated-NVFP4-DFlash
- Repositorio de vLLM: https://github.com/vllm-project/vllm
