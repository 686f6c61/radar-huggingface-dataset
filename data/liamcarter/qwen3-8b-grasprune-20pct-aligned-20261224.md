# LiamCarter/Qwen3-8B-GRASPrune-20pct-aligned-20261224

## Resumen

Qwen3-8B-GRASPrune-20pct-aligned-20261224 es una variante podada estructuralmente del modelo Qwen/Qwen3-8B publicada por el usuario LiamCarter en Hugging Face. El checkpoint aplica la técnica GRASPrune con un objetivo de reducción del 20 % sobre el total de parámetros del modelo original (incluyendo embeddings de tokens y proyección de salida), reduciendo los 8.190.735.360 parámetros de origen a 6.551.528.448 parámetros restantes (una reducción medida del 20,01294 %).

El interés de esta ficha radica en el enfoque de poda: no elimina pesos de forma aislada, sino que reduce anchuras de capas (FFN, número de cabezas de query, número de cabezas KV y dimensión de cabeza) y conserva los tensores de proyección ya materializados. Esto implica que el modelo resultante tiene capas de anchura variable y no puede cargarse directamente con un modelo denso estándar de Transformers.

Es un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, orientado a validar el pipeline GRASPrune sobre una base Qwen3-8B. Se distribuye bajo licencia Apache 2.0, en formato BF16 safetensors, con un tamaño de repositorio de 13,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-8B con poda estructural GRASPrune (capas de anchura variable) |
| Parámetros totales | 6.551.528.448 (reducción medida del 20,01294 % sobre los 8.190.735.360 originales) |
| Parámetros activos | No es MoE (modelo denso podado) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-8B, no declarada en la model card) |
| Tipos de cuantización | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 safetensors (`pruned_state_dict.safetensors`) |
| Objetivo de poda | 20 % (keep_ratio nativo = 0,764) |
| Revisión base | b968826d9c46dd6066d109eabc6255188de91218 de Qwen/Qwen3-8B |
| Fecha de guardado del checkpoint | 2026-12-19T17:03:54+00:00 |
| Tamaño del repositorio | 13,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y aplica GRASPrune, un método de poda estructural que reduce dimensiones por capa: anchura de la red FFN, número de cabezas de query, número de cabezas KV y dimensión de cabeza. Tras la poda, los tensores de proyección se materializan en el propio `pruned_state_dict.safetensors`, de modo que cada capa puede tener una anchura distinta. El export original conserva los grupos de atención originales y no se aplicó ningún parche de reemplazo de grupos.

La carga requiere reconstruir cada capa con `rebuild_from_meta` de GRASPrune usando las dimensiones declaradas en `meta.json`, aplicar la anchura FFN, el número de cabezas de query, el número de cabezas KV y la dimensión de cabeza por capa, y después cargar el `pruned_state_dict.safetensors` con coincidencia estricta de claves. Un modelo denso estándar de Transformers no puede cargar directamente estas anchuras variables. No se documenta en la información disponible si hubo reentrenamiento, destilación o fine-tuning posterior a la poda, ni detalles sobre el dataset o los tokens de entrenamiento. Los pesos de origen no se han modificado.

## Capacidades

- Generación de texto y razonamiento heredados de la base Qwen3-8B, sujetos a la degradación introducida por la poda del 20 %.
- Capacidad de código y matemáticas esperada por herencia de Qwen3-8B, sin métricas verificadas en la información disponible.
- Soporte multilingüe presumiblemente heredado de la base, aunque no se declara lista de idiomas.
- No se documentan capacidades específicas de tool calling, agentes, visión ni audio en la información proporcionada.
- No se declara modo de razonamiento ni etiquetas think específicas en esta variante.

## Casos de uso

- Investigación en poda estructural: validar el pipeline GRASPrune y comparar la degradación de calidad frente al Qwen3-8B original con `pruning_metrics.json` y `provenance.json` como referencia reproducible.
- Evaluación de eficiencia de inferencia: medir ahorro de memoria y latencia al reducir de 8,19B a 6,55B parámetros en un entorno controlado antes de decidir si el método es viable en producción.
- Despliegue con memoria restringida en GPUs de gama media: el checkpoint de 12-13 GB en BF16 permite pruebas en tarjetas con 16 GB o más, y cuantizado a 8 bits o 4 bits podría caber en GPUs de consumo de 8-12 GB, siempre que se integre el cargador personalizado de GRASPrune.
- Fine-tuning de dominio específico: usar la versión podada como punto de partida para ajustar tareas concretas cuando el coste de entrenamiento de 8B resulta prohibitivo y la pérdida de calidad es aceptable.
- Reproducción de experimentos académicos: servir como baseline "original export" sin parche de reemplazo de grupos de atención para comparar contra variantes posteriores del mismo pipeline.
- Benchmarking de técnicas de compresión: comparar GRASPrune al 20 % con otras técnicas de poda estructurada (por ejemplo, recorte de capas o destilación) sobre la misma base Qwen3-8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 13 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda GPU con 24 GB o más para contexto largo.
- VRAM estimada en cuantización 8 bits: aproximadamente 7-8 GB de pesos; en 4 bits, aproximadamente 4-5 GB, si bien el soporte de cuantización depende de que la herramienta admita las anchuras variables de GRASPrune.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16 cómodo; RTX 3090/4080 con cuantización para pruebas.
- GPU de consumo: posible en RTX 4090 (24 GB) en BF16 con contexto moderado; en 8 GB solo con cuantización agresiva y cargador compatible.
- Opciones de despliegue: no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin adaptación, ya que el modelo requiere el cargador de GRASPrune (`rebuild_from_meta` + carga estricta) y no puede cargarse como Transformers denso estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B (base) | 8.190.735.360 | No disponible aquí | Apache 2.0 | Safetensors | Público en Hugging Face |
| Qwen3-8B-GRASPrune-20pct | 6.551.528.448 | No disponible | Apache 2.0 | BF16 safetensors con anchuras variables | Público en Hugging Face (0 descargas) |
| Alternativas de poda de Qwen3-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- La poda del 20 % implica degradación de calidad esperable en tareas complejas de razonamiento, código y matemáticas; no hay benchmarks publicados que cuantifiquen la pérdida.
- No puede cargarse con un pipeline estándar de Transformers ni con herramientas de inferencia habituales sin implementar el cargador personalizado de GRASPrune y respetar `meta.json`.
- Las anchuras variables por capa complican la compatibilidad con frameworks de cuantización, vLLM, TGI y Ollama.
- No se declaran idiomas soportados ni contexto máximo en la model card; hay que consultar la base Qwen3-8B para valores de referencia.
- Riesgo de alucinación heredado del modelo base y potencialmente agravado por la poda; no hay evaluación específica.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria, y fue creado el 2026-12-24 (checkpoint guardado el 2026-12-19); es un experimento reciente sin evidencia de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre datos de entrenamiento y evalúa conviene verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen3-8B-GRASPrune-20pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revisión base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Métricas de poda: ./pruning_metrics.json (en el repositorio)
- Procedencia: ./provenance.json (en el repositorio)
- Checksums: ./SHA256SUMS (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
