# chanind-goodfire/bsf-gemma-2-9b

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un conjunto de block-sparse featurizers (BSF) entrenados sobre el residual stream de `google/gemma-2-9b`. Los BSFs son una variante de sparse autoencoder (SAE) con estructura de bloques que descompone las activaciones internas del modelo base en caracteristicas interpretables, con un patron de activacion disperso a nivel de bloque y no solo de neurona individual.

El autor, chanind-goodfire, publica 32 variantes organizadas por capa (2, 10, 20 y 31), numero de bloques (16k, 32k y 65k), tamano de bloque (4, 8 y 12 latentes) y nivel de dispersión L0 (8 o 32 bloques activos). El objetivo es facilitar analisis de interpretabilidad mecanicista sobre Gemma 2 9B: identificar direcciones latentes, estudiar circuitos y monitorizar activaciones en el residual stream.

Es relevante porque las BSFs agrupan latentes correlacionados en bloques, lo que reduce el coste de entrenamiento y produce representaciones mas estructuradas que los SAEs clasicos. El repositorio ocupa 187,9 GB y requiere una version de SAELens con soporte experimental de block-sparse featurizers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (SAE con estructura de bloques, activacion JumpReLU) sobre el residual stream de google/gemma-2-9b |
| Parametros totales | No disponible (depende de la variante; el repo completo ocupa 187,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (cargables via `sae_lens.SAE.from_pretrained`) |

## Arquitectura y entrenamiento

Cada featurizer es un block-sparse autoencoder con activacion JumpReLU entrenado sobre las activaciones post-residual (`blocks.N.hook_resid_post`) de `google/gemma-2-9b`. La innovacion frente a un SAE estandar es que los latentes se agrupan en bloques de 4, 8 o 12 unidades y la penalizacion de dispersión se aplica a nivel de bloque: en lugar de activar un numero fijo de latentes individuales (L0 clasico), se activan un numero fijo de bloques (L0 blocks de 8 o 32), lo que induce representaciones mas coherentes y reduce el numero de bloques muertos.

El repositorio cubre cuatro capas del modelo base (2, 10, 20 y 31), tres configuraciones de numero de bloques (16.384, 32.768 y 65.536), tres tamanos de bloque (4, 8 y 12 latentes) y dos niveles de L0 (8 y 32 bloques). Las metricas reportadas incluyen FVU (fraccion de varianza no explicada), dCE (incremento de cross-entropy en nats por token al insertar la reconstruccion), bloques muertos (nunca se activan en tokens no-BOS de validacion) y bloques inertes (se activan en menos de 1e-5 de los tokens). No se detallan en la ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste fino adicional.

## Capacidades

- Descomposicion interpretable de activaciones del residual stream de `google/gemma-2-9b` en caracteristicas latentes agrupadas en bloques.
- Extraccion de features para analisis de interpretabilidad mecanicista (circuitos, direcciones, activaciones por token).
- Evaluacion cuantitativa de reconstruccion mediante FVU y dCE sobre tokens no-BOS de validacion.
- Seleccion de granularidad: 32 variantes que cubren capas 2, 10, 20 y 31 con distintos niveles de dispersion y tamano de bloque.
- Integracion con la libreria SAELens mediante `SAE.from_pretrained`.
- No es un modelo generativo: no produce texto, codigo ni mantiene conversaciones.

## Casos de uso

- Analisis de interpretabilidad en investigacion: cargar una variante concreta (por ejemplo `layer_10/blocks_32k_size_8/l0_32`, FVU 0,122, dCE 0,014) para estudiar que caracteristicas se activan en la capa 10 ante prompts especificos de Gemma 2 9B.
- Monitorizacion de features en produccion: usar los featurizers para detectar activaciones anomalas en el residual stream de Gemma 2 9B y construir clasificadores o alarmas sobre comportamiento del modelo.
- Estudio de circuitos y mecanismos: comparar las variantes de capa 2, 10, 20 y 31 para trazar como evoluciona la representacion de una feature a lo largo de la red.
- Seleccion de granularidad experimental: elegir entre bloques de 4, 8 o 12 latentes y L0 de 8 o 32 bloques segun el compromiso entre FVU (por ejemplo 0,043 en `layer_2/blocks_32k_size_12/l0_32` frente a 0,116 en `layer_2/blocks_16k_size_4/l0_8`) y coste computacional.
- Deteccion de bloques muertos e inertes: auditar las variantes con mayor proporcion de bloques muertos (por ejemplo `layer_20/blocks_16k_size_12/l0_8` con 2.237 muertos) para descartar configuraciones poco utiles en analisis posteriores.
- Investigacion reproducible: reutilizar las metricas publicadas (FVU, dCE, dead, inert) como linea base para comparar nuevos entrenamientos de BSFs sobre el mismo modelo base.

## Benchmarks y rendimiento

Metricas de reconstruccion reportadas por el autor (FVU y dCE en nats/token sobre tokens no-BOS de validacion). Se muestran las variantes de capa 2 y capa 20 como referencia representativa:

| Variante | Capa | Bloques | Tam. bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,116 | 0,025 | 1 | 15 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | 16.384 | 4 | 65.536 | 31,89 | 127,6 | 0,092 | 0,012 | 1 | 9 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,90 | 382,8 | 0,043 | 0,004 | 7 | 16 |
| `layer_10/blocks_32k_size_8/l0_32` | 10 | 32.768 | 8 | 262.144 | 31,90 | 255,2 | 0,122 | 0,014 | 31 | 88 |
| `layer_20/blocks_16k_size_12/l0_8` | 20 | 16.384 | 12 | 196.608 | 7,96 | 95,5 | 0,262 | 0,197 | 2.237 | 2.374 |
| `layer_20/blocks_32k_size_12/l0_32` | 20 | 32.768 | 12 | 393.216 | 31,94 | 383,3 | 0,158 | 0,040 | 380 | 498 |
| `layer_31/blocks_16k_size_4/l0_32` | 31 | 16.384 | 4 | 65.536 | 32,00 | 128,0 | 0,169 | 0,120 | 33 | 56 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; depende de la variante cargada y del modelo base `google/gemma-2-9b` que se debe ejecutar en paralelo para obtener activaciones. El repo completo ocupa 187,9 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para ejecutar Gemma 2 9B subyacente se requiere al menos una GPU con VRAM suficiente para el modelo base (no detallado aqui).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante `sae_lens.SAE.from_pretrained("chanind-goodfire/bsf-gemma-2-9b", "<variante>")`, con la version de SAELens que incluya el soporte de block-sparse featurizers (actualmente el PR https://github.com/decoderesearch/SAELens/pull/844).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Latentes | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| chanind-goodfire/bsf-gemma-2-9b | Block-sparse featurizer | google/gemma-2-9b | 65.536 a 393.216 segun variante | No disponible | No disponible | Hugging Face (1026 descargas) |
| SAEs clasicos sobre Gemma 2 9B (p. ej. Gemma Scope) | Sparse autoencoder | google/gemma-2-9b | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha |
| SAE estandar de SAELens | Sparse autoencoder | Diversos | No disponible | No disponible | No disponible | No disponible en esta ficha |

No se dispone de datos comparativos detallados de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para tareas de texto, codigo, razonamiento ni conversacion.
- Requiere una version de SAELens con soporte de block-sparse featurizers; la ficha referencia un PR abierto (https://github.com/decoderesearch/SAELens/pull/844) que puede no estar fusionado ni liberado.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion sin consultar el repositorio original.
- Idiomas y contexto no disponibles: cualquier analisis multilingue o de contexto largo depende del modelo base Gemma 2 9B, no de este repositorio.
- Algunas variantes presentan un numero elevado de bloques muertos e inertes (por ejemplo `layer_20/blocks_16k_size_12/l0_8` con 2.237 muertos y 2.374 inertes), lo que reduce la utilidad practica de esas configuraciones.
- Los featurizers solo son validos para la capa y el hook point especificados (`blocks.N.hook_resid_post`); no son transferibles a otras capas ni a otros modelos.
- El tamano del repositorio (187,9 GB) implica requisitos de almacenamiento considerables; conviene descargar solo la variante necesaria.
- Riesgo de alucinacion: no aplica directamente al no ser generativo, pero las interpretaciones derivadas de las features deben validarse experimentalmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-9b
- PR de SAELens con soporte de block-sparse featurizers: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/google/gemma-2-9b
