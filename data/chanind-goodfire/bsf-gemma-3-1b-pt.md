# chanind-goodfire/bsf-gemma-3-1b-pt

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un conjunto de block-sparse featurizers (BSF) entrenados sobre la corriente residual de `google/gemma-3-1b-pt`, el modelo base de 1.000 millones de parametros de la familia Gemma 3 de Google. Los BSF son una variante de autoencoder disperso (SAE) en la que las unidades activas se agrupan en bloques contiguos de tamano fijo, lo que impone una estructura de dispersion mas realista que la dispersion por latente individual. El autor es `chanind-goodfire` y la libreria de carga es SAELens.

El interes practico es de interpretabilidad mecanistica: estos featurizers permiten descomponer las activaciones internas de Gemma 3 1B en caracteristicas interpretables en las capas 1, 6, 12 y 19, con configuraciones que van de 16.384 a 65.536 bloques y tamanos de bloque de 4, 8 y 12 latentes. El repo ocupa 99,1 GB y agrupa decenas de variantes con distinto presupuesto de dispersion (L0 de 8 y 32 bloques), lo que permite estudiar el compromiso entre reconstruccion (FVU) y dispersión.

Su relevancia ahora es doble: por un lado, Gemma 3 1B es un modelo pequeno y facil de ejecutar en GPU de consumo, lo que abarata los estudios de interpretabilidad a gran escala; por otro, la implementacion de BSF en SAELens todavia requiere una pull request abierta, de modo que este repo es uno de los primeros conjuntos publicos de featurizers de este tipo para un modelo de la familia Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (SAE con activacion JumpReLU y agrupacion en bloques) sobre la corriente residual de Gemma 3 1B |
| Parametros totales | No disponible (el repo contiene multiples variantes; el modelo base subyacente es Gemma 3 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Gemma 3 1B sobre el que se entrena) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base Gemma 3 1B) |
| Licencia | No disponible |
| Formato de pesos | Pesos de SAELens (cargables via `SAE.from_pretrained`) |

Variantes incluidas (seleccion representativa):

| Carpeta | Capa | Punto de hook | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | `blocks.1.hook_resid_post` | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,114 | 0,054 | 3 | 5 |
| `layer_1/blocks_16k_size_12/l0_32` | 1 | `blocks.1.hook_resid_post` | 16.384 | 12 | 196.608 | 31,99 | 383,8 | 0,029 | 0,006 | 17 | 24 |
| `layer_1/blocks_32k_size_12/l0_32` | 1 | `blocks.1.hook_resid_post` | 32.768 | 12 | 393.216 | 31,98 | 383,7 | 0,024 | 0,005 | 33 | 44 |
| `layer_6/blocks_16k_size_8/l0_32` | 6 | `blocks.6.hook_resid_post` | 16.384 | 8 | 131.072 | 31,98 | 255,9 | 0,110 | 0,034 | 1 | 5 |
| `layer_12/blocks_16k_size_8/l0_32` | 12 | `blocks.12.hook_resid_post` | 16.384 | 8 | 131.072 | 31,92 | 255,4 | 0,152 | 0,072 | 1 | 1 |
| `layer_19/blocks_16k_size_12/l0_32` | 19 | `blocks.19.hook_resid_post` | 16.384 | 12 | 196.608 | 31,95 | 383,4 | 0,095 | 0,067 | 15 | 20 |

## Arquitectura y entrenamiento

Cada featurizer es un autoencoder disperso con activacion JumpReLU entrenado sobre las activaciones post-residual (`hook_resid_post`) de una capa concreta de `google/gemma-3-1b-pt`. A diferencia de un SAE clasico, donde cada latente se activa de forma independiente, un block-sparse featurizer agrupa los latentes en bloques contiguos de 4, 8 o 12 unidades y aplica la dispersion a nivel de bloque: cuando un bloque se activa, lo hacen todos sus latentes. El resultado es una representacion mas estructurada y semanticamente coherente, con un numero efectivo de latentes activos igual a L0 bloques multiplicado por el tamano de bloque (por ejemplo, 8 bloques de 8 latentes dan 64 latentes activos).

El repositorio cubre cuatro capas (1, 6, 12 y 19), tres tamanos de diccionario (16.384, 32.768 y 65.536 bloques), tres tamanos de bloque (4, 8 y 12) y dos presupuestos de dispersion (L0 de 8 y 32 bloques). Las metricas reportadas incluyen FVU (fraccion de varianza no explicada), dCE en nats (cambio en la perdida de entropia cruzada al sustituir la activacion original por la reconstruida) y el numero de latentes muertos e inertes. Los mejores valores de reconstruccion aparecen en la capa 1 con diccionarios grandes: `blocks_32k_size_12/l0_32` alcanza FVU 0,024 y dCE 0,005 nats, mientras que en capas mas profundas (12 y 19) el FVU sube a 0,095-0,233 con dCE de 0,067-0,385 nats, lo que refleja la mayor dificultad de descomponer representaciones mas abstractas.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de regularizacion adicionales mas alla de la propia JumpReLU y la dispersion por bloques.

## Capacidades

- Extraccion de caracteristicas interpretables de las activaciones internas de Gemma 3 1B en las capas 1, 6, 12 y 19.
- Reconstruccion de la corriente residual con niveles de error medidos (FVU entre 0,024 y 0,290 segun variante y capa).
- Analisis de dispersion controlada: permite elegir entre L0 de 8 o 32 bloques para ajustar el compromiso entre fidelidad y esparsidad.
- Soporte de agrupacion en bloques de 4, 8 y 12 latentes, lo que facilita el analisis de caracteristicas correlacionadas.
- Carga programatica mediante la libreria SAELens (`SAE.from_pretrained`), con identificador de variante compuesto por capa, numero de bloques, tamano de bloque y L0.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling, y no tiene capacidades multilingues propias.

## Casos de uso

- Analisis de mecanismos en Gemma 3 1B: cargar una variante de capa 1 o 6 y proyectar las activaciones de un prompt concreto para identificar que bloques se activan ante conceptos especificos, aprovechando que el FVU bajo (0,024-0,114) garantiza que la reconstruccion es fiel.
- Deteccion de caracteristicas latentes en tareas de seguridad: usar las variantes de capa 12 y 19, donde las representaciones son mas abstractas, para localizar direcciones asociadas a sesgos o toxicidad y monitorizar su activacion en produccion.
- Estudio de la evolucion de representaciones entre capas: comparar las mismas entradas a traves de las variantes de capa 1, 6, 12 y 19 para trazar como un concepto se transforma a lo largo de la red, gracias a que el repo cubre cuatro profundidades con configuraciones equivalentes.
- Seleccion de variantes para investigacion reproducible: el autor publica FVU, dCE y conteo de latentes muertos e inertes para cada configuracion, lo que permite elegir a priori la variante con mejor relacion fidelidad/esparsidad sin reentrenar.
- Integracion en pipelines de SAELens: cargar los featurizers con `SAE.from_pretrained` dentro de notebooks o scripts de analisis, siempre que se aplique la pull request 844 de SAELens que anade soporte de block-sparse featurizers.
- Comparacion de metodos de interpretabilidad: usar estos BSF como linea base frente a SAE clasicos entrenados sobre el mismo modelo base, comparando FVU y dCE bajo presupuestos de dispersion equivalentes.
- Docencia y divulgacion: al estar construidos sobre un modelo de 1B parametros, permiten demostrar tecnicas de interpretabilidad en GPU de consumo sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas proporcionadas son las de reconstruccion de los propios featurizers (FVU, dCE, latentes muertos e inertes) recogidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM para cargar el modelo base Gemma 3 1B: aproximadamente 2-3 GB en precision completa (bf16), menos con cuantizacion.
- VRAM para cargar un featurizer individual: depende del numero de latentes; una variante de 65.536 latentes con tamano de bloque 4 ocupa del orden de cientos de MB, mientras que las de 393.216 latentes pueden superar 1-2 GB. El repo completo ocupa 99,1 GB, por lo que no conviene descargarlo entero si solo se necesita una variante.
- GPU recomendadas: cualquier GPU con 8 GB o mas permite ejecutar Gemma 3 1B junto con un featurizer de tamano moderado; para las variantes de 393.216 latentes se recomienda 16 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o RTX 4090, siempre que se elija una variante de diccionario moderado.
- Opciones de despliegue: la carga se realiza mediante SAELens (`SAE.from_pretrained`), que requiere la pull request 844 del repositorio decoderesearch/SAELens hasta que se publique la version estable. El modelo base Gemma 3 1B se puede servir con vLLM, llama.cpp, Ollama o TGI, pero los featurizers se usan en analisis offline, no en inferencia generativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Latentes | Dispersion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-gemma-3-1b-pt` | Block-sparse featurizer | Gemma 3 1B | 65.536 a 393.216 | L0 de 8 o 32 bloques | No disponible | Hugging Face, requiere PR 844 de SAELens |
| SAE clasicos para Gemma 3 1B | Sparse autoencoder | Gemma 3 1B | No disponible | L0 por latente | No disponible | No disponible en la informacion proporcionada |
| SAE de Gemma 2 2B (referencia habitual en interpretabilidad) | Sparse autoencoder | Gemma 2 2B | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde consultas; usarlo como si fuera Gemma 3 1B es un error de categoria.
- Requiere una version de SAELens con soporte de block-sparse featurizers, disponible solo mediante la pull request 844 en el momento de la publicacion; sin ella, la carga falla.
- Los featurizers estan entrenados exclusivamente sobre la corriente residual de Gemma 3 1B; no son transferibles a otros modelos ni a otras arquitecturas sin reentrenamiento.
- El FVU y el dCE empeoran notablemente en capas profundas (capa 19: FVU hasta 0,233 y dCE hasta 0,385 nats), por lo que las interpretaciones basadas en capas tardias son menos fiables.
- Algunas variantes presentan un numero elevado de latentes muertos e inertes (por ejemplo, `layer_6/blocks_32k_size_12/l0_8` con 477 muertos y 1.444 inertes), lo que reduce la cobertura efectiva del diccionario.
- La licencia no esta declarada en la informacion disponible; antes de un uso comercial o de redistribucion conviene verificar los terminos del repositorio y los del modelo base Gemma 3 1B.
- El repo ocupa 99,1 GB; descargarlo completo es costoso y probablemente innecesario si solo se necesita una variante.
- No hay informacion sobre sesgos, idiomas ni comportamiento del modelo base subyacente en esta ficha; deben consultarse en la model card de `google/gemma-3-1b-pt`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-1b-pt
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Pull request de SAELens con soporte de block-sparse featurizers: https://github.com/decoderesearch/SAELens/pull/844
- Repositorio SAELens: https://github.com/decoderesearch/SAELens
