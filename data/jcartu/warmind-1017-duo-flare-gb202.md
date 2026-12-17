# jcartu/WARMIND-1017-DUO-FLARE-gb202

## Resumen

WARMIND-1017-DUO-FLARE-gb202 es un checkpoint cuantizado y modificado del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario jcartu bajo licencia MIT. Se distribuye como un núcleo de ejecución ("core") para el runtime Flare de NVIDIA, empaquetado en formato MXFP4-CSF y orientado específicamente a GPUs NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB). El checkpoint integra dos despliegues de tensor parallelism en un único repositorio: `gb202-tp4` (4 GPUs) y `gb202-tp3` (3 GPUs), unificados mediante LCM=12 y con aproximadamente 482 GiB de shards canónicos.

La característica diferencial es el mecanismo "DUO": permite servir, por petición HTTP, tanto el modelo base sin modificar (`steering_scale = 0.0`) como la variante WARMIND (`steering_scale = 1.0`), aplicando steering de subespacio en Triton sobre las capas de MoE. El modelo está marcado como "abliterated" y "uncensored", es decir, con las capas de rechazo suprimidas mediante técnicas de abliteración. El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de visión.

Es relevante porque documenta un caso poco común de empaquetado de inferencia de gran escala: un único artefacto de ~1,4 TB que sirve dos topologías de GPU distintas con verificación de gates de producción, y porque expone un patrón de control de comportamiento (steering por petición) sin reentrenar el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE); el modelo base DeepSeek-V4.1-Flash-1017 no detalla arquitectura en la información disponible |
| Parámetros totales | No disponible (el recuento de parámetros del repo está sin verificar y no debe inferirse) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible como límite nominal; el core reporta capacidad de KV cache de 21,51 M tokens (TP=4) y 1,79 M tokens (TP=3) |
| Tipos de cuantización | MXFP4-CSF (8-bit, formato CSF); cuantización del modelo base declarada como `quantized` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (shards MXFP4-CSF empaquetados para el runtime Flare) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre DeepSeek-V4.1-Flash-1017 y sobre el checkpoint intermedio jcartu/WARMIND-1017, con relación `quantized`. La arquitectura subyacente es un transformer con capas MoE, según se deduce de las referencias del autor a "shared-expert stream", "MoE scatter-add" y "preinit_scatter en capas de prefill con steering". El autor no publica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal es el sistema DUO de steering por petición: un tensor `alpha_tensor` en FP32 replicado por capa, con steering de subespacio implementado en Triton de forma in-place (sin clonación fuera de sitio de activaciones y sin escrituras de memoria cuando `scale = 0.0`). Esto permite alternar entre el comportamiento del modelo base y el comportamiento WARMIND en tiempo de inferencia. El core unifica TP=4 y TP=3 mediante LCM=12, comparte 443,38 GiB de shards canónicos y reduce el almacenamiento en torno a un 48 % frente a distribuir dos cores separados (~930 GiB). Se apoya en Flare (>= v0.7.4), FlashInfer (con corrección de colisión de épocas Lamport) y políticas y megakernels SM120 de Festr.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1017.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`); el autor reporta 12/12 en verificación de visión multimodal tanto con `scale = 0.0` como con `scale = 1.0`.
- Control de comportamiento por petición mediante steering de subespacio (modo DUO): alternar entre modelo base y variante WARMIND sin recargar pesos.
- Variante "abliterated" y "uncensored": supresión de rechazos, verificada por el autor con una tasa de flip de rechazo de 90/100 a 0/100 (TP=4) y de 91/100 a 0/100 (TP=3), con 0 rechazos benignos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en estaciones de trabajo Blackwell: el core está diseñado para 3 o 4 GPUs RTX PRO 6000 Blackwell (96 GB SM120), sirviendo entrada de imagen y texto con prefill de 64,2 K tok/s (TP=3) u 80,1 K tok/s (TP=4) a 128K de contexto.
- Evaluación comparativa de comportamiento con y sin censura: el modo DUO permite lanzar la misma petición con `steering_scale = 0.0` y `1.0` para medir diferencias de rechazo y calidad sin cambiar de despliegue, útil en investigación sobre alineación y abliteración.
- Servicio de alto rendimiento con KV cache masiva: con 21,51 M tokens de KV cache en TP=4 (168.049 páginas), es adecuado para lotes grandes de conversaciones largas o documentos extensos en un solo nodo.
- Investigación sobre steering de activaciones en MoE: el mecanismo de subespacio en Triton, con verificación de delta de logprob de 0,000000 entre ciclos `0 -> 1 -> 0`, sirve como banco de pruebas reproducible para técnicas de control de comportamiento.
- Despliegue con restricciones de memoria en 3 GPUs: la variante `gb202-tp3` ofrece 1,79 M tokens de KV cache y 346 tok/s en decodificación C=1, adecuada para entornos con solo tres aceleradores.
- Integración en pipelines de investigación con runtime Flare: al requerir Flare >= v0.7.4 y no modificar el ABI upstream, se puede integrar en infraestructura existente basada en Flare sin parches.
- Generación de código y matemáticas: no hay evidencia específica en la información disponible sobre el rendimiento en estas tareas; el modelo base podría cubrirlas, pero no se documenta.

## Benchmarks y rendimiento

El autor publica métricas de inferencia (no de calidad de modelo) en el core:

| Métrica | TP=4 (`gb202-tp4`) | TP=3 (`gb202-tp3`) |
|---|---|---|
| Prefill 32K | 75.561 tok/s (0,427 s TTFT) | 55.141 tok/s (0,585 s TTFT) |
| Prefill 128K | 80.065 tok/s (1,605 s TTFT) | 64.237 tok/s (2,001 s TTFT) |
| Decode C=1 @ 0K | 425,0 tok/s | 346,0 tok/s |
| Decode C=8 @ 0K | No disponible | 1.158,4 tok/s |
| Decode C=16 @ 0K | No disponible | 1.751,7 tok/s |
| Decode C=64 @ 0K | 3.960,9 tok/s | No disponible |
| Decode C=1 @ 128K | 419,6 tok/s | 341,2 tok/s |
| Decode C=64 @ 128K | 3.932,6 tok/s | No disponible |
| KV cache | 21,51 M tokens (168.049 páginas) | 1,79 M tokens (13.974 páginas) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el core requiere 4 o 3 GPUs NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120). El autor reporta 94.602 MiB de uso uniforme por rango en TP=3.
- GPUs recomendadas: RTX PRO 6000 Blackwell (96 GB, SM120) en configuración de 3 o 4 unidades. No hay datos de soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo; el tamaño del repo es de 1.391 GB y el core canónico ocupa 443,38 GiB de shards.
- Opciones de despliegue: runtime Flare (>= v0.7.4) con FlashInfer y políticas/megakernels Festr SM120. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,427 s (32K) y 1,605 s (128K) en TP=4; decodificación sostenida de 3.960,9 tok/s con C=64 en TP=4 y 1.751,7 tok/s con C=16 en TP=3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017-DUO-FLARE-gb202 | No disponible | KV cache 21,51 M / 1,79 M tokens | Prefill 80,1K / 64,2K tok/s (128K) | MIT | Hugging Face (jcartu) |
| DeepSeek-V4.1-Flash-1017 (base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (deepseek-ai) |
| jcartu/WARMIND-1017 (intermedio) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (jcartu) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) más allá de los checkpoints de los que deriva.

## Limitaciones y advertencias

- El modelo está marcado como "abliterated" y "uncensored": se han suprimido los mecanismos de rechazo, lo que implica riesgo elevado de generar contenido dañino o inapropiado sin filtros. No es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; el modelo base es un modelo de lenguaje y la cuantización MXFP4-CSF puede degradar la precisión frente a pesos de mayor precisión.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo deriva de DeepSeek-V4.1-Flash-1017 cuyos términos no se detallan en la información disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Requisitos de hardware muy específicos: solo soportado en GPUs SM120 Blackwell con runtime Flare; no hay soporte documentado para otras arquitecturas ni runtimes.
- El recuento de parámetros del repositorio está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- El tamaño del repo (1.391 GB) y el core (482 GiB) implican requisitos de almacenamiento y descarga considerables.
- La información sobre tool calling, agentes y modo de razonamiento no está disponible, por lo que no se puede asumir su soporte en producción.
- Las métricas de rendimiento publicadas son del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub WARMIND: https://github.com/jcartu/WARMIND
- Discord LiL: https://discord.gg/localinferencelab
- Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint intermedio: https://huggingface.co/jcartu/WARMIND-1017
