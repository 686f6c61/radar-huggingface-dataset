# dams2005/olmo-3-7b-think-saes

## Resumen

Este repositorio, publicado por el usuario `dams2005`, no contiene un modelo de lenguaje generativo, sino un conjunto de autoencoders dispersos (sparse autoencoders, SAE) entrenados sobre las activaciones del modelo `allenai/Olmo-3-7B-Think` de Ai2. Los SAE son herramientas de interpretabilidad mecanicista: descomponen activaciones internas de una red neuronal en un espacio latente disperso y de mayor dimensionalidad, lo que permite identificar caracteristicas monoesemanticas y analizar el comportamiento interno del modelo base. El paquete esta empaquetado para la libreria SAELens y se distribuye con pesos de inferencia en formato safetensors.

Se incluyen siete SAE que cubren cuatro profundidades del modelo (capas 7, 15, 23 y 31), con anchuras de 131k o 163k latentes y valores TopK de 64 o 128. Las activaciones se capturaron sobre el residuo post-capa (post-layer residual stream) de 4096 dimensiones, con fragmentos de contexto de hasta 8192 tokens, a partir de datos de Dolma `v1_6-sample` y Dolci-Instruct-SFT. Los SAE recomendados por el autor son las variantes `raw` (sin normalizacion de entrada en tiempo de ejecucion), que obtuvieron el menor error de reconstruccion normalizado en cada capa.

La relevancia de esta publicacion es doble: por un lado, ofrece SAE sobre un modelo abierto de Ai2 (OLMo 3, con su release de RLVR), lo que facilita la investigacion reproducible en interpretabilidad; por otro, el autor publica el pipeline de recoleccion y entrenamiento en un repositorio de GitHub, lo que permite auditar y replicar el proceso. El tamano del repositorio (36,5 GB) refleja el coste de almacenar siete SAE de gran anchura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TopK sparse autoencoder (tied encoder/decoder) sobre activaciones residuales |
| Parametros totales | no disponible (depende del SAE; anchura 131k o 163k latentes sobre entrada de 4096) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (SAE); activaciones recolectadas en fragmentos de hasta 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base soporta bfloat16) |
| Idiomas soportados | no disponible (heredado del corpus Dolma y Dolci-Instruct-SFT del modelo base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`sae_weights.safetensors`) + `cfg.json` por carpeta |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder disperso con TopK: un encoder lineal proyecta la activacion residual de 4096 dimensiones a un espacio latente de 131.072 o 163.840 dimensiones, se conservan solo las k activaciones mas grandes (64 o 128) y un decoder lineal reconstruye la activacion original. Las direcciones de encoder y decoder se exportan en formato de tensores de SAELens. Las variantes `raw` reconstruyen directamente la activacion sin normalizacion; las variantes `layernorm` aplican normalizacion de capa en tiempo de ejecucion y la invierten tras decodificar.

Las activaciones se recolectaron con el pipeline `collect_data.py` del repositorio `daMS2005/olmo-sae-builder`, descargando los 103 shards JSONL gzip de Dolma `v1_6-sample` y los 15 shards parquet de Dolci-Instruct-SFT, tokenizando en CPU y empaquetando fragmentos de longitud mixta en cubos (512-2048), (3500-5000) y (7000-8192) tokens. El modelo base se ejecuto en bfloat16 con `torch.no_grad()`, `eval()` y `use_cache=False`, capturando las salidas de las capas 7, 15, 23 y 31. Se eliminaron las posiciones de padding con la mascara de atencion y se guardaron tensores float16 de forma `[num_real_tokens, 4096]`. Las ejecuciones de entrenamiento del release usaron 380 fragmentos de activacion por capa, unas 20,0M de activaciones de token. No se menciona uso de RLHF ni DPO en el entrenamiento de los SAE (son modelos no supervisados de reconstruccion).

## Capacidades

- Extraccion de caracteristicas interpretables del modelo `allenai/Olmo-3-7B-Think` en las capas 7, 15, 23 y 31.
- Analisis del residuo post-capa mediante descomposicion dispersa con TopK.
- Reconstruccion de activaciones con error normalizado MSE entre 0,274970 y 0,343949 segun capa y configuracion.
- Carga via `SAE.from_pretrained(...)` de SAELens, con `encode()` y `decode()` operativos en CPU y CUDA.
- Soporte de dos modos de preprocesado: `raw` (sin normalizacion) y `layer_norm` (normalizacion en tiempo de ejecucion).
- Compatibilidad con el ecosistema SAELens para analisis de caracteristicas, steering y estudios de monosenanticidad.
- No genera texto, no hace tool calling, no soporta agentes ni vision: es una herramienta de interpretabilidad, no un modelo de lenguaje.

## Casos de uso

- Analisis de caracteristicas monosenanticas: cargar el SAE de la capa 31 y estudiar que latentes se activan ante conceptos concretos, aprovechando la anchura de 163k latentes para una descomposicion fina.
- Investigacion de seguridad y alineamiento: identificar direcciones latentes asociadas a comportamientos indeseados en el modelo base y aplicar steering o ablacion sobre ellas.
- Auditoria de modelos abiertos: comparar las representaciones internas de OLMo 3 con las de otros modelos abiertos del mismo tamano para estudiar diferencias de entrenamiento.
- Reproduccion de experimentos de interpretabilidad: el pipeline publico en `olmo-sae-builder` permite reentrenar SAE con los mismos datos y verificar los resultados reportados.
- Docencia en interpretabilidad mecanicista: usar los SAE de capas tempranas (7 y 15) por su menor coste de analisis para introducir la tecnica a estudiantes.
- Analisis de activaciones en produccion: dado que `encode()` y `decode()` corren en CUDA, se pueden instrumentar inferencias del modelo base para monitorizar caracteristicas activas en tiempo real.
- Estudio de la evolucion de representaciones por capa: comparar los SAE de las capas 7, 15, 23 y 31 para trazar como se abstrae la informacion a lo largo de la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente el error de reconstruccion normalizado (MSE) al final del entrenamiento:

| SAE id | Capa | Anchura | k | Normalizacion | MSE normalizado final |
|---|---:|---:|---:|---|---:|
| `layer_07/width_131k/topk_64_raw` | 7 | 131072 | 64 | none | 0,274970 |
| `layer_07/width_163k/topk_64_layernorm` | 7 | 163840 | 64 | layer_norm | 0,277127 |
| `layer_15/width_163k/topk_64_raw` | 15 | 163840 | 64 | none | 0,303301 |
| `layer_15/width_163k/topk_64_layernorm` | 15 | 163840 | 64 | layer_norm | 0,304524 |
| `layer_23/width_163k/topk_64_raw` | 23 | 163840 | 64 | none | 0,343949 |
| `layer_23/width_163k/topk_128_raw` | 23 | 163840 | 128 | none | 0,329776 |
| `layer_31/width_163k/topk_128_raw` | 31 | 163840 | 128 | none | 0,326502 |

## Requisitos de hardware

- El repositorio ocupa 36,5 GB, pero cada SAE individual se puede cargar de forma independiente; el SAE de capa 31 con anchura 163k almacena del orden de cientos de millones de parametros en safetensors.
- Inferencia via SAELens: `encode()` y `decode()` funcionan en CPU y CUDA; para analisis a gran escala se recomienda GPU.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el SAE y el modelo base si se instrumenta la inferencia; una RTX 4090 (24 GB) puede alojar el SAE y ejecutar el modelo base en bfloat16 con cuantizacion si fuese necesario.
- Cabe en GPU consumer para el analisis del SAE aislado; para ejecutar simultaneamente `allenai/Olmo-3-7B-Think` en bfloat16 se requiere aproximadamente 15-16 GB solo para los pesos del modelo base.
- Opciones de despliegue: SAELens (libreria nativa), PyTorch, Hugging Face Transformers para el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Anchura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dams2005/olmo-3-7b-think-saes` | SAE TopK | OLMo-3-7B-Think | 131k / 163k | no disponible | Hugging Face |
| SAE de Anthropic (Gemma Scope) | SAE JumpReLU/TopK | Gemma 2 | variable | Gemma Terms | Hugging Face |
| SAE de EleutherAI (Pythia) | SAE | Pythia | variable | Apache 2.0 | Hugging Face |
| SAE de OpenAI (GPT-2) | SAE | GPT-2 small | variable | MIT | Investigacion |

La comparativa con otros ecosistemas de SAE es cualitativa: no hay datos publicados en la informacion disponible que permitan comparar MSE normalizado entre estos SAE y los de otros proyectos.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; verificar antes de cualquier uso comercial.
- Los SAE heredan los sesgos del corpus de entrenamiento (Dolma `v1_6-sample` y Dolci-Instruct-SFT) y del modelo base `allenai/Olmo-3-7B-Think`.
- El error de reconstruccion normalizado (0,27-0,34) implica que una fraccion no trivial de la activacion no se reconstruye; las caracteristicas extraidas son aproximadas.
- Solo se cubren cuatro capas (7, 15, 23, 31) de las 32 del modelo base; no hay SAE para el resto de capas.
- El entrenamiento uso 380 fragmentos por capa (~20M activaciones de token), un volumen modesto que puede limitar la cobertura de conceptos raros.
- Las variantes `layernorm` y `raw` no son intercambiables: usar la configuracion correcta en SAELens para evitar reconstrucciones erroneas.
- El hook convention es `outputs.hidden_states[L + 1]`; usar el indice equivocado invalida el analisis.
- No es un modelo generativo: no debe emplearse para tareas de texto, codigo o razonamiento.
- El autor es un usuario individual, no Ai2; la validacion del release se limita a comprobaciones de carga y un smoke test de 256 vectores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dams2005/olmo-3-7b-think-saes
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Think
- Revision fijada del modelo base: https://huggingface.co/allenai/Olmo-3-7B-Think/tree/7c991fde2671813ab41745054310f60a610b0fac
- Codigo de entrenamiento y recoleccion: https://github.com/daMS2005/olmo-sae-builder
- Dataset Dolma: https://huggingface.co/datasets/allenai/dolma
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Libreria SAELens: https://github.com/decoderesearch/SAELens
