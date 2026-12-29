# chanind-goodfire/bsf-gemma-3-4b-pt

## Resumen

Los block-sparse featurizers (BSF) de `chanind-goodfire/bsf-gemma-3-4b-pt` no son un modelo generativo sino un conjunto de sparse autoencoders con activacion JumpReLU entrenados sobre el residual stream de `google/gemma-3-4b-pt` para tareas de interpretabilidad mecanicista. El repo lo publica el usuario `chanind-goodfire` y se integra mediante la libreria SAELens (version 6.61.0 o superior), consumiendose con `SAE.from_pretrained` y un identificador de carpeta como `layer_2/blocks_16k_size_4/l0_8`.

Su relevancia radica en que los featurizers bloque-dispersos agrupan latentes por bloques de 4, 8 o 12 componentes en lugar de tratar cada latente de forma aislada, lo que reduce la fragmentacion de caracteristicas en modelos como Gemma 3 4B y facilita analisis de mecanismos. El repo cubre las capas 2, 8, 16 y 25 con 16.384, 32.768 y 65.536 bloques y dos niveles de dispersidad (L0 de 8 y de 32 bloques), lo que produce entre 65.536 y 393.216 latentes por featurizer. El tamano total del repositorio es de 268,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder con activacion JumpReLU y estructura de bloques (block-sparse featurizer) sobre el residual stream de google/gemma-3-4b-pt |
| Parametros totales | No disponible como cifra unica; cada featurizer individual va de 65.536 a 393.216 latentes organizados en 16.384, 32.768 o 65.536 bloques |
| Parametros activos | No aplica (no es un modelo MoE); el numero de bloques activos por token es L0 = 8 o 32 |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; se evalua sobre activaciones del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | Pesos y configuraciones cargados mediante SAELens 6.61.0+; formato concreto de fichero no disponible |

## Arquitectura y entrenamiento

Cada featurizer es un autoencoder disperso de tipo JumpReLU con un diccionario de bloques: en lugar de latentes independientes, cada bloque agrupa K componentes (block size 4, 8 o 12) y el objetivo de dispersidad se expresa en bloques activos (L0 de 8 o de 32 bloques), lo que se traduce en 32 a 383,5 latentes activos por token segun la configuracion. Se entrenan sobre el hook post-residual `blocks.N.hook_resid_post` de `google/gemma-3-4b-pt` en cuatro capas (2, 8, 16 y 25), lo que permite comparar la representacion de caracteristicas en capas tempranas, medias y tardias.

La model card reporta metricas de reconstruccion y de efecto causal: FVU (fraccion de varianza no explicada), dCE en nats (cambio de cross-entropy causado por la ablacion de caracteristicas) y el conteo de latentes muertos e inertes. En la capa 2 el FVU oscila entre 0,011 y 0,046 y el dCE entre 0,008 y 0,045 nats; en la capa 8 el FVU sube a 0,024-0,074 y el dCE a 0,029-0,243 nats; en la capa 16 se alcanzan los valores mas altos (FVU 0,036-0,123, dCE 0,072-0,465 nats) junto con un fuerte aumento de latentes muertos e inertes en las configuraciones grandes de 32k y 65k bloques. No se detallan en la informacion disponible el corpus de entrenamiento, el numero de tokens, ni el uso de tecnicas de refinamiento como RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas interpretables del residual stream de Gemma 3 4B en las capas 2, 8, 16 y 25.
- Analisis de agrupacion por bloques, util para estudiar caracteristicas correlacionadas y composicion de circuitos.
- Ablacion y medicion de efecto causal mediante dCE en nats.
- Seleccion de grranularidad: 16.384, 32.768 o 65.536 bloques, con tamano de bloque 4, 8 o 12 y dispersidad L0 de 8 o 32 bloques.
- Evaluacion de calidad de reconstruccion via FVU y conteo de latentes muertos e inertes.
- Integracion directa con el ecosistema SAELens (`SAE.from_pretrained`).
- No es un modelo de generacion: no ofrece tool calling, agentes, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Interpretabilidad de modelos generativos: cargar una carpeta de featurizer, proyectar activaciones del residual stream de Gemma 3 4B y aislar caracteristicas interpretables para auditar comportamientos.
- Analisis de circuitos y mecanismos: comparar capas 2, 8, 16 y 25 del mismo modelo base para trazar como evolucionan las representaciones a lo largo de la red.
- Ablacion causal para seguridad: usar los dCE reportados y repetir ablaciones controladas sobre bloques concretos para medir cuanto contribuye una caracteristica a la prediccion de tokens.
- Comparacion de granularidades: ejecutar el mismo analisis con block size 4, 8 y 12 y con L0 de 8 o 32 bloques para elegir el equilibrio entre interpretabilidad, dispersidad y coste computacional.
- Investigacion sobre fragmentacion de caracteristicas: evaluar hasta que punto el agrupamiento en bloques reduce la duplicacion de latentes frente a SAE clasicos en un modelo de 4B.
- Validacion de featurizers para despliegue en pipelines de evaluacion: usar el conteo de latentes muertos e inertes como criterio de seleccion automatico de configuraciones aptas en un estudio de mecanismos.
- Investigacion academica reproducible: partir de una referencia publica de BSF sobre Gemma 3 4B para comparar metodos de entrenamiento de autoencoders dispersos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K: el artefacto no es un modelo de lenguaje. Las metricas disponibles son de calidad del featurizer:

| Carpeta | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,046 | 0,045 | 7 | 30 |
| `layer_2/blocks_16k_size_12/l0_32` | 2 | 16.384 | 12 | 196.608 | 31,96 | 383,5 | 0,016 | 0,011 | 8 | 18 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,91 | 382,9 | 0,011 | 0,008 | 25 | 44 |
| `layer_8/blocks_16k_size_4/l0_8` | 8 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,061 | 0,243 | 4 | 18 |
| `layer_8/blocks_32k_size_12/l0_32` | 8 | 32.768 | 12 | 393.216 | 31,95 | 383,4 | 0,024 | 0,029 | 29 | 58 |
| `layer_8/blocks_65k_size_4/l0_8` | 8 | 65.536 | 4 | 262.144 | 7,99 | 31,9 | 0,074 | 0,146 | 25 | 1.584 |
| `layer_16/blocks_16k_size_4/l0_8` | 16 | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,081 | 0,465 | 3 | 8 |
| `layer_16/blocks_32k_size_12/l0_8` | 16 | 32.768 | 12 | 393.216 | 8,00 | 96,0 | 0,066 | 0,262 | 6.586 | 10.670 |
| `layer_16/blocks_65k_size_4/l0_32` | 16 | 65.536 | 4 | 262.144 | 31,93 | 127,7 | 0,051 | 0,106 | 13 | 26 |
| `layer_25/blocks_16k_size_4/l0_8` | 25 | 16.384 | 4 | 65.536 | 7,99 | 31,9 | 0,159 | 0,393 | 7 | 13 |
| `layer_25/blocks_16k_size_8/l0_32` | 25 | 16.384 | 8 | 131.072 | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El repositorio completo ocupa 268,5 GB; el espacio en disco del featurizer concreto depende de la configuracion: desde 65.536 latentes (block size 4) hasta 393.216 latentes (block size 12), con dimension de entrada igual al residual stream de Gemma 3 4B.
- Para ejecutar el featurizer hay que cargar tambien `google/gemma-3-4b-pt`, por lo que se necesita al menos una GPU con capacidad para un modelo de 4B parametros en precision bf16 (en torno a 8-9 GB de VRAM) o en cuantizacion inferior.
- GPU recomendadas: no hay datos especificos del autor; de forma orientativa, una RTX 4090 (24 GB) permite cargar el modelo base de 4B y uno o varios featurizers pequenos; para featurizers de 393.216 latentes o analisis por lotes se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) si se seleccionan configuraciones pequenas y se procesa por lotes; el detalle de consumo por configuracion no esta publicado.
- Opciones de despliegue: SAELens 6.61.0 o superior sobre PyTorch, con el modelo base servido por Hugging Face Transformers; no se documentan rutas vLLM, llama.cpp, Ollama ni TGI porque el artefacto no es un modelo de lenguaje.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Aspecto | bsf-gemma-3-4b-pt | SAE clasico sobre Gemma 3 4B | Featurizer de otra familia (p. ej. Gemma Scope) |
|---|---|---|---|
| Tipo | Block-sparse JumpReLU featurizer | Sparse autoencoder | Sparse autoencoders por capa |
| Modelo base | google/gemma-3-4b-pt | google/gemma-3-4b-pt | no disponible |
| Capas | 2, 8, 16 y 25 | variable | variable |
| Latentes | 65.536 a 393.216 | no disponible | no disponible |
| Dispersidad | L0 de 8 o 32 bloques | L0 por latente | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face, 8.844 descargas, 1 like | no disponible | no disponible |

No se dispone de datos suficientes para comparar metricas de FVU o dCE frente a alternativas concretas.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, codigo, matematicas, vision ni conversacion.
- La licencia no esta indicada en la informacion proporcionada, por lo que el uso comercial queda sin aclarar; conviene consultar el repositorio original y las condiciones de `google/gemma-3-4b-pt`.
- Requiere SAELens 6.61.0 o posterior; versiones anteriores no cargaran las configuraciones.
- Algunas configuraciones de capa 16 y 65.536 bloques muestran miles de latentes muertos e inertes (por ejemplo 6.586 muertos y 10.670 inertes en `layer_16/blocks_32k_size_12/l0_8`), lo que reduce la cobertura efectiva del diccionario.
- La model card proporcionada esta truncada en la capa 25, de modo que no constan metricas completas para esa capa.
- El tamano de 268,5 GB del repositorio penaliza el almacenamiento y obliga a descargar solo las carpetas necesarias.
- Las metricas FVU y dCE crecen en capas profundas (por ejemplo FVU 0,159 y dCE 0,393 nats en `layer_25/blocks_16k_size_4/l0_8`), senal de que la reconstruccion empeora respecto a la capa 2.
- No hay informacion sobre sesgos del featurizer ni sobre el dataset de entrenamiento, por lo que la representatividad de las caracteristicas extraidas no esta documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-4b-pt
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Libreria SAELens (referenciada en la model card, sin URL explicita): no disponible
- Paper, blog o demo: no disponible en la informacion proporcionada
