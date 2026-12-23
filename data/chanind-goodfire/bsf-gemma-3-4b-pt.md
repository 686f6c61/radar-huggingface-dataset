# chanind-goodfire/bsf-gemma-3-4b-pt

## Resumen

`chanind-goodfire/bsf-gemma-3-4b-pt` es un conjunto de block-sparse featurizers (BSF) entrenados sobre el residual stream del modelo `google/gemma-3-4b-pt`. No es un modelo generativo en si, sino un conjunto de sparse autoencoders con estructura de bloques (JumpReLU) pensados para interpretabilidad mecanistica: descomponer las activaciones internas de Gemma 3 4B en caracteristicas dispersas y analizables.

El repositorio incluye decenas de variantes que cubren cuatro capas del transformer (2, 8, 16 y 25), distintos numeros de bloques (16k, 32k y 65k), tamanos de bloque (4, 8 y 12) y niveles de dispersidad (L0 de 8 o 32 bloques activos). Cada variante se identifica por una ruta como `layer_2/blocks_16k_size_4/l0_8` y se carga mediante la libreria SAELens.

Su relevancia radica en que los BSFs agrupan caracteristicas correlacionadas en bloques, lo que reduce el coste de entrenamiento frente a SAEs clasicos y mejora la interpretabilidad de las representaciones. El repositorio ocupa 252,4 GB y acumula unas 6.904 descargas, lo que indica uso activo en la comunidad de interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (JumpReLU) sobre el residual stream de `google/gemma-3-4b-pt` |
| Parametros totales | No disponible (varia por variante; hasta 65.536 bloques x tamano 4/8/12 y 393.216 latentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base Gemma 3 4B) |
| Licencia | No disponible |
| Formato de pesos | Pesos SAELens (cargables con `SAE.from_pretrained`), no disponible el formato exacto de fichero |

Variantes principales documentadas en la model card:

| Variante | Capa | Hook point | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) |
|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | `blocks.2.hook_resid_post` | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,168 | 0,045 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | `blocks.2.hook_resid_post` | 16.384 | 4 | 65.536 | 32,02 | 128,1 | 0,130 | 0,023 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | `blocks.2.hook_resid_post` | 32.768 | 12 | 393.216 | 31,91 | 382,9 | 0,066 | 0,008 |
| `layer_8/blocks_16k_size_4/l0_8` | 8 | `blocks.8.hook_resid_post` | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,338 | 0,243 |
| `layer_16/blocks_16k_size_4/l0_8` | 16 | `blocks.16.hook_resid_post` | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,406 | 0,465 |
| `layer_25/blocks_16k_size_4/l0_8` | 25 | `blocks.25.hook_resid_post` | 16.384 | 4 | 65.536 | 7,99 | 31,9 | 0,297 | 0,393 |

## Arquitectura y entrenamiento

Cada BSF es un sparse autoencoder con activacion JumpReLU y estructura de bloques: en lugar de activar neuronas individuales, activa bloques completos de 4, 8 o 12 latentes, lo que impone una forma de dispersion estructurada. Los featurizers se entrenan sobre el residual stream (`hook_resid_post`) de capas concretas de `google/gemma-3-4b-pt`, con configuraciones que abarcan desde 16.384 hasta 65.536 bloques y entre 65.536 y 393.216 latentes totales.

La model card reporta metricas de reconstruccion (FVU, fraction of variance unexplained) y de perdida de cross-entropy (dCE en nats) para cada variante, junto con el numero de latentes muertos (`dead`) e inertes (`inert`). La calidad mejora al aumentar el numero de bloques y el tamano de bloque: por ejemplo, en la capa 2 se pasa de FVU 0,168 y dCE 0,045 en `blocks_16k_size_4/l0_8` a FVU 0,066 y dCE 0,008 en `blocks_32k_size_12/l0_32`. No se documentan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de regularizacion adicionales.

## Capacidades

- Extraccion de caracteristicas dispersas e interpretables del residual stream de Gemma 3 4B en las capas 2, 8, 16 y 25.
- Analisis de activaciones por bloques (4, 8 o 12 latentes por bloque) con dispersion controlada (L0 de 8 o 32 bloques).
- Reconstruccion y evaluacion cuantitativa mediante FVU y dCE, con recuento de latentes muertos e inertes por variante.
- Carga programatica mediante `SAELens` (`SAE.from_pretrained`), con soporte de block-sparse featurizer pendiente de fusionar en el PR 844 del repositorio de SAELens.
- No es un modelo generativo: no realiza generacion de texto, codigo, tool calling ni razonamiento por si mismo; su funcion es interpretar las representaciones internas de Gemma 3 4B.

## Casos de uso

- Analisis de interpretabilidad mecanistica: descomponer activaciones de Gemma 3 4B en caracteristicas dispersas para estudiar que conceptos codifica cada capa, usando la variante de capa y dispersion mas adecuada al presupuesto de computo.
- Investigacion de circuitos y atribucion: localizar bloques de caracteristicas activados ante prompts concretos para trazar el flujo de informacion entre capas 2, 8, 16 y 25.
- Deteccion de caracteristicas anomales: emplear las metricas de latentes muertos e inertes para identificar representaciones infrautilizadas o redundantes en el modelo base.
- Monitorizacion de seguridad y alineamiento: inspeccionar activaciones ante entradas adversarias para detectar patrones asociados a contenido sensible o jailbreaks.
- Comparativa de metodos de interpretabilidad: usar las distintas configuraciones (16k/32k/65k bloques, tamanos 4/8/12) como referencia para comparar FVU y dCE frente a SAEs clasicos.
- Docencia y formacion: ilustrar con un caso real y reproducible como funcionan los sparse autoencoders con dispersion estructurada sobre un modelo abierto de 4B de parametros.
- Auditoria de modelos en produccion: analizar las representaciones internas de Gemma 3 4B en despliegues para detectar sesgos o comportamientos no deseados antes de poner el modelo en servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de reconstruccion y fidelidad de los featurizers (FVU, dCE, latentes muertos e inertes), resumidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 252,4 GB, aunque cada variante individual es mucho menor (desde 65.536 hasta 393.216 latentes).
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento y la evaluacion de featurizers sobre un modelo de 4B suelen requerir GPU con al menos 16-24 GB de VRAM, pero no se confirma en la model card.
- Compatibilidad con GPU de consumo: no confirmada; depende de la variante cargada y del modelo base Gemma 3 4B.
- Opciones de despliegue: carga mediante la libreria SAELens (`SAE.from_pretrained`), con soporte de block-sparse featurizer pendiente de fusionar en el PR 844. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros conjuntos de sparse autoencoders o block-sparse featurizers comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo ni tareas de razonamiento; su unico proposito es la interpretabilidad.
- Dependencia de una version no publicada de SAELens: la carga requiere el PR 844 del repositorio de SAELens, aun no fusionado, lo que puede provocar incompatibilidades.
- Licencia no disponible: no se especifica la licencia del repositorio, por lo que el uso comercial queda sin garantias hasta confirmacion del autor.
- Idiomas no disponibles: no se documenta que idiomas cubren las caracteristicas extraidas, aunque heredan el comportamiento del modelo base Gemma 3 4B.
- Calidad desigual entre variantes: las metricas FVU y dCE empeoran notablemente en capas mas profundas (por ejemplo, FVU 0,406 en capa 16 frente a 0,168 en capa 2 para la misma configuracion), y algunas variantes presentan miles de latentes muertos o inertes (hasta 10.670 inertes en `layer_16/blocks_32k_size_12/l0_8`).
- Riesgo de interpretacion erronea: las caracteristicas extraidas por SAEs no garantizan una correspondencia semantica limpia con conceptos humanos; requieren validacion manual.
- Sin datos de sesgos ni alucinacion: al no ser un modelo generativo, no aplican en el sentido habitual, pero las caracteristicas extraidas pueden reflejar sesgos presentes en Gemma 3 4B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-4b-pt
- Pull request de SAELens con soporte de block-sparse featurizer: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: `google/gemma-3-4b-pt` (no se proporciona URL directa en la informacion disponible)
