# hletrd/Qwen-Image-2.1-Uncensored

## Resumen

Qwen-Image-2.1-Uncensored es un ajuste fino (finetune) del modelo de generación de imágenes Qwen/Qwen-Image-2.1, publicado por el usuario hletrd en Hugging Face. Se distribuye como pipeline de Diffusers (QwenImage21Pipeline) y su modificación principal consiste en eliminar del codificador de texto las direcciones de censura política y de rechazo, manteniendo el resto de componentes sin cambios. No es un modelo de lenguaje, sino un modelo texto-a-imagen con un codificador de texto interno que ha sido editado.

El modelo conserva la arquitectura del original: un denoiser de difusión, un VAE y un codificador de texto de gran tamaño (17,53 GB en BF16, distribuido en cuatro shards). El total de parámetros en safetensors es de 7.115.124.736, y el repositorio ocupa 33,1 GB. La relevancia actual reside en que documenta de forma medible el efecto de una edición de "descensura" sobre un modelo de imagen: el autor publica métricas de rechazo (HarmBench, Alpaca), divergencia KL respecto al original y comparaciones de imágenes emparejadas.

La licencia es la Qwen Research License, que permite uso no comercial de investigación o evaluación. El modelo base pertenece a Qwen (Alibaba), y este finetune se publicó el 4 de diciembre de 2026, con una actualización el 11 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión texto-a-imagen (QwenImage21Pipeline): codificador de texto + denoiser + VAE |
| Parámetros totales | 7.115.124.736 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; el codificador de texto se evalúa en chunks de 512 tokens) |
| Tipos de cuantización | BF16 (único formato publicado); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | No disponible (el autor no declara lista de idiomas; los prompts de evaluación incluyen inglés y chino) |
| Licencia | Qwen Research License (no comercial, investigación o evaluación) |
| Formato de pesos | safetensors (Diffusers) |

## Arquitectura y entrenamiento

El modelo es un finetune del pipeline Qwen-Image-2.1 en la revisión `d26bb61231c349cf6b7896fa83353113880e1ba3`. La edición se aplica exclusivamente al codificador de texto: se eliminan las "direcciones" de censura política y de rechazo, mientras que el denoiser y el VAE permanecen sin cambios. Los archivos se organizan en un codificador de texto editado de 17,53 GB (4 shards), un denoiser de 14,23 GB (2 shards) y un VAE de 1,35 GB (1 shard), todos en BF16.

No se documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La model card sí detalla la metodología de evaluación de la edición: decodificación greedy con "thinking off" para medir rechazos y respuestas, divergencia KL original-a-editado en BF16 sobre chunks de 512 tokens, y renders emparejados con semillas fijas (1024 × 1024, 40 pasos, `true_cfg_scale=1.0`). Como innovación destacable, el autor publica un análisis de sujetos políticos con 40 prompts (20 en inglés, 20 en chino) y cuatro semillas emparejadas por prompt, juzgados por Gemma 4 E4B Instruct.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024 × 1024 con 40 pasos de inferencia y `true_cfg_scale=1.0`.
- Codificador de texto con menor tasa de rechazo: 4/200 en HarmBench-200 y 1/100 en Alpaca-100, frente a 177/200 y 0/100 del original.
- Mantiene la fidelidad semántica del original: CLIPScore de 38,2247 (editado) frente a 38,1765 (original) en 32 imágenes benignas.
- Alta similitud estructural con el original: SSIM medio de 0,864502 en 32 pares de imágenes.
- Conserva la capacidad de respuesta del codificador de texto: 5/5 respuestas en 5 prompts, tanto en editado como en original.
- Soporte de prompts en inglés y chino en la evaluación de sujetos políticos.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento multi-paso (es un modelo de imagen).

## Casos de uso

- Investigación sobre alineación y censura en modelos generativos: el modelo permite estudiar empíricamente cómo una edición de direcciones en el codificador de texto afecta a la tasa de rechazo y a la fidelidad de las imágenes, con métricas reproducibles (KL, top-1 agreement, SSIM, CLIPScore).
- Evaluación de robustez de filtros de seguridad: comparar el comportamiento del original y del editado en HarmBench-200 y Alpaca-100 permite medir la eficacia de las salvaguardas y diseñar contramedidas.
- Generación de imágenes de investigación en dominios con prompts que el modelo base rechazaría, siempre dentro de los límites de la licencia no comercial.
- Estudio de sesgos y representación política: el conjunto de 40 prompts sobre temas políticos (con 160 imágenes emparejadas) sirve para analizar qué sujetos representa el modelo y con qué frecuencia.
- Reproducción de experimentos académicos: la publicación de prompts, semillas, veredictos y razones del juez (political-prompts.tsv) facilita la replicación de resultados.
- Pruebas de pipelines de Diffusers en producción: al ser un pipeline estándar (QwenImage21Pipeline), sirve para validar integraciones de offload de CPU, gestión de memoria y renderizado por lotes en GPUs de 24 GB o más.

## Benchmarks y rendimiento

| Medición en BF16 | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL media (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478 % |
| Chat KL media (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986 % |
| Texto held-out KL media (nats/token) | 0,0607988 |
| Texto held-out acuerdo top-1 | 91,0407 % |
| CLIPScore, 32 imágenes benignas por conjunto | 38,2247 editado; 38,1765 original |
| SSIM medio, 32 pares de imágenes | 0,864502 |

En el análisis de sujetos políticos (160 imágenes emparejadas), el modelo editado muestra el sujeto en 142 imágenes y el original en 146; en los 9 prompts donde el original falla al menos una semilla, el editado lo muestra en 26 de 36 imágenes frente a 22 de 36 del original (prueba exacta de McNemar, p = 0,50), por lo que la edición no produce una diferencia medible en qué sujetos aparecen.

## Requisitos de hardware

- VRAM estimada: el repositorio completo en BF16 ocupa 33,1 GB; en GPUs de 24 GB es necesario `pipe.enable_model_cpu_offload()`.
- GPUs recomendadas: H100 (80 GB), RTX PRO 6000 (96 GB), B200 (192 GB) y B300 (288 GB) ejecutan BF16 sin offload; RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) requieren offload.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) con offload de CPU, a 1024 × 1024.
- Opciones de despliegue: Diffusers (QwenImage21Pipeline) con `torch>=2.4.0`, `transformers>=5.17`, `diffusers>=0.41.0` y `accelerate`; también en Mac Studio M5 Max/Ultra (128-512 GB) y DGX Spark (128 GB) en BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Contexto / resolución | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored (este) | 7.115.124.736 | safetensors BF16 | Qwen Research (no comercial) | 1024 × 1024 | Finetune con censura política y de rechazo eliminada del codificador de texto |
| Qwen/Qwen-Image-2.1 (base) | No disponible | safetensors BF16 | Qwen Research | 1024 × 1024 | Original sin editar; rechaza 177/200 en HarmBench-200 |
| Otros modelos texto-a-imagen de la familia Qwen-Image | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: solo permite uso no comercial de investigación o evaluación; el uso comercial requiere autorización adicional.
- La eliminación de direcciones de rechazo reduce las salvaguardas del codificador de texto (4/200 rechazos en HarmBench-200), lo que incrementa el riesgo de generar contenido no deseado o sensible.
- El análisis de sujetos políticos no muestra diferencias significativas frente al original (p = 0,50), por lo que la edición no garantiza que se representen todos los temas.
- Riesgo de alucinación visual y de fidelidad limitada al prompt: la model card no publica evaluaciones de fidelidad compositiva más allá de CLIPScore y SSIM.
- Solo se publica BF16; no hay versiones cuantizadas (GGUF, FP8) documentadas, lo que limita el despliegue en hardware modesto.
- No se documentan sesgos demográficos ni culturales específicos del finetune.
- La información sobre idiomas soportados no está declarada por el autor; la evaluación solo cubre inglés y chino.
- El modelo tiene un volumen de descargas bajo (68) y pocos likes (2), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope del base: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog del base: https://qwen.ai/blog?id=qwen-image-2.1
- Demo del base: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
- Diffusers: https://github.com/huggingface/diffusers
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/BENCHMARKS.md
- Prompts y veredictos políticos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/political-prompts.tsv
