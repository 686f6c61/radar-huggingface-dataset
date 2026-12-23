# intel-ai/Hy4-MXFP8-AutoRound

## Resumen

Hy4-MXFP8-AutoRound es una version cuantizada en MXFP8 (W8A8, group_size 32) del modelo multimodal tencent/Hy4-FP8, generada por Intel mediante su herramienta AutoRound con el metodo RTN (round-to-nearest). El modelo original es un modelo de vision-lenguaje (pipeline image-text-to-text) de arquitectura MoE, con 774.434.002.142 parametros en los metadatos del Hub y un repositorio de 810 GB en safetensors. La cuantizacion cubre 59.338 modulos Linear (aproximadamente el 98,5 % de los parametros), manteniendo en BF16 la torre de vision, embeddings, lm_head, router, proyecciones de atencion y capas de normalizacion.

El interes de esta ficha es practico: permite ejecutar un modelo MoE multimodal de gran tamano en vLLM con pesos MXFP8 y activaciones dinamicas MXFP8, reduciendo el coste de memoria frente a BF16. La model card incluye instrucciones concretas de despliegue con vLLM, parsers de razonamiento y tool calling, y pruebas de humo sobre MMMU-Pro y AIME 2026. La licencia es la tencent-hy-license heredada del modelo base, por lo que su uso comercial requiere revision legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), con capas densas en la capa 0 y expertos enrutados en el resto; incluye drafters DFly2 y capas MTP |
| Parametros totales | 774.434.002.142 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (W8A8, group_size 32) con activaciones dinamicas MXFP8; pesos en BF16 y F32 para modulos no cuantizados; KV cache sin cuantizar en el checkpoint |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" del modelo base tencent/Hy4-FP8) |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-FP8 es un modelo multimodal de tipo image-text-to-text con arquitectura MoE: las capas de expertos enrutados concentran la mayor parte de los parametros cuantizados, mientras que la torre de vision, los embeddings, el lm_head, el router, los expertos compartidos y las proyecciones de atencion (q_a_proj, q_b_proj, kv_a_proj_with_mqa, kv_b_proj) permanecen en BF16. Los parametros de hyper-connection nativa, sink aprendible y correccion del router se mantienen en F32. El checkpoint incluye ademas componentes de decodificacion especulativa DFly2 (proyecciones de atencion, MLP y correccion oculta del drafter) y capas de fusion MTP.

La cuantizacion se ha realizado con AutoRound 0.17.0 (con un parche de soporte de fuente block-FP8 de compressed-tensors) usando el esquema MXFP8 y el modo `--model_free`, es decir, sin ajuste por gradiente: redondeo RTN puro sobre los pesos del checkpoint oficial. El conjunto de modulos cuantizados coincide modulo a modulo con el checkpoint oficial tencent/Hy4-FP8 (59.338 modulos Linear). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto; el despliegue de referencia limita a 1 imagen por prompt y desactiva video).
- Razonamiento de tipo "thinking": el despliegue en vLLM usa `--reasoning-parser hy_v4`, lo que indica soporte de etiquetas think en la salida.
- Tool calling y function calling: soportado mediante `--enable-auto-tool-choice` y `--tool-call-parser hy_v4`.
- Capacidades agenticas y razonamiento multi-paso, con `reasoning_effort` configurable en la evaluacion.
- Razonamiento matematico y de fisica a nivel de benchmark (MMMU-Pro Math y Physics).
- Decodificacion especulativa DFly2 disponible en el checkpoint, aunque no habilitada en el despliegue reportado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar imagenes adjuntas por el usuario (capturas, fotos de productos) junto con texto en conversaciones multi-turno, usando el parser de tool calling para consultar sistemas internos.
- Analisis de documentos y formularios: extraccion y razonamiento sobre imagenes de documentos tecnicos o cientificos, aprovechando el rendimiento reportado en MMMU-Pro Math y Physics.
- Asistentes de resolucion de problemas matematicos y fisicos: el modelo mantiene el 100 % de recuperacion en AIME 2026 respecto al checkpoint FP8, lo que lo hace adecuado para tutoria o generacion de soluciones paso a paso con modo de razonamiento.
- Agentes con herramientas en pipelines de automatizacion: integracion en vLLM con tool calling habilitado para orquestar llamadas a APIs, busquedas o calculos en flujos multi-paso.
- Generacion de codigo asistida por imagen: a partir de diagramas de arquitectura o capturas de errores, el modelo puede razonar y proponer codigo o correcciones.
- Despliegue de bajo coste de un MoE multimodal grande: al reducir los pesos a MXFP8 (98,5 % de parametros cuantizados), permite servir el modelo en infraestructura con menos memoria que la version BF16, manteniendo el formato compatible con vLLM.
- Evaluacion comparativa de cuantizacion: util como referencia para medir la perdida de calidad de MXFP8 frente a block-FP8 en tareas multimodales y de razonamiento.

## Benchmarks y rendimiento

| Benchmark | tencent/Hy4-FP8 | Hy4-MXFP8 | Recuperacion |
|---|---:|---:|---:|
| MMMU-Pro Math (10 muestras) | — | 90,00 | — |
| MMMU-Pro Physics (10 muestras) | — | 80,00 | — |
| MMMU-Pro Overall (20 muestras) | — | 85,00 | — |
| AIME 2026 (5 muestras) | 100,00 | 100,00 | 100,00 % |

Advertencia de la model card: MMMU-Pro y AIME 2026 son pruebas de humo con muy pocas muestras, no resultados completos de benchmark. MMMU-Pro se ejecuto con EvalScope 1.14.0 en formato vision sobre los subconjuntos de Math y Physics (10 muestras por subconjunto, 20 en total; temperature 0,9, top_p 1,0, max_tokens 16384). La ejecucion comparativa de tencent/Hy4-FP8 se interrumpio y no tiene puntuacion completa. AIME 2026 se ejecuto con 5 muestras (temperature 1,0, top_p 0,95, reasoning_effort=high, max_tokens 131072).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 774.434.002.142 parametros y cuantizacion MXFP8 en el 98,5 % de los parametros, el peso en memoria se situa en el orden de cientos de GB, por lo que se requiere despliegue multi-GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint (810 GB en el repositorio) se necesita un nodo con varias GPU de alta memoria (por ejemplo, clase H100 o superior), aunque el autor no lo especifica.
- Cabe en GPU consumer: no, el tamano del modelo lo descarta.
- Opciones de despliegue: vLLM (version fijada en el commit 5fafe9cda8b46b8a157786eb3fe67d0f1a8e2597, con flashinfer-python 0.7.6 y transformers 5.24.1). La model card muestra el comando `vllm serve intel-ai/Hy4-MXFP8-AutoRound` con `--dtype bfloat16`, `--limit-mm-per-prompt '{"image":1,"video":0}'`, `--enable-auto-tool-choice`, `--reasoning-parser hy_v4` y `--tool-call-parser hy_v4`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La decodificacion especulativa DFly2 no esta habilitada en el despliegue reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/Hy4-MXFP8-AutoRound | 774.434.002.142 | no disponible | MXFP8 (W8A8, group 32) | tencent-hy-license | Hugging Face, 69 descargas |
| tencent/Hy4-FP8 (base) | no disponible en esta ficha | no disponible | block-FP8 | tencent-hy-license | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con otros modelos de la misma categoria; los unicos datos de comparacion son frente al checkpoint base tencent/Hy4-FP8.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion veraz sin verificacion.
- Riesgo de generar contenido soez, sesgado u ofensivo debido a las limitaciones del modelo preentrenado y de los datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- Los pesos MXFP8 con activaciones dinamicas MXFP8 son la principal fuente de error de cuantizacion; los expertos enrutados concentran la mayor parte de los parametros cuantizados.
- La KV cache no esta cuantizada en el checkpoint.
- El despliegue de referencia limita a una imagen por prompt y desactiva la entrada de video.
- La decodificacion especulativa DFly2 no esta habilitada en el despliegue reportado.
- Los resultados de benchmarks son pruebas de humo con 5 a 20 muestras; no son representativos de rendimiento completo.
- La licencia tencent-hy-license no constituye asesoramiento legal; se recomienda consultar a un abogado antes de un uso comercial.
- Las capacidades multilingues y la longitud de contexto no estan documentadas en la informacion disponible.
- El despliegue requiere versiones muy concretas de vLLM, flashinfer y transformers, ademas de variables de entorno especificas (NCCL_NVLS_ENABLE=0, VLLM_ALLREDUCE_USE_FLASHINFER=0, etc.), lo que complica la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Hy4-MXFP8-AutoRound
- Modelo base: https://huggingface.co/tencent/Hy4-FP8
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-FP8/blob/main/LICENSE
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound (arXiv 2309.05516): https://arxiv.org/abs/2309.05516
