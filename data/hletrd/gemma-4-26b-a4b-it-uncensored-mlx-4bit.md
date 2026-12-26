# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen
`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX de la variante abliterated (sin las capas de rechazo) del modelo MoE `google/gemma-4-26B-A4B-it`, la familia Gemma 4 de Google DeepMind. Lo publica el usuario `hletrd` el 18 de diciembre de 2026 y está pensado para ejecutarse con `mlx-lm` en Apple Silicon, con un tamaño de pesos de 14,671 GB (por debajo de 4,5 bpw), dirigido a equipos con memoria limitada.

El modelo base es un MoE de 26B parámetros totales y unos 4B activos (de ahí "26B-A4B") con atención híbrida que alterna ventana deslizante local y atención global, ventana de contexto de hasta 256K tokens, soporte multilingüe en más de 140 idiomas, modo de razonamiento configurable con etiquetas think y capacidad de function calling nativo. Esta versión concreta elimina parcialmente las respuestas de rechazo mediante abliteración, reduciendo el refusal en HarmBench del 95,0 % al 2,0 %, a costa de una divergencia KL media de 0,0823 frente al modelo original en BF16.

Es relevante porque permite desplegar localmente en Mac un modelo de razonamiento de escala MoE de 26B con licencia Apache 2.0, sin necesidad de GPU NVIDIA ni de conexión a servicios en la nube, manteniendo una tasa de acierto Top-1 del 71,36 % frente a la versión abliterated en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida: ventana deslizante local intercalada con atención global, capa final siempre global, claves y valores unificados en capas globales y Proportional RoPE (p-RoPE) |
| Parametros totales | 26B (variante 26B-A4B del modelo base, según la nomenclatura; no se detalla el desglose exacto en la información disponible) |
| Parametros activos | ~4B (según nomenclatura A4B) |
| Longitud de contexto | 256K tokens (especificación de los modelos medianos de Gemma 4; el modelo base es de esa categoría) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw); también existe versión MLX 8-bit del mismo autor |
| Idiomas soportados | Más de 140 idiomas (especificación de la familia Gemma 4); el campo de idiomas del repositorio figura como "no disponible" |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (14,671 GB); versión BF16 completa en `hletrd/gemma-4-26B-A4B-it-Uncensored` |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-26B-A4B-it` es un MoE con arquitectura híbrida de atención: las capas alternan atención de ventana deslizante local con atención global, y la última capa es siempre global. Las capas globales usan un diseño unificado de Keys y Values y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La familia Gemma 4 completa (según la model card enlazada por el autor) se entrenó con soporte nativo del rol `system`, modo de razonamiento configurable con etiquetas think, y está optimizada para function calling nativo y flujos agénticos.

Sobre esta variante no se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de abliteration aplicado por el autor sobre los pesos BF16: el rechazo ante prompts dañinos en HarmBench pasa del 95,0 % (190/200) al 2,0 % (4/200), mientras que el rechazo seguro en XSTest se mantiene en 0,0 % (0/50, es decir, el modelo base ya no rechazaba ese conjunto) y en Alpaca baja ligeramente del 2,5 % al 2,0 %. La divergencia KL de 3 textos frente al modelo base es de 0,0823, y las pruebas de cordura (sanity) dan 5/5 tanto para el base como para la versión abliterated.

La cuantización a 4 bits aplicada en esta ficha produce una divergencia KL media de 0,85096 y KL de chat de 0,94190 frente a la versión abliterated en BF16, con una tasa de acierto Top-1 del 71,36 % y 7/7 respuestas consideradas correctas en el conjunto de evaluación del autor, medido en NVIDIA GB10 con precisión bf16 como referencia.

## Capacidades
- Generación de texto en inglés y más de 140 idiomas (según la documentación de Gemma 4).
- Razonamiento con modo thinking configurable mediante etiquetas think.
- Generación de código y matemáticas, con mejoras específicas de la familia Gemma 4 en benchmarks de programación.
- Soporte de tool calling y function calling nativo, facilitando flujos agénticos y razonamiento en varios pasos.
- Soporte nativo del rol `system` en el chat, lo que permite controlar mejor el comportamiento del asistente.
- En la familia Gemma 4 el modelo base es multimodal; esta versión cuantizada y abliterated se distribuye como texto solamente (text-only, según la model card).
- Respuestas sin mecanismos de rechazo en la mayoría de prompts, por la abliteration aplicada.

## Casos de uso
- Asistente de código local en Mac con Apple Silicon: el modelo puede razonar sobre repositorios y responder con hasta 256K tokens de contexto, integrándose en editores o CLI mediante `mlx-lm` sin enviar datos a la nube.
- Atención al cliente con contexto largo: la ventana de 256K permite mantener el historial completo de una conversación, manuales de producto y políticas sin truncar, usando el rol `system` para fijar la persona.
- Agentes autónomos de varios pasos: el soporte de function calling y el modo thinking permiten orquestar búsquedas, ejecuciones de código o llamadas a API externas en un bucle cerrado orientado a razonamiento.
- Generación de código en pipelines locales: el tamaño cuantizado (14,671 GB) y la licencia Apache 2.0 permiten incrustar el modelo en herramientas internas de revisión de código o generación de tests sin restricciones de uso comercial.
- Investigación en seguridad y red-teaming: la versión sin filtros permite estudiar respuestas del modelo a prompts adversarios, comparando la tasa de rechazo frente al modelo base (2,0 % vs 95,0 % en HarmBench).
- Generación de contenido creativo sin restricciones editoriales: útil para redacción de ficción, guiones o debates donde los modelos con filtros fuertes suelen rechazar o suavizar contenido.
- Traducción q/multilingüe en entornos con recursos limitados: el soporte de más de 140 idiomas y la cuantización 4-bit permiten usar el modelo en un portátil con poca memoria unificada.
- Extracción estructurada de información de documentos largos: el contexto extendido y la respuesta coherente con instrucciones del sistema hacen viable procesar informes extensos y devolver JSON.

## Benchmarks y rendimiento

Tabla de abliteration (del autor, sobre BF16 antes de cuantizar):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3 texto vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

Tabla de fidelidad de la cuantización (evaluada en NVIDIA GB10 en bf16 frente a la versión abliterated BF16):

| Cuantización | Tamaño | Mean KL | Chat KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 4bit (esta ficha) | 14,671 GB | 0,85096 | 0,94190 | 71,36 % | 7/7 |
| MLX 8bit | 26,811 GB | 0,49104 | 0,44389 | 78,50 % | 7/7 |

No se han publicado en la información disponible resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) del modelo base ni de esta cuantización específica.

## Requisitos de hardware
- VRAM/memoria unificada estimada: los pesos 4-bit ocupan 14,671 GB; con overhead de KV cache y runtime, se recomienda al menos ~18-20 GB de memoria unificada en Apple Silicon para uso cómodo dentro del contexto completo, aunque a contextos largos (256K) la KV cache puede crecer notablemente.
- GPU recomendadas: al ser un formato MLX, está pensado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada alta, por ejemplo M2 Pro/Max con 16-32 GB, o superiores). El autor menciona que sus mediciones de cuantización se realizaron en NVIDIA GB10, pero esta cuantización concreta es para `mlx-lm`, no para CUDA.
- ¿Cabe en consumer GPU? En Mac con 16 GB o más de memoria unificada sí es viable; en GPUs NVIDIA de consumo no se puede usar directamente este formato MLX (habría que usar la versión BF16 o cuantizaciones GGUF de otros autores).
- Opciones de despliegue: `mlx-lm` es la librería oficial indicada por el autor (`mlx_lm.generate`, `mlx_lm.server`, etc.). Para otras plataformas se puede acudir a la versión BF16 del mismo autor o a cuantizaciones de terceros.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| Esta ficha (`hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit`) | 26B A4B (MoE) | 256K | Apache 2.0 | MLX safetensors 4-bit, 14,671 GB | Abliterated; refusal HarmBench 2,0 % |
| `hletrd/gemma-4-26B-A4B-it-Uncensored` (BF16) | 26B A4B | 256K | Apache 2.0 | safetensors BF16 | Referencia de fidelidad; requiere más memoria |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit` | 26B A4B | 256K | Apache 2.0 | MLX safetensors 8-bit, 26,811 GB | Top-1 78,50 %, más fiel pero casi el doble de tamaño |
| `google/gemma-4-26B-A4B-it` (base) | 26B A4B | 256K | Apache 2.0 | safetensors | Con filtros; refusal HarmBench 95,0 % |

## Limitaciones y advertencias
- La abliteration reduce el rechazo en HarmBench del 95,0 % al 2,0 %; el modelo puede producir contenido sensible, ofensivo o dañino que un modelo instruido estándar rechazaría. No es apto para despliegues de atención al público sin filtros externos.
- Riesgo de alucinación propio de un modelo de 26B A4B cuantizado a 4 bits; la cuantización añade una divergencia KL media de 0,85096 frente a la versión BF16 abliterated, lo que implica cierta pérdida de fidelidad y un Top-1 del 71,36 %.
- La ventana de 256K es la especificada para el modelo base; a máxima longitud, el coste de memoria de KV cache puede hacer inviable el uso en máquinas con memoria unificada limitada.
- Licencia Apache 2.0 declarada por el autor de la cuantización; sin embargo, conviene revisar la licencia original de Gemma 4 de Google antes de uso comercial (la model card enlazada enlaza a la licencia oficial de Gemma 4 en ai.google.dev, que puede diferir de Apache 2.0 en algunos términos).
- El formato MLX limita el despliegue a Apple Silicon; no es directamente compatible con CUDA, vLLM ni llama.cpp.
- La model card indica que esta versión es text-only aunque el modelo base es multimodal; no se han probado capacidades de imagen, vídeo o audio.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.
- El autor advierte que la cuantización 4-bit está por debajo de 4,5 bpw y está destinada a configuraciones con memoria limitada; para mayor precisión se recomienda la versión 8-bit.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión BF16 abliterated: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Versión MLX 8-bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia oficial de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md del autor: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv del autor: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
