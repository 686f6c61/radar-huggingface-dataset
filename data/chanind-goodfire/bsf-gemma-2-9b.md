# chanind-goodfire/bsf-gemma-2-9b

## Resumen

`chanind-goodfire/bsf-gemma-2-9b` es un repositorio de block-sparse featurizers (BSF), una variante de autoencoder disperso entrenada sobre el modelo `google/gemma-2-9b` para tareas de interpretabilidad mecanicista. No es un modelo generativo en si, sino un conjunto de artefactos que descomponen las activaciones del residual stream de Gemma 2 9B en caracteristicas interpretables mediante bloques dispersos con activacion JumpReLU.

El repositorio lo publica el usuario `chanind-goodfire` y se integra en la libreria SAELens (requiere la version 6.61.0 o posterior). Incluye featurizers entrenados en cuatro puntos de hook distintos del residual stream: `blocks.2.hook_resid_post`, `blocks.10.hook_resid_post`, `blocks.20.hook_resid_post` y `blocks.31.hook_resid_post`. Para cada capa se ofrecen configuraciones que varian el numero de bloques (16k, 32k y 65k), el tamano de bloque (4, 8 y 12) y el nivel de esparsidad (L0 de 8 o 32 bloques activos).

Su relevancia radica en que permite aplicar tecnicas de analisis de caracteristicas sobre un modelo de 9 mil millones de parametros con metricas publicadas de calidad de reconstruccion (FVU y dCE), lo que facilita auditar el comportamiento interno de Gemma 2 9B en investigacion de seguridad y alineamiento. El tamano del repositorio, 375,9 GB, refleja el elevado numero de configuraciones y el gran numero de latentes por variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer con activacion JumpReLU sobre el residual stream de `google/gemma-2-9b` |
| Parametros totales | no disponible (los latentes varian entre 65.536 y 393.216 por configuracion; no se indica el total de pesos del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos se cargan mediante `SAE.from_pretrained` de SAELens; la model card no detalla el formato de fichero) |

## Arquitectura y entrenamiento

Los featurizers son block-sparse: agrupan los latentes en bloques de tamano 4, 8 o 12 y aplican esparsidad a nivel de bloque, de modo que un numero fijo de bloques (L0 de 8 o 32) se activa por token. Cada bloque contiene varios latentes, por lo que el numero efectivo de latentes activos es siempre un multiplo del tamano de bloque (por ejemplo, L0 8 con tamano 12 implica 96 latentes activos; L0 32 con tamano 12 implica 384 latentes activos). La funcion de activacion es JumpReLU, una no linealidad con umbral aprendido que favorece la esparsidad real frente al reLU estandar.

Se entrenan sobre el residual stream de `google/gemma-2-9b` en cuatro capas (2, 10, 20 y 31), con puntos de hook `blocks.N.hook_resid_post`. Las metricas publicadas incluyen FVU (fraccion de varianza no explicada), dCE en nats (cambio en la entropia cruzada al intervenir con el featurizer), y conteos de caracteristicas muertas (dead) e inertes (inert). La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, ya que el entrenamiento corresponde a un autoencoder sobre activaciones, no a un modelo de lenguaje.

## Capacidades

- Descomposicion e interpretacion de activaciones del residual stream de Gemma 2 9B en caracteristicas dispersas.
- Analisis de caracteristicas en cuatro capas: temprana (2), media-baja (10), media-alta (20) y final (31).
- Configuraciones multiples por capa: 16k, 32k y 65k bloques; tamano de bloque 4, 8 y 12; esparsidad L0 de 8 o 32 bloques.
- Metricas cuantitativas de calidad de reconstruccion (FVU y dCE) por configuracion.
- Integracion directa con SAELens 6.61.0 o posterior.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues propias: es un artefacto de interpretabilidad.

## Casos de uso

- Auditoria de caracteristicas en investigacion de alineamiento: cargar un featurizer con `SAE.from_pretrained` y analizar que direcciones del residual stream se activan ante prompts concretos, usando FVU y dCE como criterios para elegir la configuracion.
- Deteccion de circuitos y mecanismos internos: comparar activaciones en las capas 2, 10, 20 y 31 para localizar el punto del modelo donde emerge una capacidad determinada.
- Intervenciones y edicion de activaciones: usar los latentes identificados para ablar o amplificar caracteristicas especificas y medir el efecto con dCE.
- Estudio de caracteristicas muertas e inertes: las configuraciones con recuentos altos de dead e inert (por ejemplo, `layer_20/blocks_16k_size_12/l0_8` con 2.237 dead y 2.374 inert) permiten estudiar la utilizacion de latentes y guiar el reentrenamiento.
- Validacion de metodos de interpretabilidad: comparar block-sparse featurizers con SAEs estandar sobre el mismo modelo y punto de hook, midiendo el compromiso entre esparsidad y reconstruccion.
- Investigacion academica reproducible: el repositorio fija configuraciones concretas con metricas publicadas, lo que permite replicar experimentos sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si proporciona metricas de reconstruccion por configuracion; a modo de referencia, se muestran algunas:

| Configuracion | Capa | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,116 | 0,025 | 1 | 15 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,90 | 382,8 | 0,043 | 0,004 | 7 | 16 |
| `layer_10/blocks_16k_size_8/l0_32` | 10 | 16.384 | 8 | 131.072 | 31,88 | 255,0 | 0,137 | 0,016 | 4 | 25 |
| `layer_20/blocks_16k_size_12/l0_8` | 20 | 16.384 | 12 | 196.608 | 7,96 | 95,5 | 0,262 | 0,197 | 2.237 | 2.374 |
| `layer_31/blocks_16k_size_4/l0_32` | 31 | 16.384 | 4 | 65.536 | 32,00 | 128,0 | 0,169 | 0,120 | 33 | 56 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 375,9 GB en total, pero cada configuracion individual se carga por separado; no se detalla el peso en VRAM de cada una.
- El modelo base al que se aplican los featurizers, `google/gemma-2-9b`, requiere aproximadamente 18 GB en fp16 para inferencia, aunque la model card no lo especifica.
- GPU recomendadas: no disponible.
- Opciones de despliegue: carga mediante la libreria SAELens (`SAE.from_pretrained`), que a su vez depende de PyTorch; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de otros block-sparse featurizers comparables para `google/gemma-2-9b`, ni de metricas para contrastar con SAEs estandar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `chanind-goodfire/bsf-gemma-2-9b` | no disponible (latentes de 65.536 a 393.216 por configuracion) | no disponible | no disponible | Hugging Face, libreria saelens |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un artefacto de interpretabilidad, no un modelo de lenguaje: no debe usarse para generacion, agentes ni tool calling.
- La licencia no se especifica en la model card, lo que impide confirmar condiciones de uso comercial.
- Requiere SAELens 6.61.0 o posterior; versiones anteriores no cargaran los pesos.
- Los featurizers solo cubren cuatro capas (2, 10, 20 y 31) y el punto de hook `hook_resid_post`; no se han entrenado sobre atenciones, MLP ni otras capas.
- Los recuentos de caracteristicas muertas e inertes son altos en varias configuraciones (por ejemplo, mas de 2.000 en `layer_20/blocks_16k_size_12/l0_8`), lo que indica latentes poco utilizados.
- El tamano del repositorio (375,9 GB) puede complicar la descarga y el almacenamiento en entornos con espacio limitado.
- No se publican datos de sesgo, idiomas soportados ni evaluaciones de robustez, ya que corresponden al modelo base y no a este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-9b
