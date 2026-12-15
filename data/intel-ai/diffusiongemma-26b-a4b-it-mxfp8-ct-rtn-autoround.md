# intel-ai/diffusiongemma-26B-A4B-it-MXFP8-CT-RTN-AutoRound

## Resumen

`intel-ai/diffusiongemma-26B-A4B-it-MXFP8-CT-RTN-AutoRound` es una version cuantizada en MXFP8 del modelo multimodal `google/diffusiongemma-26B-A4B-it`, generada por Intel con su herramienta AutoRound mediante redondeo RTN (round-to-nearest) y empaquetada en el formato `compressed-tensors`. El modelo base combina un transformer de tipo Mixture-of-Experts (26B parametros totales, 4B activos segun la nomenclatura A4B) con un modulo de difusion y una torre de vision, lo que le permite procesar entradas de imagen y texto y generar respuestas conversacionales.

La cuantizacion MXFP8 (W8A8 con `group_size` 32) se aplica a los expertos enrutados y a las proyecciones de self-attention del bloque de texto, mientras que el router, el MLP denso compartido, los embeddings, el modulo de self-conditioning, la torre de vision, el embedder de vision y el `lm_head` se mantienen en BF16. Segun la evaluacion publicada por el autor, la perdida media de rendimiento frente al modelo original en BF16 es de solo el 0,64 % (recuperacion media del 99,36 %), lo que convierte a esta variante en una opcion atractiva para desplegar el modelo en infraestructura con soporte para MXFP8 y kernels Marlin.

El repositorio ocupa 28,5 GB y esta publicado bajo licencia Apache 2.0, con enlace a la licencia de Gemma 4 de Google. En el momento de la consulta el modelo no registraba descargas ni "likes" en Hugging Face, lo que sugiere una publicacion muy reciente (creado el 15 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Gemma (Mixture-of-Experts con modulo de difusion y torre de vision) |
| Parametros totales | 25.823.781.228 (~25,8B) |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion RULER se realiza a 128K) |
| Tipos de cuantizacion | MXFP8 (W8A8, group_size 32) en expertos enrutados y proyecciones de self-attention; BF16 en router, MLP denso compartido, embeddings, self-conditioning, torre de vision, embedder de vision y lm_head |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base `google/diffusiongemma-26B-A4B-it` es un modelo multimodal de tipo `image-text-to-text` con arquitectura Diffusion Gemma: un backbone transformer con capas Mixture-of-Experts (26B parametros totales, ~4B activos) combinado con un modulo de difusion y una torre de vision para procesar imagenes. El pipeline declarado en el Hub es `image-text-to-text`, lo que confirma el soporte de entradas visuales junto con texto. El modelo es la variante instruct (`-it`) del modelo base.

Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento generada con `intel/auto-round` mediante el metodo RTN (round-to-nearest) y el esquema MXFP8 con `group_size` 32. La cuantizacion se aplica solo a los expertos enrutados y a las proyecciones de self-attention del bloque de texto, dejando en BF16 las capas mas sensibles (router, MLP denso compartido, embeddings, self-conditioning, torre de vision, embedder de vision y `lm_head`). El comando de generacion documentado usa `--model_free` y `--ignore_layers` para excluir esas capas del proceso de cuantizacion, y el formato de salida es `llm_compressor` (compatible con `compressed-tensors`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en un modelo instruct (`-it`) con soporte de modo de razonamiento (el servidor vLLM se arranca con `--reasoning-parser gemma4`, lo que indica soporte de etiquetas think).
- Procesamiento de imagen y texto (`image-text-to-text`): el modelo base incluye torre de vision y embedder de vision, que se mantienen en BF16 en esta cuantizacion.
- Razonamiento matematico y de sentido comun, segun los benchmarks publicados (MMLU 86,77; GSM8K 95,45; MATH-500 92,80 en MXFP8).
- Capacidad de manejar contextos largos: la evaluacion RULER se realiza a 128K tokens, con una puntuacion de 45,83 en MXFP8 (97,86 % de recuperacion frente a BF16).
- Arquitectura MoE con ~4B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 26B.
- Soporte de inferencia en vLLM con backends especificos: `TRITON_ATTN` para atencion, `marlin` para MoE y capas lineales, y `--language-model-only` como opcion de despliegue solo texto.
- Compatibilidad con `transformers` (version 5.22.2 recomendada) y con el formato `compressed-tensors`.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades de audio.

## Casos de uso

- Asistente multimodal conversacional: el modelo acepta imagenes y texto (`image-text-to-text`) y puede mantener conversaciones multi-turno con contexto largo (evaluado a 128K en RULER), lo que lo hace adecuado para asistentes que combinan preguntas sobre imagenes con dialogo extendido.
- Razonamiento matematico asistido: con un 95,45 en GSM8K y 92,80 en MATH-500 en la version MXFP8, el modelo es apto para tutoria o resolucion automatica de problemas matematicos de nivel escolar y preuniversitario.
- Despliegue en produccion con vLLM: la model card proporciona un comando `vllm serve` listo para usar con backends Marlin y Triton, lo que facilita integrar el modelo en infraestructura existente de serving con cuantizacion MXFP8 y reducir el uso de memoria frente a BF16.
- Analisis de documentos con imagenes: al conservar la torre de vision en BF16, el modelo puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en un pipeline de extraccion de informacion.
- Evaluacion de calidad de cuantizacion: el modelo sirve como referencia para comparar el impacto de MXFP8 frente a BF16 en tareas de razonamiento (MMLU, GSM8K, MATH-500) y de contexto largo (RULER, OpenAI MRCR), con recuperaciones publicadas entre el 91,26 % y el 100,32 %.
- Generacion de respuestas con modo de razonamiento: el uso de `--reasoning-parser gemma4` en vLLM indica que el modelo puede emitir cadenas de razonamiento (etiquetas think) utiles en tareas de resolucion de problemas paso a paso.
- Prototipado e investigacion en modelos MoE multimodales: al ser una variante cuantizada de un modelo MoE de 26B con ~4B activos, es util para experimentar con tecnicas de compresion y despliegue en entornos con GPU de memoria limitada.

## Benchmarks y rendimiento

| Benchmark | BF16 | MXFP8 | Recuperacion |
|---|---:|---:|---:|
| MMLU | 86,82 | 86,77 | 99,94 % |
| GSM8K | 95,15 | 95,45 | 100,32 % |
| MATH-500 | 92,80 | 92,80 | 100,00 % |
| OpenAI MRCR | 24,82 | 22,65 | 91,26 % |
| Media | 74,90 | 74,42 | 99,36 % |
| ruler_qa_squad (128K) | 46,83 | 45,83 | 97,86 % |
| Media RULER | 46,83 | 45,83 | 97,86 % |

Los datos proceden de la model card del autor. La cuantizacion MXFP8 mantiene practicamente intacto el rendimiento en MMLU, GSM8K y MATH-500 (recuperacion >= 99,94 %), con una perdida mas apreciable en tareas de contexto largo y recuperacion de informacion (OpenAI MRCR al 91,26 % y RULER al 97,86 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 28,5 GB en disco en formato MXFP8 con capas sensibles en BF16; como referencia, el modelo completo en BF16 rondaria los 51,6 GB (25,8B parametros x 2 bytes), por lo que la cuantizacion reduce aproximadamente a la mitad el peso de los tensores cuantizados.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano del checkpoint (28,5 GB) y el uso de kernels Marlin para MXFP8, se requiere una GPU con soporte para cuantizacion de 8 bits y memoria suficiente; no se confirma compatibilidad con GPUs consumer concretas.
- Cabe en consumer GPU: no disponible. El peso del checkpoint (28,5 GB) supera la VRAM de la mayoria de GPUs consumer de 24 GB, por lo que no se puede confirmar su ejecucion en RTX 4090 o similares sin informacion adicional.
- Opciones de despliegue: vLLM 0.34.0 con `--attention-backend TRITON_ATTN`, `--moe-backend marlin`, `--linear-backend marlin`, `--reasoning-parser gemma4`, `--dtype bfloat16`, `--kv-cache-dtype auto`; tambien compatible con `transformers` 5.22.2 y el formato `compressed-tensors`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/diffusiongemma-26B-A4B-it-MXFP8-CT-RTN-AutoRound | ~25,8B totales, ~4B activos | No disponible (RULER a 128K) | MMLU 86,77; GSM8K 95,45; MATH-500 92,80 (MXFP8) | Apache 2.0 | Hugging Face (intel-ai) |
| google/diffusiongemma-26B-A4B-it (BF16) | ~25,8B totales, ~4B activos | No disponible (RULER a 128K) | MMLU 86,82; GSM8K 95,15; MATH-500 92,80 (BF16) | Apache 2.0 (licencia Gemma 4) | Hugging Face (google) |

La unica comparativa directa disponible en la informacion proporcionada es frente al modelo base en BF16, ya que no se han facilitado datos de otros modelos de la misma categoria. Frente al base, la variante MXFP8 reduce el tamano del checkpoint a 28,5 GB con una recuperacion media del 99,36 % en los benchmarks evaluados.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion fiable.
- Sesgos y contenido ofensivo: la model card indica que, por las limitaciones del modelo preentrenado y de los datasets de ajuste, el modelo puede generar salidas obscenas, sesgadas u ofensivas; se recomienda realizar pruebas de seguridad antes de desplegarlo.
- Perdida de rendimiento por cuantizacion: aunque la recuperacion media es del 99,36 %, la degradacion es mayor en tareas de contexto largo y recuperacion de informacion (OpenAI MRCR al 91,26 %), por lo que conviene validar estas tareas antes de usar la version MXFP8 en produccion.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google y pide seguir la licencia del modelo original; el autor advierte de que la licencia no constituye asesoramiento legal y recomienda consultar a un abogado antes de un uso comercial.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Contexto: la longitud maxima de contexto no se indica de forma explicita en la informacion proporcionada; solo se confirma que la evaluacion RULER se realiza a 128K.
- Dependencias de despliegue: el uso documentado requiere versiones concretas de vLLM (0.34.0) y transformers (5.22.2) y backends especificos (TRITON_ATTN, marlin), lo que puede limitar la portabilidad a otros entornos de inferencia.
- Estado del repositorio: con 0 descargas y 0 "likes" en el momento de la consulta, no hay evidencia publica de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/diffusiongemma-26B-A4B-it-MXFP8-CT-RTN-AutoRound
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Repositorio AutoRound: https://github.com/intel/auto-round
- Repositorio Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound (arXiv): https://arxiv.org/abs/2309.05516
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
