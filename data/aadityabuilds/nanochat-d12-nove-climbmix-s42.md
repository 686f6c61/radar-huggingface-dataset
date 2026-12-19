# aadityabuilds/nanochat-d12-nove-climbmix-s42

## Resumen

nanochat-d12-nove-climbmix-s42 es un modelo de lenguaje base de tipo decoder-only transformer desarrollado por el usuario aadityabuilds sobre la librería nanochat, el framework de entrenamiento de referencia de Karpathy. Se trata de un modelo de 12 capas y anchura 768 (d_model) entrenado desde cero sobre el corpus ClimbMix con semilla 42, y forma parte de un estudio de ablación sobre el uso de value embeddings en la fase de preentrenamiento.

Su relevancia no reside en el rendimiento absoluto, sino en su papel como control experimental: la misma arquitectura y receta se entrenaron sobre tres corpus distintos (ClimbMix, DCLM y Atlantic-CC) para comprobar si los resultados de interpretabilidad obtenidos con value embeddings se mantienen independientemente de los datos de preentrenamiento. El modelo se distribuye con checkpoints intermedios cada 250 pasos, lo que permite analizar la evolución de la representación a lo largo del entrenamiento.

No es un modelo para producción: es un artefacto de investigación con 1,16 mil millones de tokens de entrenamiento, ventana de contexto de 2048 tokens y licencia restringida a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, 12 capas, d_model 768, 6 cabezas de atencion |
| Parametros totales | no disponible (el repo pesa 5,1 GB, incluyendo checkpoints y tokenizer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (dataset-terms), pesos liberados solo para investigacion |
| Formato de pesos | no disponible (checkpoints de nanochat; el repo incluye `tokenizer/` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat d12: un transformer decoder-only de 12 capas con anchura 768, 6 cabezas de atencion y una ventana de contexto de 2048 tokens. El patron de ventana es SSSL (short-short-short-long), una configuracion de atencion por ventanas que alterna capas con ventana local y capas con ventana completa. La variante "nove" indica que **no** incorpora value embeddings, lo que la convierte en el control del estudio de ablacion frente a las variantes con VE.

El entrenamiento se realizo desde cero sobre el dataset `karpathy/climbmix-400b-shuffle` (commit `915333b4f8b8684f39aeaafea600fea6f43fb703`), con documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 2205 pasos de 524.288 tokens cada uno, lo que suma 1,16 mil millones de tokens (ratio parametros:datos de 10,5 segun la nomenclatura de nanochat), en una unica H100 de 80 GB HBM3. El tokenizador es el BPE de nanochat de 32.768 tokens (photonmz/nanochat-ve), incluido en el repositorio. El trainer es la build de nanochat del estudio VE (sha256 del tarball `b19505167ab2...`), con `torch.compile` desactivado y empaquetado best-fit alineado a BOS. Se guardan 9 checkpoints (cada 250 pasos mas el final) y el estado del optimizador solo para el paso final. La procedencia consta como el trabajo Sherlock 55464329.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el entrenamiento de solo 1,16B tokens.
- Modelado de lenguaje y continuacion de texto en el dominio de ClimbMix.
- Capacidad de interpretabilidad experimental: los checkpoints intermedios permiten estudiar la evolucion de representaciones y el efecto de los value embeddings.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Capacidades multilingues no documentadas; el corpus ClimbMix es predominantemente en ingles.

## Casos de uso

- Estudio de interpretabilidad comparada: cargar el checkpoint final y los intermedios para analizar si los circuitos o direcciones identificados en modelos con value embeddings aparecen tambien en el control sin VE, y si esa diferencia depende del corpus (ClimbMix, DCLM, Atlantic-CC).
- Ablacion de preentrenamiento: usar este modelo como linea base para medir el impacto del corpus ClimbMix frente a DCLM y Atlantic-CC en tareas de probing o analisis de representaciones.
- Analisis de dinamica de entrenamiento: con 9 checkpoints a intervalos de 250 pasos y la curva de bits por byte de validacion (de 1,1499 en el paso 250 a 0,8704 en el 2205), se puede trazar la formacion de caracteristicas a lo largo del tiempo.
- Reproducibilidad de experimentos: el repositorio incluye `SHA256SUMS`, el hash del trainer y la referencia del job, lo que permite replicar el entrenamiento en una H100 y verificar los resultados.
- Validacion de recetas nanochat: servir como referencia para comprobar que cambios en el trainer (value embeddings, ventana de atencion, empaquetado) producen las diferencias esperadas en bpb.
- Docencia e investigacion en LLM de escala reducida: el modelo cabe en una GPU consumer en inferencia y permite ilustrar conceptos de preentrenamiento, tokenizacion BPE y evaluacion por bits por byte sin requerir infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la evolucion de bits por byte de validacion durante el preentrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1,1499 |
| 500 | 1,0328 |
| 750 | 0,9910 |
| 1000 | 0,9610 |
| 1250 | 0,9360 |
| 1500 | 0,9146 |
| 1750 | 0,8960 |
| 2000 | 0,8799 |
| 2205 | 0,8704 |

## Requisitos de hardware

- Entrenamiento: 1 GPU H100 de 80 GB HBM3, segun la model card.
- VRAM estimada para inferencia: no disponible de forma explicita; con 12 capas y d_model 768, el modelo es pequeno y deberia caber en GPUs consumer de 8-16 GB en precision completa o cuantizado, aunque no se han publicado cifras.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) deberia ser suficiente para inferencia; el entrenamiento requiere H100 o equivalente.
- Opciones de despliegue: la model card indica cargar con `checkpoint_manager.load_model` de la build VE de nanochat, con la etiqueta `abl_climbmix_d12_nove_s42`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| nanochat-d12-nove-climbmix-s42 | no disponible (12 capas, d_model 768) | 2048 | 1,16B tokens en ClimbMix | other (solo investigacion) | Control sin value embeddings |
| nanochat-d12 con value embeddings | misma arquitectura | 2048 | misma receta | other | Variante experimental del mismo estudio |
| nanochat-d12-nove-dclm | misma arquitectura | 2048 | misma receta en DCLM | other | Control sobre otro corpus |
| nanochat-d12-nove-atlantic-cc | misma arquitectura | 2048 | misma receta en Atlantic-CC | other | Control sobre otro corpus |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con solo 1,16B tokens de entrenamiento: su calidad de generacion es muy limitada y no es apto para uso en produccion.
- Licencia restringida a investigacion; los terminos del dataset ClimbMix (reempaquetado MIT de nvidia/Nemotron-ClimbMix) deben verificarse antes de cualquier redistribucion.
- Ventana de contexto de solo 2048 tokens, insuficiente para tareas que requieran contexto largo.
- Sin datos sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de ClimbMix.
- Riesgo alto de alucinacion y de generacion incoherente por la escala reducida del entrenamiento.
- No se documentan procesos de alineacion (RLHF, DPO) ni instrucciones de prompt; es un modelo base, no un modelo de chat.
- El repositorio pesa 5,1 GB e incluye 9 checkpoints; hay que seleccionar cuidadosamente el checkpoint a cargar.

## Enlaces

- Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d12-nove-climbmix-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
- Terminos de licencia del dataset: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
