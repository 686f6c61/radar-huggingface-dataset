# chanind-goodfire/bsf-olmo-2-0425-1b

## Resumen

`chanind-goodfire/bsf-olmo-2-0425-1b` es un conjunto de block-sparse featurizers (BSF), una variante de autoencoder disperso (SAE) con activaciones JumpReLU, entrenados sobre el residual stream del modelo de lenguaje `allenai/OLMo-2-0425-1B`. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista que descompone las activaciones internas de OLMo-2-1B en caracteristicas dispersas y agrupadas en bloques, lo que facilita analizar que representaciones aprendio el modelo en capas concretas.

El repositorio agrupa decenas de variantes que combinan tres capas del transformer (1, 4, 8 y, segun la model card truncada, tambien 11), distintos tamanos de diccionario de bloques (16k, 32k y 65k), tamanos de bloque (4, 8 y 12) y niveles de dispersión L0 (8 y 32 bloques activos). Cada variante se identifica por una ruta como `layer_1/blocks_16k_size_4/l0_8` y se carga mediante SAELens.

Su relevancia radica en que propone una alternativa a los SAE clasicos: en lugar de activar latentes individuales, activa bloques de latentes contiguos, lo que puede reducir el coste de entrenamiento y mejorar la interpretabilidad. El autor reporta metricas de reconstruccion (FVU y dCE en nats) y de salud del diccionario (bloques muertos e inertes) para cada configuracion. El repositorio ocupa 201,9 GB, esta etiquetado con la libreria `saelens` y ha acumulado 5.552 descargas desde su creacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (SAE con activaciones JumpReLU y agrupacion en bloques) entrenado sobre el residual stream de `allenai/OLMo-2-0425-1B` |
| Parametros totales | No disponible como cifra unica (el repo contiene multiples variantes; 16k-65k bloques y 65.536-393.216 latentes segun configuracion) |
| Parametros activos | No aplica (no es MoE); L0 de 8 o 32 bloques activos, equivalentes a 32-383 latentes activos segun variante |
| Longitud de contexto | No disponible (depende del modelo base OLMo-2-1B sobre el que se entrena) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los idiomas del modelo base no se detallan en la informacion proporcionada) |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con SAELens (formato concreto no especificado en la model card) |

## Arquitectura y entrenamiento

Cada featurizer es un autoencoder disperso que proyecta las activaciones del residual stream de OLMo-2-1B (hook points `blocks.N.hook_resid_post` para N = 1, 4, 8 y 11) hacia un espacio latente de gran dimension y las reconstruye. La particularidad es que la dispersión no se impone latente a latente, sino por bloques: cada bloque agrupa entre 4 y 12 latentes consecutivos y la activacion se decide a nivel de bloque mediante una no linealidad JumpReLU. El repositorio incluye configuraciones con 16.384, 32.768 o 65.536 bloques, lo que da diccionarios de 65.536 a 393.216 latentes.

El entrenamiento se realizo sobre el modelo `allenai/OLMo-2-0425-1B` en cuatro capas distintas, y para cada capa se entrenaron variantes con dos niveles de dispersión (L0 = 8 y L0 = 32 bloques activos). La model card reporta para cada variante el error de reconstruccion (FVU, fraccion de varianza no explicada) y el cambio en cross-entropy (dCE en nats), ademas del numero de bloques muertos e inertes. Por ejemplo, en la capa 1 con 16k bloques de tamano 8 y L0 = 32 se obtiene FVU = 0,088, dCE = 0,031 nats, 10 bloques muertos y 31 inertes; en la capa 8 con 65k bloques de tamano 4 y L0 = 8 se obtiene FVU = 0,258, dCE = 0,199 nats y 1.276 bloques inertes. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF (no aplica a un SAE) o regularizaciones adicionales.

## Capacidades

- Extraccion de caracteristicas interpretables del residual stream de OLMo-2-0425-1B en las capas 1, 4, 8 y 11.
- Descomposicion dispersa con activacion por bloques (block-sparse), con control explicito del nivel de dispersión (L0 de 8 o 32 bloques).
- Carga directa mediante SAELens con `SAE.from_pretrained("chanind-goodfire/bsf-olmo-2-0425-1b", "<ruta>")`, requiriendo la version de SAELens con soporte de block-sparse featurizers (PR #844 del repositorio decoderesearch/SAELens).
- Evaluacion cuantitativa de calidad de reconstruccion por variante: FVU, dCE en nats y conteo de bloques muertos e inertes.
- No es un modelo de generacion de texto: no soporta tool calling, agentes, vision, audio ni capacidades multilingues propiamente dichas.

## Casos de uso

- Analisis de interpretabilidad mecanicista: cargar una variante concreta (por ejemplo `layer_8/blocks_16k_size_8/l0_32`, FVU = 0,182) y examinar que bloques se activan ante prompts concretos para identificar representaciones asociadas a conceptos o patrones sintacticos.
- Comparacion de estrategias de dispersión: entrenar o evaluar variantes con distinto tamano de bloque (4, 8, 12) y distinto L0 (8, 32) para estudiar el compromiso entre FVU, dCE y numero de bloques muertos.
- Seleccion de featurizer segun capa: usar las metricas reportadas para elegir la capa con mejor relacion reconstruccion/dispersión en una tarea downstream (por ejemplo, la capa 1 con 32k bloques y tamano 12 alcanza FVU = 0,047 y dCE = 0,012 nats con L0 = 32).
- Investigacion de circuitos y features: emplear los bloques activos como unidades de analisis para atribuir comportamiento del modelo base OLMo-2-1B a caracteristicas concretas.
- Auditoria de representaciones: detectar bloques muertos o inertes (por ejemplo, 1.276 bloques inertes en `layer_8/blocks_65k_size_4/l0_8`) para diagnosticar problemas de entrenamiento del featurizer.
- Docencia y reproduccion: servir como ejemplo reproducible de block-sparse featurizers con SAELens, dado que la model card documenta rutas, metricas y codigo de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de reconstruccion y salud del diccionario por variante (FVU, dCE en nats, bloques muertos e inertes); se reproducen a continuacion las cifras destacadas para las variantes de capa 1 y capa 8 con L0 = 32:

| Variante | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_8/l0_32` | 1 | 16.384 | 8 | 131.072 | 31,94 | 255,5 | 0,088 | 0,031 | 10 | 31 |
| `layer_1/blocks_32k_size_12/l0_32` | 1 | 32.768 | 12 | 393.216 | 31,98 | 383,7 | 0,047 | 0,012 | 38 | 95 |
| `layer_8/blocks_16k_size_8/l0_32` | 8 | 16.384 | 8 | 131.072 | 31,88 | 255,1 | 0,182 | 0,072 | 3 | 7 |
| `layer_8/blocks_65k_size_4/l0_8` | 8 | 65.536 | 4 | 262.144 | 7,99 | 32,0 | 0,258 | 0,199 | 18 | 1.276 |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks estandar de modelos de lenguaje, ya que este repositorio no contiene un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio completo ocupa 201,9 GB, pero cada variante individual es mucho menor; el tamano exacto por variante no se detalla.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `saelens` (con soporte de block-sparse featurizers, PR #844 de SAELens). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un featurizer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Latentes | Dispersión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-olmo-2-0425-1b` | Block-sparse featurizer (JumpReLU) | OLMo-2-0425-1B | 65.536-393.216 | L0 = 8 o 32 bloques | No disponible | Hugging Face, via SAELens |
| SAE clasicos para OLMo-2-1B | Sparse autoencoder | OLMo-2-0425-1B | No disponible en la informacion | No disponible | No disponible | No disponible |
| Block-sparse featurizers para otros modelos | BSF | Diversos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; solo extrae representaciones del residual stream de OLMo-2-0425-1B.
- Requiere una version de SAELens con soporte de block-sparse featurizers (PR #844), que en el momento de la model card estaba pendiente de publicacion; sin ella no se puede cargar el modelo.
- La licencia no esta indicada en la informacion disponible, por lo que se desconoce si se permite uso comercial.
- No se detallan los datos de entrenamiento (tokens, composicion) ni el modelo base en detalle; la calidad de las features depende del entrenamiento del featurizer y del propio OLMo-2-1B.
- Algunas variantes presentan un numero elevado de bloques muertos e inertes (por ejemplo, 1.276 inertes en `layer_8/blocks_65k_size_4/l0_8`), lo que reduce la cobertura efectiva del diccionario.
- La model card proporcionada esta truncada a partir de la entrada `la...`, por lo que las variantes posteriores de las capas 11 y siguientes no estan documentadas en la informacion disponible.
- No hay garantias de que las features sean estables entre variantes ni interpretables semanticamente sin analisis adicional.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-2-0425-1b
- PR de SAELens para block-sparse featurizers: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: `allenai/OLMo-2-0425-1B` (no se incluye URL directa en la informacion proporcionada)
