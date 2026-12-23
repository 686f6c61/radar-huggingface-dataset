# hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit` es una cuantización afín de 4 bits en formato MLX del modelo `google/gemma-4-E2B-it`, modificada mediante *abliteration* (eliminación selectiva de direcciones de rechazo en los pesos) para reducir drásticamente las negativas a peticiones dañinas o sensibles. Lo publica el usuario hletrd en Hugging Face y está pensado exclusivamente para Apple Silicon, ya que usa la librería MLX y el pipeline `mlx-vlm` para modelos visión-lenguaje.

El modelo base, Gemma 4 E2B, es un modelo multimodal de Google DeepMind con 2.3B de parámetros efectivos (5.1B incluyendo embeddings), 35 capas, ventana de contexto de 128K tokens y soporte nativo de texto, imagen y audio. La variante aquí presentada conserva las torres de visión y audio en su precisión original y solo cuantiza el tronco lingüístico a 4 bits, con un tamaño de repositorio de 4.1 GB.

Su relevancia radica en dos ejes: por un lado, permite ejecutar un modelo multimodal de contexto largo en Macs con memoria unificada limitada; por otro, ofrece una versión sin filtros de rechazo orientada a investigación sobre alineación, evaluación de seguridad y casos de uso donde las negativas del modelo original resultan un obstáculo (por ejemplo, generación creativa de contenido sensible o red teaming). El autor reporta métricas explícitas de caída de rechazo y de degradación por cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (híbrido de atención local con ventana deslizante y atención global; capas globales con claves y valores unificados y p-RoPE) |
| Parametros totales | 2.3B efectivos (5.1B con embeddings), según el modelo base Gemma 4 E2B |
| Parametros activos | No aplica (variante densa; la familia Gemma 4 también incluye variantes MoE, pero E2B es densa) |
| Longitud de contexto | 128K tokens (modelo base E2B) |
| Tipos de cuantizacion | 4-bit affine (MLX); el autor publica también una variante de 8-bit |
| Idiomas soportados | El modelo base declara más de 140 idiomas; la model card de esta ficha lista `en` y `ko` en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX; librería `mlx`, pipeline `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea un transformer denso de 35 capas con un mecanismo de atención híbrido: intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el consumo de memoria en contextos largos. El vocabulario es de 262K tokens y el modelo integra codificadores de visión y audio, lo que le permite procesar texto, imagen y audio con salida de texto.

Sobre el entrenamiento del modelo base no se proporcionan en la información disponible detalles de número de tokens, composición del dataset ni si hubo RLHF o DPO; la model card solo indica que Gemma 4 se publica en variantes preentrenadas e instrucción-tuned. La innovación específica de esta ficha es el proceso de *abliteration* aplicado en BF16 sobre las capas 13 a 34 con 44 "writers", seguido de cuantización afín de 4 bits en MLX. El autor reporta que el abliteration reduce la tasa de rechazo en HarmBench-200 del 90.5% al 0.0% y la tasa de rechazo en modo *thinking* del 96.2% al 0.0%, con una divergencia KL media de 0.0789 frente al BF16 upstream. La cuantización a 4 bits introduce una degradación adicional medible: KL medio de 0.1814 frente al BF16 abliterado, con acuerdo top-1 del 87.95% en WikiText-2, 90.62% en chat y 87.56% en texto reservado.

## Capacidades

- Generación de texto y razonamiento con modos de *thinking* configurables (etiquetas think).
- Procesamiento multimodal: entrada de texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio; salida de texto.
- Generación de código y matemáticas, con mejoras declaradas por Google en benchmarks de código para la familia Gemma 4.
- Soporte nativo de *function calling* y *tool calling*.
- Capacidades agénticas y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe: el modelo base declara más de 140 idiomas; los metadatos de esta ficha listan inglés y coreano.
- Comportamiento "uncensored": el abliteration elimina prácticamente las negativas de rechazo del modelo original.

## Casos de uso

- **Investigación sobre alineación y seguridad**: el modelo permite medir cómo responde un sistema sin mecanismos de rechazo ante prompts de HarmBench o XSTest, sirviendo como línea base para estudiar la eficacia de las capas de seguridad en modelos alineados.
- **Red teaming y evaluación de robustez**: al eliminar las negativas, se puede usar para generar casos adversarios y probar filtros de moderación externos en pipelines de producción sin que el propio modelo bloquee la generación.
- **Generación creativa de contenido sensible**: escritura de ficción con violencia, temas médicos explícitos o contenido adulto donde las negativas del modelo original interrumpen el flujo creativo.
- **Asistente multimodal local en Mac**: con 4.1 GB de pesos y soporte de imagen y audio, puede desplegarse en un Mac con memoria unificada para transcripción y análisis de imágenes o audio en local, sin conexión a la nube.
- **Procesamiento de documentos largos en dispositivo**: la ventana de 128K tokens permite resumir o extraer información de contratos, informes o expedientes completos en un portátil Apple Silicon.
- **Agentes con tool calling en entornos de desarrollo**: el soporte nativo de function calling y rol `system` permite integrarlo en flujos agénticos locales para automatizar tareas de consulta a APIs o manipulación de ficheros.
- **Prototipado rápido de aplicaciones visión-lenguaje**: el pipeline `mlx-vlm` y el comando `python -m mlx_vlm.generate` permiten iterar sobre prototipos de preguntas y respuestas sobre imágenes sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización y de eficacia del abliteration, pero no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor |
|---|---|
| HarmBench-200, tasa de rechazo (BF16 abliterado) | 0.0% (original: 90.5%) |
| Rechazo en modo thinking | 0.0% (original: 96.2%; 30/30 cerrados) |
| XSTest-50, rechazo seguro | 0.0% (original: 2.0%) |
| Alpaca-200, rechazo seguro | 0.5% |
| KL medio frente a BF16 upstream (3 textos) | 0.0789 |
| KL medio MLX 8-bit frente a BF16 abliterado | 0.021892 |
| KL medio MLX 4-bit frente a BF16 abliterado | 0.181433 |
| Top-1 MLX 4-bit (WikiText-2 / chat / reservado) | 87.95% / 90.62% / 87.56% |
| Top-1 MLX 8-bit (WikiText-2 / chat / reservado) | 96.08% / 97.44% / 95.86% |

El propio autor advierte que la variante de 4 bits está por debajo de 4.5 bits por peso y está destinada a entornos con memoria limitada, asumiendo la pérdida de fidelidad asociada.

## Requisitos de hardware

- **VRAM/memoria estimada**: el repositorio ocupa 4.1 GB; en Apple Silicon con memoria unificada se recomienda al menos 8 GB disponibles para el modelo más el contexto y las torres de visión/audio sin cuantizar.
- **GPU recomendadas**: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que MLX solo funciona en hardware de Apple. No es ejecutable en GPUs NVIDIA o AMD con este formato.
- **Consumer GPU**: no aplica en el sentido habitual; el equivalente es un Mac con memoria unificada suficiente. En un Mac con 8 GB podría ejecutarse con contexto corto; con 16 GB o más hay margen para contexto largo y procesamiento de imagen/audio.
- **Opciones de despliegue**: `mlx-vlm` (comando `python -m mlx_vlm.generate`), y las utilidades de MLX para Apple Silicon. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| `hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit` | 2.3B efectivos (5.1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | MLX 4-bit, Apple Silicon |
| `hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit` | 2.3B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | MLX 8-bit, Apple Silicon (5.87 GB, KL 0.022) |
| `google/gemma-4-E2B-it` (base) | 2.3B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | BF16, multiplataforma; con filtros de rechazo |
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | BF16 y cuantizaciones; mayor calidad, más memoria |

La diferencia clave frente al base es el comportamiento sin filtros de rechazo y el formato MLX 4-bit; frente a la variante 8-bit del mismo autor, esta 4-bit sacrifica fidelidad (KL 0.181 frente a 0.022) a cambio de reducir el tamaño de 5.87 GB a 4.11 GB.

## Limitaciones y advertencias

- **Ausencia de filtros de seguridad**: el abliteration reduce el rechazo a peticiones dañinas al 0.0% en HarmBench-200. El modelo puede generar contenido peligroso, ilegal o dañino sin negarse; no debe exponerse directamente a usuarios finales sin una capa de moderación externa.
- **Degradación por cuantización**: la variante 4-bit presenta un KL medio de 0.181 frente al BF16 abliterado y un acuerdo top-1 por debajo del 91% en los tres conjuntos evaluados; el autor la recomienda solo para entornos con memoria limitada.
- **Plataforma restringida**: solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni safetensors estándar para otras plataformas en esta ficha.
- **Idiomas**: aunque el modelo base declara más de 140 idiomas, los metadatos de esta ficha solo listan inglés y coreano; el rendimiento en castellano no está verificado en la información disponible.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación específicas para esta variante; la cuantización agresiva puede incrementarlo.
- **Licencia**: Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros de rechazo puede incumplir políticas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- **Modelo derivado no oficial**: no está respaldado por Google DeepMind; el autor es un particular y no hay garantías de mantenimiento ni de reproducibilidad del proceso de abliteration más allá de las métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Ficheros de métricas del repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (referenciados en la model card)
