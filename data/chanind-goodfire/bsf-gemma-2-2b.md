# chanind-goodfire/bsf-gemma-2-2b

## Resumen

BSF-gemma-2-2b es una coleccion de block-sparse featurizers (BSFs) entrenados sobre el modelo base `google/gemma-2-2b`. Los BSFs son una variante de autoencoder disperso (sparse autoencoder) que agrupa las activaciones en bloques contiguos en lugar de unidades individuales, lo que facilita la interpretabilidad mecanistica del modelo subyacente. El repositorio lo publica el usuario `chanind-goodfire` bajo la libreria `saelens` y contiene decenas de variantes con distinto numero de bloques, tamano de bloque y nivel de dispersion (L0).

El activo no es un modelo generativo listo para inferencia, sino un conjunto de artefactos de interpretabilidad: cada subcarpeta contiene un BSF entrenado en un punto de enganche concreto del residual stream (`blocks.1.hook_resid_post`, `blocks.6.hook_resid_post`, `blocks.12.hook_resid_post` y `blocks.19.hook_resid_post`) de Gemma 2 2B. El repositorio ocupa 241,7 GB por la cantidad de variantes almacenadas (hasta 393.216 latentes por configuracion).

Su relevancia actual radica en que sistematiza la comparativa de configuraciones (bloques de 16k, 32k y 65k; tamanos de bloque 4, 8 y 12; L0 de 8 y 32) con metricas objetivas como FVU, dCE (nats) y numero de latentes muertos e inertes, algo que facilita la seleccion de un BSF para tareas de analisis de caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (autoencoder disperso con JumpReLU sobre bloques) |
| Parametros totales | no disponible (depende de la variante; hasta 393.216 latentes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (opera sobre activaciones; el modelo base Gemma 2 2B tiene contexto de 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (artefacto de interpretabilidad) |
| Licencia | no disponible |
| Formato de pesos | pesos gestionados por SAELens (no se especifica formato de fichero) |

## Arquitectura y entrenamiento

Cada artefacto es un featurizer disperso por bloques entrenado sobre el residual stream de `google/gemma-2-2b` en puntos de enganche concretos (`blocks.N.hook_resid_post`, con N en {1, 6, 12, 19}). A diferencia de un SAE clasico que dispersa a nivel de latente individual, el BSF agrupa las dimensiones del diccionario en bloques de tamano fijo (4, 8 o 12), y separa las activaciones a nivel de bloque. Esto produce modelos con un numero de bloques (16.384, 32.768 o 65.536) y un numero de latentes igual a bloques x tamano de bloque (desde 65.536 hasta 393.216 latentes).

La activacion utiliza JumpReLU, y la card reporta para cada variante la dispersion efectiva en bloques (L0 blocks) y en latentes (L0 latents), el error de reconstruccion (FVU), el cambio en la perdida de cross-entropy del modelo base (dCE en nats), y el numero de latentes muertos e inertes. En la capa 1, por ejemplo, la configuracion `blocks_16k_size_4/l0_8` da L0 blocks de 8,03, L0 latents de 32,1, FVU de 0,112 y dCE de 0,037; la variante `blocks_32k_size_12/l0_32` baja a FVU 0,037 y dCE 0,006. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO (no aplica al ser un artefacto de interpretabilidad, no un LLM).

## Capacidades

- Extraccion de caracteristicas interpretables del residual stream de Gemma 2 2B en capas 1, 6, 12 y 19.
- Descomposicion dispersa por bloques con densidad configurable (L0 de 8 o 32 bloques).
- Analisis comparativo de reconstruccion (FVU) y efecto sobre la perdida del modelo (dCE en nats).
- Identificacion de latentes muertos e inertes para diagnosticar calidad del diccionario.
- Compatible con la libreria SAELens (version 6.61.0 o superior) mediante `SAE.from_pretrained`.
- No soporta generacion de texto, tool calling ni agentes; es un artefacto de analisis.
- No dispone de capacidades multilingues, de vision, de audio ni de modo de razonamiento.

## Casos de uso

- Analisis de mecanismos internos de Gemma 2 2B: usar los BSFs de la capa 1 y 6 para inspeccionar que direcciones del residual stream se activan con un prompt concreto y relacionarlas con fenomenos linguisticos o de razonamiento.
- Auditoria de seguridad de modelos: aplicar un BSF de la capa 12 (`blocks_12.hook_resid_post`) para buscar caracteristicas asociadas a contenido sensible y monitorizar su activacion durante la inferencia.
- Investigacion academica de interpretabilidad comparada: entrenar y evaluar BSFs de la misma arquitectura sobre Gemma 2 2B y comparar FVU y dCE con los valores publicados en esta coleccion.
- Diagnostico de calidad de diccionarios: seleccionar variantes con baja tasa de latentes muertos e inertes (por ejemplo `layer_1/blocks_16k_size_4/l0_32`, con 7 muertos y 20 inertes) para evitar diccionarios redundantes.
- Estudio de transferencia entre capas: comparar metricas entre `layer_1`, `layer_6`, `layer_12` y `layer_19` para localizar en que profundidad la representacion es mas reconstruible (FVU mas bajo).
- Reproduccion de resultados de interpretabilidad en entornos de investigacion: cargar el BSF con `SAE.from_pretrained("chanind-goodfire/bsf-gemma-2-2b", "layer_1/blocks_16k_size_4/l0_8")` y usar la API de SAELens para activar y decodificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La card si publica metricas propias de calidad del featurizer; se resume una seleccion comparativa a continuacion.

| Variante | Capa | L0 blocks | L0 latents | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | 8,03 | 32,1 | 0,112 | 0,037 | 8 | 21 |
| `layer_1/blocks_16k_size_4/l0_32` | 1 | 32,08 | 128,3 | 0,085 | 0,019 | 7 | 20 |
| `layer_1/blocks_32k_size_12/l0_32` | 1 | 32,09 | 385,1 | 0,037 | 0,006 | 19 | 36 |
| `layer_6/blocks_16k_size_4/l0_32` | 6 | 31,96 | 127,8 | 0,139 | 0,032 | 6 | 20 |
| `layer_12/blocks_32k_size_12/l0_32` | 12 | 31,88 | 382,6 | 0,131 | 0,033 | 119 | 151 |
| `layer_19/blocks_16k_size_4/l0_32` | 19 | 32,01 | 128,0 | 0,163 | 0,115 | 8 | 15 |

En terminos generales, la reconstruccion (FVU) empeora a medida que se sube de capa (mejor en capa 1, peor en capa 19) y mejora al aumentar el numero de latentes y el L0.

## Requisitos de hardware

- VRAM dependiente de la variante cargada: las configuraciones con 65.536 latentes (bloques de 16.384 x tamano 4) son las mas ligeras; las de 393.216 latentes (bloques de 32.768 x tamano 12) requieren mucha mas memoria para cargar pesos y para la matriz de activaciones.
- El modelo base `google/gemma-2-2b` necesita aproximadamente 5 GB en fp16 y 3 GB en int8 para inferencia; a ello se suma la memoria del BSF.
- GPUs recomendadas: A100/H100 para las variantes grandes; RTX 4090 y GPUs consumer de 24 GB pueden cargar las variantes pequeñas (16k bloques) sin problema.
- Caben en consumer GPU siempre que se elija una variante reducida (16.384 bloques, tamano 4); las variantes de 65.536 bloques pueden no caber en GPUs de menos de 24 GB.
- Despliegue mediante SAELens (Python) con `SAE.from_pretrained`; no aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | BSF-gemma-2-2b | SAE estandar para Gemma 2 2B | SAE de otros modelos |
|---|---|---|---|
| Tipo de featurizer | Block-sparse featurizer | Sparse autoencoder clasico | Sparse autoencoder clasico |
| Modelo base | google/gemma-2-2b | google/gemma-2-2b | Otro LLM |
| Puntos de enganche | capas 1, 6, 12, 19 | variable | variable |
| Dispersión a nivel | bloque | latente | latente |
| Licencia | no disponible | no disponible en esta info | no disponible en esta info |
| Disponibilidad | Hugging Face, 7.698 descargas | Hugging Face | Hugging Face |

No se conocen en la informacion disponible otros repositorios comparables con la misma combinacion de bloques y tamanos de bloque; la comparativa detallada con alternativas concretas queda fuera del alcance de la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de interpretabilidad, no un LLM: no se puede usar para generar texto ni como endpoint de inferencia.
- Requiere SAELens 6.61.0 o superior; versiones anteriores pueden no cargar el formato.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial requiere verificar la licencia de Gemma 2 y la del propio repositorio antes de producción.
- Los BSFs estan entrenados exclusivamente sobre `google/gemma-2-2b` en capas 1, 6, 12 y 19; no son transferibles a otros modelos ni a otras capas sin reentrenamiento.
- La calidad cae con la profundidad: FVU y dCE empeoran notablemente en la capa 12 y 19 frente a la capa 1, y aumentan los latentes muertos e inertes en configuraciones grandes (por ejemplo, 199 muertos y 4.121 inertes en `layer_12/blocks_65k_size_4/l0_8`).
- La coleccion no documenta el dataset de entrenamiento ni el protocolo de evaluacion completo, lo que limita la reproducibilidad.
- El tamano del repositorio (241,7 GB) implica descargas grandes si se quiere acceder a todas las variantes simultaneamente.
- Riesgo de conclusiones erroneas si se interpretan las metricas (FVU, dCE) sin tener en cuenta la variante, la capa y la dispersion seleccionada.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-2b
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Libreria SAELens: https://github.com/safety-research/SAELens (no se proporciona URL explicita en la informacion disponible; se infiere por el tag `saelens`)
