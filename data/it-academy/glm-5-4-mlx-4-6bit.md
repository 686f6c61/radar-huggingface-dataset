# it-academy/GLM-5.4-MLX-4.6bit

## Resumen

GLM-5.4-MLX-4.6bit es una conversión no oficial del modelo GLM-5.4 de Z.AI al formato MLX, realizada por la Academy of Information Technologies (ANO APE «Academy IT», Magas, Rusia) para su ejecución en Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 754.000 millones de parámetros totales y aproximadamente 32.000 millones activos, distribuidos en 256 expertos enrutados con top-8, e incluye atención MLA, atención dispersa DSA y un bloque central con bucle (glm_loop).

La conversión reduce el peso original MXFP8 de aproximadamente 727 GB a 427,6 GB mediante cuantización mixta de precisión media de 4,6 bits por peso. Está pensada para ejecutarse en un único Mac Studio M3 Ultra con 512 GB de memoria unificada, lo que convierte a GLM-5.4 en un modelo viable en hardware de sobremesa de gama alta con un compromiso de velocidad de generación de 11-13 tokens por segundo.

Su relevancia radica en que permite probar localmente un modelo MoE de escala masiva sin infraestructura de servidores, aunque con requisitos de memoria muy por encima de una GPU de consumo convencional y con código de modelo específico (`glm_loop.py`) que todavía no está integrado en mlx-lm upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA y atención dispersa DSA; bloque central con bucle (model_type: glm_loop). 26 capas de prelude, 28 capas ejecutadas dos veces y 24 capas de coda (78 capas físicas, 106 llamadas de capa por token) |
| Parametros totales | 754.000 millones |
| Parametros activos | ~32.000 millones (256 expertos enrutados, top-8) |
| Longitud de contexto | No disponible en la información proporcionada (probado hasta 16.112 tokens) |
| Tipos de cuantizacion | Mixta de precisión media 4,6 bits: expertos enrutados en 4-bit affine (grupo 64); atención MLA, consultas del indexador DSA, experto compartido, MLP densos, embeddings y lm_head en 8-bit (grupo 64); normas, router MoE, puertas de bucle, claves y pesos de cabeza en BF16; `e_score_correction_bias` en FP32 |
| Idiomas soportados | Inglés, chino, ruso |
| Licencia | glm-5.4 (other) |
| Formato de pesos | MLX safetensors, 79 shards |

## Arquitectura y entrenamiento

GLM-5.4 emplea una arquitectura MoE con atención MLA (multi-head latent attention) y atención dispersa DSA, sobre la que se añade un bloque central con bucle. El modelo se divide en 26 capas de prelude, seguidas de 28 capas que se ejecutan dos veces y 24 capas de coda, lo que suma 78 capas físicas y 106 llamadas de capa por token. Cada pasada del bucle se mezcla mediante una puerta aprendida, y la segunda pasada reutiliza la selección top-k de DSA de la primera y atiende a dos bancos de KV en un solo softmax: las claves de la primera pasada (seleccionadas por top-k) y las propias dentro de una ventana deslizante de 128 tokens.

La conversión a MLX se realizó con `scripts/convert_glm54.py`, que lee el checkpoint MXFP8 original (FP8 E4M3 con escalas de bloque UE8M0, convertidas exactamente a BF16) capa por capa, renombra los tensores, apila los 256 expertos de cada capa y separa `kv_b_proj` en las proyecciones absorbidas de MLA antes de cuantizar. El código del modelo reside en `mlx_lm_models/glm_loop.py`, implementado sobre los bloques de `deepseek_v32` de mlx-lm, con una caché KV separada por cada pasada. La validación se realizó contra la implementación de referencia de Z.AI (PR #52355 de Transformers) en un modelo aleatorio pequeño en FP32: los logits coinciden en ~2·10⁻⁶ con y sin caché KV, y en ~10⁻⁵ con la selección top-k activada una vez ambas partes usan la misma selección.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento: el chat template abre siempre con etiquetas think; la profundidad se controla con `reasoning_effort` (`low`, `high` o `max`, con `max` por defecto).
- Recuperación de información en contexto largo: las pruebas de needle in a haystack a 4.060 y 16.112 tokens encuentran la aguja.
- Generación de código y aritmética: validado con preguntas cortas en Python y aritmética.
- Multilingüe en inglés, chino y ruso.
- Capacidad de ejecución local en Apple Silicon mediante mlx-lm y servidor compatible con OpenAI (`mlx_lm.server`).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Modalidades: solo texto. No se incluyen la torre de visión (`model.visual.*`) ni la capa MTP.

## Casos de uso

- Evaluación local de un MoE de escala masiva: probar GLM-5.4 en un único Mac Studio M3 Ultra de 512 GB sin depender de API externas, con 11-13 tokens/s de generación y 86-138 tokens/s de procesamiento de prompt.
- Asistente de razonamiento multilingüe en inglés, chino y ruso: usar el servidor compatible con OpenAI para integrar el modelo en aplicaciones internas de análisis o redacción, ajustando `reasoning_effort` según la profundidad requerida.
- Análisis de documentos largos de hasta 16k tokens: la prueba de needle in a haystack a 16.112 tokens confirma la recuperación de información enterrada en texto de relleno, útil para resúmenes o extracción de datos en informes extensos.
- Generación y revisión de código en Python: las pruebas de preguntas cortas con código Python dan respuestas correctas y coherentes, adecuado para asistencia de programación en un entorno local aislado.
- Investigación sobre arquitecturas con bucle y atención dispersa: el código `glm_loop.py` implementa el bucle, la reutilización de selecciones top-k y la ventana deslizante de 128 tokens, útil para estudiar estas técnicas en reproducción controlada.
- Conversaciones en profundidad con modo de razonamiento configurable: `reasoning_effort` permite elegir entre respuestas rápidas (`low`) y razonamiento extenso (`max`) según la tarea, sin necesidad de cambiar de modelo.
- Prototipado sin conexión: el despliegue local con mlx-lm y el servidor OpenAI-compatible permite construir prototipos de agentes o pipelines de texto en máquinas Apple Silicon con memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las mediciones proporcionadas corresponden a pruebas funcionales y de rendimiento en Mac Studio M3 Ultra con 512 GB, macOS 27.2, mlx 0.32.5, mlx-lm `c4c9c76` + `glm_loop.py`, decodificación greedy y `reasoning_effort: low`:

| Prueba | Resultado |
|---|---|
| Preguntas cortas (ruso, inglés, código Python, aritmética) | respuestas correctas y coherentes |
| Needle in a haystack, 4.060 tokens | aguja encontrada |
| Needle in a haystack, 16.112 tokens | aguja encontrada |
| Velocidad de generación | 11-13 tokens/s |
| Procesamiento de prompt | ~138 tokens/s a 4k tokens; ~86 tokens/s a 16k tokens |
| Memoria pico | 428 GB (prompts cortos), 434 GB (4k), 448 GB (16k) |

## Requisitos de hardware

- Memoria unificada: Apple Silicon con 512 GB (probado en Mac Studio M3 Ultra de 512 GB). Los pesos ocupan 428 GB y 16k tokens de contexto alcanzaron 448 GB de pico.
- Límite de memoria GPU: es necesario ejecutar `sudo sysctl iogpu.wired_limit_mb=480000`, ya que macOS asigna por defecto aproximadamente el 75% de la RAM a la GPU y el ajuste se restablece al reiniciar.
- Software: mlx ≥ 0.32.5 y mlx-lm desde git en el commit `c4c9c76`, más `glm_loop.py` copiado al directorio `models/` de mlx_lm.
- Alternativa para Mac con 256 GB: `it-academy/GLM-5.4-MLX-2.5bit` (expertos en 2 bits, 237 GB).
- Despliegue: servidor OpenAI-compatible con `python -m mlx_lm.server --chat-template-args '{"reasoning_effort": "low"}'` o uso en Python con `mlx_lm.load` y `generate`.
- LM Studio: no compatible todavía; requiere soporte de GLM-5.4 en mlx-lm upstream.
- GPU CUDA (A100, H100, RTX 4090): no disponible; el formato es MLX y está orientado a Apple Silicon.
- Latencia y throughput: 11-13 tokens/s de generación y ~86-138 tokens/s de procesamiento de prompt en M3 Ultra de 512 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-MLX-4.6bit | 754B totales / ~32B activos | No disponible (probado a 16.112 tokens) | 11-13 tokens/s en M3 Ultra 512 GB; sin benchmarks MMLU ni perplejidad | glm-5.4 (other) | Hugging Face, 427,6 GB, 190 descargas |
| it-academy/GLM-5.4-MLX-2.5bit | 754B totales / ~32B activos | No disponible | No disponible | glm-5.4 (other) | Hugging Face, 237 GB, pensado para Mac de 256 GB |
| zai-org/GLM-5.4 | 754B totales / ~32B activos | No disponible | No disponible | glm-5.4 (other) | Modelo base original MXFP8, ~727 GB |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Z.AI y no dispone de soporte oficial; el código `glm_loop.py` todavía no está en mlx-lm upstream.
- Requisitos de hardware extremos: exige Apple Silicon con 512 GB de memoria unificada; no cabe en GPU de consumo ni en Mac de 256 GB (para este último existe la variante de 2,5 bits).
- Solo texto: no se incluye la torre de visión ni la capa MTP, por lo que no hay capacidades de imagen.
- Razonamiento obligatorio: el chat template abre siempre con etiquetas think y no hay opción para desactivarlo; hay que reservar espacio en `max_tokens` para el razonamiento y ajustar `reasoning_effort` (`low`, `high` o `max`, con `max` por defecto, que produce razonamiento largo).
- Rendimiento no validado con benchmarks estándar: no hay puntuaciones MMLU ni perplejidad frente al original; las pruebas solo cubren preguntas cortas, needle in a haystack y velocidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; como modelo generativo de texto, presenta los riesgos habituales, no documentados en la ficha.
- Idiomas limitados a inglés, chino y ruso; no hay datos de cobertura para otros idiomas.
- Licencia glm-5.4 (other): es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial antes de usar el modelo en producción.
- LM Studio no es compatible por ahora; la integración requiere una pull request pendiente en mlx-lm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/it-academy/GLM-5.4-MLX-4.6bit
- Versión alternativa para 256 GB: https://huggingface.co/it-academy/GLM-5.4-MLX-2.5bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Pull request de referencia de Transformers: https://github.com/huggingface/transformers/pull/52355
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Academy of Information Technologies: https://ingacademy.ru/
- Versión en ruso de la model card: README.ru.md (en el repositorio de Hugging Face)
