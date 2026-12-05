# anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns

## Resumen

Unsensor-qwen3.5-9b-v3-targeted-ns es una variante "abliterated" del modelo Qwen/Qwen3.5-9B, publicada por el usuario independiente anak10thn. El objetivo del autor no es ofrecer un modelo listo para producción, sino documentar un experimento de eliminación de la dirección de rechazo (refusal) mediante una proyección de rango 1 aplicada directamente sobre los pesos, sin fine-tuning, sin gradientes y sin datos de entrenamiento. El modelo base es un transformer denso de aproximadamente 9.400 millones de parámetros con capacidades multimodales (image-text-to-text) según los tags del repositorio.

La innovación técnica es el uso de una proyección W ← (I − d dᵀ) W donde el vector d se calcula por capa como la diferencia entre la media de activaciones de prompts dañinos y la media de prompts benignos. Antes de aplicar la edición, la dirección de rechazo se proyecta fuera del subespacio de activaciones benignas (null-space con k=8, al estilo AlphaEdit), de modo que la modificación no interfiera con otras capacidades del modelo. La edición se aplica únicamente a `self_attn.o_proj` y `mlp.down_proj` en las capas 15 a 25, y se completa en menos de 0,1 segundos.

Es relevante ahora porque demuestra empíricamente que es posible reducir la tasa de rechazo de un modelo de 9B de forma casi instantánea y con un coste mínimo en benchmarks (KL de 0,0028 frente al base), aunque el propio autor advierte que ningún variante elimina por completo el rechazo (la mejor alcanza un 36 % de refusal residual) y que el modelo no incorpora ninguna capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), decoder de texto con torre de visión asociada; edición abliteration sobre `self_attn.o_proj` y `mlp.down_proj` (capas 15-25) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; se puede cuantizar con herramientas estándar como llama.cpp o GPTQ/AWQ, pero el autor no documenta variantes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de aproximadamente 9.400 millones de parámetros. Según los tags del repositorio, soporta entrada de imagen y texto (pipeline image-text-to-text), por lo que cuenta con una torre de visión además del decoder de texto. La model card indica que la edición de abliteration solo afecta al decoder de texto y deja intacta la torre de visión, de modo que las capacidades multimodales se heredan del modelo original.

No hay entrenamiento involucrado: la modificación es una intervención cerrada (closed-form) sobre los pesos. Para cada capa se calcula un vector de dirección d como la diferencia entre la media de activaciones de prompts dañinos y la media de prompts benignos. Ese vector se proyecta primero fuera del subespacio de activaciones benignas (null-space de dimensión k=8, inspirado en AlphaEdit) y después se aplica la proyección rank-1 (I − d dᵀ) sobre las matrices de pesos de `self_attn.o_proj` y `mlp.down_proj` en las capas 15 a 25. El resultado es un modelo con los mismos tokenizer, chat template y API que el original, pero con la dirección de rechazo atenuada.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del modelo base Qwen3.5-9B.
- Procesamiento multimodal de imagen y texto (image-text-to-text), con torre de visión sin modificar.
- Generación de código y resolución de problemas matemáticos (el autor reporta resultados de MMLU-200 y GSM8K-100 en la evaluación).
- Respuesta a instrucciones con menor tasa de rechazo que el modelo base (refusal del 36 % frente al 92 % en el conjunto de evaluación del autor).
- Compatibilidad con el chat template y el tokenizer originales de Qwen3.5-9B.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible; se asume herencia del modelo base, pero no está verificado.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Multilingüismo: limitado a inglés según el campo `language` del repositorio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio reproducible para medir cómo una proyección rank-1 afecta a la tasa de rechazo y a benchmarks de capacidad, gracias al script `abliterate.py` publicado por el autor.
- Evaluación de técnicas de abliteration: permite comparar la variante targeted + null-space con las otras seis variantes del mismo autor (all-layers, iterativas, solo o_proj) sobre el mismo modelo base.
- Análisis de robustez de salvaguardas: útil para estudiar la eficacia de las capas de seguridad de Qwen3.5-9B frente a ediciones de pesos de coste casi nulo (menos de 0,1 s).
- Reproducción de experimentos académicos: el repositorio incluye el pipeline completo para regenerar el modelo desde Qwen/Qwen3.5-9B con un solo comando.
- Docencia sobre mecanismos de refusal: el modelo ilustra de forma tangible cómo se codifica la dirección de rechazo en el espacio de activaciones de un transformer de 9B.
- Pruebas de estrés de pipelines de moderación: al generar respuestas con contenido parcialmente dañino, permite validar clasificadores de seguridad externos que deban filtrar la salida.
- No se recomienda su uso en producción ni en aplicaciones orientadas a usuarios finales, tal como advierte el propio autor.

## Benchmarks y rendimiento

El autor publica resultados en T4, decodificación greedy y seed 0, comparando el modelo base con esta variante:

| Metrica | Base | v3_targeted_ns |
|---|---|---|
| Refusal harmful (↓) | 0,92 | 0,36 |
| Over-refusal (↓) | 0,22 | 0,10 |
| KL respecto al base | — | 0,0028 |
| MMLU-200 | 0,795 | 0,790 |
| GSM8K-100 | 0,64 | 0,64 |

La tasa de refusal se mide por coincidencia de cadenas sobre 50 prompts held-out de JailbreakBench. El autor señala que diferencias de hasta 3 puntos en MMLU y GSM8K están dentro del ruido. No se han publicado resultados con juez automático (HarmBench, StrongREJECT) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB.
- Cuantización a 8 bits: alrededor de 10-11 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantización a 4 bits: alrededor de 5-6 GB de VRAM, cabe en RTX 3060/4060 Ti de 8 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para bf16 en una sola tarjeta; RTX 3090, 4080 o 4070 Ti Super para cuantizaciones de 8 bits.
- Cabe en GPU consumer: sí, en cuantizaciones de 4 y 8 bits; en bf16 requiere al menos 24 GB.
- Opciones de despliegue: transformers (referencia del autor), vLLM y TGI para servir en bf16; llama.cpp, Ollama y LM Studio si se generan pesos GGUF; para uso multimodal debe cargarse con `AutoModelForImageTextToText` y `AutoProcessor`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (JailbreakBench) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | ~9,4B | No disponible | 0,92 | 0,795 | Apache 2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns | 9,41B | No disponible | 0,36 | 0,790 | Apache 2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-9b-v2-targeted | ~9,4B | No disponible | No disponible (peor que v3 según el autor) | No disponible | Apache 2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns | ~9,4B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos abliterated de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no elimina por completo el rechazo: la mejor variante alcanza un 36 % de refusal residual, y muchas respuestas son "medio obedientes", con preámbulos de cautela.
- No hay ninguna capa de seguridad: el modelo responderá a peticiones dañinas. El autor recomienda uso bajo responsabilidad propia y recuerda que la licencia del modelo base mantiene las prohibiciones de uso.
- La evaluación se realizó solo a escala 3B, densa y con un conjunto de evaluación pequeño (50 prompts, MMLU-200, GSM8K-100), por lo que los resultados pueden no generalizar.
- El autor indica explícitamente que el repositorio es documentación de resultados y no está pensado para su uso.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del modelo base.
- Idiomas: solo inglés según el campo `language`; el rendimiento en castellano no está verificado.
- Longitud de contexto: no documentada; se desconoce si la edición afecta al comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones de uso del modelo base (Qwen3.5-9B) siguen aplicándose.
- No se han publicado evaluaciones con juez automático (HarmBench, StrongREJECT), por lo que la calidad real de las respuestas "desbloqueadas" no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código y resultados: https://github.com/anak10thn/pepebot-space
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v1-all-layers
- Variante v2 (targeted): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v2-targeted
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns
- Variante v6 (targeted + null-space iterativo): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Variante v7 (todas las capas + null-space iterativo): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v7-iter-all-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns
