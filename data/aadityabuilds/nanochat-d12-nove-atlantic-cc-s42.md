# aadityabuilds/nanochat-d12-nove-atlantic-cc-s42

## Resumen

nanochat-d12-nove-atlantic-cc-s42 es un modelo de lenguaje base de tipo transformer desarrollado por el usuario aadityabuilds dentro del proyecto nanochat. Se trata de un modelo pequeño, de 12 capas y 768 dimensiones de embedding, entrenado desde cero sobre 1.160 millones de tokens del corpus Atlantic-CC (Common Crawl). Su propósito no es la competición por rendimiento, sino servir como control experimental en un estudio de ablación sobre "value embeddings": la misma arquitectura y receta se entrena sobre distintos corpus (ClimbMix, DCLM y Atlantic-CC) para comprobar si los resultados de interpretabilidad se mantienen entre conjuntos de datos de preentrenamiento.

El modelo carece de value embeddings (variante no-VE) y se publica junto a checkpoints intermedios cada 250 pasos, lo que lo convierte en una herramienta útil para investigar dinámicas de entrenamiento y análisis de representaciones. Su relevancia es metodológica: ofrece reproducibilidad (hashes, seeds, datos fijados por commit) para estudios de interpretabilidad y ablación de datos, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanochat), 12 capas, d_model 768, 6 cabezas de atencion, patron de ventana SSSL |
| Parametros totales | no disponible (el autor cita una relacion parametros:datos de 10.5, lo que sugiere del orden de 110M, pero no se publica el conteo exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (seq len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en el formato nativo de nanochat) |
| Idiomas soportados | no disponible |
| Licencia | other / dataset-terms (pesos liberados para investigacion; datos bajo terminos de Common Crawl) |
| Formato de pesos | checkpoints nanochat (no safetensors ni GGUF; repo de 5.1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con d_model de 768 y 6 cabezas de atencion, con un patron de ventana de atencion denominado SSSL y una longitud de secuencia de 2048 tokens. Emplea un tokenizador BPE de 32.768 tokens propio de nanochat (photonmz/nanochat-ve), incluido en el repositorio. La variante "nove" indica la ausencia de value embeddings, que en el estudio original se anaden a la arquitectura como mecanismo interpretable; este checkpoint actua como control sin esa componente.

El entrenamiento se realizo desde cero durante 2205 pasos con un tamano de lote de 524.288 tokens por paso, sumando 1.160 millones de tokens (relacion parametros:datos de 10.5), sobre una unica GPU H100 de 80 GB HBM3. Los datos provienen de commoncrawl/atlantic-cc-400m-1x-v1.0 (commit d3dbe522), con documentos barajados en shards parquet fijos y el ultimo shard reservado para validacion. Se uso el build de nanochat del estudio VE, con torch.compile desactivado y empaquetado BOS-aligned best-fit. Se publican 9 checkpoints (cada 250 pasos mas el final), con estado del optimizador solo para el paso final. La validacion final alcanza 1,0138 bits por byte (bpb), partiendo de 1,3556 en el paso 250.

## Capacidades

- Generacion de texto autoregresiva basica en ingles (corpus Common Crawl), sin ajuste por instrucciones ni RLHF.
- Modelado de lenguaje y evaluacion de perplejidad/bpb sobre el corpus de validacion.
- Analisis de interpretabilidad y extraccion de representaciones internas por capa.
- Estudio de ablacion de datos de preentrenamiento (comparacion entre ClimbMix, DCLM y Atlantic-CC).
- Seguimiento de dinamicas de entrenamiento gracias a los checkpoints intermedios cada 250 pasos.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no documentadas (el corpus es Common Crawl, mayoritariamente ingles).

## Casos de uso

- Investigacion de interpretabilidad: comparar activaciones y representaciones entre checkpoints con y sin value embeddings para validar hipotesis sobre mecanismos internos del transformer.
- Ablacion de corpus de preentrenamiento: entrenar la misma receta sobre ClimbMix, DCLM y Atlantic-CC y medir si las conclusiones de interpretabilidad dependen del dataset.
- Analisis de curvas de aprendizaje: usar los 9 checkpoints para estudiar la evolucion de la perdida (bpb) y de caracteristicas internas a lo largo del entrenamiento.
- Reproducibilidad de experimentos: el repositorio incluye SHA256SUMS, commit del dataset y seed 42, lo que permite replicar exactamente el entrenamiento en una H100.
- Estudio de eficiencia de atencion con ventana SSSL: analizar el impacto del patron de ventana en la calidad del modelo a contexto de 2048 tokens.
- Docencia y formacion: modelo pequeno (1,16B tokens de entrenamiento) adecuado para explicar el ciclo completo de preentrenamiento desde cero sin grandes infraestructuras.
- Baseline para tecnicas de interpretabilidad: servir como referencia "sin mecanismo" frente a variantes con value embeddings en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento publicado es la evolucion de bits por byte (bpb) en validacion:

| Paso | Val bpb |
|---|---|
| 250 | 1.3556 |
| 500 | 1.2055 |
| 750 | 1.1587 |
| 1000 | 1.1212 |
| 1250 | 1.0919 |
| 1500 | 1.0666 |
| 1750 | 1.0446 |
| 2000 | 1.0252 |
| 2205 | 1.0138 |

## Requisitos de hardware

- Entrenamiento: 1x H100 80GB HBM3 (dato del autor); el modelo completo cabe holgadamente en una GPU de 40-80 GB.
- Inferencia: al no publicarse el conteo exacto de parametros, la VRAM estimada no esta disponible; por la relacion parametros:datos de 10.5 y el tamano del repo (5.1 GB con 9 checkpoints), cada checkpoint individual es del orden de cientos de MB, por lo que cabria en GPU consumer (RTX 3090/4090) con margen amplio.
- Despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con el build VE de nanochat (`checkpoint_manager.load_model`, tag `abl_atlantic_d12_nove_s42`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-d12-nove-atlantic-cc-s42 | no disponible (~110M estimado) | 2048 | 1,16B tokens Atlantic-CC | other / dataset-terms | Hugging Face (nanochat) |
| nanochat d12 con value embeddings (misma serie) | misma arquitectura | 2048 | mismo corpus y receta | other | Hugging Face (serie del autor) |
| nanochat d12 sobre ClimbMix / DCLM | misma arquitectura | 2048 | corpus distinto, misma receta | other | Hugging Face (serie del autor) |

No se dispone de datos comparativos de rendimiento frente a modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones; su salida es continuacion de texto.
- Entrenado con solo 1,16B tokens, por lo que su calidad linguistica y de conocimiento es muy limitada frente a modelos de escala mayor.
- Ausencia de value embeddings por diseno (control experimental), lo que lo hace inadecuado como modelo de produccion.
- Sesgos heredados de Common Crawl (Atlantic-CC), no evaluados ni mitigados.
- Riesgo alto de alucinacion y de generacion de texto incoherente en contextos fuera de distribucion.
- Idiomas soportados no documentados; el corpus es mayoritariamente ingles.
- Licencia "other" con terminos de dataset: pesos liberados para investigacion; verificar los terminos de Common Crawl antes de cualquier redistribucion o uso comercial.
- Dependencia del build especifico de nanochat del estudio VE (sha256 b19505167ab2...); no es compatible con librerias estandar sin adaptacion.
- No hay datos de cuantizacion ni de despliegue en servidores de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d12-nove-atlantic-cc-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/commoncrawl/atlantic-cc-400m-1x-v1.0
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
- Repositorio nanochat (proyecto base): no disponible en la informacion proporcionada
- Paper o blog del estudio de value embeddings: no disponible en la informacion proporcionada
