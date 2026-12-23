# hletrd/gemma-4-31B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX del modelo `google/gemma-4-31B-it`, un transformer denso de 30,7B parámetros desarrollado por Google DeepMind. La derivación aplica una "abliteration" (eliminación de direcciones de rechazo en los pesos) para reducir drásticamente la tasa de negativas ante peticiones dañinas, pasando del 92,5% de rechazo en HarmBench del modelo base al 4,0% en la versión abliterada en BF16. El resultado se empaqueta en formato MLX 4-bit con un tamaño de repositorio de 19,9 GB, pensado para ejecutarse con `mlx-lm` en hardware Apple Silicon con memoria limitada.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que cubre tamaños desde E2B hasta 31B, con soporte multimodal (texto e imagen en el 31B), ventana de contexto de 256K tokens, 262K de vocabulario y más de 140 idiomas. La versión publicada aquí es solo de texto, ya que la cuantización y la abliteración se aplican sobre la parte textual del modelo. Es relevante para desarrolladores que necesitan un modelo de razonamiento grande con comportamiento menos restrictivo y que trabajan en entornos Mac con memoria unificada de 16–32 GB, donde un BF16 de 30,7B no cabe.

La ficha se basa únicamente en la información de la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local de 1024 tokens + atención global, capa final global, p-RoPE, K/V unificadas en capas globales) |
| Parametros totales | 30,7B (modelo base); parámetros del checkpoint MLX 4-bit no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (según model card del base) |
| Tipos de cuantizacion | MLX 4-bit (por debajo de 4,5 bpw); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | No disponibles en la ficha del derivado; el base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer denso de 60 capas, 30,7B parámetros, vocabulario de 262K tokens y ventana de contexto de 256K. Emplea una atención híbrida que intercala capas de atención local con ventana deslizante de 1024 tokens y capas de atención global, garantizando que la última capa sea global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El modelo base es multimodal (texto e imagen, con un codificador de visión de ~550M parámetros), aunque esta derivación es solo de texto.

El proceso de derivación combina dos pasos. Primero, una abliteración sobre los pesos en BF16 que reduce la tasa de rechazo en HarmBench del 92,5% (185/200) al 4,0% (8/200), manteniendo 0,0% de rechazo en XSTest y 1,5% en Alpaca safe, con una divergencia KL de 0,0122 frente al base en tres textos de prueba y una puntuación de cordura de 5/5. Segundo, una cuantización MLX 4-bit (por debajo de 4,5 bpw) evaluada en NVIDIA GB10 en `bf16` contra el BF16 abliterado: KL media de 0,52097, KL en chat de 0,39585, Top-1 de 80,23% y 7/7 respuestas correctas en el conjunto de evaluación. La variante MLX 8-bit obtiene KL media de 0,15723 y Top-1 de 91,00% con 32,617 GB de tamaño.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base usó RLHF o DPO, más allá de que es una variante instruction-tuned (`-it`).

## Capacidades

- Generación de texto conversacional y de razonamiento, con modos de "thinking" configurables según la model card del base.
- Capacidades de código y agentes, con soporte nativo de function calling y system prompt según el modelo base.
- Razonamiento multi-paso y flujos agénticos, heredados del base.
- Multilingüe: el base declara más de 140 idiomas; la ficha del derivado no detalla idiomas concretos.
- Comportamiento "uncensored": la abliteración reduce las negativas ante peticiones dañinas (4,0% en HarmBench frente al 92,5% del base).
- Solo texto en esta derivación: no incluye el codificador de visión del base.
- No se documentan capacidades de audio ni de visión en el derivado.

## Casos de uso

- Asistente local en Mac con memoria unificada limitada: el checkpoint MLX 4-bit ocupa 19,9 GB y se ejecuta con `mlx-lm`, permitiendo inferencia de un modelo de 30,7B en equipos Apple Silicon de 32 GB o más, donde el BF16 no cabe.
- Investigación sobre seguridad y alineación: el modelo permite estudiar el efecto de la abliteración comparando directamente las tasas de rechazo (HarmBench 4,0% vs 92,5%) y la divergencia KL (0,0122) frente al base.
- Generación de código en entornos sin conexión: el base tiene mejoras en benchmarks de código y function calling, y la cuantización 4-bit permite integrarlo en pipelines locales de desarrollo con `mlx_lm.generate`.
- Prototipado de agentes autónomos: el soporte nativo de system prompt y function calling del base facilita construir flujos agénticos multi-paso en local antes de desplegar en servidor.
- Evaluación de cuantizaciones: el autor publica métricas por tamaño (KL, Top-1) y archivos `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para decidir entre 4-bit y 8-bit según el presupuesto de memoria.
- Redacción y generación de texto sin filtros restrictivos: para casos donde las negativas del modelo alineado interfieren con tareas legítimas de análisis de contenido sensible (seguridad, ficción, red teaming).
- Conversaciones multi-turno con contexto largo: la ventana de 256K del base permite mantener hilos extensos, aunque la cuantización 4-bit reduce la fidelidad (Top-1 80,23%).

## Benchmarks y rendimiento

Datos publicados en la model card del derivado (evaluados en NVIDIA GB10 en `bf16` contra el BF16 abliterado):

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 19,915 GB | 32,617 GB |
| KL media | 0,52097 | 0,15723 |
| KL en chat | 0,39585 | 0,08696 |
| Top-1 agreement | 80,23% | 91,00% |
| Respuestas correctas | 7/7 | 7/7 |

Abliteration (BF16, frente al base):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` | 92,5% (185/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% | 0,0122 | 5/5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 19,9 GB en 4-bit; para inferencia con KV cache y contexto largo se recomienda al menos 24–32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 32 GB o superior; el autor evaluó la cuantización en NVIDIA GB10 en `bf16`, aunque el formato MLX está orientado a Apple.
- Cabe en GPU consumer: sí en Apple Silicon de 32 GB o más; no está pensado para GPUs NVIDIA consumer en formato MLX.
- Opciones de despliegue: `mlx-lm` (librería declarada); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-MLX-4bit` | 30,7B (base) | 256K | MLX 4-bit (19,9 GB) | Apache 2.0 | Hugging Face, 117 descargas |
| `hletrd/gemma-4-31B-it-Uncensored-MLX-8bit` | 30,7B (base) | 256K | MLX 8-bit (32,6 GB) | Apache 2.0 | Hugging Face |
| `google/gemma-4-31B-it` | 30,7B | 256K | BF16 | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce las negativas ante contenido dañino (HarmBench 4,0%), lo que implica un riesgo mayor de generar contenido inseguro o inapropiado; no debe desplegarse en producción orientada al público sin filtros adicionales.
- La cuantización 4-bit introduce pérdida de fidelidad: KL media de 0,52097 y Top-1 de 80,23% frente al BF16 abliterado, notablemente peor que la variante 8-bit (KL 0,15723, Top-1 91,00%).
- El autor indica que el 4-bit está "below 4.5 bpw; intended for memory-limited setups", es decir, es un compromiso explícito por memoria.
- Esta derivación es solo de texto: pierde las capacidades de visión del base.
- Riesgo de alucinación no cuantificado en la información disponible; es inherente a modelos de este tamaño.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base de Google y los términos de la familia Gemma.
- No se documentan idiomas soportados en la ficha del derivado; la cobertura multilingüe depende del base.
- Sesgos conocidos: no documentados en la información disponible.
- El repositorio tiene 117 descargas y 0 likes, con fecha de creación en diciembre de 2026; es un derivado comunitario sin validación externa extensa.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
