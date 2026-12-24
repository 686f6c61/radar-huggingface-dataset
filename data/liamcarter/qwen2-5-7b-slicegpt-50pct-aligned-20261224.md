# LiamCarter/Qwen2.5-7B-SliceGPT-50pct-aligned-20261224

## Resumen

Qwen2.5-7B-SliceGPT-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se ha aplicado SliceGPT, una técnica de poda estructurada, hasta lograr una reducción objetivo del 50 % del número total de parámetros. El resultado es un modelo de 3.800.376.256 parámetros (frente a los 7.615.616.512 del original, lo que supone una reducción medida del 50,09759 %), con un ancho de flujo residual de 1560 en lugar del ancho original.

Lo desarrolla el usuario LiamCarter y se publica bajo licencia Apache 2.0. El interés del checkpoint reside en que SliceGPT elimina filas y columnas completas de las matrices de pesos, de modo que la reducción de parámetros se traduce directamente en una reducción del tiempo de cómputo, a diferencia de la poda no estructurada. Es, por tanto, un punto de partida útil para estudiar el compromiso entre tamaño y calidad de un modelo de la familia Qwen2.5 de 7B.

La carga requiere un adaptador externo, `slicegpt_qwen`, ya que el autoloading estándar de Transformers no puede reconstruir la arquitectura podada. El checkpoint se almacena en FP16 safetensors (7,6 GB en el repositorio) y se calibró sobre el conjunto de entrenamiento de WikiText2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), podado estructuradamente con SliceGPT; flujo residual de ancho 1560 |
| Parámetros totales | 3.800.376.256 (original: 7.615.616.512) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), con `slicing_config.json` y shards |

Datos adicionales del registro de poda: reducción objetivo del 50 %, reducción medida del 50,09759 %, dispersión de ancho (width sparsity) de 0,5636, conjunto de calibración WikiText2 train, pesos originales guardados el 2026-12-19T07:37:27+00:00 y configuración guardada con Transformers 4.51.0.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B y aplica SliceGPT, un método de poda estructurada que proyecta las representaciones para eliminar filas y columnas enteras de los bloques Transformer. En concreto, se reduce el flujo residual a un ancho de 1560 y se recortan los atajos (shortcuts) de atención y MLP. El checkpoint resultante no se puede cargar con el autoloading estándar de Transformers: necesita el adaptador externo `slicegpt_qwen`, que reconstruye la arquitectura podada a partir de `slicing_config.json` y el índice de shards.

No se ha documentado en la información disponible un proceso de fine-tuning posterior a la poda ni un entrenamiento adicional con RLHF o DPO. La calibración de SliceGPT se realizó sobre el conjunto de entrenamiento de WikiText2 para estimar las matrices de proyección. La reducción se mide sobre el total de parámetros, incluidas las embeddings y la cabeza de salida.

## Capacidades

- Generación de texto en inglés y multilingüe heredada de Qwen2.5-7B (conjunto exacto de idiomas no disponible).
- Razonamiento de múltiples pasos y matemáticas, según las capacidades del modelo base.
- Generación de código, heredada del modelo base.
- Tool calling y function calling, según el comportamiento de Qwen2.5-7B (no verificado específicamente tras la poda).
- Uso en agentes y cadenas de razonamiento, con calidad sujeta a la degradación por poda.
- No se documentan capacidades de visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Investigación sobre poda estructurada: el checkpoint permite evaluar cuantitativamente el efecto de una reducción del 50 % de parámetros sobre Qwen2.5-7B, comparando perplejidad y benchmarks frente al original.
- Despliegue con límites de memoria: al reducir parámetros y ancho residual, cabe en GPUs con menos VRAM que el modelo original de 7B, útil en entornos de inferencia restringidos.
- Servicio de generación de texto en CPU o GPU de gama media: la menor huella de memoria (7,6 GB en FP16) permite ejecutar el modelo en hardware modesto mediante el adaptador y, tras conversión, en runtimes ligeros.
- Benchmarking de técnicas de compresión: sirve como referencia frente a cuantización o poda no estructurada para medir la pérdida de calidad por método.
- Prototipado de asistentes conversacionales de bajo coste: aplicaciones donde la calidad del modelo base es suficiente pero el coste por token es crítico.
- Estudio de degradación lingüística tras poda: análisis de cómo afecta el recorte a tareas multilingües o de código del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 7,6 GB de pesos más memoria para activaciones y KV cache; la longitud de contexto no está documentada, por lo que el tamaño exacto de la caché no se puede calcular.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 en carga básica; GPUs de 16-24 GB (RTX 4090, A10, L4) dan margen para lotes y contexto mayores; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (p. ej. RTX 3070/4060 Ti 8 GB en el límite, RTX 4080/4090 con holgura). La carga en CPU también es viable.
- Opciones de despliegue: requiere el adaptador `slicegpt_qwen` con TransformerCompression; la integración con vLLM, llama.cpp, Ollama o TGI no está documentada y depende de si el adaptador permite exportar a esos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B-SliceGPT-50pct (este) | 3,80 B | No disponible | Apache 2.0 | Requiere adaptador externo para cargar |
| Qwen/Qwen2.5-7B (base) | 7,62 B | No disponible | Apache 2.0 | Carga estándar con Transformers |
| Alternativas de 3-4B densos | No disponible | No disponible | No disponible | No se aportan comparables en la información disponible |

No se dispone de resultados de benchmarks del modelo podado ni de comparativas verificadas frente a otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La poda del 50 % de parámetros previsiblemente degrada la calidad respecto al Qwen2.5-7B original; no hay métricas publicadas que cuantifiquen esa pérdida.
- La carga no es directa: el autoloading estándar de Transformers falla y se necesita el adaptador `slicegpt_qwen` y sus dependencias (configuración guardada con Transformers 4.51.0).
- Deben mantenerse juntos todos los shards, `model.safetensors.index.json` y `slicing_config.json` en la raíz del snapshot.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente mayor tras la poda.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Qwen2.5-7B.
- Idiomas soportados no documentados; la calibración solo con WikiText2 (inglés) puede afectar de forma desigual al rendimiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo día de la consulta; no hay validación comunitaria de su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-50pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796
- Métricas de poda: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-50pct-aligned-20261224/blob/main/pruning_metrics.json
- Procedencia: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-50pct-aligned-20261224/blob/main/provenance.json
- Sumas de verificación: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-50pct-aligned-20261224/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-50pct-aligned-20261224/blob/main/LICENSE
