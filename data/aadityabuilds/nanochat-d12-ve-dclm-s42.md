# aadityabuilds/nanochat-d12-ve-dclm-s42

## Resumen

nanochat-d12-ve-dclm-s42 es un modelo de lenguaje base de tipo transformer denso desarrollado por aadityabuilds como parte de un estudio de ablacion sobre "value embeddings" (VE) durante el preentrenamiento. Se trata de un modelo nanochat de 12 capas con d_model 768, 6 cabezas de atencion y una longitud de secuencia de 2048 tokens, entrenado desde cero sobre el corpus DCLM (DataComp-LM) con la semilla 42.

El modelo forma parte de una serie experimental que entrena la misma arquitectura y receta sobre tres corpus distintos (ClimbMix, DCLM y Atlantic-CC) para comprobar si los resultados de interpretabilidad se mantienen a traves de diferentes datos de preentrenamiento. Incorpora value embeddings indexados por token, una tecnica de interpretabilidad que asocia vectores de valor a tokens concretos.

Su relevancia es principalmente academica: no es un modelo orientado a produccion, sino un artefacto de investigacion que permite estudiar como los value embeddings interactuan con el corpus de entrenamiento. El modelo se entreno durante 2205 pasos con 524.288 tokens por paso, acumulando 1.16B tokens en una unica GPU H100 de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con value embeddings indexados por token; patron de ventana SSSL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | dataset-terms (pesos liberados para investigacion; datos de entrenamiento CC BY 4.0) |
| Formato de pesos | no disponible (checkpoints de nanochat; el repo ocupa 8.4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat: 12 capas, dimension de modelo 768, 6 cabezas de atencion y una ventana de secuencia de 2048 tokens con patron de ventana "SSSL". La innovacion principal es la inclusion de value embeddings (VE) completos, indexados por token, que se anaden a los mecanismos de atencion como parte del estudio de interpretabilidad. El tokenizador es un BPE de 32.768 tokens de nanochat (photonmz/nanochat-ve), incluido en el directorio `tokenizer/` del repositorio.

El entrenamiento se realizo desde cero sobre el dataset mlfoundations/dclm-baseline-1.0-parquet (commit 817d6752765f6a41261085171dd546b104f60626), con los documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 2205 pasos de 524.288 tokens cada uno, totalizando 1.16B tokens con una ratio parametros:datos de 10.5. El entrenamiento corrio en una H100 80GB HBM3 con torch.compile desactivado y empaquetado best-fit alineado a BOS. Se guardaron 9 checkpoints (cada 250 pasos mas el final), con estado del optimizador solo para el paso final.

## Capacidades

- Generacion de texto autoregresiva en el dominio de los datos de preentrenamiento (DCLM).
- Razonamiento basico y completado de texto, limitado por el tamano reducido del modelo (12 capas, 1.16B tokens de entrenamiento).
- No se dispone de informacion sobre soporte de tool calling o function calling.
- No se dispone de informacion sobre capacidades de agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el modelo card no especifica idiomas).
- Capacidad especial: value embeddings indexados por token para analisis de interpretabilidad.
- No se dispone de informacion sobre vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en interpretabilidad: analizar como los value embeddings indexados por token se comportan a lo largo del entrenamiento y comparar los resultados con los otros modelos de la serie (ClimbMix y Atlantic-CC) para validar hallazgos entre corpus.
- Ablacion de datos de preentrenamiento: usar este checkpoint como referencia DCLM dentro del estudio controlado de la serie, manteniendo arquitectura y receta constantes.
- Estudio de dinamica de entrenamiento: los 9 checkpoints intermedios (cada 250 pasos) permiten trazar la evolucion de la perdida de validacion (bpb) desde 1.3133 en el paso 250 hasta 1.0414 en el paso 2205.
- Reproduccion de experimentos: el repositorio incluye `SHA256SUMS` y el hash del trainer (train-src.tar.gz, sha256 b19505167ab2...), lo que facilita la reproduccion exacta del entrenamiento.
- Punto de partida para fine-tuning experimental: al ser un modelo base pequeno y con licencia de investigacion, puede servir como inicializacion para experimentos academicos de ajuste.
- Analisis de tokenizacion: el tokenizador BPE de 32.768 tokens incluido permite estudiar el efecto del vocabulario en modelos nanochat de escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico metrica reportada es la perdida de validacion en bits por byte (val bpb):

| Paso | val bpb |
|---|---|
| 250 | 1.3133 |
| 500 | 1.2019 |
| 750 | 1.1620 |
| 1000 | 1.1315 |
| 1250 | 1.1066 |
| 1500 | 1.0850 |
| 1750 | 1.0663 |
| 2000 | 1.0507 |
| 2205 | 1.0414 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 8.4 GB (incluye 9 checkpoints y tokenizador), por lo que un checkpoint individual es sustancialmente menor.
- GPU recomendadas: el entrenamiento se realizo en una H100 80GB HBM3; para inferencia de un modelo de 12 capas y d_model 768 se espera que quepa en GPUs consumer, aunque no se proporcionan medidas concretas.
- Cabe en GPU consumer: previsiblemente si (modelo de escala reducida), pero no se especifica que modelos exactos.
- Opciones de despliegue: la carga se realiza mediante el build VE-study de nanochat (`checkpoint_manager.load_model`) con la etiqueta `abl_dclm_d12_ve_s42`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nanochat-d12-ve-dclm-s42 | no disponible (12 capas, d_model 768) | 2048 | dataset-terms | Estudio VE, corpus DCLM, seed 42 |
| nanochat-d12-ve-climbmix (serie) | misma arquitectura | 2048 | dataset-terms | Mismo estudio, corpus ClimbMix |
| nanochat-d12-ve-atlantic-cc (serie) | misma arquitectura | 2048 | dataset-terms | Mismo estudio, corpus Atlantic-CC |

Los unicos modelos comparables identificados son los otros miembros de la misma serie de ablacion, que comparten arquitectura y receta pero difieren en el corpus de preentrenamiento. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: los pesos se liberan para investigacion; la licencia es dataset-terms y los datos de entrenamiento son CC BY 4.0, por lo que debe revisarse los terminos del dataset antes de cualquier redistribucion.
- Tamano reducido: 12 capas, d_model 768 y 1.16B tokens de entrenamiento implican capacidades limitadas de razonamiento, codigo y matematicas en comparacion con modelos de mayor escala.
- Contexto corto: 2048 tokens, insuficiente para tareas que requieran ventanas largas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo base sin ajuste por RLHF/DPO, es esperable un comportamiento de completado sin alineacion.
- Idiomas: no se especifican los idiomas soportados; el corpus DCLM es predominantemente en ingles.
- Sesgos: no se han publicado analisis de sesgos.
- Uso en produccion: no recomendado; el modelo esta disenado para experimentos de interpretabilidad y ablacion de datos, no para aplicaciones de usuario final.
- Dependencia de un build especifico: la carga requiere el build VE-study de nanochat, no una libreria estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d12-ve-dclm-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
