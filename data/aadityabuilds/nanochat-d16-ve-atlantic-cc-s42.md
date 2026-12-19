# aadityabuilds/nanochat-d16-ve-atlantic-cc-s42

## Resumen

nanochat-d16-ve-atlantic-cc-s42 es un modelo de lenguaje base de tipo transformer denso, desarrollado por el usuario aadityabuilds dentro del ecosistema nanochat. Se trata de un experimento de ablación sobre datos de preentrenamiento para estudiar la interpretabilidad de los value embeddings indexados por token (VE), una técnica que asocia representaciones adicionales a cada token del vocabulario. El modelo se entrena desde cero sobre el corpus Atlantic-CC (Common Crawl filtrado), con semilla 42, y forma parte de una comparativa junto a otros corpus como ClimbMix y DCLM para verificar si los resultados de interpretabilidad se mantienen entre distintas distribuciones de datos.

La arquitectura es compacta: 16 capas, dimensión de modelo 1024, 8 cabezas de atención, longitud de secuencia 2048 y un patrón de ventana de atención SSSL (sliding window en la mayoría de capas). El entrenamiento consume 2,47 mil millones de tokens en 4704 pasos sobre una única H100 de 80 GB, con una ratio parámetros-datos de 10,5, lo que lo sitúa como un modelo de investigación de escala pequeña. Su relevancia radica en que permite reproducir y auditar experimentos de interpretabilidad con un coste computacional reducido, además de ofrecer checkpoints intermedios cada 250 pasos para analizar la evolución del aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con value embeddings indexados por token; 16 capas, d_model 1024, 8 cabezas, longitud de secuencia 2048, patrón de ventana SSSL |
| Parametros totales | No disponible (ratio parámetros-datos de 10,5 sobre 2,47B tokens; estimación aproximada de ~260M, no confirmada en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other / dataset-terms (pesos liberados para investigación; términos del dataset Atlantic-CC) |
| Formato de pesos | No disponible (checkpoints de nanochat; el repo ocupa 31,6 GB e incluye tokenizer y SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat d16: un transformer decoder-only denso con 16 capas, dimensión de modelo 1024, 8 cabezas de atención y una ventana de contexto de 2048 tokens. La innovación principal es la inclusión de value embeddings indexados por token en todas las capas ("VE full"), que añaden un vector aprendido por cada token del vocabulario a la representación de valores en la atención, facilitando análisis de interpretabilidad. El patrón de ventana SSSL combina atención deslizante en la mayoría de capas con atención completa en algunas, reduciendo el coste computacional.

El entrenamiento se realizó desde cero sobre el dataset commoncrawl/atlantic-cc-400m-1x-v1.0 (commit d3dbe522), con documentos mezclados en shards parquet fijos y el último shard reservado para validación. Se ejecutaron 4704 pasos con un batch total de 524.288 tokens por paso, acumulando 2,47 mil millones de tokens en una sola H100 de 80 GB. El optimizador y el empaquetado best-fit alineado a BOS se gestionaron con el build VE-study de nanochat, con torch.compile desactivado. Los pasos 1-4000 provienen de la ejecución original y el entrenamiento se reanudó en el paso 4000 sobre shards nuevos no leídos previamente tras corregir un problema de capacidad de datos, sin repetir documentos. Se guardaron 19 checkpoints (cada 250 pasos más el final), con estado del optimizador solo en el último.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma de Common Crawl; no se declaran otros idiomas).
- Modelo base sin ajuste por instrucciones: no está entrenado para seguir órdenes ni para conversar.
- Razonamiento y conocimiento limitados por su escala (~260M parámetros estimados) y por los 2,47B tokens de entrenamiento.
- Soporte de tool calling / function calling: no disponible (modelo base sin post-entrenamiento).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: value embeddings indexados por token diseñados para estudios de interpretabilidad; checkpoints intermedios para análisis de dinámicas de entrenamiento.
- Tokenizer BPE propio de nanochat con 32.768 tokens, incluido en el repositorio.

## Casos de uso

- Investigación en interpretabilidad de mecanismos: los value embeddings indexados por token permiten analizar cómo se asocian representaciones a tokens concretos y comparar patrones entre corpus de preentrenamiento (Atlantic-CC, ClimbMix, DCLM) con la misma receta.
- Ablaciones de datos de preentrenamiento: al compartir arquitectura y receta con otros modelos de la serie, sirve para aislar el efecto del corpus en métricas como bits por byte de validación.
- Estudio de dinámicas de entrenamiento: los 19 checkpoints permiten trazar la evolución de la pérdida (val bpb de 1,2772 en el paso 250 a 0,9154 en el 4704) y analizar fases de aprendizaje.
- Reproducción de experimentos a bajo coste: entrenar un modelo de esta escala requiere una sola H100, lo que facilita replicar resultados en entornos académicos.
- Validación de técnicas de tokenización: el tokenizer BPE de 32.768 tokens incluido permite estudiar su impacto en la compresión y en la calidad del modelo.
- Base para experimentos de post-entrenamiento: al ser un modelo base, puede utilizarse como punto de partida para probar técnicas de fine-tuning o alineación en escala pequeña antes de escalar a modelos mayores.
- Benchmarking de infraestructura de entrenamiento: el registro de provenance (job Sherlock 56065965, hashes SHA256SUMS) y la reanudación controlada lo hacen útil para auditar pipelines de datos y checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta bits por byte de validación a lo largo del entrenamiento:

| Paso | val bpb |
|---|---|
| 250 | 1.2772 |
| 500 | 1.1417 |
| 1000 | 1.0675 |
| 1500 | 1.0378 |
| 2000 | 1.0127 |
| 2500 | 0.9893 |
| 3000 | 0.9687 |
| 3500 | 0.9497 |
| 4000 | 0.9329 |
| 4500 | 0.9193 |
| 4704 | 0.9154 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con una estimación de ~260M parámetros, en fp16 ocuparía aproximadamente 0,5 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits o 4 bits cabría holgadamente en GPUs consumer.
- GPU recomendadas: el entrenamiento se realizó en una H100 de 80 GB HBM3; para inferencia no se especifican requisitos.
- Cabe en GPU consumer: previsiblemente sí (RTX 3090, RTX 4090, incluso GPUs con 8-12 GB) dada la escala estimada, aunque no está confirmado en la documentación.
- Opciones de despliegue: el modelo se carga con el build VE-study de nanochat (`checkpoint_manager.load_model`, tag `abl_atlantic_d16_ve_s42`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 31,6 GB (incluye 19 checkpoints, tokenizer y hashes).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanochat-d16-ve-atlantic-cc-s42 | ~260M (estimado, no confirmado) | 2048 | Other / dataset-terms | Hugging Face (aadityabuilds) |
| Otros modelos de la serie VE-study (ClimbMix, DCLM) | Misma arquitectura d16 | 2048 | Other / dataset-terms | No disponibles en la información proporcionada |
| nanochat base d16 sin VE | Misma arquitectura d16 | 2048 | No disponible | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin post-entrenamiento: no sigue instrucciones, no mantiene conversaciones y no es apto para uso directo en producción sin fine-tuning.
- Escala pequeña (~260M parámetros estimados) y solo 2,47B tokens de entrenamiento: conocimiento del mundo y capacidades de razonamiento muy limitadas en comparación con modelos actuales.
- Entrenado únicamente sobre Common Crawl (Atlantic-CC): sesgos propios de datos web, posible contenido tóxico o sesgado, y sin control de calidad curado.
- Idioma: no se declaran idiomas soportados; el corpus es de Common Crawl, predominantemente inglés.
- Riesgo de alucinación elevado por la escala y la falta de alineación.
- Licencia restrictiva: pesos liberados solo para investigación; los términos del dataset Atlantic-CC (Common Crawl terms of use) deben verificarse antes de cualquier redistribución. Uso comercial no permitido sin comprobación explícita.
- Contexto limitado a 2048 tokens, insuficiente para tareas de documentos largos.
- El entrenamiento se reanudó en el paso 4000 con un batch de dispositivo distinto (16 en lugar de 32), aunque el batch total se mantuvo; esto puede introducir diferencias sutiles frente a una ejecución continua.
- No hay resultados de benchmarks estándar publicados, por lo que no se puede evaluar su calidad frente a alternativas.
- El repositorio ocupa 31,6 GB por los 19 checkpoints; para inferencia solo se necesita el checkpoint final.

## Enlaces

- Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d16-ve-atlantic-cc-s42
- Dataset Atlantic-CC: https://huggingface.co/datasets/commoncrawl/atlantic-cc-400m-1x-v1.0
- Tokenizer: photonmz/nanochat-ve (referenciado en la model card, sin URL directa proporcionada)
- Términos de uso de Common Crawl: no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponibles en la información proporcionada
