# jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4

## Resumen

Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 es una cuantización derivada del modelo Qwen4-35B-A3B, publicada por el usuario jnjn y orientada específicamente al despliegue nativo en hardware NVIDIA DGX Spark (GB10, arquitectura SM121a). Parte del checkpoint no censurado NVFP4 de DealignAI y añade una capa adicional de optimización: cuantización FP8 por canal de las proyecciones de auto-atención QSA en las diez capas que las utilizan, corrección de metadatos para carga nativa en vLLM, y cuantización NVFP4 de los expertos MTP de decodificación especulativa.

El modelo es un MoE multimodal (image-text-to-text) con capacidades declaradas de visión, vídeo, razonamiento, tool calling y contexto de hasta 1M de tokens, según las etiquetas del autor. El checkpoint real de safetensors contiene 56.823.261.843 parámetros, aunque el nombre comercial hace referencia a 35B totales y 3B activos, lo que indica que el conteo de safetensors incluye componentes adicionales (tabla de embeddings Engram/PLE, capas MTP, etc.).

Su relevancia es acotada pero clara: es un artefacto de ingeniería para servir un MoE multimodal grande en una única máquina GB10 de 128 GB, con recetas de vLLM validadas, decodificación especulativa (DFlash2 y MTP) y offload a disco de la tabla de embeddings para liberar memoria. No es un modelo de propósito general para cualquier infraestructura, sino un checkpoint optimizado para un target de hardware muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con auto-atención dispersa QSA, capa MTP y tabla de embeddings Engram/PLE; pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | Hasta 1M tokens (según etiqueta del autor; `--max_model_len auto`) |
| Tipos de cuantizacion | NVFP4 (W4A4) en pesos principales y expertos MTP; FP8 E4M3 por canal en proyecciones QSA; KV cache NVFP4; indexer de atención dispersa en FP8/BF16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (licencia por capas; ver enlace en la model card) |
| Formato de pesos | safetensors (compatible con `fastsafetensors` y `safetensors` para offload a disco) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE multimodal del linaje Qwen4, con atención dispersa QSA en diez capas (índices 3, 7, 11, …, 39) y una capa MTP nativa para decodificación especulativa. Incorpora además una tabla de embeddings Engram/PLE (n-gram embedding) que puede mantenerse en memoria de host/GPU o descargarse a disco mediante mmap. El pipeline es image-text-to-text, con soporte declarado de vídeo y razonamiento.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO para el modelo base Qwen4-35B-A3B. Lo que sí documenta el autor es el trabajo de cuantización: FP8 E4M3 con escalas estáticas por canal de salida en las proyecciones q/k/v/o de las capas QSA (el indexer de atención dispersa permanece en BF16), corrección de metadatos en `config.json` y `model.safetensors.index.json` para carga nativa en vLLM, y cuantización NVFP4 de los 256 expertos enrutados de la capa MTP (escalas de bloque FP8-E4M3 de grupo 16 más escalas globales/entrada FP32, usando `nvfp4_quantize` de flashinfer, con error relativo de ida y vuelta ≈ 9,4 %). El checkpoint MTP pasa de 1610,6 MB a 453,0 MB (3,55×). La atención MTP, el experto compartido y las normas permanecen en BF16.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento declarado (parser `qwen4`).
- Comprensión de imagen y texto (pipeline image-text-to-text) y capacidades de vídeo según etiquetas del autor.
- Tool calling / function calling con parser dedicado (`--tool-call-parser qwen4`) y auto-selección de herramientas.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües en en, zh, ja, ko, de, fr y es.
- Decodificación especulativa nativa vía MTP (2 tokens) o vía modelo borrador DFlash2 (3 tokens).
- Contexto largo de hasta 1M tokens con caché KV en NVFP4 y offload de la tabla PLE a disco.
- Variante no censurada (uncensored) heredada de DealignAI.

## Casos de uso

- Servicio de un MoE multimodal en una única DGX Spark: el checkpoint está dimensionado para caber con `--gpu_memory_utilization 0.52` (42 GB de pesos más ~0,66 GB del borrador DFlash2) en 128 GB de GB10, lo que permite desplegar un modelo de razonamiento y visión sin clúster.
- Asistente con contexto muy largo: gracias a la ventana de hasta 1M tokens y al offload de la tabla PLE a disco, se pueden procesar documentos extensos, bases de código o transcripciones largas en una sola pasada con `--gpu_memory_utilization 0.33`.
- Automatización de agentes con tool calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrar el modelo en orquestadores de agentes que encadenan llamadas a APIs y razonamiento intermedio.
- Análisis de imagen y vídeo en pipelines de documentación: al ser image-text-to-text, puede emplearse para describir, resumir o extraer información de capturas, diagramas y fotogramas.
- Generación de código asistida en producción: con tool calling y contexto largo puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o explicación de errores sobre repositorios completos.
- Evaluación comparativa de decodificación especulativa: el checkpoint permite medir aceptación media (~2,1 con `num_speculative_tokens=2` en MTP) y throughput frente al baseline sin especulación en el mismo hardware.
- Investigación sobre cuantización NVFP4/FP8: sirve como caso de estudio reproducible de cuantización por capas (QSA en FP8, expertos MTP en NVFP4) y de su impacto en la carga nativa en vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor únicamente reporta métricas de serving: aceptación media de decodificación especulativa ≈ 2,1 con `num_speculative_tokens=2` en MTP, error relativo de ida y vuelta ≈ 9,4 % en la cuantización NVFP4 de los expertos MTP, y reducción de tamaño del checkpoint MTP de 1610,6 MB a 453,0 MB (3,55×). No hay datos de MMLU, HumanEval, GSM8K ni comparativas de calidad frente al modelo base.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~42 GB; con DFlash2 (~0,66 GB adicional) el autor valida `--gpu_memory_utilization 0.52` en 128 GB. Para la variante MTP se recomienda ~0,49. Con offload de la tabla PLE a disco, `--gpu_memory_utilization 0.33` basta para el contexto completo de 1M.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121a), que es el target validado. No se documenta funcionamiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el checkpoint está pensado para GB10 y no se reportan pruebas en GPUs consumer.
- Opciones de despliegue: vLLM `0.35.0rc1.dev438` con build nativo SM121a del repositorio `sunshinejnjn/qwen4-sm121a-native`; el plugin `qwen4-dflash-plugin` es necesario para la variante DFlash2. La librería declarada en Hugging Face es sglang, pero las recetas documentadas son de vLLM. No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se reporta la longitud media de aceptación especulativa (~2,1 con MTP=2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 | 56,8B en safetensors (35B-A3B nominal) | Hasta 1M | NVFP4 + FP8 QSA + KV NVFP4 | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face, 0 descargas |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 (modelo base) | 35B-A3B nominal | No disponible | NVFP4 | Ver licencia de DealignAI | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B-A3B nominal | No disponible | BF16 (presumiblemente) | Ver licencia de Qwen | Hugging Face |
| jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim (borrador) | No disponible | No disponible | NVFP4 | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo es una cuantización agresiva (NVFP4 W4A4 más FP8 en QSA): puede degradar la calidad frente al modelo base BF16, aunque no se publican evaluaciones que lo cuantifiquen.
- El error relativo de ida y vuelta de la cuantización NVFP4 de los expertos MTP es ≈ 9,4 %, lo que puede afectar a la calidad de la decodificación especulativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia es por capas (`layered-dealignai-v0.3-apache-2.0-jnjn-additions`) y remite a la licencia de DealignAI; es necesario revisarla antes de cualquier uso comercial, ya que no es una licencia Apache 2.0 pura.
- El modelo es una variante no censurada: puede generar contenido que los modelos alineados rechazarían, lo que exige filtros y políticas de uso en producción.
- El despliegue está validado únicamente en GB10 (SM121a) con una versión concreta de vLLM; en otro hardware o versión pueden aparecer incompatibilidades.
- Advertencias operativas documentadas: no mezclar sintaxis de punto y JSON en `--engram-config` (el valor con punto gana silenciosamente), y `--load-format fastsafetensors` es incompatible con `disk_offload` (falla al arrancar con `ValueError: PLE embedding shard 0 weight is not a file-backed view`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4
- Modelo base no censurado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio de scripts y build SM121a: https://github.com/sunshinejnjn/qwen4-sm121a-native
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
