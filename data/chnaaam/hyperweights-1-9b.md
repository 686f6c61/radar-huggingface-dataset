# chnaaam/hyperweights-1-9B

## Resumen

hyperweights-1-9B es una versión comprimida del modelo Qwen3.5-9B publicada por el usuario chnaaam en Hugging Face. Se trata de una cuantización extrema a 2,071 bits por peso (BPW) que reduce el modelo original de aproximadamente 17,9 GB en BF16 a 2,3 GB, manteniendo el mismo número de parámetros (8.953.803.264) pero almacenándolos con una codificación de muy baja precisión. El problema que aborda es el de la eficiencia de memoria en inferencia: permitir ejecutar un modelo de 9B en hardware con muy poca VRAM.

La relevancia de esta ficha es doble. Por un lado, los resultados publicados por el autor muestran una degradación moderada en benchmarks de razonamiento y conocimiento (media de 75,71 frente a 80,80 del BF16), lo que resulta notable para una compresión de 2 bits. Por otro, la model card indica explícitamente que el método de compresión y el código de restauración no son públicos, lo que limita seriamente su reproducibilidad y su uso en producción.

El modelo hereda la arquitectura y las capacidades del base Qwen3.5-9B, pero al ser una cuantización propietaria en formato cerrado (`model.hwq`), no es directamente compatible con los runners estándar de la comunidad (llama.cpp, vLLM, TGI) sin el código de restauración del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); detalles no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,071 bits por peso (formato propietario `model.hwq`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.hwq` (formato propietario, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-9B, un transformer de 8,95 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba. La model card de esta cuantización no detalla la arquitectura interna del base (número de capas, dimensiones ocultas, tipo de atención, etc.), por lo que esos datos deben consultarse en la ficha del modelo original.

El proceso de compresión aplicado por chnaaam reduce cada tensor a una media de 2,071 bits por peso, con un total de 2.317.875.524 bytes contabilizando todos los tensores. El autor proporciona el sha256 del archivo `model.hwq` en el fichero `SHA256` para verificación de integridad. No se especifica si hubo entrenamiento adicional, destilación, calibración con datos o ajuste fino tras la cuantización; tampoco se publica el algoritmo de compresión ni el código de restauración, lo que impide auditar el método o reproducir los resultados.

## Capacidades

- Generación de texto y razonamiento general, heredados del base Qwen3.5-9B.
- Razonamiento matemático (GSM8K, MATH500) y conocimiento factual (MMLU-Redux) con degradación moderada respecto al BF16.
- Generación de código (HumanEval+, MBPP+) y seguimiento de instrucciones (IFEval).
- Razonamiento científico de nivel experto (GPQA-Diamond), con la mayor caída relativa frente al base.
- Capacidades multilingües: no disponibles en la información proporcionada (el base Qwen3.5 sí las soporta, pero esta cuantización no las documenta).
- Tool calling, function calling y comportamiento agéntico: no documentados en esta ficha; dependen del base y de la fidelidad de la cuantización.
- Modo thinking: los benchmarks publicados corresponden a modo non-thinking; no se documenta el comportamiento en modo thinking.

## Casos de uso

- Investigación en cuantización extrema: sirve como referencia empírica de hasta dónde se puede comprimir un modelo de 9B manteniendo una media de benchmarks cercana al 94% del BF16 (75,71 frente a 80,80).
- Despliegue en entornos con VRAM muy limitada: con 2,3 GB de pesos, cabría en GPUs de gama de entrada o incluso en memoria unificada de placas integradas, siempre que se disponga del código de restauración del autor.
- Evaluación comparativa de métodos de compresión: útil para contrastar contra otras técnicas de 2 bits como Ternary-Bonsai-2-9B PQ2_0, con resultados publicados en la misma tabla.
- Prototipado rápido de pipelines de generación de texto donde el coste de memoria sea el factor limitante y la pérdida de precisión sea aceptable.
- Reproducción de benchmarks: el autor publica medias sobre 10 semillas, lo que permite replicar la evaluación si se obtiene acceso al formato y al código de restauración.
- Análisis de robustez de modelos comprimidos: estudiar la caída diferencial por tarea (por ejemplo, GPQA-D cae de 62,1 a 47,3, mientras GSM8K apenas baja de 95,4 a 95,0).

## Benchmarks y rendimiento

Resultados publicados por el autor, modo non-thinking, media sobre semillas:

| Modelo | Semillas | MMLU-Redux | GSM8K | MATH500 | GPQA-D | HumanEval+ | MBPP+ | IFEval | Media |
|---|---|---|---|---|---|---|---|---|---|
| hyperweights-1-9B (2,071 BPW) | 10 | 82,0 | 95,0 | 88,1 | 47,3 | 82,0 | 56,6 | 79,0 | 75,71 |
| Ternary-Bonsai-2-9B PQ2_0 (≈2,16 BPW) | 10 | 80,6 | 94,2 | 87,8 | 45,7 | 76,8 | 59,6 | 81,1 | 75,11 |
| Qwen3.5-9B BF16 | 4 | 86,0 | 95,4 | 92,2 | 62,1 | 81,2 | 64,0 | 84,6 | 80,80 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB solo para los pesos; hay que añadir KV cache y overhead del runtime, por lo que el consumo real será mayor y no está documentado.
- GPU recomendadas: no disponibles en la información proporcionada; al no publicarse el runtime de restauración, no se puede confirmar compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: por tamaño de pesos sí (2,3 GB), pero la compatibilidad depende del código de restauración propietario, no distribuido.
- Opciones de despliegue: llama.cpp, vLLM, TGI y Ollama no soportan el formato `model.hwq` de forma nativa; se requiere el código de restauración del autor, que no es público.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | BPW / precisión | Media benchmarks | Licencia | Formato |
|---|---|---|---|---|---|
| hyperweights-1-9B | 8,95B | 2,071 BPW | 75,71 | Apache 2.0 | `model.hwq` propietario |
| Ternary-Bonsai-2-9B PQ2_0 | ~9B (según nombre) | ≈2,16 BPW | 75,11 | no disponible | no disponible |
| Qwen3.5-9B BF16 | 8,95B | 16 bits | 80,80 | Apache 2.0 | safetensors (presumiblemente) |

## Limitaciones y advertencias

- El método de compresión y el código de restauración no son públicos, lo que impide auditar la cuantización, reproducir los resultados y desplegar el modelo sin acceso al runtime del autor.
- El formato `model.hwq` no es estándar y no es compatible con las herramientas habituales de inferencia (llama.cpp, vLLM, TGI, Ollama).
- Degradación notable en GPQA-Diamond (47,3 frente a 62,1 del BF16), lo que sugiere pérdida de precisión en razonamiento científico de nivel experto.
- Caída en MBPP+ (56,6 frente a 64,0) e IFEval (79,0 frente a 84,6), relevante para generación de código e instrucciones.
- No se documentan sesgos, idiomas soportados ni comportamiento en modo thinking.
- Riesgo de alucinación no cuantificado en la información disponible; la compresión a 2 bits puede amplificarlo en tareas de conocimiento factual.
- Licencia Apache 2.0 declarada, pero la opacidad del formato y del código de restauración limita el uso comercial práctico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chnaaam/hyperweights-1-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
