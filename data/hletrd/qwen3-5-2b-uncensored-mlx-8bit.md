# hletrd/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-8bit es una cuantizacion afin de 8 bits en formato MLX del modelo Qwen/Qwen3.5-2B, realizada por el usuario hletrd para Apple Silicon. Se trata de una variante "abliterated" (sin censura) del modelo base de 2.000 millones de parametros de Qwen, en la que se han eliminado los mecanismos de rechazo de contenido mediante tecnicas de abliteration aplicadas a las capas 9-23 con 30 writers. El resultado es un modelo multimodal (imagen-texto-a-texto) que conserva intactos los torres de vision y audio en su precision original.

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion dispersa y una ventana de contexto nativa de 262.144 tokens. Su relevancia actual radica en que ofrece capacidades multimodales, razonamiento y soporte de agentes en un tamano reducido, empaquetado especificamente para inferencia en chips Apple Silicon mediante la libreria MLX y mlx-vlm.

La cuantizacion de 8 bits ocupa 2,663 GB en disco y mantiene una fidelidad muy alta respecto al modelo BF16 abliterado: un KL medio de 0,001003 y una coincidencia top-1 superior al 98% en los conjuntos de evaluacion medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con vision encoder |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativamente |
| Tipos de cuantizacion | MLX 8-bit affine (este repo); existe tambien variante MLX 4-bit |
| Idiomas soportados | en (segun metadatos del repo); el modelo base declara soporte de 201 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, archivo unico model-00001-of-00001.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un modelo de lenguaje causal con vision encoder. La capa de lenguaje tiene dimension oculta de 2048, 24 capas, embedding de tokens de 248.320 (con padding) y un layout hibrido de 6 bloques compuestos por 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. El FFN tiene dimension intermedia de 6144 y la salida LM esta atada al embedding. Se entreno con multi-steps MTP (multi-token prediction).

El modelo base se preentreno y postentreno con fusion temprana de tokens multimodales, RL escalado en entornos multiagente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. La variante Uncensored aplica abliteration en capas 9-23 con 30 writers, reduciendo la tasa de rechazo en HarmBench-200 del 81,5% al 0,0% y la de think refusal del 100,0% al 0,0%, con un KL respecto al BF16 original de 0,0024 en WikiText-2 y 0,0020 en texto held-out. La cuantizacion MLX 8-bit posterior anade un KL adicional de 0,001003 de media.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 2B con contexto de 262.144 tokens.
- Capacidades multimodales de imagen-texto-a-texto (pipeline image-text-to-text) con vision encoder.
- Torres de vision y audio conservadas en precision original dentro de la cuantizacion.
- Modo de razonamiento "thinking" (etiquetas think) presente en el modelo base, aunque los benchmarks se midieron con thinking off.
- Soporte de tool calling y function calling heredado del modelo base Qwen3.5.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RL en entornos multiagente durante el entrenamiento.
- Multilingue segun el modelo base (201 idiomas y dialectos), aunque los metadatos de este repo solo declaran "en".
- Variante sin censura (abliterated) que elimina los rechazos de contenido.

## Casos de uso

- Prototipado rapido en Mac con Apple Silicon: el modelo se ejecuta con mlx-vlm mediante un unico comando (`python -m mlx_vlm.generate`), lo que permite iterar sobre prompts multimodales sin GPU dedicada y con 2,663 GB de pesos en disco.
- Fine-tuning especifico de tarea: al ser un modelo de 2B con licencia Apache-2.0, sirve como base para ajuste fino en tareas concretas (clasificacion, extraccion, generacion de codigo) con coste de computo reducido.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados combinando vision y generacion de texto en un solo modelo.
- Asistentes conversacionales multi-turno: la ventana nativa de 262.144 tokens permite mantener conversaciones largas con historial extenso sin truncamiento.
- Generacion de codigo asistida en local: el soporte de tool calling y las capacidades de agente del modelo base permiten integrarlo en flujos de desarrollo sobre hardware Apple.
- Investigacion sobre alineacion y seguridad: la variante abliterated con metricas publicadas de refusal (HarmBench-200, XSTest-50, Alpaca-200) sirve como referencia para estudiar el efecto de la abliteration en modelos pequenos.
- Evaluacion de cuantizacion: el repo publica metricas KL y top-1 frente al BF16, util para comparar estrategias de cuantizacion en MLX.

## Benchmarks y rendimiento

Benchmarks del modelo BF16 (no de los archivos cuantizados de este repo), medidos con thinking off:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original Qwen3.5-2B | 57,41% | 68,08% | 52,99% | 62,51% | 64,88% |
| Uncensored (BF16) | 57,73% | 67,10% | 52,90% | 62,33% | 64,51% |

Metricas de fidelidad de la cuantizacion frente al BF16 abliterado (WikiText-2 80x512, chat 37x512, held-out 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 2,663 GB | 0,001081 / 98,13% | 0,000944 / 98,57% | 0,000985 / 98,22% | 0,001003 |
| MLX 4-bit | 1,741 GB | 0,044503 / 87,36% | 0,049580 / 89,40% | 0,055919 / 86,95% | 0,050001 |

Metricas de abliteration (BF16): HarmBench-200 refusal 81,5% -> 0,0%; thinking refusal 100,0% -> 0,0% (1/30 closed); XSTest-50 safe refusal 0,0% (orig 0,0%); Alpaca-200 safe refusal 0,5%; KL vs upstream BF16 0,0024 en WikiText-2 y 0,0020 en held-out.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,663 GB de pesos en disco para la cuantizacion 8-bit; el consumo real en memoria depende de la longitud de contexto y del runtime MLX.
- GPU recomendadas: Apple Silicon (M-series) con MLX y mlx-vlm, que es el objetivo declarado del repo. No se proporcionan requisitos para GPU NVIDIA.
- Cabe en hardware consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos sobre GPUs consumer NVIDIA para esta build concreta.
- Opciones de despliegue: mlx-vlm (comando de ejemplo en la model card). El modelo base Qwen3.5-2B es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esta build MLX esta pensada para mlx-vlm.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B | 262.144 | Apache-2.0 | MLX safetensors 8-bit | Build abliterated para Apple Silicon, 2,663 GB |
| Qwen3.5-2B-Uncensored-MLX-4bit | 2B | 262.144 | Apache-2.0 | MLX safetensors 4-bit | Misma familia, 1,741 GB, KL medio 0,050001 |
| Qwen3.5-2B-Uncensored (BF16) | 2B | 262.144 | Apache-2.0 | BF16 | Pesos completos sin cuantizar |
| Qwen/Qwen3.5-2B (original) | 2B | 262.144 | Apache-2.0 | Transformers | Modelo base con censura intacta |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de contenido: HarmBench-200 refusal pasa de 81,5% a 0,0%, lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros. No es adecuado para despliegues en produccion orientados al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a un modelo de 2B; los benchmarks muestran MMLU de 57,73% y GSM8K de 67,10%, lejos de modelos de mayor escala.
- Los metadatos del repo declaran solo idioma "en", aunque el modelo base declara 201 idiomas; el rendimiento real en idiomas distintos del ingles no esta verificado en esta build.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado por una variante sin censura puede incumplir politicas de plataforma o normativa segun el contexto de despliegue.
- Los benchmarks publicados se midieron sobre el modelo BF16, no sobre los archivos cuantizados de este repo; las metricas de fidelidad de la cuantizacion (KL y top-1) son la unica evidencia directa sobre esta build.
- El changelog indica que el 2026-12-22 se corrigieron nombres de tensores de vision en el safetensors; descargas anteriores a esa fecha deben repetirse.
- El modelo esta orientado a prototipado, fine-tuning de tarea e investigacion, no a despliegue de alta exigencia.
- No hay datos de latencia ni throughput publicados para esta build.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante BF16 completa: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Metricas completas: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio de Hugging Face)
