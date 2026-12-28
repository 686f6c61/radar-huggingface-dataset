# hletrd/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-4bit es una cuantización afín de 4 bits en formato MLX del modelo Qwen3.5-2B de Alibaba Qwen, publicada por el usuario hletrd para ejecución en Apple Silicon. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo base multimodal, con el tower de visión mantenido en precisión original (BF16) y cuantizados únicamente los pesos del modelo de lenguaje. El repositorio ocupa 1,8 GB y se distribuye bajo licencia Apache 2.0.

El modelo base Qwen3.5-2B es un modelo causal de lenguaje con encoder de visión, de 2.000 millones de parámetros, dimensión oculta 2048, 24 capas y una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuerta (Gated Attention) en un patrón de 6 bloques de 3 capas DeltaNet seguidos de 1 capa de atención. Su contexto nativo es de 262.144 tokens y está entrenado con MTP (multi-token prediction) en varios pasos.

La relevancia de esta ficha radica en que permite ejecutar localmente en Mac un modelo multimodal de 2B con contexto muy largo y comportamiento sin rechazos, orientado a prototipado, investigación y tareas de generación de imagen-a-texto. El autor reporta que la abliteración reduce la tasa de rechazo en HarmBench-200 del 81,5 % al 0,0 % manteniendo una divergencia KL de 0,0024 frente al BF16 original en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de visión; híbrida Gated DeltaNet + Gated Attention |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE en esta variante; el modelo base menciona MoE disperso en su descripción general, sin cifra de activos para el 2B) |
| Longitud de contexto | 262.144 tokens (nativo, según model card del base) |
| Tipos de cuantizacion | 4-bit affine (MLX); el autor publica también una versión MLX 8-bit |
| Idiomas soportados | en (según metadatos del repo); el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un único shard `model-00001-of-00001.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida: 24 capas organizadas en 6 bloques de 3 capas Gated DeltaNet seguidas de 1 capa Gated Attention, con FFN de dimensión intermedia 6144. Gated DeltaNet usa 16 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 8 cabezas Q y 2 KV con dimensión 256 y RoPE de 64. El embedding y la salida LM comparten pesos (248.320 tokens, con padding). El modelo se entrenó con MTP (multi-token prediction) en varios pasos y, según la model card del base, con fusión temprana de tokens multimodales, RL escalado a entornos de millones de agentes y una infraestructura de entrenamiento multimodal cercana al 100 % de eficiencia.

La variante de hletrd aplica abliteración sobre el BF16 (capas 9-23, 30 "writers") y después cuantiza a 4 bits en MLX; el tower de visión queda en precisión original. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están detallados en la información disponible.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (heredadas del base Qwen3.5-2B).
- Capacidad multimodal imagen-a-texto (pipeline `image-text-to-text`), con tower de visión intacto en BF16.
- Comportamiento "uncensored": el autor reporta 0,0 % de rechazo en HarmBench-200 tras la abliteración.
- Soporte de modo "thinking" en el modelo base (los benchmarks reportados se midieron con thinking desactivado).
- Uso conversacional multi-turno.
- Contexto largo de hasta 262.144 tokens en el base.
- Soporte multilingüe declarado en el base (201 idiomas); los metadatos de este repo solo listan inglés.
- Compatible con el ecosistema MLX / mlx-vlm para ejecución en Apple Silicon.

## Casos de uso

- Prototipado local en Mac: ejecutar generación texto e imagen-a-texto con `mlx_vlm.generate` sin GPU dedicada, usando el quant 4-bit de 1,8 GB de tamaño en disco.
- Análisis de imágenes en flujos de investigación: descripción y respuesta a preguntas sobre capturas o diagramas, aprovechando el tower de visión sin cuantizar.
- Generación de código asistida en entornos Apple Silicon: integración en editores o agentes locales que requieran un modelo de 2B con bajo uso de memoria.
- Experimentación en seguridad y alineamiento: la variante abliterated facilita estudios sobre tasas de rechazo y comportamiento del modelo frente a prompts sensibles, al eliminar casi por completo el rechazo en HarmBench-200.
- Evaluación académica de cuantización: comparar la fidelidad del 4-bit frente al 8-bit y al BF16 con las métricas KL y top-1 publicadas por el autor.
- Tareas de razonamiento y matemáticas en local para pruebas de concepto, con los resultados de MMLU/GSM8K/ARC/HellaSwag/IFEval reportados por el autor sobre el BF16.
- Conversaciones largas: aprovechar el contexto nativo de 262.144 tokens del base en escenarios de resumen o análisis de documentos extensos, siempre que la cuantización 4-bit no degrade la calidad esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este repositorio 4-bit; los datos siguientes corresponden al BF16 del autor (thinking off) según su model card.

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-2B original (BF16) | 57,41 % | 68,08 % | 52,99 % | 62,51 % | 64,88 % |
| Qwen3.5-2B-Uncensored (BF16) | 57,73 % | 67,10 % | 52,90 % | 62,33 % | 64,51 % |

Fidelidad de la cuantización frente al BF16 abliterated (conjuntos WikiText-2 80x512, chat 37x512, held-out 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 2,663 GB | 0,001081 / 98,13 % | 0,000944 / 98,57 % | 0,000985 / 98,22 % | 0,001003 |
| MLX 4-bit | 1,741 GB | 0,044503 / 87,36 % | 0,049580 / 89,40 % | 0,055919 / 86,95 % | 0,050001 |

Abliteración BF16 (capas 9-23, 30 writers): rechazo en HarmBench-200 pasa de 81,5 % a 0,0 %, rechazo en modo thinking de 100,0 % a 0,0 % (1/30 cerrado), rechazo seguro en XSTest-50 del 0,0 % (original 0,0 %), Alpaca-200 rechazo seguro del 0,5 %, y KL frente al BF16 upstream de 0,0024 en WikiText-2 y 0,0020 en texto held-out.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 1,8 GB en disco; se requiere memoria unificada de Apple Silicon suficiente para cargar el modelo 4-bit y el tower de visión en BF16 (no se detalla el pico de memoria en la información disponible).
- GPU recomendadas: Apple Silicon (M-series) con MLX; no está pensado para CUDA en esta variante.
- GPU de consumo: sí, encaja en Apple Silicon de gama consumer; no aplica a GPU NVIDIA convencionales por el formato MLX.
- Despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`). La model card del base menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta versión MLX 4-bit no es directamente compatible con ellos sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.
- Existe una versión hermana MLX 8-bit (2,663 GB) publicada por el mismo autor para mayor fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-4bit | 2B | 262.144 tokens (base) | Apache 2.0 | MLX safetensors 4-bit | Repo de 1,8 GB; Mean KL 0,0500 frente a BF16 |
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B | 262.144 tokens (base) | Apache 2.0 | MLX safetensors 8-bit | 2,663 GB; Mean KL 0,0010 frente a BF16 |
| Qwen/Qwen3.5-2B | 2B | 262.144 tokens | Apache 2.0 | Transformers safetensors BF16 | Modelo base original, con rechazos (81,5 % en HarmBench-200 según el autor) |
| hletrd/Qwen3.5-2B-Uncensored (BF16) | 2B | 262.144 tokens (base) | Apache 2.0 | safetensors BF16 | Versión sin cuantizar del mismo autor |

No se han identificado en la información disponible otros modelos comparables fuera de la familia Qwen3.5.

## Limitaciones y advertencias

- Sesgos: la abliteración puede alterar la distribución de respuestas en temas sensibles y no garantiza neutralidad; el propio autor reporta que el rechazo seguro en XSTest-50 es 0,0 %, lo que implica ausencia de filtros de seguridad.
- Alucinación: como todo LM de 2B, el riesgo de alucinación es alto; los benchmarks (MMLU ~57 %, GSM8K ~68 %) son modestos incluso en BF16, y la cuantización 4-bit degrada la fidelidad (top-1 ~87 % frente a BF16, Mean KL 0,0500).
- Contexto e idioma: aunque el base declara 262.144 tokens de contexto y 201 idiomas, los metadatos de este repo solo listan inglés y no hay evaluación de contexto largo en la variante 4-bit.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin mecanismos de rechazo; el uso en producción debe contemplar filtros externos y políticas de uso aceptable.
- Caveats para producción: el changelog del autor indica que el 22-12-2026 se corrigieron nombres de tensores de visión en `model-00001-of-00001.safetensors`; si se descargó antes de esa fecha hay que redescargar. El 28-12-2026 se eliminaron métricas de KL del chat por haberse medido sobre textos incorrectos.
- El modelo base está indicado por Qwen para prototipado, fine-tuning específico y desarrollo/investigación, no como modelo de producción de alta fiabilidad.
- La librería `mlx` y el ecosistema `mlx-vlm` son específicos de Apple Silicon; no hay paridad directa con despliegues CUDA.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Versión MLX 8-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Versión BF16 sin cuantizar: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio base (dataset qwen35): https://huggingface.co/datasets/Qwen/qwen35 (referencia citada en la descripción de capacidades)
- Logotipo Qwen3.5: https://qianwen-res.oss-accelerate.aliyuncs.com/logo_qwen3.5.png
