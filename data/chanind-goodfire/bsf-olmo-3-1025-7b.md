# chanind-goodfire/bsf-olmo-3-1025-7b

## Resumen

`chanind-goodfire/bsf-olmo-3-1025-7b` es una coleccion de block-sparse featurizers (BSF) entrenados sobre el modelo `allenai/Olmo-3-1025-7B`. No se trata de un modelo de lenguaje generativo, sino de un artefacto de interpretabilidad mecanistica: un conjunto de sparse autoencoders de tipo JumpReLU que descomponen las activaciones del residual stream del modelo base en caracteristicas interpretables agrupadas en bloques.

Lo publica el usuario `chanind-goodfire` y se distribuye a traves de la libreria SAELens, con lo que su uso requiere soporte especifico de block-sparse featurizer (disponible en un pull request abierto de SAELens en el momento de la publicacion). El repositorio ocupa 390,9 GB y contiene decenas de variantes que cubren cuatro capas (2, 8, 16 y 23), cuatro configuraciones de bloques por capa (16k, 32k y 65k) y distintos niveles de sparsity (L0 de 8 y de 32 bloques).

Su relevancia actual es doble: por un lado, permite analizar el modelo base Olmo-3-1025-7B a nivel de caracteristicas; por otro, ofrece metricas objetivas de calidad de cada featurizer (FVU, dCE en nats, numero de latentes muertos e inertes), lo que facilita seleccionar la configuracion adecuada para experimentos de interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JumpReLU block-sparse featurizer (sparse autoencoder con agrupacion en bloques) sobre el residual stream de `allenai/Olmo-3-1025-7B` |
| Parametros totales | no disponible (varia por configuracion; el repositorio ocupa 390,9 GB en total) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (cargable via `sae_lens.SAE.from_pretrained`) |

Capas y puntos de enganche disponibles:

| Capa | Hook point | Configuraciones (blocks x block size, L0) |
|---|---|---|
| 2 | `blocks.2.hook_resid_post` | 16k/4, 16k/8, 16k/12, 32k/8, 32k/12, 65k/4, con L0 = 8 y 32 |
| 8 | `blocks.8.hook_resid_post` | 16k/4, 16k/8, 16k/12, 32k/8, 32k/12, 65k/4, con L0 = 8 y 32 |
| 16 | `blocks.16.hook_resid_post` | 16k/4, 16k/8, 16k/12, 32k/8, 32k/12, 65k/4, con L0 = 8 y 32 |
| 23 | `blocks.23.hook_resid_post` | 16k/4, 16k/8, 32k/8 (la tabla publicada esta truncada a partir de aqui) |

Metricas de entrenamiento por configuracion (las mas relevantes):

| Configuracion | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|
| layer_2/16k/4/L0=8 | 65.536 | 8,01 | 32,0 | 0,202 | 0,048 | 7 | 55 |
| layer_2/16k/4/L0=32 | 65.536 | 31,96 | 127,8 | 0,170 | 0,024 | 11 | 55 |
| layer_2/32k/8/L0=32 | 262.144 | 31,88 | 255,0 | 0,095 | 0,008 | 58 | 107 |
| layer_2/32k/12/L0=32 | 393.216 | 31,94 | 383,3 | 0,077 | 0,006 | 66 | 105 |
| layer_8/16k/4/L0=8 | 65.536 | 7,99 | 32,0 | 0,368 | 0,112 | 22 | 74 |
| layer_8/32k/12/L0=32 | 393.216 | 31,99 | 383,9 | 0,191 | 0,017 | 29 | 110 |
| layer_16/16k/4/L0=8 | 65.536 | 7,99 | 32,0 | 0,373 | 0,246 | 7 | 17 |
| layer_16/65k/4/L0=8 | 262.144 | 7,99 | 32,0 | 0,334 | 0,192 | 432 | 3.789 |
| layer_23/16k/4/L0=8 | 65.536 | 8,00 | 32,0 | 0,333 | 0,378 | 15 | 29 |
| layer_23/16k/4/L0=32 | 65.536 | 31,98 | 127,9 | 0,237 | 0,138 | 42 | 68 |

## Arquitectura y entrenamiento

Cada featurizer es un sparse autoencoder con activacion JumpReLU que agrupa las caracteristicas en bloques contiguos: el parametro `blocks` fija cuantos bloques existen por capa, `block size` fija cuantos latentes hay en cada bloque y `L0` fija cuantos bloques se activan de media por token. Esta agrupacion impone una estructura de sparsity por bloques que produce representaciones mas faciles de interpretar que un SAE clasico de tipo top-k o JumpReLU sin bloques, porque las unidades correlacionadas tienden a quedar en el mismo bloque.

El entrenamiento se realiza sobre el residual stream del modelo base `allenai/Olmo-3-1025-7B` en los puntos posteriores a las capas 2, 8, 16 y 23 (`blocks.N.hook_resid_post`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales. Cada configuracion reporta metricas de reconstruccion (FVU, fraccion de varianza no explicada, y dCE, cambio en la perdida de cross-entropy en nats con el modelo bajo intervencion), ademas del recuento de latentes muertos (nunca activados) e inertes (que nunca afectan a la salida).

Los resultados muestran un compromiso claro: en la capa 2 se alcanzan los mejores valores de reconstruccion (FVU minimo de 0,077 y dCE de 0,006 nats en 32k/12 con L0 = 32), mientras que en capas mas profundas (16 y 23) la reconstruccion empeora de forma sistematica (FVU por encima de 0,19 incluso con L0 = 32, y dCE de hasta 0,378 nats en la capa 23). Las configuraciones con `blocks_65k_size_4` en capas interiores acumulan ademas un numero elevado de latentes inertes (3.789 en la capa 16 con L0 = 8).

## Capacidades

- Extraccion de caracteristicas interpretables del residual stream de Olmo-3-1025-7B en las capas 2, 8, 16 y 23.
- Sparsity estructurada por bloques, que permite agrupar unidades con comportamiento correlacionado.
- Seleccion configurable de resolucion de diccionario (16k, 32k y 65k bloques) y de granularidad (tamano de bloque 4, 8 o 12).
- Seleccion configurable de nivel de activacion (L0 de 8 o 32 bloques por token).
- Evaluacion objetiva mediante FVU, dCE, latentes muertos e inertes.
- Interoperabilidad con `sae_lens.SAE.from_pretrained` para carga y analisis en pipelines de interpretabilidad.
- No es un modelo generativo: no redacta texto, no ejecuta tool calling ni razonamiento, no soporta agentes ni capacidades multilingues.

## Casos de uso

- Analisis de caracteristicas en el residual stream de Olmo-3-1025-7B: cargar una configuracion con `SAE.from_pretrained` y examinar que latentes se activan ante prompts concretos para identificar direcciones semanticas del modelo.
- Seleccion de featurizer para un experimento: comparar FVU y dCE entre las configuraciones publicadas para elegir la que mejor se ajusta al presupuesto de calculo y a la calidad de reconstruccion requerida.
- Estudios de sparsity estructurada: emplear los distintos `block size` (4, 8 y 12) para medir como la agrupacion en bloques afecta a la interpretabilidad y a la reconstruccion, manteniendo fijas las demas variables.
- Auditoria de estabilidad de caracteristicas: usar el recuento de latentes muertos e inertes para filtrar configuraciones con un porcentaje alto de unidades inutiles antes de un analisis a gran escala (por ejemplo, descartar `layer_16/blocks_65k_size_4/l0_8`, con 3.789 inertes).
- Investigacion academica reproducible: combinar estos featurizers con el modelo base para publicar analisis con metricas estandar (FVU, dCE) y comparables con trabajos previos de interpretabilidad mecanistica.
- Integracion con librerias de interpretabilidad: usar la salida `sae_lens` en notebooks y scripts de analisis de activaciones, con codigo de carga minimo.
- Analisis por capas: comparar las capas 2, 8, 16 y 23 para estudiar la evolucion de las representaciones a lo largo de la red, aprovechando que el repositorio cubre las cuatro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Como alternativa, la model card publica metricas de calidad de reconstruccion de los propios featurizers. Se muestran las configuraciones mas representativas por capa:

| Capa | Configuracion | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|
| 2 | 16k/4 | 8,01 | 32,0 | 0,202 | 0,048 | 7 | 55 |
| 2 | 32k/12 | 31,94 | 383,3 | 0,077 | 0,006 | 66 | 105 |
| 8 | 16k/4 | 7,99 | 32,0 | 0,368 | 0,112 | 22 | 74 |
| 8 | 32k/12 | 31,99 | 383,9 | 0,191 | 0,017 | 29 | 110 |
| 16 | 16k/4 | 7,99 | 32,0 | 0,373 | 0,246 | 7 | 17 |
| 16 | 16k/8 | 32,09 | 256,7 | 0,234 | 0,058 | 13 | 21 |
| 23 | 16k/4 | 8,00 | 32,0 | 0,333 | 0,378 | 15 | 29 |
| 23 | 16k/4 | 31,98 | 127,9 | 0,237 | 0,138 | 42 | 68 |

## Requisitos de hardware

- El repositorio completo ocupa 390,9 GB en disco; conviene descargar solo la configuracion concreta que se vaya a usar (los directorios por capa y por `blocks/size/l0`).
- Cada featurizer debe evaluarse junto al modelo base `allenai/Olmo-3-1025-7B` (7B parametros) para obtener las activaciones del residual stream: esto exige cargar el modelo en GPU o ejecutarlo con cuantizacion y capturar los hooks.
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, los diccionarios con 262.144 o 393.216 latentes son los que mas memoria consumen en la capa del featurizer.
- GPU recomendadas: no disponible. La carga del modelo base de 7B y la ejecucion de hooks de interpretabilidad encajan en GPU de gama alta (A100, H100) y, con cuantizacion del modelo base, en GPUs de consumo; no se aportan recomendaciones especificas en la informacion disponible.
- Opciones de despliegue: la unica via documentada es SAELens con soporte de block-sparse featurizer (el pull request enlazado, hasta su publicacion en release). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables de tipo block-sparse featurizer sobre Olmo-3-1025-7B. Se compara con la alternativa generica del ecosistema SAELens (SAE de tipo JumpReLU o top-k sin agrupacion en bloques), aunque no se dispone de metricas de esos modelos en la informacion proporcionada.

| Modelo | Tipo | Latentes tipicos | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-olmo-3-1025-7b` | JumpReLU block-sparse featurizer sobre Olmo-3-1025-7B | Hasta 393.216 | FVU, dCE, muertos e inertes | no disponible | Hugging Face (SAELens) |
| SAEs clasicos de SAELens (no agrupados) | JumpReLU o top-k sin bloques | no disponible | no disponible en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje: no debe publicitarse ni usarse como generador, razonador o agente.
- La carga requiere SAELens con soporte de block-sparse featurizer. Segun la model card, esto depende del pull request 844 de SAELens, no liberado en el momento de la publicacion; sin el, `from_pretrained` puede fallar.
- La tabla de la model card esta truncada: solo aparecen las configuraciones de la capa 23 hasta `layer_23/blocks_16k_size_8/l0_8`, por lo que faltan variantes de esa capa.
- Las metricas de reconstruccion empeoran en las capas profundas: FVU minimo de 0,191 en la capa 8 frente a 0,077 en la capa 2, y dCE de hasta 0,378 nats en la capa 23. Las intervenciones basadas en la capa 23 tendran mayor impacto en la salida del modelo base.
- Hay configuraciones con muchos latentes inertes, especialmente `layer_16/blocks_65k_size_4/l0_8` (3.789 inertes) y `layer_8/blocks_65k_size_4/l0_8` (2.096 inertes); conviene revisar ese indicador antes de usar configuraciones de 65k bloques con tamano 4.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial del artefacto ni del modelo base Olmo-3-1025-7B asociado.
- La model card no detalla el dataset de entrenamiento, la longitud de contexto ni los idiomas, por lo que no es posible evaluar sesgos derivados de esos datos.
- Riesgo de alucinacion de interpretaciones: las caracteristicas estimadas por un featurizer no son explicaciones causales por si mismas; deben validarse con intervenciones y con dCE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-3-1025-7b
- Modelo base: `allenai/Olmo-3-1025-7B` (identificador citado en la model card; no se incluye URL)
- SAELens: https://github.com/decoderesearch/SAELens
- Pull request con soporte de block-sparse featurizer: https://github.com/decoderesearch/SAELens/pull/844
