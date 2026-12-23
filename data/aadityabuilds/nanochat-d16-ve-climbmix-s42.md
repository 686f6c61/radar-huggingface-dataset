# aadityabuilds/nanochat-d16-ve-climbmix-s42

## Resumen

nanochat-d16-ve-climbmix-s42 es un modelo base de tipo transformer denso entrenado desde cero por el usuario aadityabuilds dentro del proyecto nanochat, una implementacion educativa y ligera de la pila de entrenamiento de LLM popularizada por Andrej Karpathy. El modelo forma parte de un estudio de ablacion sobre *value embeddings* (VE): la misma arquitectura y receta se entrena sobre tres corpus distintos (ClimbMix, DCLM y Atlantic-CC) para comprobar si los resultados de interpretabilidad se mantienen independientemente del corpus de preentrenamiento.

La arquitectura tiene 16 capas, ancho de modelo (d_model) de 1024, 8 cabezas de atencion y una longitud de secuencia de 2048 tokens, con un patron de ventana de atencion SSSL. Se entreno durante 4704 pasos con 524.288 tokens por paso, lo que suma 2,47 mil millones de tokens, una ratio parametros:datos de 10,5, sobre una unica GPU NVIDIA A100-SXM4-80GB en precision bf16.

Su relevancia es fundamentalmente investigadora: no es un modelo de proposito general para produccion, sino un checkpoint base (sin ajuste por instrucciones ni RLHF) pensado para analizar el comportamiento de los value embeddings indexados por token y para reproducir experimentos de interpretabilidad y ablacion de datos de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat), 16 capas, d_model 1024, 8 cabezas, seq len 2048, patron de ventana SSSL |
| Parametros totales | no disponible (ratio parametros:datos de 10,5 sobre 2,47B tokens; el conteo exacto no se publica en la model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en bf16 presumiblemente) |
| Idiomas soportados | no disponible |
| Licencia | other / dataset-terms (pesos liberados para investigacion; terminos del dataset karpathy/climbmix-400b-shuffle) |
| Formato de pesos | no disponible (checkpoints de nanochat; el repo ocupa 31,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat: un transformer denso de 16 capas con d_model 1024 y 8 cabezas de atencion, entrenado con atencion PyTorch SDPA en bf16 y con `torch.compile` desactivado. La secuencia de entrenamiento es de 2048 tokens y el patron de ventana de atencion es SSSL (alternando atencion deslizante y completa). La innovacion principal es la inclusion de *value embeddings* indexados por token (VE completos), una modificacion de la capa de atencion que asocia a cada token de entrada un vector de valor adicional, objeto de estudio del proyecto de interpretabilidad.

El entrenamiento se realizo desde cero sobre el corpus `karpathy/climbmix-400b-shuffle` (revision `915333b4f8b8684f39aeaafea600fea6f43fb703`), con documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 4704 pasos de 524.288 tokens cada uno (2,47B tokens totales), con empaquetado BOS-aligned best-fit. El tokenizador es un BPE de 32.768 tokens de nanochat (photonmz/nanochat-ve), incluido en el repositorio. Se guardaron checkpoints cada 250 pasos mas el final (19 en total), con estado del optimizador solo para el paso final. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo estrictamente base.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt, en modo base (sin ajuste por instrucciones).
- Modelado de lenguaje y prediccion del siguiente token; util para evaluar perplejidad y bits por byte.
- Capacidad de analisis de interpretabilidad: los value embeddings indexados por token permiten estudiar representaciones internas y atribucion de tokens.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base sin ajuste).
- Capacidades multilingues: no disponibles / no documentadas.
- Capacidades especiales: no dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion de interpretabilidad de transformers: el modelo permite inspeccionar los value embeddings indexados por token y comparar sus representaciones con los de los otros dos brazos de la ablacion (DCLM y Atlantic-CC) para evaluar si los hallazgos dependen del corpus de preentrenamiento.
- Ablacion de datos de preentrenamiento: al compartir arquitectura y receta con los otros modelos del estudio, sirve para medir el efecto del corpus (ClimbMix frente a DCLM y Atlantic-CC) sobre la curva de bits por byte de validacion.
- Reproduccion de experimentos de nanochat: el checkpoint final y los 19 intermedios permiten reproducir curvas de entrenamiento y validar recetas de preentrenamiento a pequena escala con una sola GPU A100.
- Estudio de dinamica de entrenamiento: los checkpoints cada 250 pasos permiten analizar la evolucion de representaciones y de la perdida a lo largo del entrenamiento (de 1,0862 a 0,7932 bpb).
- Punto de partida para ajuste fino experimental: al ser un modelo base de 2,47B tokens de entrenamiento, puede usarse como inicializacion en experimentos academicos de fine-tuning o LoRA para tareas concretas.
- Evaluacion de tecnicas de atencion: el patron de ventana SSSL y los value embeddings permiten comparar variantes de atencion en un entorno controlado y de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la curva de bits por byte (bpb) de validacion durante el preentrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1,0862 |
| 500 | 0,9809 |
| 750 | 0,9418 |
| 1000 | 0,9196 |
| 1250 | 0,9056 |
| 1500 | 0,8949 |
| 1750 | 0,8853 |
| 2000 | 0,8745 |
| 2250 | 0,8645 |
| 2500 | 0,8552 |
| 2750 | 0,8463 |
| 3000 | 0,8379 |
| 3250 | 0,8297 |
| 3500 | 0,8222 |
| 3750 | 0,8149 |
| 4000 | 0,8081 |
| 4250 | 0,8020 |
| 4500 | 0,7966 |
| 4704 (final) | 0,7932 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 31,6 GB (incluye 19 checkpoints y el tokenizador), por lo que un unico checkpoint en bf16 ocuparia del orden de unos pocos GB, aunque el conteo exacto de parametros no se publica.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100-SXM4-80GB; los otros brazos del estudio usaron H100. Para inferencia de un modelo de este tamano es suficiente una GPU consumer de gama alta (RTX 4090) si se dispone de cuantizacion, aunque no se documentan formatos cuantizados.
- Cabe en consumer GPU: previsiblemente si en GPUs con 24 GB o mas, condicionado a la disponibilidad de pesos cuantizados (no documentada).
- Opciones de despliegue: la model card indica cargar con el build de nanochat del estudio VE (`checkpoint_manager.load_model`, tag `abl_climbmix_d16_ve_s42`) y descargar con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-d16-ve-climbmix-s42 | no disponible (ratio 10,5 sobre 2,47B tokens) | 2048 | 2,47B tokens, ClimbMix | other / dataset-terms | Hugging Face, libreria nanochat |
| Otros brazos de la ablacion (nanochat-d16-ve-DCLM, nanochat-d16-ve-Atlantic-CC) | misma arquitectura | 2048 | 2,47B tokens, DCLM / Atlantic-CC | dataset-terms | no disponible en la informacion proporcionada |
| Modelos base de nanochat sin VE | misma arquitectura d16 | 2048 | misma receta | no disponible | no disponible en la informacion proporcionada |

La comparativa se limita a los modelos del propio estudio de ablacion, ya que no se proporcionan datos de modelos externos comparables.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni RLHF: no es adecuado para uso conversacional directo ni para tareas de agentes sin fine-tuning previo.
- La longitud de contexto es de solo 2048 tokens, insuficiente para la mayoria de aplicaciones de produccion con documentos largos.
- No se documentan idiomas soportados; el entrenamiento sobre ClimbMix (corpus mayoritariamente en ingles) sugiere un rendimiento limitado en castellano y otros idiomas.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; al ser un modelo base de 2,47B tokens de entrenamiento, cabe esperar calidad generativa limitada y sesgos heredados del corpus.
- Restricciones de licencia: los pesos se liberan para investigacion; los terminos del dataset (MIT repackaging de nvidia/Nemotron-ClimbMix) deben revisarse antes de cualquier redistribucion o uso comercial.
- El repo ocupa 31,6 GB por incluir 19 checkpoints; el almacenamiento necesario es considerable para un modelo de este tamano.
- La carga requiere un build especifico de nanochat (VE-study build); no hay garantia de compatibilidad con herramientas estandar de inferencia.
- El estado del optimizador solo esta disponible para el paso final, lo que limita reanudar el entrenamiento desde checkpoints intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d16-ve-climbmix-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
- Repositorio nanochat (proyecto base): no disponible en la informacion proporcionada
- Paper / blog del estudio de value embeddings: no disponible en la informacion proporcionada
