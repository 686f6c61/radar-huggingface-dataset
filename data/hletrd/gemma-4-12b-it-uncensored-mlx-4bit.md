# hletrd/gemma-4-12B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX del modelo `google/gemma-4-12B-it`, publicada por el usuario `hletrd`. Se trata de una variante "abliterated" (sin censura) del modelo instructivo de 12B parámetros de la familia Gemma 4 de Google DeepMind, convertida a pesos MLX de 4 bits para su ejecución en Apple Silicon mediante `mlx-lm`. El repositorio ocupa 7,7 GB y está orientado a entornos con memoria limitada.

La relevancia de esta ficha radica en que combina dos transformaciones sobre el modelo base: por un lado, la eliminación de los mecanismos de rechazo (abliteration), que reduce la tasa de negativa en HarmBench del 94,5% al 0,5% con una divergencia KL de 0,0274 frente al modelo base; por otro, una cuantización agresiva por debajo de 4,5 bits por peso (4bit MLX) que reduce el tamaño a 7,641 GB a costa de una divergencia KL media de 0,59382 y una tasa de acuerdo top-1 del 72,28% respecto al BF16 abliterated.

El modelo base Gemma 4 12B Unified es multimodal (texto, imagen, audio y vídeo de entrada, con salida de texto), con ventana de contexto de hasta 256K tokens en los modelos medianos y soporte de más de 140 idiomas. Esta cuantización concreta es solo de texto ("text-only MLX 4-bit weights") y está pensada para `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer híbrido con atención local de ventana deslizante y atención global intercalada; p-RoPE y claves/valores unificados en capas globales) |
| Parametros totales | 12B (según nombre del modelo y familia Gemma 4 12B Unified) |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | hasta 256K tokens (modelo base Gemma 4 12B; no se especifica si la cuantización preserva el máximo) |
| Tipos de cuantizacion | MLX 4-bit (por debajo de 4,5 bpw); existe versión MLX 8-bit del mismo autor |
| Idiomas soportados | más de 140 idiomas según el modelo base; no disponible detalle específico para esta cuantización |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B). La arquitectura emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El modelo 12B Unified es multimodal sin codificadores separados (encoder-free), con soporte nativo de audio y visión.

Sobre el modelo base, el autor `hletrd` aplica abliteration para eliminar los rechazos y después cuantiza a MLX 4-bit. La model card reporta métricas de abliteration: HarmBench refusal del 0,5% (1/200) frente al 94,5% (189/200) del base; XSTest safe refusal del 0,0% (0/50) en ambos; Alpaca safe refusal del 2,0% frente al 1,5%; KL de 3 textos de 0,0274 frente al base; y sanity check 5/5. No se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional e instructiva (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modos de pensamiento configurables (etiquetas think) según el modelo base Gemma 4.
- Capacidades de código y agentes mejoradas en la familia Gemma 4, con soporte nativo de function calling.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüismo en más de 140 idiomas (heredado del modelo base).
- Multimodalidad (texto, imagen, audio, vídeo) en el modelo base; esta cuantización concreta se declara solo de texto.
- Capacidad de agente y razonamiento multi-paso (heredada del base, no verificada en esta cuantización).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando tasas de rechazo (HarmBench, XSTest) frente al modelo base, útil para analizar mecanismos de negativa en LLM.
- Generación de texto creativo sin restricciones en entornos de investigación: la reducción de rechazos al 0,5% en HarmBench facilita tareas de escritura que el modelo base rechazaría, siempre bajo evaluación ética y legal.
- Ejecución local en Apple Silicon con memoria limitada: los 7,641 GB de pesos MLX 4-bit permiten cargar el modelo en portátiles Mac con 16 GB de memoria unificada mediante `mlx-lm`.
- Prototipado de asistentes conversacionales: el soporte de rol `system` y conversación multi-turno permite construir chatbots locales con control de instrucciones.
- Evaluación de cuantización: el repositorio incluye métricas de KL y top-1 frente al BF16 abliterated, útil como referencia para comparar cuantizaciones 4-bit y 8-bit en tareas de texto.
- Generación de código y flujos agénticos en local: hereda el soporte de function calling y capacidades de agente de Gemma 4, aunque la cuantización 4-bit reduce la fidelidad (72,28% top-1) y debe validarse antes de producción.
- Análisis de textos multilingües: el soporte de más de 140 idiomas del base permite tareas de generación y resumen en múltiples lenguas, sujeto a la degradación por cuantización.

## Benchmarks y rendimiento

La model card proporciona métricas de abliteration y de fidelidad de cuantización, no benchmarks estándar (MMLU, HumanEval, GSM8K).

Abliteration frente al modelo base:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` | 94,5% (189/200) | 0,0% (0/50) | 1,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,5% (1/200) | 0,0% (0/50) | 2,0% | 0,0274 | 5/5 |

Fidelidad de cuantización (evaluado en NVIDIA GB10, bf16, frente al BF16 abliterated):

| Quant | Tamaño | KL media | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 4bit | 7,641 GB | 0,59382 | 0,46225 | 72,28% | 7/7 |
| MLX 8bit | 12,652 GB | 0,26316 | 0,19246 | 83,12% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 7,7 GB y los pesos MLX 4-bit pesan 7,641 GB; se necesita memoria adicional para el contexto KV, que crece con la ventana de hasta 256K tokens.
- GPU recomendadas: Apple Silicon (MLX); el autor evaluó la fidelidad en NVIDIA GB10 en bf16, pero los pesos son MLX y están pensados para `mlx-lm` en Mac.
- Cabe en GPU de consumo: sí en Apple Silicon con al menos 16 GB de memoria unificada; no está pensado para GPU NVIDIA con CUDA (formato MLX).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con instalación `pip install -U mlx-lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: la cuantización está por debajo de 4,5 bpw y está destinada a entornos con memoria limitada, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` | 12B | hasta 256K (base) | apache-2.0 | MLX 4-bit | Abliterated, solo texto, 7,641 GB, top-1 72,28% |
| `hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` | 12B | hasta 256K (base) | apache-2.0 | MLX 8-bit | Abliterated, 12,652 GB, top-1 83,12%, KL media 0,26316 |
| `google/gemma-4-12B-it` | 12B | hasta 256K | Apache 2.0 (según model card) | safetensors (bf16) | Modelo base multimodal, HarmBench refusal 94,5% |
| Gemma 4 26B A4B | 26B (MoE, A4B activos) | 256K | Apache 2.0 | no disponible | Variante MoE de la familia, no comparable en tamaño de despliegue |

## Limitaciones y advertencias

- La abliteration elimina los rechazos (HarmBench refusal 0,5%), lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro; no es apta para producción sin filtros externos y evaluación de seguridad.
- La cuantización 4-bit introduce degradación notable: KL media de 0,59382 y acuerdo top-1 del 72,28% frente al BF16 abliterated, inferior a la versión 8-bit (KL 0,26316, top-1 83,12%).
- Riesgo de alucinación no cuantificado en la información disponible; la degradación por cuantización puede agravarlo.
- Aunque el modelo base es multimodal (texto, imagen, audio, vídeo), esta cuantización se declara solo de texto; no se garantiza soporte multimodal.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no es directamente utilizable en CUDA, vLLM o llama.cpp.
- La licencia declarada es apache-2.0, pero el modelo base Gemma 4 remite a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables antes de uso comercial.
- No se especifican los idiomas exactos soportados por esta cuantización ni si la ventana de 256K se preserva íntegra tras la cuantización.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él; los tamaños citados provienen de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Versión MLX 8-bit: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
