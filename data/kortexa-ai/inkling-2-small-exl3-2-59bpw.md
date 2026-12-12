# kortexa-ai/Inkling-2-Small-EXL3-2.59bpw

## Resumen

Inkling-2-Small-EXL3-2.59bpw es una exportación cuantizada en formato EXL3 del modelo base thinkingmachines/Inkling-2-Small, publicada por el usuario kortexa-ai. Se trata de un artefacto de inferencia de texto pensado para ejecutarse en dos nodos NVIDIA DGX Spark de 128 GB cada uno, no de un modelo listo para usar con Transformers, vLLM o el servidor estándar de ExLlamaV3. La cuantización aplica un bitrate medio de 2,59375 bits sobre los pesos de los expertos, manteniendo los tensores densos en su precisión publicada.

El modelo conserva las 48 capas y los 384 expertos por capa del checkpoint original, con una asignación diferenciada de K3 y K2 según la frecuencia de enrutamiento observada en calibración. El repo ocupa 208,5 GB (194,052 GiB reales según el autor) e incluye el tokenizador, los índices de integridad SHA-256 y los manifiestos de conversión y procedencia.

Su relevancia es doble: por un lado demuestra una ruta de cuantización extrema (por debajo de 3 bits por peso de experto) con pérdida de calidad medida y acotada; por otro, documenta con detalle un despliegue multi-nodo real sobre hardware consumer/prosumer (GB10), incluyendo validaciones de recuperación de contexto, integridad de pesos y rendimiento. La licencia del modelo original es Apache-2.0 y el códec de EXL3 es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 48 capas, 384 expertos por capa |
| Parametros totales | no disponible (repo de 208,5 GB; tamaño original no declarado en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens validados en modelo completo; objetivo de runtime 512K sin validar; máximo anunciado en metadatos de origen 1.048.576 |
| Tipos de cuantizacion | EXL3 con bitrate medio de 2,59375 bits en expertos (K3 en capa 0 y capas 40-47; K3/K2 mixto en capas 1-39); activaciones NVFP4/MXFP8 nativas; unembedding en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos originales); códec EXL3 bajo MIT |
| Formato de pesos | EXL3 propietario (checkpoint.json + ranks/rank-0.json y rank-1.json), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 48 capas y 384 expertos por capa. La exportación EXL3 conserva la totalidad de los expertos y aplica una política de cuantización dependiente de la capa: la capa 0 y las capas 40 a 47 usan K3, mientras que en las capas 1 a 39 los 192 expertos con mayor frecuencia de enrutamiento en calibración usan K3 y el resto K2. Esta asignación busca concentrar la precisión en los expertos más utilizados. El resultado es un bitrate medio de 2,59375 bits por peso de experto.

La cuantización de activaciones NVFP4/MXFP8 se mantiene nativa y la unembedding produce salidas en FP32. Los tensores auxiliares de visión y draft se preservan, pero el runtime actual solo soporta inferencia de texto. La validación se hizo sobre un panel disjunto de 8.192 tokens de texto real de 17 conversaciones con 1.088 posiciones fijas de comparación, emulando la acumulación FP4 del origen. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en el runtime validado.
- Recuperación de información en contexto largo: la prueba de 8K recuperó agujas al principio, en medio y al final del prompt.
- Razonamiento aritmético básico dentro del prompt (la validación respondió correctamente a una pregunta aritmética sobre el contenido inyectado).
- Modo de pensamiento configurable: la CLI abre explícitamente el bloque de texto del asistente para esfuerzo de pensamiento cero (etiquetas think gestionadas por el runtime).
- Capacidades multimodales y de draft preservadas en los tensores, aunque no habilitadas en este runtime.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en cuantización extrema: el artefacto sirve para estudiar el impacto de bitrates por debajo de 3 bits en modelos MoE, con métricas de NLL, KL y acuerdo top-1 ya publicadas y reproducibles.
- Despliegue en clústeres de dos DGX Spark: el recetario standalone permite levantar inferencia de texto en hardware GB10 sin GPU de centro de datos, útil para laboratorios con presupuesto limitado.
- Evaluación de recuperación en contexto largo: con 8K validados y pruebas de aguja en múltiples posiciones, es adecuado para experimentos de needle-in-a-haystack a esa longitud.
- Pruebas de integridad y procedencia de pesos: el checkpoint incluye hashes SHA-256 de 2.363 artefactos y manifiestos de conversión, lo que facilita auditorías de cadena de custodia en entornos regulados.
- Benchmarking de decodificación especulativa: el adaptador DSpark opcional permite medir aceleraciones en prosa y código (16,59 a 18,33 tok/s y 16,59 a 19,76 tok/s respectivamente) con verificación de que los 4.096 IDs de salida coinciden.
- Desarrollo de recetas multi-nodo con EP2 y TP2: el runtime nativo TensorFold sirve como base para probar estrategias de paralelismo de expertos y tensores sobre enlaces Gloo.
- Validación de codecs de cuantización: los tests del códec K2/K3 (20 casos de proyección/fila por host, error L2 relativo máximo de 1,75e-06) son útiles para verificar implementaciones independientes de EXL3.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| NLL de referencia nativa | 1,341903329 |
| NLL convertida | 1,348285437 |
| Incremento de NLL | 0,006382108 |
| Divergencia KL media | 0,022117095 |
| Acuerdo top-1 | 95,956% |

Rendimiento medido en dos GB10 (A-B-B-A, salidas de 256 tokens, asignación de 512K):

| Petición | Plain tok/s | DSpark tok/s |
|---|---:|---:|
| Prosa corta | 16,59 | 18,33 |
| Código | 16,59 | 19,76 |
| 8K | 11,77 | 12,37 |
| 32K | 7,47 | 6,74 |

Prueba de modelo completo en dos Spark: 8.128 tokens de prompt, 13 tokens generados, prefill de 324,924 s, generación total de 334,030 s, pico de memoria GPU asignada de 92,228/98,198 GiB. La receta portable standalone logró 8.128 tokens de prompt y 11 generados con prefill de 409,514 s y pico de 91,090/97,754 GiB.

## Requisitos de hardware

- Dos nodos NVIDIA DGX Spark con GB10 de 128 GB cada uno; el modelo no cabe en una sola GPU.
- Memoria GPU: pico medido de 92,228 GiB en el nodo más cargado durante la prueba de 8K.
- Memoria host: mínimo observado de 6,17 GiB libres; disponibilidad de 23,260/16,373 GiB al finalizar la prueba de modelo completo.
- Disco: al menos 125 GiB libres por host para el shard del modelo, además de espacio para Docker y compilación.
- No cabe en GPU consumer convencionales (RTX 4090, 3090); requiere el clúster de dos GB10 o hardware con memoria agregada equivalente.
- Opciones de despliegue: recetario standalone kortexa-ai/inkling2-exl3-spark y receta nativa TensorFold con EP2 de expertos completos, TP2 de atención y KV en BF16 exacto. No es compatible con vLLM, ExLlamaV3 estándar ni llama.cpp/Ollama.
- Latencia: prefill de aproximadamente 325-410 s para 8K tokens; decodificación de 11,77-19,76 tok/s según perfil y longitud.
- El adaptador DSpark opcional añade 103.326.656 bytes de cabeza plegada fuera del manifiesto original y requiere verificación SHA-256 adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-EXL3-2.59bpw | no disponible (MoE 48 capas, 384 expertos) | 8K validado / 512K objetivo | EXL3 2,59375 bits expertos | Apache-2.0 | Hugging Face, repo de 208,5 GB |
| thinkingmachines/Inkling-2-Small (base) | no disponible | 1.048.576 anunciado | FP4/FP8 nativo | Apache-2.0 | Hugging Face |
| Modelos MoE cuantizados a ~3 bits en EXL3 | no disponible | variable | EXL3 2-3 bits | variable | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks comparativos frente a alternativas de la misma categoría, por lo que la comparación se limita a parámetros estructurales y disponibilidad.

## Limitaciones y advertencias

- No es un modelo drop-in: requiere el recetario específico de dos Spark y no funciona con Transformers, vLLM ni el servidor estándar de ExLlamaV3.
- El contexto validado en modelo completo es de 8K tokens; los 512K son un objetivo de runtime no validado y los 1.048.576 de los metadatos de origen requieren cambios en el workspace de atención y validación separada.
- El autor no reclama paridad con un motor de inferencia upstream completo: la validación emula la acumulación FP4 del origen.
- Solo inferencia de texto: los tensores de visión y draft están presentes pero no se usan en este runtime.
- El adaptador DSpark degrada el rendimiento a 32K (7,47 a 6,74 tok/s) y por eso queda fuera de la promoción por defecto.
- Riesgo de alucinación: no cuantificado en la información disponible; la pérdida de calidad medida es un incremento de NLL de 0,0064 y un acuerdo top-1 del 95,956%, lo que implica divergencias respecto al modelo original.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- Sesgos conocidos: no documentados en la información disponible.
- Uso comercial permitido por Apache-2.0, pero el códec EXL3 tiene licencia MIT independiente y el despliegue requiere cumplir ambas.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Requiere al menos 125 GiB de disco libre por host y gestión cuidadosa de memoria host (mínimo observado de 6,17 GiB libres).

## Enlaces

- Hugging Face: https://huggingface.co/kortexa-ai/Inkling-2-Small-EXL3-2.59bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Recetario standalone dos Spark: https://github.com/kortexa-ai/inkling2-exl3-spark
- Receta nativa TensorFold: https://github.com/kortexa-ai/TensorFold/tree/kortexa-ai/inkling2-draft/recipes/inkling2-spark
- Validación modelo completo 8K: validation/spark-8k.json (dentro del repo)
- Validación portable 8K: validation/portable-spark-8k.json (dentro del repo)
- Prompt sintético de validación: validation/portable-spark-8k-prompt.txt (dentro del repo)
- Manifiesto de conversión: provenance/conversion-manifest.json.gz (dentro del repo)
