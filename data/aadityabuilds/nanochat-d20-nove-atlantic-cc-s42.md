# aadityabuilds/nanochat-d20-nove-atlantic-cc-s42

## Resumen

nanochat-d20-nove-atlantic-cc-s42 es un modelo de lenguaje base de la familia nanochat, desarrollado por el usuario aadityabuilds, que forma parte de un estudio de ablacion sobre *value embeddings* en el preentrenamiento. Se trata de un transformer denso de 20 capas y anchura 1280 (d_model), con 10 cabezas de atencion y una longitud de secuencia de 2048 tokens, entrenado desde cero sobre el corpus Atlantic-CC (Common Crawl) con la semilla 42.

El modelo es una variante de control sin *value embeddings* (no-VE) dentro de una comparativa que entrena la misma arquitectura y receta sobre tres corpus distintos (ClimbMix, DCLM y Atlantic-CC) para verificar si los resultados de interpretabilidad se mantienen entre diferentes datos de preentrenamiento. Se entrenaron 4,57 mil millones de tokens en 4357 pasos sobre una unica A100-SXM4-80GB, con una relacion parametros-datos de 10,5.

Su relevancia es principalmente metodologica: sirve como linea base reproducible para investigacion en interpretabilidad y analisis de datos de preentrenamiento, no como modelo de proposito general para produccion. El repositorio ocupa 34,9 GB e incluye 18 checkpoints (cada 250 pasos mas el final) y el tokenizador BPE de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat), 20 capas, d_model 1280, 10 cabezas, patron de ventana SSSL |
| Parametros totales | no disponible (relacion parametros-datos 10,5 sobre 4,57B tokens) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (dataset-terms; pesos liberados para investigacion, datos bajo terminos de Common Crawl) |
| Formato de pesos | no disponible (checkpoints de nanochat; tokenizer incluido en `tokenizer/`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat: un transformer denso de 20 capas con anchura 1280, 10 cabezas de atencion y un patron de ventana SSSL (probablemente combinacion de atencion deslizante y completa). La longitud de secuencia es de 2048 tokens. Esta variante concreta es el control sin *value embeddings* (no-VE), es decir, se elimina el mecanismo de value embeddings presente en otras variantes del estudio para medir su efecto.

El entrenamiento se realizo desde cero sobre el dataset `commoncrawl/atlantic-cc-400m-1x-v1.0` (commit `d3dbe522ca2989a9373a005e93734196e3f3a5cc`), con los documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 4357 pasos de 1.048.576 tokens cada uno, totalizando 4,57B tokens, con una relacion parametros-datos de 10,5. El entrenamiento corrio en una A100-SXM4-80GB (los otros runs del estudio usaron H100), con `torch.compile` desactivado, atencion SDPA de PyTorch en bf16 y empaquetado BOS-aligned best-fit. Se guardaron 18 checkpoints (cada 250 pasos mas el final), con estado del optimizador solo para el paso final. El tokenizador es un BPE de 32.768 tokens de nanochat (`photonmz/nanochat-ve`), incluido en el repositorio.

## Capacidades

- Generacion de texto autoregresiva basica como modelo base preentrenado (sin ajuste por instrucciones).
- Modelado de lenguaje y evaluacion de perplejidad (bits per byte) sobre el corpus de validacion.
- Capacidad de servir como linea base de interpretabilidad: analisis de representaciones internas y comparacion entre corpus de preentrenamiento.
- Reproduccion de experimentos de ablacion de *value embeddings* (variante no-VE).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (no se especifican idiomas).

## Casos de uso

- Investigacion en interpretabilidad: usar los 18 checkpoints para analizar la evolucion de representaciones internas a lo largo del entrenamiento y comparar con las variantes con value embeddings entrenadas sobre el mismo corpus.
- Ablacion de datos de preentrenamiento: comparar curvas de bits per byte y comportamiento interno frente a los runs sobre ClimbMix y DCLM para aislar el efecto del corpus.
- Reproducibilidad de experimentos: el repositorio incluye hashes SHA256 (`SHA256SUMS`) y procedencia del job (Sherlock job 56251977), lo que permite replicar el entrenamiento y verificar artefactos.
- Estudio de tokenizacion: el tokenizador BPE de 32.768 tokens incluido permite analizar el impacto del vocabulario en modelos pequenos con relacion parametros-datos fija.
- Docencia y formacion: modelo de escala manejable (20 capas, contexto 2048) adecuado para explicar el ciclo completo de preentrenamiento, desde datos hasta checkpoints intermedios.
- Analisis de datos Common Crawl: evaluar el comportamiento de un modelo entrenado exclusivamente sobre Atlantic-CC frente a otros corpus web, util para decidir que datos usar en modelos mayores.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado es la evolucion de bits per byte (bpb) en validacion a lo largo del entrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1.2325 |
| 500 | 1.0933 |
| 750 | 1.0457 |
| 1000 | 1.0216 |
| 1250 | 1.0045 |
| 1500 | 0.9930 |
| 1750 | 0.9789 |
| 2000 | 0.9650 |
| 2250 | 0.9532 |
| 2500 | 0.9415 |
| 2750 | 0.9306 |
| 3000 | 0.9200 |
| 3250 | 0.9099 |
| 3500 | 0.9003 |
| 3750 | 0.8914 |
| 4000 | 0.8833 |
| 4250 | 0.8765 |
| 4357 | 0.8742 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una A100-SXM4-80GB, lo que sugiere que la inferencia en bf16 cabe holgadamente en GPUs de 24-48 GB, aunque no se confirma el tamano exacto de parametros.
- GPU recomendadas: A100-SXM4-80GB (usada en entrenamiento) o H100 (usada en los otros runs del estudio); para inferencia, cualquier GPU con suficiente VRAM para el checkpoint.
- Cabe en GPU consumer: probablemente si en RTX 3090/4090 (24 GB) en bf16 o cuantizado, pero no confirmado en la documentacion.
- Opciones de despliegue: la model card indica cargar con el build de nanochat del estudio (`checkpoint_manager.load_model`, tag `abl_atlantic_d20_nove_s42`) mediante `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanochat-d20-nove-atlantic-cc-s42 | no disponible (d20, d_model 1280) | 2048 | other (dataset-terms) | Hugging Face, investigacion |
| Variantes nanochat con value embeddings (mismo estudio) | misma arquitectura | 2048 | other | Hugging Face (referenciadas en el estudio) |
| nanochat base (photonmz/nanochat-ve tokenizer) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de estos comparables en la informacion proporcionada; la comparativa se limita a arquitectura y disponibilidad.

## Limitaciones y advertencias

- Es un modelo base preentrenado sin ajuste por instrucciones: no esta disenado para responder preguntas ni seguir ordenes de forma fiable.
- Riesgo de alucinacion alto en uso generativo, como corresponde a un modelo de 4,57B tokens de entrenamiento y escala pequena.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no documentados; el corpus Atlantic-CC es web en ingles predominantemente, por lo que el rendimiento en castellano es incierto.
- Licencia `other` con `dataset-terms`: los pesos se liberan para investigacion y los datos de entrenamiento estan sujetos a los terminos de uso de Common Crawl; verificar antes de cualquier redistribucion o uso comercial.
- Entrenado en una sola A100 (no H100 como el resto del estudio), lo que puede introducir diferencias numericas menores frente a los otros runs.
- El repositorio pesa 34,9 GB por los 18 checkpoints; el estado del optimizador solo esta disponible para el paso final.
- No se documentan cuantizaciones ni formatos de pesos alternativos; el despliegue requiere el build especifico de nanochat del estudio.

## Enlaces

- Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d20-nove-atlantic-cc-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/commoncrawl/atlantic-cc-400m-1x-v1.0
- Tokenizador referenciado: https://huggingface.co/photonmz/nanochat-ve
- Terminos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Resultado de busqueda web no relacionado con el modelo (produccion de bitcoin de Bitdeer): https://blockspace.media/insight/bitdeer-monthly-bitcoin-production-jumps-251-as-hashrate-hits-45-7-eh-s/
