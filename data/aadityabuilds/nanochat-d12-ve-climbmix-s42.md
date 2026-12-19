# aadityabuilds/nanochat-d12-ve-climbmix-s42

## Resumen

`nanochat-d12-ve-climbmix-s42` es un modelo base de tipo transformer, de 12 capas y dimension 768, entrenado desde cero por el usuario aadityabuilds dentro del proyecto nanochat de Karpathy. Forma parte de un estudio de ablacion sobre embeddings de valor (value embeddings, VE) indexados por token, orientado a interpretabilidad, que compara la misma arquitectura y receta de entrenamiento sobre tres corpus distintos: ClimbMix, DCLM y Atlantic-CC. Esta variante concreta se entrena sobre ClimbMix con semilla 42.

El modelo resuelve un problema de investigacion: permitir que los resultados de interpretabilidad sobre value embeddings se puedan verificar a traves de distintos corpus de preentrenamiento. Con 1,16 mil millones de tokens de entrenamiento y una ventana de contexto de 2048 tokens, es un modelo pequeno pensado para experimentacion academica, no para despliegue en produccion.

Su relevancia actual es metodologica: publica checkpoints intermedios cada 250 pasos (9 en total), curvas de bits por byte en validacion y hashes de integridad, lo que facilita la reproducibilidad y el analisis de dinamicas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 12 capas, d_model 768, 6 cabezas de atencion, patron de ventana SSSL, con value embeddings (VE) completos indexados por token |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en formato nativo de nanochat) |
| Idiomas soportados | no disponible |
| Licencia | other / dataset-terms (pesos liberados para investigacion; terminos del dataset ClimbMix) |
| Formato de pesos | formato nativo de nanochat (carpeta de checkpoint); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso con 12 capas, ancho de modelo 768 y 6 cabezas de atencion. La innovacion tecnica destacada son los value embeddings completos indexados por token, una modificacion de la atencion que asocia a cada token un vector de valor aprendido, utilizada aqui como objeto de estudio de interpretabilidad. El patron de ventana es SSSL (probablemente una secuencia de ventanas cortas y largas alternadas, aunque la model card no lo detalla).

El entrenamiento se realizo desde cero durante 2205 pasos con un tamano de lote de 524.288 tokens, lo que suma 1,16 mil millones de tokens (ratio parametros:datos de 10,5 segun la nomenclatura de nanochat). Se ejecuto en una unica GPU H100 de 80 GB HBM3. Los datos son `karpathy/climbmix-400b-shuffle` en un commit concreto, con documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. El tokenizador es un BPE de 32.768 tokens propio de nanochat (photonmz/nanochat-ve), incluido en el repositorio. El entrenador es una build de nanochat especifica del estudio VE, con `torch.compile` desactivado y empaquetado BOS-aligned best-fit. Se conservan checkpoints cada 250 pasos mas el final (9 en total), con estado del optimizador solo para el paso final.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (12 capas, 768 de dimension) y por el contexto de 2048 tokens.
- Modelado de lenguaje y evaluacion de perplejidad (bits por byte) sobre el corpus de validacion de ClimbMix.
- Analisis de interpretabilidad: los value embeddings indexados por token permiten estudiar representaciones internas y comparar su comportamiento entre corpus de preentrenamiento.
- Reproducibilidad experimental: checkpoints intermedios cada 250 pasos para trazar curvas de aprendizaje.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el corpus ClimbMix es predominantemente en ingles y la model card no declara idiomas.

## Casos de uso

- Investigacion en interpretabilidad de mecanismos: el modelo permite analizar como evolucionan los value embeddings a lo largo del entrenamiento gracias a sus 9 checkpoints y compararlos con las variantes DCLM y Atlantic-CC del mismo estudio.
- Ablacion de corpus de preentrenamiento: al compartir arquitectura y receta con las otras variantes, sirve para aislar el efecto del dataset (ClimbMix frente a DCLM o Atlantic-CC) en metricas de validacion y en propiedades de representacion.
- Estudio de dinamicas de entrenamiento: la curva de bits por byte (de 1,1047 en el paso 250 a 0,8604 en el paso 2205) permite analizar convergencia y escalado en regimen de datos limitados.
- Reproduccion de experimentos de nanochat: el repositorio incluye tokenizador, hashes SHA256 y referencia al job de entrenamiento (Sherlock 55464328), lo que facilita replicar el pipeline en una unica H100.
- Evaluacion de tecnicas de atencion con ventana: el patron SSSL y los value embeddings permiten estudiar el impacto de ventanas de atencion cortas y largas en modelos pequenos.
- Docencia y formacion: modelo de 12 capas entrenable en una GPU de 80 GB, adecuado para ilustrar el ciclo completo de preentrenamiento desde cero con datos abiertos.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan bits por byte en validacion a lo largo del entrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1,1047 |
| 500 | 1,0092 |
| 750 | 0,9720 |
| 1000 | 0,9442 |
| 1250 | 0,9211 |
| 1500 | 0,9012 |
| 1750 | 0,8838 |
| 2000 | 0,8690 |
| 2205 | 0,8604 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una unica GPU H100 de 80 GB HBM3, segun la model card.
- Inferencia: no se indica VRAM estimada. El repositorio ocupa 8,4 GB, lo que incluye 9 checkpoints y el tokenizador; un checkpoint individual de un modelo de 12 capas y 768 de dimension deberia caber holgadamente en GPUs de consumo, aunque no hay cifras oficiales.
- GPU recomendadas: H100 para entrenamiento; para inferencia no disponible.
- Despliegue: la model card solo documenta la carga mediante la build de nanochat del estudio VE (`checkpoint_manager.load_model`, tag `abl_climbmix_d12_ve_s42`) tras descargar con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Las variantes hermanas del mismo estudio (misma arquitectura d12 con value embeddings entrenadas sobre DCLM y Atlantic-CC) serian las alternativas naturales, pero sus cifras no aparecen en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanochat-d12-ve-climbmix-s42 | no disponible | 2048 | other / dataset-terms | Hugging Face |
| Variantes DCLM y Atlantic-CC del estudio VE | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion de escala muy reducida (12 capas, 1,16B tokens de entrenamiento): su calidad de generacion es limitada y no es apto para tareas de produccion.
- Riesgo de alucinacion alto por el bajo volumen de datos y la ausencia de ajuste por instrucciones (es un modelo base, no instruct).
- Ventana de contexto corta (2048 tokens), lo que restringe tareas que requieran contexto largo.
- Idiomas soportados no declarados; el corpus ClimbMix es mayoritariamente en ingles.
- Licencia: pesos liberados solo para investigacion; los datos de entrenamiento tienen terminos propios (MIT repackaging de nvidia/Nemotron-ClimbMix) que deben revisarse antes de cualquier redistribucion. Uso comercial no garantizado.
- Formato de pesos especifico de nanochat, sin conversion documentada a GGUF o safetensors estandar.
- Sesgos conocidos: no documentados, pero esperables sesgos heredados del corpus ClimbMix.
- Requiere la build especifica del estudio VE de nanochat para cargar los checkpoints; no funciona con cargadores genericos.

## Enlaces

- Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d12-ve-climbmix-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
- Terminos del dataset (licencia): https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
