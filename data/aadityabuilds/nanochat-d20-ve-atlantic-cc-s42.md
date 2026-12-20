# aadityabuilds/nanochat-d20-ve-atlantic-cc-s42

## Resumen

nanochat-d20-ve-atlantic-cc-s42 es un modelo base de tipo transformer denso de 20 capas y 1280 dimensiones de embedding (d_model), entrenado desde cero por el autor aadityabuilds dentro de un estudio de ablacion sobre *value embeddings* (VE) y corpus de preentrenamiento. Forma parte de una serie que replica la misma arquitectura y receta sobre tres conjuntos de datos distintos (ClimbMix, DCLM y Atlantic-CC) para comprobar si los resultados de interpretabilidad se mantienen al cambiar el corpus. Esta variante concreta usa Atlantic-CC y la semilla 42.

El modelo no es un asistente conversacional ni un modelo de proposito general: es un checkpoint de investigacion pensado para analizar representaciones internas (concretamente, embeddings indexados por token) y para estudiar el efecto de los datos de preentrenamiento. Se entrena con 4.570 millones de tokens (ratio parametros:datos de 10,5) en una unica A100-SXM4-80GB, con una longitud de secuencia de 2048 y un patron de ventana de atencion SSSL.

Su relevancia es metodologica: publica checkpoints intermedios cada 250 pasos (18 en total), curvas de bits por byte (bpb) de validacion y hashes de ficheros, lo que permite reproducir y auditar el entrenamiento. La licencia de los pesos es de investigacion y los terminos del dataset (Common Crawl) condicionan su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso estilo nanochat, 20 capas, d_model 1280, 10 cabezas de atencion, patron de ventana SSSL, con value embeddings indexados por token |
| Parametros totales | No disponible de forma explicita; el ratio parametros:datos indicado (10,5) sobre 4,57B tokens sugiere del orden de 435M, pero no se confirma en la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other / dataset-terms (pesos liberados para investigacion; datos bajo terminos de Common Crawl) |
| Formato de pesos | No especificado; checkpoints de nanochat (libreria `nanochat`), con `tokenizer/` incluido y `SHA256SUMS` para verificacion |

## Arquitectura y entrenamiento

Se trata de un transformer denso de 20 capas con ancho 1280 y 10 cabezas, secuencia de 2048 tokens y un patron de ventana de atencion SSSL. La innovacion principal respecto al nanochat estandar es la inclusion de *value embeddings* (VE) completos, indexados por token: cada token de entrada dispone de una representacion de valor propia que se incorpora al calculo de la atencion, un mecanismo orientado a mejorar la interpretabilidad de las representaciones aprendidas. El entrenamiento usa atencion SDPA de PyTorch en bf16, con `torch.compile` desactivado y empaquetado best-fit alineado a BOS.

El preentrenamiento se realizo desde cero sobre el dataset `commoncrawl/atlantic-cc-400m-1x-v1.0` (commit `d3dbe522ca2989a9373a005e93734196e3f3a5cc`), con los documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 4357 pasos de 1.048.576 tokens cada uno, para un total de 4,57B tokens, en una A100-SXM4-80GB (los otros runs de la ablacion usaron H100). El tokenizador es un BPE de 32.768 tokens de nanochat (photonmz/nanochat-ve), incluido en el repositorio. Se guardan checkpoints cada 250 pasos mas el final (18 en total), con estado del optimizador solo para el paso final. La model card no menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva a partir de un modelo base, sin ajuste instructivo.
- Modelado de lenguaje y prediccion del siguiente token; utilidad principal como objeto de estudio, no como asistente.
- Analisis de representaciones internas mediante value embeddings indexados por token.
- Capacidad de continuacion de texto y few-shot prompting basica, limitada por el contexto de 2048 tokens.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Capacidades especiales: checkpoints intermedios para estudiar la evolucion del entrenamiento; sin vision, audio ni modo de razonamiento.

## Casos de uso

- Investigacion de interpretabilidad: extraer y comparar los value embeddings por token en distintos checkpoints para estudiar como se organiza la informacion en las capas y si el fenomeno se replica entre corpora.
- Ablacion de datos de preentrenamiento: comparar este modelo (Atlantic-CC) con las variantes entrenadas sobre ClimbMix y DCLM bajo la misma arquitectura y receta, para aislar el efecto del corpus.
- Analisis de dinamica de entrenamiento: usar los 18 checkpoints y la curva de bpb de validacion para estudiar la evolucion de las representaciones a lo largo de los 4357 pasos.
- Reproducibilidad y auditoria: verificar los ficheros con `SHA256SUMS` y reproducir el entrenamiento a partir del `train-src.tar.gz` y del commit del dataset.
- Experimentos de tokenizacion: al incluir el tokenizador BPE de 32.768 tokens en `tokenizer/`, sirve para probar tecnicas de analisis token a token sobre un vocabulario controlado.
- Estudio de patrones de atencion: el patron de ventana SSSL y la secuencia de 2048 permiten analizar el comportamiento de la atencion local y su interaccion con los value embeddings.
- Docencia y prototipado de bajo coste: al ser un modelo pequeno entrenado en una sola GPU A100, es adecuado para demostrar el ciclo completo de preentrenamiento en cursos o laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta bits por byte (bpb) de validacion a lo largo del entrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1.1752 |
| 500 | 1.0668 |
| 750 | 1.0234 |
| 1000 | 0.9987 |
| 1250 | 0.9825 |
| 1500 | 0.9705 |
| 1750 | 0.9577 |
| 2000 | 0.9448 |
| 2250 | 0.9334 |
| 2500 | 0.9224 |
| 2750 | 0.9122 |
| 3000 | 0.9024 |
| 3250 | 0.8931 |
| 3500 | 0.8844 |
| 3750 | 0.8764 |
| 4000 | 0.8692 |
| 4250 | 0.8633 |
| 4357 | 0.8613 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 20 capas y d_model 1280, el modelo es pequeno y cabe con holgura en GPUs de consumo, pero el tamano exacto de pesos no se publica.
- GPU de entrenamiento: NVIDIA A100-SXM4-80GB (una sola unidad); los otros runs de la ablacion usaron H100.
- GPU recomendadas para inferencia: cualquier GPU con suficiente memoria para el checkpoint; no se documentan requisitos minimos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de la arquitectura, aunque no se confirma en la model card.
- Opciones de despliegue: la model card solo documenta la carga mediante el build de nanochat del estudio VE (`checkpoint_manager.load_model`, etiqueta `abl_atlantic_d20_ve_s42`) y la descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 51,7 GB (incluye 18 checkpoints y el tokenizador).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales de las otras variantes de la misma ablacion (misma arquitectura y receta, distinto corpus):

| Modelo | Corpus | Arquitectura | Contexto | Licencia |
|---|---|---|---|---|
| nanochat-d20-ve-atlantic-cc-s42 | Atlantic-CC | 20 capas, d_model 1280, VE completos, ventana SSSL | 2048 | other / dataset-terms |
| Variante ClimbMix (misma ablacion) | ClimbMix | Identica | 2048 | No disponible |
| Variante DCLM (misma ablacion) | DCLM | Identica | 2048 | No disponible |

No se identifican en la informacion disponible otros modelos publicos comparables en parametros, contexto y proposito (estudio de interpretabilidad con value embeddings).

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Contexto muy limitado (2048 tokens), insuficiente para tareas de contexto largo.
- Entrenado con solo 4,57B tokens y un ratio parametros:datos de 10,5, lo que implica un modelo infraentrenado respecto a estandares actuales; su calidad de generacion sera baja.
- Riesgo alto de alucinacion y de texto incoherente fuera de distribucion, propio de un modelo de este tamano y presupuesto de entrenamiento.
- Sesgos: al entrenarse sobre Common Crawl (Atlantic-CC), hereda los sesgos y la calidad variable del corpus web; no se documenta ningun filtrado o mitigacion.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Licencia de pesos "other" con nombre "dataset-terms": liberado para investigacion, pero los terminos de Common Crawl condicionan el uso y la redistribucion de los datos; revisar antes de cualquier uso comercial.
- No se especifica el formato de pesos ni herramientas de cuantizacion, lo que complica el despliegue fuera del entorno nanochat.
- El estado del optimizador solo se guarda para el paso final, lo que limita reanudar el entrenamiento desde checkpoints intermedios.
- Entrenado en A100 mientras los otros runs usaron H100: pequenas diferencias de hardware podrian afectar la comparabilidad exacta entre variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d20-ve-atlantic-cc-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/commoncrawl/atlantic-cc-400m-1x-v1.0
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
- Terminos de uso de Common Crawl: no disponible como enlace directo en la informacion proporcionada
