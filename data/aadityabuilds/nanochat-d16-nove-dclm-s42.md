# aadityabuilds/nanochat-d16-nove-dclm-s42

## Resumen

nanochat-d16-nove-dclm-s42 es un modelo de lenguaje base de tipo transformer denso desarrollado por el usuario aadityabuilds dentro del proyecto nanochat. Se trata de un control experimental sin value embeddings (no-VE) entrenado desde cero sobre el corpus DCLM (DataComp-LM), con semilla 42, como parte de un estudio de ablacion sobre el impacto de los value embeddings en interpretabilidad segun el corpus de preentrenamiento. El modelo tiene 16 capas, dimension de modelo 1024, 8 cabezas de atencion y una longitud de secuencia de 2048 tokens, con un patron de ventana de atencion SSSL.

Su relevancia es metodologica mas que de producto: permite comparar resultados de interpretabilidad entre arquitecturas con y sin value embeddings entrenadas sobre tres corpus distintos (ClimbMix, DCLM y Atlantic-CC). El modelo se entreno durante 4704 pasos con 524.288 tokens por paso, lo que suma 2,47 mil millones de tokens, con una ratio parametros:datos de 10,5, en una sola GPU H100 de 80 GB. No esta pensado para uso en produccion ni para tareas generativas de proposito general, sino como artefacto de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat), 16 capas, d_model 1024, 8 cabezas, patron de ventana SSSL |
| Parametros totales | no disponible (ratio parametros:datos de 10,5 sobre 2,47B tokens) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (dataset-terms); pesos liberados para investigacion, datos de entrenamiento CC BY 4.0 |
| Formato de pesos | no disponible (checkpoints de nanochat; repo de 20,3 GB con 19 checkpoints) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat: un transformer denso de 16 capas con d_model de 1024 y 8 cabezas de atencion, con un patron de ventana de atencion denominado SSSL y una longitud de secuencia de 2048 tokens. La variante "nove" indica explicitamente la ausencia de value embeddings, lo que la convierte en el control frente a las variantes con value embeddings del mismo estudio. El tokenizador es un BPE de 32.768 tokens de nanochat (photonmz/nanochat-ve), incluido en el repositorio.

El entrenamiento se realizo desde cero sobre el dataset mlfoundations/dclm-baseline-1.0-parquet (commit 817d6752765f6a41261085171dd546b104f60626), con documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 4704 pasos de 524.288 tokens cada uno (2,47B tokens en total) en una H100 80GB HBM3, con torch.compile desactivado y empaquetado best-fit alineado a BOS. Los pasos 1-4000 provienen de la ejecucion original y el entrenamiento se reanudo en el paso 4000 sobre shards nuevos tras corregir un limite de capacidad de datos, sin repetir documentos. Se guardaron checkpoints cada 250 pasos mas el final (19 en total), con estado del optimizador solo para el paso final. La validacion final alcanzo 0,9787 bits por byte (bpb).

## Capacidades

- Generacion de texto autoregresiva basica como modelo de lenguaje preentrenado.
- Modelado de lenguaje y calculo de perplejidad/bits por byte sobre texto en ingles del corpus DCLM.
- Capacidad de continuacion de texto y evaluacion de distribuciones token a token.
- No dispone de ajuste por instrucciones (no es un modelo instruct), por lo que no soporta de forma fiable dialogos, tool calling ni function calling.
- No se documenta soporte de agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte multilingue ni capacidades de vision o audio.
- Su proposito principal es servir como sujeto de estudio en experimentos de interpretabilidad y ablacion de datos de preentrenamiento.

## Casos de uso

- Investigacion de interpretabilidad: analizar activaciones y representaciones internas del modelo y compararlas con las variantes con value embeddings para aislar el efecto de esa componente.
- Ablacion de corpus de preentrenamiento: comparar el modelo entrenado sobre DCLM con los entrenados sobre ClimbMix y Atlantic-CC bajo la misma receta y semilla, para medir como cambia el rendimiento y la interpretabilidad segun el corpus.
- Estudio de escalado de datos: utilizar la curva de bits por byte por paso (de 1,3431 en el paso 250 a 0,9787 en el 4704) para analizar la dinamica de aprendizaje y el limite de capacidad de datos.
- Reproducibilidad de experimentos: servir como referencia verificable con hashes SHA256 y procedencia de job (Sherlock job 56062855) para replicar resultados en entornos de investigacion.
- Evaluacion de tokenizadores: emplear el tokenizador BPE de 32.768 tokens incluido para estudiar su efecto en tareas de compresion y modelado sobre DCLM.
- Docencia y formacion: usar un modelo pequeno (16 capas, d_model 1024) entrenado con receta abierta para explicar el ciclo completo de preentrenamiento, desde el empaquetado de datos hasta la validacion en bits por byte.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes, dado que es un modelo base sin ajuste por instrucciones y de escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento publicado es la evolucion de la validacion en bits por byte:

| Paso | Val bpb |
|---|---|
| 250 | 1,3431 |
| 500 | 1,1963 |
| 750 | 1,1475 |
| 1000 | 1,1238 |
| 1250 | 1,1076 |
| 1500 | 1,0961 |
| 1750 | 1,0852 |
| 2000 | 1,0730 |
| 2250 | 1,0612 |
| 2500 | 1,0505 |
| 2750 | 1,0402 |
| 3000 | 1,0305 |
| 3250 | 1,0212 |
| 3500 | 1,0124 |
| 3750 | 1,0039 |
| 4000 | 0,9961 |
| 4250 | 0,9888 |
| 4500 | 0,9827 |
| 4704 | 0,9787 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una H100 80GB HBM3, y el repositorio ocupa 20,3 GB con 19 checkpoints, por lo que un checkpoint individual pesa aproximadamente 1 GB.
- GPU recomendadas: H100 80GB para entrenamiento (dato confirmado); para inferencia se desconoce la recomendacion del autor.
- Cabe en GPU de consumo: no disponible; por el tamano de checkpoint (~1 GB) es plausible que quepa en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: la model card indica cargar el modelo con el build de nanochat del estudio VE (`checkpoint_manager.load_model`, tag `abl_dclm_d16_nove_s42`) y descargarlo con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-d16-nove-dclm-s42 | no disponible (ratio 10,5 sobre 2,47B tokens) | 2048 | val bpb 0,9787 | other (dataset-terms), uso en investigacion | Hugging Face (0 descargas) |
| nanochat-d16 con value embeddings (variante del mismo estudio) | misma arquitectura | 2048 | no disponible | no disponible | no disponible en la informacion |
| nanochat-d16 variantes ClimbMix y Atlantic-CC | misma arquitectura | 2048 | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a instrucciones, dialogos ni tool calling.
- La longitud de contexto es de solo 2048 tokens, insuficiente para tareas que requieran ventanas largas.
- No se documentan los idiomas soportados; el entrenamiento sobre DCLM sugiere predominio de ingles, pero no esta confirmado.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado por el autor.
- Licencia restrictiva: pesos liberados para investigacion; los terminos del dataset (CC BY 4.0) deben revisarse antes de redistribuir.
- El entrenamiento se reanudo en el paso 4000 tras corregir un limite de capacidad de datos, lo que introduce una discontinuidad metodologica que conviene tener en cuenta al comparar con otras ejecuciones.
- El modelo tiene 0 descargas y 0 likes, sin senales de uso o validacion por la comunidad.
- No se documentan tipos de cuantizacion ni formato de pesos, lo que dificulta su despliegue fuera del stack nanochat.

## Enlaces

- Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d16-nove-dclm-s42
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Tokenizador referenciado: photonmz/nanochat-ve (no se proporciona URL directa en la informacion)
