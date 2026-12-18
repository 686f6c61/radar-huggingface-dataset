# cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw es una cuantización de precisión mixta en formato EXL3 (ExLlamaV3) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario cglab-org. El checkpoint reduce los pesos a una media de 3,07 bits por peso (bpw) mediante cuantización entera estándar EXL3, sin tensores de 2 bits ni de medio bit, lo que permite ejecutar un modelo de más de 111 000 millones de parámetros en hardware con memoria unificada o configuraciones multi-GPU de gama alta.

El paquete incluye componentes auxiliares ya cuantizados: un cabezal de borrador MTP/DSpark de 3 capas en 4 bits para decodificación especulativa, un codificador de visión en 6 bits y los metadatos de WarpGrid (`engram.json`, `dsv41_token_map.json`). El modelo base pertenece a la familia DeepSeek V4.1 con arquitectura MoE (según los tags `deepseek_v41` y las referencias a tablas Engram de n-gramas), y esta versión está pensada para servirse con WarpGrid v0.8.7+, ExLlamaV3 o TensorFold.

Su relevancia radica en que demuestra que un modelo de esta escala puede servirse con fidelidad de logits verificada (KL media de 0,03093 frente a la referencia BF16, con 95,86 % de acuerdo top-1 en 98 304 tokens de validación) en un nodo de 256 GiB de memoria unificada, como dos NVIDIA DGX Spark en tensor paralelo 2, con contexto de hasta 262 144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de la familia DeepSeek V4.1 (con tablas Engram de n-gramas y cabezal MTP/DSpark) |
| Parametros totales | 111 443 364 690 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262 144 tokens (configuración de referencia en WarpGrid, 8 slots × 262K) |
| Tipos de cuantizacion | EXL3 entera estándar a 3,07 bpw; cabezal MTP/DSpark en 4 bits; codificador de visión en 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (41 shards EXL3, 207,68 GiB / 222 991 940 974 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia DeepSeek V4.1, con un mecanismo adicional de tablas Engram de n-gramas que se carga desde dos shards específicos del repositorio base (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`). La model card advierte explícitamente de que la versión 1214 actualiza ambas tablas Engram respecto a la versión 1017, por lo que no deben reutilizarse los shards de 1017 con los pesos de 1214. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La cuantización aplicada es EXL3 entera estándar a 3,07 bpw, con cero tensores de 2 bits y cero tensores de medio bit, lo que simplifica el kernel de inferencia y evita los caminos de baja precisión más propensos a degradación. El checkpoint incorpora además un cabezal de borrador MTP/DSpark de 3 capas en 4 bits para decodificación especulativa (parámetro `--draft-k 5` en WarpGrid) y un codificador de visión en 6 bits, coherente con el pipeline `image-text-to-text`. Los metadatos de WarpGrid (`engram.json`, `dsv41_token_map.json`) permiten al runtime cargar y enrutar las tablas Engram y el mapa de tokens de la versión 1214.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262 144 tokens.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y se incluye codificador de visión en 6 bits.
- Razonamiento y matemáticas: la evaluación de fidelidad incluye splits específicos de código y matemáticas con perplejidad y acuerdo top-1 medidos frente a BF16.
- Generación de código: split de código evaluado con KL de 0,01935 y 97,81 % de acuerdo top-1 respecto a la referencia BF16.
- Decodificación especulativa integrada mediante cabezal MTP/DSpark de 3 capas en 4 bits, con `draft-k` configurable.
- Soporte de tablas Engram de n-gramas para memoria léxica/factual externa al transformer.
- Servido con slots paginados (8 × 262K paged CSA2 en la receta de referencia) y tensor paralelo 2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat multimodal de contexto largo: el modelo acepta imagen y texto y mantiene ventanas de hasta 262 144 tokens con 8 slots paginados, adecuado para asistentes que arrastran documentos extensos o historiales largos sin truncado agresivo.
- Asistencia de programación en repositorios grandes: el split de código muestra un acuerdo top-1 del 97,81 % frente a BF16, de modo que la cuantización apenas degrada la generación de código; puede integrarse en pipelines de revisión o autocompletado sobre contextos de cientos de miles de tokens.
- Razonamiento matemático y resolución de problemas: el split de matemáticas mantiene un acuerdo top-1 del 97,10 % y una variación de perplejidad de +0,021, suficiente para tareas de cálculo simbólico y verificación de pasos.
- Despliegue en hardware de memoria unificada: la receta oficial para 2× NVIDIA DGX Spark (256 GiB) con tensor paralelo 2 permite servir el modelo en un clúster de dos nodos pequeños en lugar de exigir GPUs de centro de datos.
- Evaluación de cuantizaciones y reproducción de fidelidad: el checkpoint publica métricas KL y acuerdo top-1 frente a BF16 en 98 304 tokens retenidos, útil como referencia para comparar otras cuantizaciones del mismo modelo base.
- Generación aumentada por recuperación con memoria n-grama: las tablas Engram de n-gramas actúan como memoria léxica/factual complementaria, útil en dominios con vocabulario técnico repetitivo donde conviene reforzar la recuperación de entidades.
- Decodificación especulativa de baja latencia: el cabezal MTP/DSpark de 4 bits incluido permite acelerar la generación con `draft-k` ajustable sin cargar un modelo borrador separado.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de logits frente a la referencia BF16 nativa con Engram activado, sobre 98 304 tokens retenidos (KL top-128 + cola agrupada; KL p95 global = 0,14855):

| Split | BF16 PPL | Quant PPL | ΔPPL | KL(BF16 ‖ Q) | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| Overall | 1,898 | 1,927 | +0,029 | 0,03093 | 95,86 % |
| Code | 1,336 | 1,342 | +0,006 | 0,01935 | 97,81 % |
| Math | 1,598 | 1,620 | +0,021 | 0,02100 | 97,10 % |
| WikiText-2 | 3,202 | 3,292 | +0,090 | 0,05244 | 92,68 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores miden fidelidad de cuantización, no capacidad absoluta del modelo.

## Requisitos de hardware

- Tamaño en disco: 207,68 GiB en 41 shards safetensors (222 991 940 974 bytes), más los dos shards Engram de la versión 1214 descargados aparte del repositorio base.
- Configuración de referencia: 2× NVIDIA DGX Spark con 256 GiB de memoria unificada en tensor paralelo 2, con 8 slots × 262K de contexto paginado CSA2.
- Memoria necesaria para inferencia: no se especifica VRAM exacta; el checkpoint completo ocupa ~208 GiB, por lo que no cabe en una única GPU de consumo ni en una GPU de centro de datos de 80 GB sin sharding adicional.
- GPU recomendadas: el autor documenta DGX Spark (memoria unificada); no se documentan configuraciones con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no con el checkpoint completo; no hay datos de variantes más agresivas de cuantización en esta ficha.
- Opciones de despliegue: WarpGrid v0.8.7+ (soporte nativo, con receta `recipes/deepseek/dgx-spark-1214-tp2.sh`), ExLlamaV3 (carga vía `Config`/`Model`/`Tokenizer`) y TensorFold.
- Latencia y throughput: no disponibles; la receta usa decodificación especulativa con `--draft-k 5`, `ROUTER_TOP_P=1.0` y `COLD_MOE_PCT=0` por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw (este) | 111,4 B | 262 144 | EXL3 3,07 bpw, safetensors | MIT | Hugging Face, 330 descargas, 2 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base BF16) | 111,4 B | no disponible | BF16, safetensors | MIT | Hugging Face (repositorio base) |
| Otras cuantizaciones EXL3 del mismo base | 111,4 B | no disponible | EXL3 con otros bpw | MIT (heredada) | no disponible en la información proporcionada |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada; la comparación se limita al modelo base BF16 y a la relación de cuantización.

## Limitaciones y advertencias

- La cuantización a 3,07 bpw introduce degradación medible: ΔPPL de +0,090 en WikiText-2 y acuerdo top-1 del 92,68 % en ese split, inferior al de código y matemáticas.
- Las tablas Engram de la versión 1214 son distintas de las de 1017; reutilizar los shards de 1017 con pesos 1214 produce resultados incorrectos.
- El checkpoint no incluye los shards Engram: deben descargarse por separado del repositorio base (`model-00047-of-00048.safetensors`, `model-00048-of-00048.safetensors` y `model.safetensors.index.json`).
- El tamaño de ~208 GiB impide el despliegue en una sola GPU de consumo o en GPUs de 80 GB sin sharding; la receta oficial asume 256 GiB de memoria unificada en dos nodos.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta cuantización.
- No hay información sobre soporte de tool calling, agentes o razonamiento multi-paso en la model card.
- La licencia MIT del checkpoint hereda la del modelo base; no se documentan restricciones adicionales de uso comercial, pero conviene verificar la licencia del repositorio base antes de producción.
- El pipeline declarado es `image-text-to-text`, pero no se detallan capacidades de visión más allá de la inclusión del codificador en 6 bits.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- WarpGrid (runtime): https://github.com/cglab-public/warpgrid
- Receta de despliegue DGX Spark TP2: https://github.com/cglab-public/warpgrid/blob/main/recipes/deepseek/dgx-spark-1214-tp2.sh
- Tarjeta de evaluación (imagen en el repo): ./eval_card.png
