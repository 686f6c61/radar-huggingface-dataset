# chanind-goodfire/bsf-gemma-2-2b

## Resumen

`chanind-goodfire/bsf-gemma-2-2b` es una coleccion de block-sparse featurizers (BSF) entrenados sobre el flujo residual del modelo `google/gemma-2-2b`. No es un modelo de lenguaje en si, sino un conjunto de sparse autoencoders con estructura de bloques disenados para interpretabilidad mecanistica: descomponen las activaciones internas del modelo base en caracteristicas latentes dispersas y agrupadas en bloques contiguos.

El repositorio, publicado por el usuario `chanind-goodfire`, contiene variantes entrenadas en las capas 1, 6, 12 y 19 del modelo Gemma 2 de 2B parametros, con distintos tamanos de diccionario (16k, 32k y 65k bloques), tamanos de bloque (4, 8 y 12 latentes por bloque) y niveles de dispersidad (L0 de 8 y 32 bloques activos). Cada variante se identifica por una ruta del tipo `layer_N/blocks_M_size_K/l0_L`.

Su relevancia radica en que los BSFs imponen una estructura de bloques sobre las caracteristicas aprendidas, lo que facilita el analisis de circuitos y la interpretacion de representaciones internas frente a los SAEs clasicos sin agrupacion. El repositorio ocupa 241,7 GB, coherente con el gran numero de variantes y el tamano de los diccionarios (hasta 393.216 latentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (SAE con estructura de bloques) sobre el flujo residual de `google/gemma-2-2b` |
| Parametros totales | No disponible (depende de la variante; diccionarios de 65.536 a 393.216 latentes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (hereda la del modelo base `google/gemma-2-2b`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con la libreria `saelens` (formato nativo de SAELens) |

## Arquitectura y entrenamiento

Cada variante es un block-sparse featurizer entrenado sobre el hook `blocks.N.hook_resid_post` de `google/gemma-2-2b`, es decir, sobre la salida del flujo residual tras el bloque N. Las variantes cubren las capas 1, 6, 12 y 19. La activacion utiliza una no linealidad JumpReLU, segun indica la model card ("JumpReLU block-sparse featurizers").

La estructura de bloques se parametriza con tres ejes: numero de bloques (16.384, 32.768 o 65.536), tamano de bloque en latentes (4, 8 o 12) y nivel de dispersidad L0 medido en bloques activos (8 o 32). El numero total de latentes es el producto de bloques por tamano de bloque, oscilando entre 65.536 y 393.216. La model card reporta metricas de reconstruccion (FVU), cambio en cross-entropy (dCE en nats), numero de latentes muertos e inertes para cada variante. Por ejemplo, `layer_1/blocks_16k_size_4/l0_8` alcanza FVU 0,112 y dCE 0,037 nats con 8 latentes muertos y 21 inertes, mientras que `layer_1/blocks_32k_size_12/l0_32` baja a FVU 0,037 y dCE 0,006 nats con 19 muertos y 36 inertes. No se detallan en la informacion disponible el dataset de entrenamiento, el numero de tokens ni si hubo fases de ajuste adicionales.

## Capacidades

- Extraccion de caracteristicas latentes dispersas y agrupadas en bloques del flujo residual de `google/gemma-2-2b`.
- Analisis de interpretabilidad mecanistica en las capas 1, 6, 12 y 19 del modelo base.
- Reconstruccion de activaciones con metricas cuantificadas (FVU y dCE) por variante.
- Seleccion configurable de granularidad: distinto numero de bloques, tamano de bloque y nivel L0.
- Integracion con la libreria `saelens` mediante `SAE.from_pretrained`.
- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo.
- No soporta tool calling, agentes ni capacidades multilingues propias.

## Casos de uso

- Analisis de caracteristicas en la capa 1: usar `layer_1/blocks_16k_size_4/l0_8` para inspeccionar representaciones tempranas con baja dispersion (L0 de 8 bloques) y FVU de 0,112, adecuado para estudiar tokenizacion y features superficiales.
- Estudio de circuitos en capas intermedias: emplear variantes de capa 6 o 12 para rastrear como se componen caracteristicas entre capas, comparando FVU y dCE entre configuraciones de 16k, 32k y 65k bloques.
- Analisis de representaciones tardias: usar variantes de capa 19 (por ejemplo `layer_19/blocks_16k_size_4/l0_32`, FVU 0,163, dCE 0,115) para estudiar features de alto nivel cerca de la salida del modelo.
- Barrido de hiperparametros de interpretabilidad: comparar sistematicamente el efecto de tamano de bloque (4, 8, 12) y L0 (8, 32) sobre FVU y dCE usando las metricas reportadas por variante.
- Deteccion de latentes muertos e inertes: las variantes con recuentos bajos (por ejemplo `layer_12/blocks_16k_size_8/l0_8` con 1 muerto y 5 inertes) son utiles para estudiar salud del diccionario y poda de caracteristicas.
- Investigacion academica reproducible: cargar variantes concretas con `SAE.from_pretrained("chanind-goodfire/bsf-gemma-2-2b", "<ruta>")` para replicar experimentos de interpretabilidad sobre Gemma 2 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona metricas de reconstruccion por variante (FVU, dCE en nats, latentes muertos e inertes), resumidas a continuacion para las variantes de capa 1:

| Variante | Bloques | Tamano bloque | Latentes | L0 bloques | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 16.384 | 4 | 65.536 | 8,03 | 0,112 | 0,037 | 8 | 21 |
| `layer_1/blocks_16k_size_8/l0_32` | 16.384 | 8 | 131.072 | 32,11 | 0,059 | 0,011 | 5 | 17 |
| `layer_1/blocks_32k_size_12/l0_32` | 32.768 | 12 | 393.216 | 32,09 | 0,037 | 0,006 | 19 | 36 |
| `layer_1/blocks_65k_size_4/l0_32` | 65.536 | 4 | 262.144 | 32,05 | 0,057 | 0,010 | 228 | 308 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende de la variante cargada. Los diccionarios de 65.536 a 393.216 latentes implican pesos de gran tamano, y el repositorio completo ocupa 241,7 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para variantes grandes (diccionarios de 393.216 latentes) se requiere VRAM elevada; las variantes pequenas (16k bloques, tamano 4) son las mas ligeras.
- Cabe en GPU consumer: no disponible; debe evaluarse por variante segun el tamano del diccionario.
- Opciones de despliegue: carga mediante la libreria `saelens` con soporte de block-sparse featurizer (actualmente en el pull request https://github.com/decoderesearch/SAELens/pull/844 hasta su publicacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a otros SAEs o BSFs.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; su uso es exclusivamente de interpretabilidad sobre `google/gemma-2-2b`.
- Requiere una version de `saelens` con soporte de block-sparse featurizer; la model card indica que depende de un pull request no publicado (PR 844 de SAELens), lo que puede afectar la reproducibilidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas no disponibles: no se declaran idiomas soportados.
- Algunas variantes presentan un numero elevado de latentes muertos e inertes (por ejemplo `layer_12/blocks_32k_size_12/l0_8` con 284 muertos y 1.340 inertes; `layer_12/blocks_65k_size_4/l0_8` con 199 muertos y 4.121 inertes), lo que reduce la utilidad practica de esas configuraciones.
- El repositorio ocupa 241,7 GB, lo que implica costes de almacenamiento y descarga considerables.
- No se documentan sesgos ni riesgos de alucinacion porque el artefacto no es generativo.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-2b
- Pull request de SAELens con soporte de block-sparse featurizer: https://github.com/decoderesearch/SAELens/pull/844
